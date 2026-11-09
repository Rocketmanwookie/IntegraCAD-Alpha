"""Source-governed preliminary infeed conductor proposal.

The project form records requirements. This module only proposes a conductor
when a designer supplies an explicit installation and calculation rule. It does
not implement NFPA 79, UL 508A, hazardous-location, or safety approval tables.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any

BLOCKED = 'blocked_missing_input'
PROPOSED = 'needs_engineering_decision'


def _positive(value: Any, name: str, *, allow_zero: bool = False) -> float:
    if isinstance(value, bool):
        raise ValueError(f'{name} must be a finite positive number')
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f'{name} must be a finite positive number') from exc
    if not math.isfinite(number) or number < 0 or (number == 0 and not allow_zero):
        raise ValueError(f'{name} must be a finite positive number')
    return number


def _source(value: Any) -> bool:
    return isinstance(value, dict) and bool(value.get('document') or value.get('url') or value.get('title')) and bool(value.get('locator') or value.get('revision'))


def _size_label(value: Any, unit: str) -> str:
    """Accept ordinary AWG and 1/0–4/0 names or positive metric area."""
    if unit == 'AWG':
        label = str(value).strip()
        if re.fullmatch(r'(?:[1-9]|[12][0-9]|3[0-9]|40|[1-4]/0)', label):
            return label
        raise ValueError('AWG size must be 1–40 or 1/0–4/0')
    if unit == 'mm2':
        return f'{_positive(value, "size"):g}'
    raise ValueError('size_unit must be AWG or mm2')


def design_constraints(data: dict[str, Any]) -> list[str]:
    """Surface owner requests to hardware, panel, wiring, and safety review."""
    result = []
    if data.get('safety_category_3_requested'):
        result.append('Category 3 safety architecture requested; risk assessment, safety-function design and validation remain required')
    if data.get('explosion_proof_requested'):
        result.append('Hazardous/classified-location review requested; document classification before selecting enclosure, devices or wiring method')
    if data.get('harsh_environment_requested'):
        result.append('Harsh environment requested; confirm ambient, washdown, corrosion, dust and outdoor conditions before equipment selection')
    if not data.get('available_fault_current_ka'):
        result.append('Available fault current is unresolved for later panel SCCR and protection review')
    for protocol in data.get('communication_protocols') or []:
        result.append(f'{protocol} communication requested; verify controller, module and device compatibility')
    if str(data.get('communication_other') or '').strip():
        result.append(f"Custom communication requirement: {str(data['communication_other']).strip()}; verify compatibility")
    for key, count in (data.get('planned_equipment_counts') or {}).items():
        result.append(f'{count} planned {key} unit(s); reconcile with I/O, catalog and panel design')
    return result


def load_infeed_rules(path: str | Path) -> dict[str, Any]:
    """Read a selected JSON rule file; never substitute a standards title for tables."""
    selected = Path(path).expanduser()
    if not selected.is_file() or selected.stat().st_size > 2_000_000:
        raise ValueError('Infeed rule path must be an existing JSON file under 2 MB')
    def reject(value):
        raise ValueError('Nonfinite JSON value: ' + value)
    data = json.loads(selected.read_text(encoding='utf-8'), parse_constant=reject)
    if not isinstance(data, dict) or not isinstance(data.get('infeed'), dict):
        raise ValueError('Infeed rule file needs an infeed object')
    return data['infeed']


def review_infeed(data: dict[str, Any], rules: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a sourced planning candidate or an exact missing-input list.

    Conductor candidates are tested against the designer's explicit ampacity,
    correction and resistance-only drop method. A breaker size is not a load
    current or available fault current. Output needs independent engineering
    review and cannot certify a machine or installation.
    """
    issues: list[str] = []
    constraints = design_constraints(data)
    values: dict[str, float] = {}
    for key, label in (
        ('upstream_breaker_a', 'Upstream breaker rating (A)'),
        ('amps', 'Expected running/load current (A)'),
        ('infeed_length_ft', 'One-way breaker-to-panel route length (ft)'),
        ('voltage_v', 'Nominal supply voltage (V)'),
    ):
        try:
            values[key] = _positive(data.get(key), label)
        except ValueError as exc:
            issues.append(str(exc))
    if data.get('load_current_basis') != 'expected_running_load':
        issues.append('Confirm expected running/load current; legacy available-current data is not a load basis')
    if str(data.get('load_duty') or '').strip().lower() in {'', 'unknown'}:
        issues.append('Record load duty before a conductor proposal')
    electrical_type = data.get('electrical_type')
    if electrical_type not in {'AC', 'DC'}:
        issues.append('Select AC or DC supply type')
    if electrical_type == 'AC' and data.get('phases') not in {1, 3}:
        issues.append('Select one or three AC phases')
    if data.get('explosion_proof_requested') and not str(data.get('hazardous_location_classification') or '').strip():
        issues.append('Document classified-location conditions before choosing an infeed wiring method')
    if rules is None:
        path = data.get('infeed_sizing_rule_path')
        if path:
            try:
                rules = load_infeed_rules(path)
            except (OSError, ValueError, json.JSONDecodeError) as exc:
                issues.append(f'Infeed rule file: {exc}')
        else:
            issues.append('Select a source-backed infeed sizing rule file for a wire-size proposal')
    if isinstance(rules, dict) and isinstance(rules.get('infeed'), dict):
        rules = rules['infeed']
    if not isinstance(rules, dict):
        rules = {}
    for key in ('profile', 'material', 'insulation', 'installation_method', 'termination_temperature_c',
                'ambient_c', 'current_carrying_conductors', 'required_current_factor',
                'breaker_ampacity_factor', 'voltage_drop_multiplier', 'max_drop_percent'):
        if key not in rules or rules[key] in (None, ''):
            issues.append(f'Infeed sizing rule requires {key}')
    if not _source(rules.get('source')):
        issues.append('Infeed sizing rule requires a source with locator or revision')
    conditions = rules.get('condition_basis')
    if not isinstance(conditions, dict) or not _source(conditions.get('source')):
        issues.append('Infeed sizing rule requires sourced condition_basis for ambient, carrying conductors and terminations')
    else:
        for field in ('ambient_c', 'current_carrying_conductors', 'termination_temperature_c'):
            if conditions.get(field) != rules.get(field):
                issues.append(f'condition_basis must match {field} in the sizing rule')
    if not isinstance(rules.get('correction_factors'), list):
        issues.append('Infeed sizing rule requires explicit correction_factors (empty list means unity)')
    if not isinstance(rules.get('ampacity_table'), list) or not rules.get('ampacity_table'):
        issues.append('Infeed sizing rule requires a sourced ampacity/resistance table')
    if data.get('harsh_environment_requested') and rules.get('environment_reviewed') is not True:
        issues.append('Harsh-environment correction needs designer review in the sizing rule')
    if data.get('explosion_proof_requested'):
        if rules.get('hazardous_location_reviewed') is not True or (
            rules.get('hazardous_location_classification') != data.get('hazardous_location_classification')
        ):
            issues.append('Sourcing rule must review and match the classified-location conditions')
    base = {'status': BLOCKED, 'issues': issues, 'selected_size': None, 'selected': None,
            'design_constraints': constraints,
            'basis': 'Preliminary breaker-to-panel conductor planning; sourced installation rule and engineer review required'}
    if issues:
        return base
    try:
        load = values['amps']
        breaker = values['upstream_breaker_a']
        if load > breaker:
            raise ValueError('Expected running load exceeds entered upstream breaker rating; review supply facts')
        length_m = values['infeed_length_ft'] * 0.3048
        voltage = values['voltage_v']
        load_factor = _positive(rules['required_current_factor'], 'required_current_factor')
        breaker_factor = _positive(rules['breaker_ampacity_factor'], 'breaker_ampacity_factor')
        correction = 1.0
        for index, factor in enumerate(rules['correction_factors']):
            f = _positive(factor, f'correction_factors[{index}]')
            if f > 1:
                raise ValueError('Correction factors above 1 need a separate reviewed method')
            correction *= f
        multiplier = _positive(rules['voltage_drop_multiplier'], 'voltage_drop_multiplier')
        max_drop = _positive(rules['max_drop_percent'], 'max_drop_percent')
        _positive(rules['termination_temperature_c'], 'termination_temperature_c')
        if isinstance(rules['ambient_c'], bool) or not math.isfinite(float(rules['ambient_c'])):
            raise ValueError('ambient_c must be a finite temperature')
        carrying = _positive(rules['current_carrying_conductors'], 'current_carrying_conductors')
        if not carrying.is_integer():
            raise ValueError('current_carrying_conductors must be a whole number')
        required = max(load * load_factor, breaker * breaker_factor)
        candidates = []
        for entry in rules['ampacity_table']:
            if not isinstance(entry, dict) or not _source(entry.get('source')) or entry.get('size_unit') not in {'AWG', 'mm2'}:
                continue
            try:
                ampacity = _positive(entry.get('ampacity_a'), 'ampacity_a') * correction
                resistance = _positive(entry.get('resistance_ohm_km'), 'resistance_ohm_km')
                size = _size_label(entry.get('size'), entry['size_unit'])
            except ValueError:
                continue
            drop_v = load * length_m / 1000 * resistance * multiplier
            drop_percent = 100 * drop_v / voltage
            if ampacity >= required and drop_percent <= max_drop:
                candidates.append({**entry, 'corrected_ampacity_a': ampacity,
                                   'voltage_drop_v': drop_v, 'voltage_drop_percent': drop_percent,
                                   'size': size})
        if not candidates:
            raise ValueError('No sourced table entry satisfies corrected ampacity and drop limit')
        selected = candidates[0]
        return {**base, 'status': PROPOSED, 'issues': [], 'selected_size': f"{selected['size']} {selected['size_unit']}",
                'selected': selected, 'candidates': candidates, 'length_m': length_m,
                'required_ampacity_a': required, 'rule_source': rules['source'], 'rule_profile': rules['profile']}
    except (TypeError, ValueError, KeyError) as exc:
        base['issues'].append(str(exc))
        return base
