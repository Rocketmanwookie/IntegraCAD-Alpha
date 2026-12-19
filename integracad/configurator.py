"""Siemens S7-1200 Configurator orchestrating Actual I/O, Controlled Loads, and Control Panel Standard subsystems.

Pure stdlib. Never fabricates vendor ratings or mixes S7-1200 Classic with G2
hardware, and hard-blocks non-safety-rated PLC hardware from Category 3 / F-I/O
safety paths.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any, Iterable

from .controlled_loads import derive_controlled_load_requirements, normalize_controlled_load
from .engineering import BLOCKED, PROPOSED, configure_hardware, signal_requirements
from .panel_configurator import STANDARD_PANEL_SUBSYSTEMS
from .parts import bom_candidates
from .standards import (
    evaluate_standards_guardrails,
    evaluate_ul508a_listing_gate,
    standards_profile_tuple,
)

Record = dict[str, Any]


def _props(record: Record) -> dict[str, Any]:
    p = record.get('properties')
    return p if isinstance(p, dict) else {}


def _project_props(records: list[Record]) -> dict[str, Any]:
    for r in records:
        if r.get('kind') in {'CI_Project', 'project', 'infeed'}:
            return _props(r)
    return {}


def _filter_generation_catalog(catalog: Any, generation: str | None) -> tuple[list[dict[str, Any]], list[str]]:
    """Enforce strict S7-1200 Classic vs. G2 segregation across CPUs and modules."""
    products = list(catalog.get('products', []) if isinstance(catalog, dict) else catalog)
    by_id = {str(p.get('id', p.get('article_number', ''))): p for p in products if isinstance(p, dict)}
    issues: list[str] = []
    filtered: list[dict[str, Any]] = []
    for p in products:
        if not isinstance(p, dict):
            continue
        p_gen = str(p.get('generation') or '').strip()
        if generation and p_gen and p_gen.lower() != generation.strip().lower():
            continue
        item = deepcopy(p)
        if str(item.get('kind', item.get('category', ''))).lower() == 'cpu' and isinstance(item.get('supported_modules'), list):
            clean_mods = []
            for mid in item['supported_modules']:
                mod = by_id.get(str(mid))
                if not mod:
                    clean_mods.append(mid)
                    continue
                m_gen = str(mod.get('generation') or '').strip()
                if p_gen and m_gen and p_gen.lower() != m_gen.lower():
                    issues.append(
                        f"Generation conflict blocked: CPU {item.get('id')} ({p_gen}) cannot mix with module {mid} ({m_gen})"
                    )
                    continue
                clean_mods.append(mid)
            item['supported_modules'] = clean_mods
        filtered.append(item)
    return filtered, issues


def run_s7_1200_configurator(
    records: Iterable[Record],
    catalog: Any,
    *,
    spare: float = 0.2,
    generation: str | None = None,
    dc_headroom: float = 0.25,
    rules: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run full Siemens S7-1200 Configurator across Actual I/O, Controlled Loads, and 13 panel subsystems."""
    recs = list(records)
    proj = _project_props(recs)
    profile = standards_profile_tuple(proj)
    effective_spare = max(float(spare), float(proj.get('spare_fraction', 0.2) or 0.2), 0.2)

    issues: list[str] = []

    # 1. Actual I/O demand (preserving >=20% spare per compatible physical channel type & station)
    io_demand = signal_requirements(recs, spare=effective_spare)
    safety_io_keys = [k for k in io_demand['counts'] if k.startswith(('FDI', 'FDO'))]
    cat3_requested = bool(proj.get('safety_category_3_requested'))

    # 2. Controlled Loads + Motor Plate branch derivations
    load_records = [
        r for r in recs
        if r.get('kind') in {'CI_ControlledLoad', 'CI_ManagedLoad', 'CI_Circuit', 'CI_MotorBranch', 'motor', 'heater', 'servo', 'load', 'circuit'}
        and not _props(r).get('exclude_from_loads')
    ]
    controlled_load_proposals = []
    required_load_roles: set[str] = set()
    proposed_io_from_loads: list[dict[str, Any]] = []
    dc_24v_load_a = 0.0
    for lr in load_records:
        derived = derive_controlled_load_requirements(normalize_controlled_load(lr), profile)
        derived['record_id'] = lr.get('id', '')
        controlled_load_proposals.append(derived)
        required_load_roles.update(derived['required_panel_roles'])
        dc_24v_load_a += float(derived['dc_24v_demand_a'])
        for ch in derived['proposed_io_channels']:
            proposed_io_from_loads.append({'load_id': lr.get('id', ''), 'load_tag': derived['tag'], **ch})
        if derived['status'] == BLOCKED:
            issues.append(f"Controlled Load '{derived['tag'] or lr.get('id')}': unresolved Motor Plate facts ({'; '.join(derived['missing_motor_plate_fields'])})")

    # 3. Generation-segregated Siemens S7-1200 selection & safety-CPU hard block
    filtered_products, gen_issues = _filter_generation_catalog(catalog, generation)
    issues.extend(gen_issues)
    has_ext_safety = any(
        str(_props(r).get('device_role') or _props(r).get('role') or '').lower() == 'safety_controller'
        and _props(r).get('safety_rated') is True
        for r in bom_candidates(recs)
    )
    need_f_cpu = bool(safety_io_keys) or (cat3_requested and not has_ext_safety)
    if safety_io_keys:
        # Standard non-safety CPUs/modules cannot satisfy FDI/FDO demand
        safe_products = []
        for p in filtered_products:
            kind = str(p.get('kind', p.get('category', ''))).lower()
            caps = p.get('capacities') if isinstance(p.get('capacities'), dict) else {}
            offers_safety = any(str(k).startswith(('FDI', 'FDO')) for k in caps)
            if kind in {'cpu', 'module'} and offers_safety and p.get('safety_rated') is not True:
                issues.append(f"Non-safety-rated PLC hardware '{p.get('id')}' blocked from FDI/FDO safety channels")
                continue
            safe_products.append(p)
        filtered_products = safe_products

    cpu_records = [p for p in filtered_products if str(p.get('kind', p.get('category', ''))).lower() == 'cpu']
    if need_f_cpu:
        if any(p.get('safety_rated') is True for p in cpu_records):
            filtered_products = [
                p for p in filtered_products
                if str(p.get('kind', p.get('category', ''))).lower() != 'cpu' or p.get('safety_rated') is True
            ]
    elif any(p.get('safety_rated') is not True for p in cpu_records):
        filtered_products = [
            p for p in filtered_products
            if str(p.get('kind', p.get('category', ''))).lower() != 'cpu' or p.get('safety_rated') is not True
        ]

    plc_proposal = configure_hardware(recs, {'products': filtered_products}, spare=effective_spare)
    if plc_proposal['selected']:
        by_id = {str(p.get('id', p.get('article_number', ''))): p for p in filtered_products}
        sel_cpu = by_id.get(plc_proposal['selected']['cpu'], {})
        if (safety_io_keys or cat3_requested) and sel_cpu.get('safety_rated') is not True:
            # Standard S7-1200 CPU is valid ONLY if safety circuits use an independent safety controller
            if safety_io_keys or (cat3_requested and not has_ext_safety):
                issues.append(
                    f"Selected standard S7-1200 CPU '{sel_cpu.get('id')}' (safety_rated=False) cannot serve as Category 3 / F-I/O safety solver; add a dedicated safety controller or select an S7-1200 F-CPU"
                )

    # 4. Dual power-rail accounting (5 V DC backplane vs 24 V DC field & Controlled Loads)
    backplane_5v_ma = float(plc_proposal['selected']['power_ma']) if plc_proposal['selected'] else 0.0
    dc_24v_device_a = 0.0
    for r in recs:
        p = _props(r)
        if p.get('dc_power_included') is True and p.get('current_a') is not None:
            val = p['current_a']['value'] if isinstance(p['current_a'], dict) else p['current_a']
            dc_24v_device_a += float(val) * float(p.get('quantity', 1))
    total_24v_a = round(dc_24v_load_a + dc_24v_device_a, 4)
    recommended_24v_psu_a = round(total_24v_a * (1.0 + max(dc_headroom, 0.2)), 4)

    # 5. Control Panel Standard 13-subsystem coverage audit
    present_roles: set[str] = set()
    for r in bom_candidates(recs):
        p = _props(r)
        for key in ('device_role', 'role'):
            if p.get(key):
                present_roles.add(str(p[key]).strip().lower())
        if isinstance(p.get('roles'), list):
            present_roles.update(str(x).strip().lower() for x in p['roles'])
        kind_role_map = {
            'CI_Panel': 'enclosure', 'CI_Backplate': 'backplate', 'CI_DINRail': 'din_rail',
            'CI_WireDuct': 'wire_duct', 'CI_TerminalStrip': 'terminal_strip',
            'CI_Fastener': 'fastener', 'CI_SafetyDevice': 'safety_device',
            'CI_SiemensS71200': 'plc_cpu',
        }
        if r.get('kind') in kind_role_map:
            present_roles.add(kind_role_map[r['kind']])
    if plc_proposal['selected']:
        present_roles.add('plc_cpu')
        if plc_proposal['selected'].get('modules'):
            present_roles.add('plc_module')

    subsystem_audit = {}
    for sub_id, spec in STANDARD_PANEL_SUBSYSTEMS.items():
        roles_tuple = spec['roles']
        covered = [role for role in roles_tuple if role in present_roles]
        needed_from_loads = [role for role in roles_tuple if role in required_load_roles and role not in present_roles]
        subsystem_audit[sub_id] = {
            'label': spec['label'],
            'covered_roles': covered,
            'missing_required_from_loads': needed_from_loads,
            'all_standard_roles': list(roles_tuple),
            'industry_leaders': list(spec['industry_leaders']),
        }

    # 6. Standards Guardrails & UL 508A Listing Gate on selected/placed hardware
    guardrails = evaluate_standards_guardrails(recs, rules=rules)
    by_id_all = {str(p.get('id', p.get('article_number', ''))): p for p in filtered_products}
    selected_candidates_as_parts = []
    if plc_proposal['selected']:
        for pid in [plc_proposal['selected']['cpu'], *plc_proposal['selected']['modules']]:
            if pid in by_id_all:
                selected_candidates_as_parts.append(by_id_all[pid])
    ul508a_parts = list(bom_candidates(recs)) + selected_candidates_as_parts
    ul508a = evaluate_ul508a_listing_gate(proj, ul508a_parts)

    if ul508a['enabled'] and ul508a['blockers']:
        issues.extend(f"UL508A [{b['code']}]: {b['message']}" for b in ul508a['blockers'])
    if guardrails['blocker_count']:
        issues.extend(f"Guardrail [{f['code']}]: {f['message']}" for f in guardrails['findings'] if f['severity'] == 'blocker')
    if plc_proposal['status'] == BLOCKED:
        issues.extend(plc_proposal['issues'])

    return {
        'status': BLOCKED if issues else PROPOSED,
        'standards_profile': profile,
        'io_demand': io_demand,
        'plc_station': plc_proposal,
        'controlled_loads': controlled_load_proposals,
        'proposed_io_from_loads': proposed_io_from_loads,
        'power_budgets': {
            'backplane_5v_dc_ma': backplane_5v_ma,
            'field_and_load_24v_dc_a': total_24v_a,
            'recommended_24v_psu_min_a': recommended_24v_psu_a,
            'dc_headroom_fraction': max(dc_headroom, 0.2),
        },
        'panel_subsystems': subsystem_audit,
        'ul508a_review': ul508a,
        'standards_guardrails': guardrails,
        'issues': list(dict.fromkeys(issues)),
        'certified': False,
        'basis': 'Siemens S7-1200 Configurator proposal covering Actual I/O, Controlled Loads, and Control Panel Standard subsystems; qualified engineering review required',
    }
