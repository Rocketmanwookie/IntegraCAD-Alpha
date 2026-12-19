"""Canonical Controlled Load and Motor Plate domain model (pure stdlib).

Driven electrical circuit branches (motors, VFDs, servos, hydraulics, pumps,
heat strips, solenoids/valves) are governed by physical Motor Plate or load
nameplate data rather than guessed from controller I/O counts. Legacy
``CI_ManagedLoad`` and ``managed_load_defaults`` shapes normalize cleanly into
this model without data loss.
"""
from __future__ import annotations

from copy import deepcopy
import math
from typing import Any

BLOCKED = 'blocked_missing_input'
PROPOSED = 'needs_engineering_decision'

CONTROLLED_LOAD_CATEGORIES = (
    'dol_motor',
    'vfd_motor',
    'servo_axis',
    'hydraulic_power_unit',
    'pump_motor',
    'resistive_heater',
    'solenoid_valve_contactor',
)

MOTOR_BRANCH_CATEGORIES = frozenset({
    'dol_motor',
    'vfd_motor',
    'servo_axis',
    'hydraulic_power_unit',
    'pump_motor',
})

THERMAL_SENSOR_TYPES = (
    'none',
    'ptc_thermistor',
    'klixon_nc_switch',
    'rtd_pt100',
    'kty84',
)

FEEDBACK_DEVICES = (
    'none',
    'incremental_ttl',
    'incremental_htl',
    'absolute_endat',
    'hiperface',
    'resolver',
    'drive_cliq',
)

_LEGACY_CATEGORY_MAP = {
    'motor': 'dol_motor',
    'heater': 'resistive_heater',
    'heat_strip': 'resistive_heater',
    'solenoid': 'solenoid_valve_contactor',
    'valve': 'solenoid_valve_contactor',
    'hydraulic': 'hydraulic_power_unit',
    'hydraulic_motor': 'hydraulic_power_unit',
    'pump': 'pump_motor',
    'servo': 'servo_axis',
    'motor_dol': 'dol_motor',
    'motor_vfd': 'vfd_motor',
    'servo_no_brake': 'servo_axis',
    'servo_with_brake': 'servo_axis',
    'solenoid_valve': 'solenoid_valve_contactor',
}


def _finite_number(value: Any, minimum: float = 0.0) -> float:
    if isinstance(value, bool):
        raise ValueError('boolean is not a numeric rating')
    result = float(value)
    if not math.isfinite(result) or result < minimum:
        raise ValueError(f'expected finite value >= {minimum}')
    return result


def motor_plate_defaults() -> dict[str, Any]:
    """Structured Motor Plate / load nameplate ratings (no guessed values)."""
    return {
        'source_basis': 'vendor_datasheet',
        'source_document': '',
        'manufacturer': '',
        'model_number': '',
        'supply_type': 'AC',
        'phases': None,
        'connected_voltage_v': None,
        'frequency_hz': 60,
        'nameplate_fla_a': None,
        'nec_table_flc_a': None,
        'nec_flc_source': '',
        'rated_shaft_power_value': None,
        'rated_shaft_power_unit': 'HP',
        'service_factor': None,
        'nema_code_letter': '',
        'locked_rotor_amps_a': None,
        'nema_design_letter': '',
        'continuous_duty': True,
        'inverter_duty_rated': None,
        'embedded_thermal_sensor': 'none',
        'has_holding_brake': False,
        'brake_voltage_v': None,
        'brake_current_a': None,
        'feedback_device': 'none',
        'enclosure_type': '',
        'hazloc_rated': False,
        't_code': '',
    }


