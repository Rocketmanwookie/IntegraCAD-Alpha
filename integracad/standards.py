"""UL 508A Listing Gate and Standards Profile Guardrails (pure stdlib).

Evaluates physical parts, wire rules, safety circuits, and hazardous-location
declarations against explicit project standards profiles. Software outputs form
part of an Acceptance Documentation Package for qualified engineer review and
never confer UL listing, code compliance, or achieved safety PL/Category.
"""
from __future__ import annotations

import math
from typing import Any, Iterable

from .parts import bom_candidates

Record = dict[str, Any]

UL508A_BLOCKED = 'blocked_ul508a_defect'
UL508A_READY = 'ready_for_ul508a_review'
UL508A_BLOCKED_BANNER = (
    'BLOCKED - UNRESOLVED UL 508A DEFECTS (NOT READY FOR PANEL SHOP INSPECTION)'
)
UL508A_REVIEW_DISCLAIMER = (
    'Acceptance Documentation Package for qualified engineer & UL 508A MTR review. '
    'Software output does NOT confer UL Listing or NITW certification.'
)


def _props(record: Record) -> dict[str, Any]:
    p = record.get('properties')
    return p if isinstance(p, dict) else {}


def _has_source(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    return (
        isinstance(value, dict)
        and bool(value.get('document') or value.get('url') or value.get('title'))
        and bool(value.get('locator') or value.get('revision') or value.get('checked_date'))
    )


def _project_props(records_or_project: Any) -> dict[str, Any]:
    if isinstance(records_or_project, dict):
        if 'properties' in records_or_project and isinstance(records_or_project['properties'], dict):
            return records_or_project['properties']
        return records_or_project
    for r in records_or_project or ():
        if isinstance(r, dict) and r.get('kind') in {'CI_Project', 'project', 'infeed'}:
            return _props(r)
    return {}


def _extract_ul_fields(part: dict[str, Any]) -> dict[str, Any]:
    props = _props(part) if 'properties' in part and isinstance(part['properties'], dict) else {}
    prop_cert = props.get('certification') if isinstance(props.get('certification'), dict) else {}
    top_cert = part.get('certification') if isinstance(part.get('certification'), dict) else {}
    containers = [c for c in (props, prop_cert, part, top_cert) if isinstance(c, dict) and c]

    def _pick(*keys: str, default: Any = None, allow_false: bool = False) -> Any:
        for k in keys:
            for container in containers:
                if k in container:
                    val = container[k]
                    if val is None or val == '':
                        continue
                    if val is False and not allow_false:
                        continue
                    return val
        return default

    ul_status = _pick('ul_status', 'ul508a_status')
    ul_ccn = _pick('ul_ccn', 'ul_category_code', default='')
    ul_file = _pick('ul_file_number', default='')
    ul_std = _pick('ul_standard', default='')
    source = _pick('listing_source', 'source')
    coas: Any = []
    for container in containers:
        val = container.get('ul_conditions_of_acceptability')
        if isinstance(val, list) and val:
            coas = list(val)
            break
        if isinstance(val, str) and val.strip():
            coas = [val]
            break
    coa_reviewed = _pick('coa_reviewed', default=False, allow_false=True)
    coa_disp = _pick('coa_reviewer_disposition', default='')

    device_role = _pick('device_role', 'role', default='')
    if not device_role:
        for container in (props, part):
            roles = container.get('roles')
            if isinstance(roles, list) and roles and isinstance(roles[0], str):
                device_role = roles[0]
                break

    sccr_raw = _pick('sccr_ka')
    if isinstance(sccr_raw, dict):
        sccr_val = sccr_raw.get('value') if sccr_raw.get('unit') == 'kA' else None
    else:
        sccr_val = sccr_raw

    return {
        'ul_status': str(ul_status).strip() if ul_status not in (None, '') else 'Unverified',
        'ul_ccn': str(ul_ccn or '').strip(),
        'ul_file_number': str(ul_file or '').strip(),
        'ul_standard': str(ul_std or '').strip(),
        'listing_source': source,
        'ul_conditions_of_acceptability': coas,
        'coa_reviewed': bool(coa_reviewed),
        'coa_reviewer_disposition': str(coa_disp or '').strip(),
        'circuit_zone': str(_pick('circuit_zone', default='') or '').strip().lower(),
        'device_role': str(device_role or '').strip().lower(),
        'sccr_ka': sccr_val,
        'article_number': str(_pick('article_number', 'part_number', default='') or '').strip(),
        'manufacturer': str(_pick('manufacturer', default='') or '').strip(),
    }


def evaluate_ul508a_listing_gate(
    project: dict[str, Any] | None,
    physical_parts: Iterable[dict[str, Any]],
) -> dict[str, Any]:
    """Enforce universal UL 508A part listing across database & PDF exports."""
    proj = _project_props(project or {})
    enabled = bool(proj.get('ul508a_enabled'))
    parts = list(physical_parts)
    if not enabled:
        return {
            'enabled': False,
            'status': 'not_applicable',
            'compliant_parts': [],
            'blockers': [],
            'rows': [],
            'banner': '',
            'certified': False,
            'basis': 'UL 508A is not enabled on this project',
        }

    compliant: list[str] = []
    blockers: list[dict[str, Any]] = []
    rows: list[dict[str, Any]] = []

    for index, part in enumerate(parts, 1):
        pid = str(part.get('id') or f'part-{index}')
        label = str(part.get('label') or pid)
        meta = _extract_ul_fields(part)
        part_issues: list[tuple[str, str]] = []

        if meta['ul_status'] not in {'UL_Listed', 'UL_Recognized'}:
            part_issues.append((
                'unlisted_or_unverified',
                f"Part '{label}' has UL status '{meta['ul_status']}'; every part in a UL 508A project must be UL_Listed or UL_Recognized",
            ))
        if not meta['ul_file_number']:
            part_issues.append(('missing_ul_file_number', f"Part '{label}' is missing a verified UL file number (e.g., E123456)"))
        if not meta['ul_ccn']:
            part_issues.append(('missing_ul_ccn', f"Part '{label}' is missing a UL Category Control Number (CCN)"))
        if not _has_source(meta['listing_source']):
            part_issues.append(('missing_listing_source', f"Part '{label}' is missing a locatable UL listing source citation"))
        if meta['ul_status'] == 'UL_Recognized':
            if not meta['ul_conditions_of_acceptability'] or not meta['coa_reviewed']:
                part_issues.append((
                    'unreviewed_recognized_coa',
                    f"UL Recognized part '{label}' requires documented Conditions of Acceptability and reviewer sign-off (coa_reviewed=True)",
                ))

        # Hard guardrail: UL 1077 / QVNU2 supplementary protectors cannot serve as Feeder/Branch OCPD.
        is_ul1077 = meta['ul_standard'].upper().replace(' ', '') == 'UL1077' or meta['ul_ccn'].upper() == 'QVNU2'
        if is_ul1077 and (
            meta['circuit_zone'] in {'feeder', 'branch'}
            or meta['device_role'] in {'circuit_breaker', 'disconnect', 'fuse_assembly', 'bcpd'}
        ):
            part_issues.append((
                'ul1077_in_branch_or_feeder_slot',
                f"Part '{label}' is UL 1077 / QVNU2 supplementary protection and is hard-blocked from Feeder/Branch OCPD slots under UL 508A",
            ))

        # UL 508A Rev. 2025-06-26: one-port SPDs connected to power circuits require explicit SCCR.
        if (meta['device_role'] == 'spd' or meta['ul_ccn'].upper() == 'VZCA') and meta['circuit_zone'] != 'control':
            sccr = meta['sccr_ka']
            valid_sccr = False
            if sccr not in (None, '') and not isinstance(sccr, bool):
                try:
                    valid_sccr = math.isfinite(float(sccr)) and float(sccr) > 0
                except (TypeError, ValueError):
                    valid_sccr = False
            if not valid_sccr:
                part_issues.append((
                    'spd_missing_sccr',
                    f"Power-circuit SPD '{label}' requires an explicit marked SCCR (kA) under UL 508A Rev. 2025-06-26",
                ))

        for code, msg in part_issues:
            blockers.append({
                'part_id': pid,
                'label': label,
                'article_number': meta['article_number'],
                'code': code,
                'message': msg,
            })

        if not part_issues:
            compliant.append(pid)

        rows.append({
            'id': pid,
            'label': label,
            'article_number': meta['article_number'],
            'manufacturer': meta['manufacturer'],
            'ul_status': meta['ul_status'],
            'ul_ccn': meta['ul_ccn'],
            'ul_file_number': meta['ul_file_number'],
            'ul_standard': meta['ul_standard'],
            'coa_status': (
                'reviewed' if meta['ul_status'] == 'UL_Recognized' and meta['coa_reviewed']
                else ('coa_review_required' if meta['ul_status'] == 'UL_Recognized' else 'n/a')
            ),
            'circuit_zone': meta['circuit_zone'] or 'unspecified',
            'sccr_ka': '' if meta['sccr_ka'] is None else meta['sccr_ka'],
            'gate_status': 'blocked' if part_issues else 'verified_metadata',
            'issues': '; '.join(msg for _, msg in part_issues),
        })

    if not parts:
        blockers.append({
            'part_id': '',
            'label': 'Project BOM',
            'article_number': '',
            'code': 'empty_bom',
            'message': 'UL 508A project contains no physical parts to audit',
        })

    status = UL508A_BLOCKED if blockers else UL508A_READY
    return {
        'enabled': True,
        'status': status,
        'compliant_parts': compliant,
        'blockers': blockers,
        'rows': rows,
        'banner': UL508A_BLOCKED_BANNER if blockers else UL508A_REVIEW_DISCLAIMER,
        'certified': False,
        'basis': UL508A_REVIEW_DISCLAIMER,
    }


def ul508a_gate_for_records(records: Iterable[Record]) -> dict[str, Any]:
    """Convenience helper evaluating the UL 508A Listing Gate on a full record list."""
    recs = list(records)
    return evaluate_ul508a_listing_gate(_project_props(recs), bom_candidates(recs))


def standards_profile_tuple(project: dict[str, Any] | None) -> dict[str, str]:
    """Return a composite, non-conflated standards profile tuple for a project."""
    proj = _project_props(project or {})
    explicit = proj.get('standards_profile') if isinstance(proj.get('standards_profile'), dict) else {}
    editions = proj.get('standards_editions') if isinstance(proj.get('standards_editions'), dict) else {}
    elec = str(proj.get('electrical_profile') or '').upper()
    if explicit.get('machinery_standard'):
        machinery = str(explicit['machinery_standard'])
    elif 'IEC' in elec and 'NFPA' not in elec:
        machinery = 'IEC_60204_1'
    else:
        nfpa_ed = str(editions.get('NFPA79') or '2024').strip()
        machinery = f'NFPA_79_{nfpa_ed}'
    if explicit.get('panel_construction_standard'):
        panel_std = str(explicit['panel_construction_standard'])
    elif proj.get('ul508a_enabled'):
        ul_ed = str(editions.get('UL508A') or '3 (revision 2025-06-26)').strip()
        panel_std = f'UL_508A_{ul_ed}'
    else:
        panel_std = 'NONE'
    install = str(explicit.get('installation_code') or ('IEC_60364' if machinery.startswith('IEC') else 'NEC'))
    naming = str(explicit.get('device_naming_convention') or (
        'IEC_81346' if str(proj.get('naming_profile') or 'IEC').upper().startswith('IEC') else 'NFPA_JIC'
    ))
    return {
        'machinery_standard': machinery,
        'panel_construction_standard': panel_std,
        'installation_code': install,
        'device_naming_convention': naming,
    }


def evaluate_is_entity_loop(
    barrier: dict[str, Any],
    field_device: dict[str, Any],
    cable: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Check all five NEC Art. 504 / UL 698A Intrinsic Safety entity inequalities."""
    issues: list[str] = []
    if not isinstance(barrier, dict) or not isinstance(field_device, dict):
        return {'valid': False, 'issues': ['Barrier and field device entity parameter maps are required']}
    cable = cable if isinstance(cable, dict) else {}

    def _req(mapping: dict[str, Any], *keys: str, label: str) -> float | None:
        for k in keys:
            val = mapping.get(k)
            if val not in (None, '') and not isinstance(val, bool):
                try:
                    num = float(val)
                    if math.isfinite(num) and num >= 0:
                        return num
                except (TypeError, ValueError):
                    pass
        issues.append(f'Missing or invalid numeric IS entity parameter: {label}')
        return None

    uo = _req(barrier, 'Uo', 'Voc', 'uo', 'voc', label='barrier Uo/Voc')
    io = _req(barrier, 'Io', 'Isc', 'io', 'isc', label='barrier Io/Isc')
    po = _req(barrier, 'Po', 'po', label='barrier Po')
    co = _req(barrier, 'Co', 'Ca', 'co', 'ca', label='barrier Co/Ca')
    lo = _req(barrier, 'Lo', 'La', 'lo', 'la', label='barrier Lo/La')

    ui = _req(field_device, 'Ui', 'Vmax', 'ui', 'vmax', label='field device Ui/Vmax')
    ii = _req(field_device, 'Ii', 'Imax', 'ii', 'imax', label='field device Ii/Imax')
    pi = _req(field_device, 'Pi', 'pi', label='field device Pi')
    ci = _req(field_device, 'Ci', 'ci', label='field device Ci')
    li = _req(field_device, 'Li', 'li', label='field device Li')

    cc = _req(cable, 'Ccable', 'C_cable', 'c_cable', label='cable capacitance C_cable')
    lc = _req(cable, 'Lcable', 'L_cable', 'l_cable', label='cable inductance L_cable')

    if uo is not None and ui is not None and uo > ui:
        issues.append(f'IS voltage violation: barrier Uo ({uo}) > field Ui ({ui})')
    if io is not None and ii is not None and io > ii:
        issues.append(f'IS current violation: barrier Io ({io}) > field Ii ({ii})')
    if po is not None and pi is not None and po > pi:
        issues.append(f'IS power violation: barrier Po ({po}) > field Pi ({pi})')
    if co is not None and ci is not None and cc is not None and co < ci + cc:
        issues.append(f'IS capacitance violation: barrier Co ({co}) < Ci + C_cable ({ci + cc})')
    if lo is not None and li is not None and lc is not None and lo < li + lc:
        issues.append(f'IS inductance violation: barrier Lo ({lo}) < Li + L_cable ({li + lc})')

    return {'valid': not issues, 'issues': issues}


def evaluate_standards_guardrails(
    records: Iterable[Record],
    rules: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evaluate NFPA 79, UL 508A, IEC isolation, Category 3, and HazLoc guardrails."""
    recs = list(records)
    proj = _project_props(recs)
    profile = standards_profile_tuple(proj)
    machinery = profile['machinery_standard'].upper()
    is_nfpa79 = machinery.startswith('NFPA_79')
    is_iec = machinery.startswith('IEC_60204')
    ul508a_on = bool(proj.get('ul508a_enabled'))
    parts = bom_candidates(recs)
    by_id = {r['id']: r for r in recs if 'id' in r}

    findings: list[dict[str, Any]] = []

    def add(standard: str, severity: str, code: str, message: str, affected_ids: list[str], source_ref: str, resolution: str):
        findings.append({
            'standard': standard,
            'severity': severity,
            'code': code,
            'message': message,
            'affected_ids': affected_ids,
            'source_reference': source_ref,
            'resolution_required': resolution,
        })

    # 1. Cross-standard wire profile / color / unit isolation
    by_circuit = (rules or {}).get('circuits', rules or {}) if isinstance(rules, dict) else {}
    for r in recs:
        if r.get('kind') not in {'wire', 'cable', 'CI_Wire', 'CI_Cable'}:
            continue
        p = _props(r)
        rule = p.get('wire_rule') or by_circuit.get(str(p.get('circuit_id', '')), {})
        if not isinstance(rule, dict) or not rule:
            continue
        r_prof = str(rule.get('profile') or '').upper()
        r_color = str(rule.get('color') or '').strip().lower().replace(' ', '_')
        r_unit = str(rule.get('size_unit') or '').strip()
        net_role = str(p.get('conductor_role') or rule.get('conductor_role') or '').strip().lower()
        if is_nfpa79 and 'IEC' in r_prof and 'NFPA' not in r_prof:
            add('NFPA 79 / IEC Isolation', 'blocker', 'cross_standard_wire_profile_conflict',
                f"Wire '{r['id']}' uses IEC rule profile '{rule.get('profile')}' inside an NFPA 79 project",
                [r['id']], 'NFPA 79:2024 Ch. 13 / ADR-0002', 'Supply an NFPA 79 wire rule without silently mixing IEC profiles')
        if is_iec and 'NFPA' in r_prof and 'IEC' not in r_prof:
            add('IEC 60204-1 / NFPA Isolation', 'blocker', 'cross_standard_wire_profile_conflict',
                f"Wire '{r['id']}' uses NFPA rule profile '{rule.get('profile')}' inside an IEC 60204-1 project",
                [r['id']], 'IEC 60204-1 / ADR-0002', 'Supply an IEC 60204-1 wire rule')
        if is_nfpa79 and ul508a_on and r_unit == 'mm2' and not rule.get('dual_rated_awg_verified'):
            add('UL 508A / NFPA 79', 'blocker', 'cross_standard_unit_conflict',
                f"Wire '{r['id']}' specifies mm2 sizing in a US NFPA 79 / UL 508A build without verified AWG equivalence",
                [r['id']], 'NFPA 79:2024 Ch. 12 / UL 508A', 'Use sourced AWG/kcmil conductor sizing or verified dual-rated AWG equivalence')
        if is_nfpa79 and net_role in {'ac_neutral', 'neutral'} and r_color in {'blue', 'light_blue'}:
            add('NFPA 79:2024', 'blocker', 'nfpa79_iec_blue_neutral_collision',
                f"Wire '{r['id']}' assigns blue/light-blue to AC neutral under NFPA 79 (blue is ungrounded DC control in NFPA 79; white/gray is AC neutral)",
                [r['id']], 'NFPA 79:2024 §13.2', 'Change grounded AC neutral conductor color to white or natural gray')

    # 2. NFPA 79 machinery mandates (stricter-wins even when UL 508A is enabled)
    safety_circuits = [r for r in recs if r.get('kind') in {'safety_circuit', 'CI_SafetyCircuit'}]
    if is_nfpa79 and safety_circuits:
        has_spd = any(
            str(_props(p).get('device_role') or _props(p).get('role') or '').lower() == 'spd'
            or str(_props(p).get('ul_ccn') or '').upper() == 'VZCA'
            for p in parts
        )
        if not has_spd:
            add('NFPA 79:2024', 'blocker', 'nfpa79_7_8_1_missing_spd',
                'Machine includes safety circuits but no UL 1449 Surge Protective Device (SPD) is present',
                [r['id'] for r in safety_circuits], 'NFPA 79:2024 §7.8.1', 'Add a UL 1449 SPD with marked SCCR to the panel power supply')
    for sc in safety_circuits:
        sp = _props(sc)
        stop_cat = str(sp.get('stop_category') or '').strip().lower()
        fn = str(sp.get('function') or '').lower()
        if is_nfpa79 and ('estop' in fn or 'e-stop' in fn or 'emergency' in fn) and stop_cat in {'2', 'cat_2', 'cat 2', 'category 2', 'category_2'}:
            add('NFPA 79:2024', 'blocker', 'nfpa79_cat2_estop_prohibited',
                f"Safety circuit '{sc['id']}' specifies Stop Category 2 for E-Stop; only Category 0 or Category 1 is permitted",
                [sc['id']], 'NFPA 79:2024 §9.2.5', 'Change E-Stop stop_category to Category 0 or Category 1')

    # 3. Category 3 Safety Architecture guardrails (ISO 13849-1)
    cat3_active = bool(proj.get('safety_category_3_requested')) or any(
        '3' in str(_props(sc).get('target_category') or _props(sc).get('required_performance') or '')
        and 'cat' in str(_props(sc).get('target_category') or _props(sc).get('required_performance') or '').lower()
        for sc in safety_circuits
    )
    if cat3_active:
        if not safety_circuits:
            add('ISO 13849-1 Cat 3', 'blocker', 'cat3_no_safety_circuit',
                'Category 3 safety architecture is requested on project intake, but no CI_SafetyCircuit is defined',
                [], 'ISO 13849-1 Category 3', 'Define dual-channel safety circuit(s) with safety-rated logic solver, EDM, and manual reset')
        for sc in safety_circuits:
            sp = _props(sc)
            channels = sp.get('channels')
            dual = bool(sp.get('dual_channel')) or (isinstance(channels, int) and not isinstance(channels, bool) and channels >= 2) or (bool(sp.get('channel_a')) and bool(sp.get('channel_b')))
            if not dual:
                add('ISO 13849-1 Cat 3', 'blocker', 'cat3_single_channel_prohibited',
                    f"Safety circuit '{sc['id']}' lacks verified dual-channel architecture required for Category 3 single-fault tolerance",
                    [sc['id']], 'ISO 13849-1 Category 3', 'Model independent Channel A and Channel B inputs/outputs')
            if not (sp.get('edm_feedback_node_id') or sp.get('edm_monitored') is True or sp.get('sto_dual_channel') is True):
                add('ISO 13849-1 Cat 3', 'blocker', 'cat3_missing_edm_monitoring',
                    f"Safety circuit '{sc['id']}' is missing EDM mirror-contact feedback or dual-channel STO fault detection",
                    [sc['id']], 'ISO 13849-1 Category 3', 'Wire force-guided mirror NC contacts to EDM feedback or use certified dual-channel STO')
            ccf = sp.get('ccf_score')
            valid_ccf = isinstance(ccf, (int, float)) and not isinstance(ccf, bool) and math.isfinite(ccf) and ccf >= 65
            if not valid_ccf:
                add('ISO 13849-1 Cat 3', 'blocker', 'cat3_ccf_below_65_or_missing',
                    f"Safety circuit '{sc['id']}' requires an ISO 13849-1 Annex F CCF score >= 65 (recorded: {ccf})",
                    [sc['id']], 'ISO 13849-1 Annex F', 'Complete and document Annex F Common Cause Failure mitigations (>= 65 points)')
            reset_val = str(sp.get('reset_behavior') or '').strip().lower()
            if not reset_val or 'auto' in reset_val:
                add('ISO 13849-1 Cat 3', 'blocker', 'cat3_missing_manual_reset',
                    f"Safety circuit '{sc['id']}' requires a monitored manual reset separate from machine Start",
                    [sc['id']], 'ISO 13849-1 / NFPA 79 §9.2.5', 'Specify supervised manual reset outside the hazard zone')

            # Hard block standard non-fail-safe PLC hardware in safety shutdown path
            referenced_ids: list[str] = []
            if sp.get('logic_solver_id'):
                referenced_ids.append(str(sp['logic_solver_id']))
            for key in ('device_ids', 'actuator_ids', 'input_ids'):
                if isinstance(sp.get(key), list):
                    referenced_ids.extend(str(x) for x in sp[key])
            for dev_id in referenced_ids:
                dev = by_id.get(dev_id)
                if not dev:
                    continue
                dp = _props(dev)
                if dp.get('safety_rated') is not True:
                    add('ISO 13849-1 Cat 3', 'blocker', 'cat3_standard_plc_prohibited',
                        f"Non-safety-rated device '{dev_id}' ({dp.get('article_number') or dev.get('label')}) is hard-blocked from Category 3 safety circuit '{sc['id']}'",
                        [sc['id'], dev_id], 'ISO 13849-1 Category 3 / ADR-0002',
                        'Use a dedicated safety relay/controller or certified fail-safe F-CPU + F-I/O (safety_rated=True)')

    # 4. Explosion-Proof & Hazardous Environment guardrails
    haz = proj.get('hazardous_location') if isinstance(proj.get('hazardous_location'), dict) else {}
    haz_text = str(proj.get('hazardous_location_classification') or '').strip()
    haz_active = bool(proj.get('explosion_proof_requested')) or bool(haz.get('classified')) or bool(haz_text)
    if haz_active:
        system = str(haz.get('code_system') or '').strip()
        has_div = system == 'NEC_500_Class_Div' or ('div' in haz_text.lower() or 'class ' in haz_text.lower())
        has_zone = system == 'NEC_505_Zone' or ('zone ' in haz_text.lower())
        if has_div and has_zone:
            add('NEC Art. 500/505', 'blocker', 'hazloc_system_conflict',
                'Hazardous location mixes Class/Division (NEC 500) and Zone (NEC 505/506) classifications in one declaration',
                [], 'NEC Art. 500 & 505', 'Declare either NEC Art. 500 Class/Division or NEC Art. 505/506 Zone explicitly without silent conversion')
        if not (has_div or has_zone):
            add('NEC Art. 500/505', 'blocker', 'hazloc_missing_classification',
                'Hazardous/explosion-proof build requested without explicit NEC Class/Division/Group/T-code or Zone classification',
                [], 'NEC Art. 500 / 505', 'Record exact site hazardous area classification and T-code before selecting hardware')

        strategy = str(haz.get('protection_strategy') or '').strip().lower()
        valid_strategies = {'nema_7_9', 'nfpa496_type_x', 'nfpa496_type_y', 'nfpa496_type_z', 'intrinsic_safety'}
        if strategy not in valid_strategies:
            add('NEC / NFPA 496', 'blocker', 'hazloc_missing_protection_strategy',
                'Hazardous location requires an explicit protection strategy (nema_7_9, nfpa496_type_x/y/z, or intrinsic_safety)',
                [], 'UL 1203 / NFPA 496 / NEC 504', 'Select and document the hazardous-location protection strategy')

        purge_verified = False
        if strategy == 'nfpa496_type_x':
            if haz.get('purge_power_cutoff_interlock') is True and haz.get('conduit_seals_present') is True:
                purge_verified = True
            else:
                add('NFPA 496 Type X', 'blocker', 'hazloc_type_x_missing_interlock',
                    'NFPA 496 Type X pressurization requires an automatic main power cut-off interlock and conduit pressure seals',
                    [], 'NFPA 496 Type X', 'Model Type X purge controller with automatic power cut-off and conduit seals')
        elif strategy == 'nfpa496_type_z':
            if haz.get('purge_pressure_alarm') is True and haz.get('conduit_seals_present') is True:
                purge_verified = True
            else:
                add('NFPA 496 Type Z', 'blocker', 'hazloc_type_z_missing_alarm',
                    'NFPA 496 Type Z pressurization requires continuous pressure-loss alarm and conduit pressure seals',
                    [], 'NFPA 496 Type Z', 'Model Type Z purge controller with continuous alarm and conduit seals')
        elif strategy == 'nema_7_9':
            if haz.get('conduit_seals_present') is not True:
                add('NEC 501.15', 'blocker', 'hazloc_missing_conduit_seals',
                    'NEMA 7/9 explosion-proof enclosure requires NEC 501.15 conduit seal-off fittings',
                    [], 'NEC 501.15 / UL 1203', 'Add UL 1203 conduit seal-off fittings at enclosure and boundary entries')

        for p_rec in parts:
            pp = _props(p_rec)
            rating = str(pp.get('hazloc_rating') or 'ordinary').strip().lower()
            role = str(pp.get('device_role') or pp.get('role') or '').strip().lower()
            if strategy == 'nema_7_9' and role == 'thermal_cooling':
                add('UL 1203 NEMA 7/9', 'blocker', 'hazloc_open_filter_fan_prohibited',
                    f"Open filter fan '{p_rec['id']}' is prohibited on a NEMA 7/9 explosion-proof enclosure",
                    [p_rec['id']], 'UL 1203', 'Use closed-box thermal conduction or hazardous-rated closed-loop cooling')
            if rating == 'ordinary' and not purge_verified:
                reason = (
                    f"Ordinary-location part '{p_rec['id']}' is hard-blocked under NFPA 496 Type Y (interior remains Div 2 / Zone 2)"
                    if strategy == 'nfpa496_type_y' else
                    f"Ordinary-location part '{p_rec['id']}' is hard-blocked in a classified hazardous location without validated Type X/Z pressurization"
                )
                add('NEC Art. 500/505 / NFPA 496', 'blocker', 'hazloc_ordinary_part_blocked',
                    reason, [p_rec['id']], 'UL 1203 / UL 121201 / NFPA 496',
                    'Replace with hazardous-rated hardware (Class_Div/Zone) or enclose inside a validated Type X/Z pressurized cabinet')

        for loop in haz.get('is_loops', []) if isinstance(haz.get('is_loops'), list) else []:
            if not isinstance(loop, dict):
                continue
            check = evaluate_is_entity_loop(loop.get('barrier') or {}, loop.get('field_device') or {}, loop.get('cable'))
            if not check['valid']:
                add('NEC Art. 504 / UL 698A', 'blocker', 'hazloc_is_entity_violation',
                    f"IS loop '{loop.get('id', 'unnamed')}' failed entity verification: {'; '.join(check['issues'])}",
                    [str(loop.get('id', ''))], 'NEC Art. 504 / UL 698A',
                    'Supply matching barrier, field device, and cable C/L parameters satisfying all five IS entity inequalities')

    blockers = [f for f in findings if f['severity'] == 'blocker']
    return {
        'profile_tuple': profile,
        'status': 'blocked_guardrail_defect' if blockers else 'ready_for_engineering_review',
        'blocker_count': len(blockers),
        'findings': findings,
        'certified': False,
        'basis': 'Deterministic Standards Profile Guardrails; software never certifies code compliance or achieved safety PL/Category',
    }