def controlled_load_defaults() -> dict[str, Any]:
    """Canonical Stage 3 Controlled Load intake defaults."""
    return {
        'tag': '',
        'branch_category': 'vfd_motor',
        'load_type': 'motor',
        'drive_method': 'vfd',
        'data_source': 'manual',
        'datasheet_file': '',
        'voltage_v': None,
        'phases': None,
        'fla': None,
        'continuous': True,
        'wire_length_ft': None,
        'switching_method': 'contactor',
        'multi_motor_on_drive': False,
        'reversing': False,
        'coil_voltage_v': None,
        'coil_current_a': None,
        'motor_plate': motor_plate_defaults(),
    }


def _infer_branch_category(raw: dict[str, Any]) -> str:
    explicit = str(raw.get('branch_category') or '').strip().lower()
    if explicit in CONTROLLED_LOAD_CATEGORIES:
        return explicit
    if explicit in _LEGACY_CATEGORY_MAP:
        return _LEGACY_CATEGORY_MAP[explicit]
    load_type = str(raw.get('load_type') or '').strip().lower()
    drive = str(raw.get('drive_method') or '').strip().lower()
    if load_type == 'motor':
        if drive == 'vfd':
            return 'vfd_motor'
        if drive == 'driver':
            return 'servo_axis'
        return 'dol_motor'
    if load_type in _LEGACY_CATEGORY_MAP:
        return _LEGACY_CATEGORY_MAP[load_type]
    if drive == 'vfd':
        return 'vfd_motor'
    return 'dol_motor'


def normalize_controlled_load(record_or_dict: dict[str, Any]) -> dict[str, Any]:
    """Expand-contract adapter accepting canonical or legacy CI_ManagedLoad shapes."""
    if not isinstance(record_or_dict, dict):
        raise ValueError('Controlled load must be a field map')
    is_record = 'properties' in record_or_dict and isinstance(record_or_dict['properties'], dict)
    raw = dict(record_or_dict['properties']) if is_record else dict(record_or_dict)
    normalized = controlled_load_defaults()
    for key in normalized:
        if key == 'motor_plate':
            continue
        if key in raw and raw[key] is not None:
            normalized[key] = deepcopy(raw[key])
    if not normalized['tag'] and is_record:
        normalized['tag'] = str(record_or_dict.get('label') or record_or_dict.get('id') or '')
    if normalized['fla'] is None and raw.get('current_a') is not None:
        normalized['fla'] = raw['current_a']
    plate = motor_plate_defaults()
    raw_plate = raw.get('motor_plate')
    if isinstance(raw_plate, dict):
        plate.update(deepcopy(raw_plate))
    if plate['connected_voltage_v'] is None and normalized['voltage_v'] is not None:
        plate['connected_voltage_v'] = normalized['voltage_v']
    if plate['phases'] is None and normalized['phases'] is not None:
        plate['phases'] = normalized['phases']
    if plate['nameplate_fla_a'] is None and normalized['fla'] is not None:
        plate['nameplate_fla_a'] = normalized['fla']
    if raw.get('electrical_type') in ('AC', 'DC'):
        plate['supply_type'] = raw['electrical_type']
    if raw.get('datasheet_file') and not plate['source_document']:
        plate['source_document'] = str(raw['datasheet_file'])
    if str(raw.get('branch_category') or '').lower() == 'servo_with_brake':
        plate['has_holding_brake'] = True
    normalized['motor_plate'] = plate
    normalized['branch_category'] = _infer_branch_category(raw)
    if normalized['voltage_v'] is None and plate['connected_voltage_v'] is not None:
        normalized['voltage_v'] = plate['connected_voltage_v']
    if normalized['phases'] is None and plate['phases'] is not None:
        normalized['phases'] = plate['phases']
    if normalized['fla'] is None and plate['nameplate_fla_a'] is not None:
        normalized['fla'] = plate['nameplate_fla_a']
    return normalized


def validate_motor_plate(plate: dict[str, Any], *, branch_category: str = 'dol_motor') -> dict[str, Any]:
    """Validate structured Motor Plate ratings without fabricating missing values."""
    issues: list[str] = []
    warnings: list[str] = []
    if not isinstance(plate, dict):
        return {'status': 'draft', 'issues': ['Motor plate must be a field map'], 'warnings': []}
    if plate.get('supply_type') not in ('AC', 'DC', 'SERVO_AC_BUS'):
        issues.append('Motor plate supply_type must be AC, DC, or SERVO_AC_BUS')
    for key, label, minimum in (
        ('connected_voltage_v', 'Connected voltage', 1e-6),
        ('nameplate_fla_a', 'Nameplate FLA', 1e-6),
        ('nec_table_flc_a', 'NEC Table FLC', 1e-6),
        ('rated_shaft_power_value', 'Rated shaft power', 1e-6),
        ('service_factor', 'Service factor', 0.5),
        ('locked_rotor_amps_a', 'Locked rotor amps', 1e-6),
        ('frequency_hz', 'Frequency', 1e-6),
    ):
        value = plate.get(key)
        if value in (None, ''):
            continue
        try:
            _finite_number(value, minimum)
        except (TypeError, ValueError):
            issues.append(f'{label} must be a positive finite value')
    if plate.get('rated_shaft_power_value') not in (None, '') and plate.get('rated_shaft_power_unit') not in ('HP', 'kW'):
        issues.append('Rated shaft power unit must be HP or kW')
    if plate.get('embedded_thermal_sensor') not in THERMAL_SENSOR_TYPES:
        issues.append('Select a supported embedded thermal sensor type')
    if plate.get('embedded_thermal_sensor') == 'ptc_thermistor':
        warnings.append('PTC thermistor requires a sourced thermistor protection relay; do not map directly to an RTD PLC module')
    if plate.get('has_holding_brake'):
        for key, label in (('brake_voltage_v', 'Holding brake voltage'), ('brake_current_a', 'Holding brake current')):
            try:
                _finite_number(plate.get(key), 1e-6)
            except (TypeError, ValueError):
                issues.append(f'{label} is required when holding brake is present')
    if branch_category in MOTOR_BRANCH_CATEGORIES:
        if plate.get('connected_voltage_v') in (None, ''):
            issues.append('Motor plate connected voltage is required')
        if plate.get('nameplate_fla_a') in (None, ''):
            issues.append('Motor plate nameplate FLA is required')
        if plate.get('nec_table_flc_a') not in (None, '') and not str(plate.get('nec_flc_source') or '').strip():
            issues.append('NEC Table FLC requires an explicit source citation (e.g., NEC Table 430.250)')
    return {'status': 'draft' if issues else 'ready', 'issues': issues, 'warnings': warnings}


def validate_controlled_load(load: dict[str, Any]) -> dict[str, Any]:
    """Validate canonical Controlled Load and embedded Motor Plate facts."""
    if not isinstance(load, dict):
        return {'status': 'draft', 'issues': ['Controlled load must be a field map'], 'warnings': []}
    normalized = normalize_controlled_load(load)
    issues: list[str] = []
    warnings: list[str] = []
    if not str(normalized.get('tag') or '').strip():
        issues.append('Controlled load tag or name is required')
    category = normalized.get('branch_category')
    if category not in CONTROLLED_LOAD_CATEGORIES:
        issues.append('Select a supported controlled load branch category')
    data_source = normalized.get('data_source')
    if data_source not in ('manual', 'datasheet'):
        issues.append('Select manual data or datasheet')
    if data_source == 'datasheet' and not str(normalized.get('datasheet_file') or '').strip():
        issues.append('Select the controlled load datasheet file')
    if data_source == 'manual':
        plate_check = validate_motor_plate(normalized['motor_plate'], branch_category=category)
        issues.extend(plate_check['issues'])
        warnings.extend(plate_check['warnings'])
        if category not in MOTOR_BRANCH_CATEGORIES:
            for key, label in (('voltage_v', 'Rated voltage'), ('fla', 'Full load amps')):
                try:
                    _finite_number(normalized.get(key), 1e-6)
                except (TypeError, ValueError):
                    issues.append(f'{label} must be a positive finite value')
        if normalized['motor_plate'].get('supply_type') == 'AC' and normalized.get('phases') not in (1, 3):
            issues.append('Select one or three phases for an AC controlled load')
    if normalized.get('wire_length_ft') not in (None, ''):
        try:
            _finite_number(normalized.get('wire_length_ft'), 0.0)
        except (TypeError, ValueError):
            issues.append('Wire length must be a finite nonnegative number')
    return {
        'status': 'draft' if issues else 'ready',
        'branch_category': category,
        'issues': issues,
        'warnings': warnings,
    }


def derive_controlled_load_requirements(
    load: dict[str, Any],
    standards_profile: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Map a Controlled Load + Motor Plate to branch-protection and panel roles.

    Never fabricates numeric breaker, fuse, or conductor sizes. Missing Motor
    Plate facts stay explicitly unresolved so an engineer or sourced rule file
    supplies the final rating.
    """
    normalized = normalize_controlled_load(load)
    category = normalized['branch_category']
    plate = normalized['motor_plate']
    profile = standards_profile or {}
    machinery_std = str(profile.get('machinery_standard') or profile.get('electrical_profile') or 'NFPA_79_2024')
    is_us_profile = 'NFPA' in machinery_std.upper() or 'UL' in machinery_std.upper() or 'US' in machinery_std.upper()

    missing: list[str] = []
    guardrails: list[str] = []
    dc_24v_demand_a = 0.0

    validation = validate_controlled_load(normalized)
    missing.extend(validation['issues'])
    guardrails.extend(validation['warnings'])

    if category == 'dol_motor':
        roles = ['disconnect', 'circuit_breaker', 'contactor', 'overload_relay']
        bcpd_basis = 'UL 489 MCCB, UL 248 Class CC/J/RK5 branch fuse, or Type E/F self-protected starter sized per sourced NEC 430.52 rule'
        overload_basis = 'Thermal or electronic overload relay sized from Motor Plate nameplate FLA (NEC 430.32 / NFPA 79 §7.3)'
        disconnect_basis = 'Panel main disconnect plus lockable in-sight local motor disconnect (NEC 430.102(B))'
        controller_basis = 'Reversing mechanically/electrically interlocked AC-3 contactors' if normalized.get('reversing') else 'AC-3 motor contactor'
        proposed_io = [
            {'signal_class': 'DO', 'function': 'Motor Run Forward'},
            {'signal_class': 'DI', 'function': 'Motor Contactor Aux Feedback'},
            {'signal_class': 'DI', 'function': 'Overload Trip Status'},
        ]
        if normalized.get('reversing'):
            proposed_io.insert(1, {'signal_class': 'DO', 'function': 'Motor Run Reverse'})
        if is_us_profile and plate.get('nec_table_flc_a') in (None, ''):
            missing.append('motor_plate.nec_table_flc_a (NEC Table FLC required separately from nameplate FLA for US branch sizing)')

    elif category == 'vfd_motor':
        roles = ['disconnect', 'fuse_assembly', 'vfd', 'drive_accessory']
        bcpd_basis = 'Drive-manual-specified UL 489 MCCB or UL 248 Class J / high-speed fuse matching tested VFD SCCR combination'
        if normalized.get('multi_motor_on_drive'):
            roles.append('overload_relay')
            overload_basis = 'Per-motor external thermal/electronic overload relays required because multiple motors share one VFD'
        else:
            overload_basis = 'VFD internal I2t electronic overload (single motor per drive) plus optional motor thermal relay'
        disconnect_basis = 'Panel disconnect plus local motor disconnect with early-break aux wired to VFD run-enable'
        controller_basis = 'VFD sized per drive input current (NEC 430.122), with optional line reactor, EMC filter, or braking resistor'
        proposed_io = [
            {'signal_class': 'DO', 'function': 'VFD Run Enable'},
            {'signal_class': 'AO', 'function': 'VFD Speed Reference (or PROFINET telegram)'},
            {'signal_class': 'DI', 'function': 'VFD Ready / Fault Feedback'},
        ]
        if plate.get('inverter_duty_rated') is not True:
            guardrails.append('Confirm motor is inverter-duty rated and evaluate dV/dt filter for cable length')

    elif category == 'servo_axis':
        roles = ['disconnect', 'fuse_assembly', 'servo_drive', 'drive_accessory']
        bcpd_basis = 'Servo-drive-specified UL 489 MCCB or Class J / semiconductor fuse matching tested SCCR combination'
        overload_basis = 'Servo drive internal thermal I2t model plus motor temperature feedback'
        disconnect_basis = 'Panel disconnect; confirm local disconnect exception and early-break drive enable interlock'
        controller_basis = 'Servo drive + feedback cable + optional external braking resistor with NC thermal switch'
        proposed_io = [
            {'signal_class': 'DI', 'function': 'Servo Home / Overtravel Limits'},
            {'signal_class': 'DI', 'function': 'Servo Drive Ready / Fault'},
        ]
        if plate.get('has_holding_brake'):
            roles.append('relay')
            controller_basis += ' + holding-brake control relay (verify Safe Brake Control if vertical/suspended load)'
            if plate.get('brake_voltage_v') == 24 and plate.get('brake_current_a') not in (None, ''):
                dc_24v_demand_a += float(plate['brake_current_a'])

    elif category == 'hydraulic_power_unit':
        roles = ['disconnect', 'circuit_breaker', 'contactor', 'overload_relay', 'relay']
        bcpd_basis = 'Motor branch BCPD sized for hydraulic power unit LRA / high-inertia start per sourced rule'
        overload_basis = 'Continuous-duty motor overload relay plus reservoir oil high-temperature cutout'
        disconnect_basis = 'Lockable motor disconnect plus hydraulic stored-energy / accumulator bleed-down lockout verification'
        controller_basis = 'DOL starter, soft starter, or VFD plus unloading/directional solenoid valve interface'
        proposed_io = [
            {'signal_class': 'DO', 'function': 'HPU Motor Start'},
            {'signal_class': 'DO', 'function': 'Hydraulic Unloading / Dump Valve'},
            {'signal_class': 'AI', 'function': 'Hydraulic System Pressure (4-20 mA)'},
            {'signal_class': 'DI', 'function': 'Oil Level / Filter Clogged / High Temp'},
        ]
        if is_us_profile and plate.get('nec_table_flc_a') in (None, ''):
            missing.append('motor_plate.nec_table_flc_a (NEC Table FLC required for US hydraulic motor branch sizing)')

    elif category == 'pump_motor':
        roles = ['disconnect', 'circuit_breaker', 'contactor', 'overload_relay']
        bcpd_basis = 'UL 489 MCCB or UL 248 branch fuse per motor drive method and sourced NEC 430.52 rule'
        overload_basis = 'Electronic overload relay with underload/dry-run jam protection or external flow/pressure interlock'
        disconnect_basis = 'Panel disconnect plus local lockable motor disconnect rated for washdown/process area'
        controller_basis = 'DOL starter, soft starter, or VFD with seal-leak/dry-run protection'
        proposed_io = [
            {'signal_class': 'DO', 'function': 'Pump Motor Run'},
            {'signal_class': 'AI', 'function': 'Discharge Pressure / Flow'},
            {'signal_class': 'DI', 'function': 'Dry-Run / Seal-Leak / Overload Fault'},
        ]
        if is_us_profile and plate.get('nec_table_flc_a') in (None, ''):
            missing.append('motor_plate.nec_table_flc_a (NEC Table FLC required for US pump motor branch sizing)')

    elif category == 'resistive_heater':
        use_ssr = str(normalized.get('switching_method') or '').lower() in ('ssr', 'scr')
        roles = ['disconnect', 'fuse_assembly' if use_ssr else 'circuit_breaker', 'ssr' if use_ssr else 'contactor', 'contactor']
        bcpd_basis = (
            'UL 489/248 branch OCPD (125% continuous sizing factor per NEC 422/424) plus high-speed I2t semiconductor fuse for SSR/SCR'
            if use_ssr else
            'UL 489 MCCB or UL 248 branch fuse (125% continuous sizing factor per NEC 422/424)'
        )
        overload_basis = 'NOT a motor overload: requires independent mechanical high-limit overtemperature controller + series safety/limit contactor'
        disconnect_basis = 'Load-break lockable disconnecting means sized for 125% continuous heater FLA'
        controller_basis = 'SSR/SCR controller (with heatsink derating) + independent series high-limit contactor' if use_ssr else 'AC-1 rated heater contactor + independent series high-limit contactor'
        proposed_io = [
            {'signal_class': 'DO', 'function': 'Heater Zone Enable / PWM (or AO 4-20 mA to SCR)'},
            {'signal_class': 'AI', 'function': 'Heater Zone Temperature (RTD/TC/Transmitter)'},
            {'signal_class': 'DI', 'function': 'Independent High-Limit Overtemperature Trip'},
        ]
        guardrails.append('Heater branch requires an independent series high-limit contactor so a shorted SSR/contactor fails safe')

    else:  # solenoid_valve_contactor
        coil_v = normalized.get('coil_voltage_v') or normalized.get('voltage_v')
        coil_a = normalized.get('coil_current_a') or normalized.get('fla')
        needs_interposing = True
        if coil_v == 24 and plate.get('supply_type') == 'DC' and coil_a not in (None, ''):
            try:
                coil_val = float(coil_a)
                dc_24v_demand_a += coil_val
                needs_interposing = coil_val > 0.5
            except (TypeError, ValueError):
                needs_interposing = True
        roles = ['dc_circuit_protector' if coil_v == 24 else 'supplementary_protector']
        if needs_interposing:
            roles.append('relay')
        bcpd_basis = '24 VDC selective electronic circuit protector or UL 1077 supplementary protector downstream of UL 489/248 BCPD'
        overload_basis = 'Coil surge suppression required (flyback diode/TVS for DC; RC/varistor snubber for AC)'
        disconnect_basis = 'Isolated via control-power disconnect / E-stop safe-off group'
        controller_basis = (
            'Interposing relay required (coil exceeds 0.5 A 24 VDC direct PLC MOSFET limit or uses AC voltage)'
            if needs_interposing else
            'Direct 24 VDC PLC DO permitted only with verified flyback suppression and per-common current review'
        )
        proposed_io = [
            {'signal_class': 'DO', 'function': 'Solenoid / Valve Coil Energize'},
        ]

    if plate.get('embedded_thermal_sensor') == 'ptc_thermistor' and 'signal_conditioner' not in roles:
        roles.append('signal_conditioner')

    return {
        'tag': normalized['tag'],
        'branch_category': category,
        'status': BLOCKED if missing else PROPOSED,
        'required_panel_roles': list(dict.fromkeys(roles)),
        'bcpd_basis': bcpd_basis,
        'overload_basis': overload_basis,
        'disconnect_basis': disconnect_basis,
        'controller_basis': controller_basis,
        'proposed_io_channels': proposed_io,
        'dc_24v_demand_a': round(dc_24v_demand_a, 4),
        'missing_motor_plate_fields': missing,
        'guardrail_notes': guardrails,
        'motor_plate': plate,
        'certified': False,
        'basis': 'Derived branch architecture from Controlled Load and Motor Plate facts; final breaker/conductor ratings require sourced rule tables and qualified engineering review',
    }
