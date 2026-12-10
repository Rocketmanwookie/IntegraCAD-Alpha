"""Guided machine-function and I/O intake, independent of FreeCAD and Qt.

Profiles suggest questions, not fixed hardware or channel counts. Every physical
channel and network data item is entered explicitly and retains its own ID.
"""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
import math
from typing import Any


# These are question sets, not assertions that the listed hardware is required.
_PROFILES = (
    ('discrete.limit', 'Mechanical limit switch', 'Detection', ('condition', 'contact_arrangement', 'normal_state', 'actuated_state'), ('Limit switch',)),
    ('discrete.proximity', 'Proximity sensor', 'Detection', ('condition', 'sensor_technology', 'output_arrangement', 'switching_frequency'), ('Proximity sensor',)),
    ('discrete.photoelectric', 'Photoelectric sensor', 'Detection', ('condition', 'sensor_technology', 'output_arrangement', 'switching_frequency'), ('Photoeye',)),
    ('discrete.pressure_switch', 'Pressure or vacuum switch', 'Detection', ('condition', 'setpoint', 'contact_arrangement', 'normal_state'), ('Pressure switch',)),
    ('measurement.temperature', 'Temperature measurement', 'Measurement', ('sensor_technology', 'sensor_part_or_curve', 'lead_arrangement', 'temperature_range', 'connection_path', 'accuracy', 'update_requirement', 'cable_requirements'), ('RTD', 'Thermocouple', 'Thermistor', 'Temperature transmitter', 'Thermistor protection relay')),
    ('measurement.pressure', 'Pressure transducer', 'Measurement', ('process_range', 'process_units', 'electrical_output', 'power_arrangement', 'accuracy', 'fail_behavior', 'update_requirement'), ('Pressure transducer',)),
    ('measurement.process', 'Process measurement', 'Measurement', ('measurand', 'process_range', 'process_units', 'electrical_output', 'power_arrangement', 'accuracy'), ('Flow meter', 'Level transmitter', 'Load cell', 'Vibration sensor')),
    ('motion.motor', 'Motor and starter', 'Motion', ('load_mechanism', 'existing_or_new', 'control_method', 'supply', 'duty_cycle', 'speed_range', 'starting_behavior', 'stop_behavior', 'environment'), ('Motor', 'Starter', 'Contactor', 'Overload device')),
    ('motion.vfd', 'VFD-driven motor', 'Motion', ('load_mechanism', 'existing_or_new', 'supply', 'speed_range', 'accel_decel', 'duty_cycle', 'control_method', 'feedback_method', 'brake_type', 'environment'), ('Motor', 'VFD', 'Brake', 'Encoder')),
    ('motion.servo', 'Servo or positioning axis', 'Motion', ('load_mechanism', 'existing_or_new', 'motion_profile', 'load_inertia', 'gear_ratio', 'position_tolerance', 'encoder', 'home_method', 'limit_arrangement', 'control_method', 'brake_type', 'environment'), ('Servo motor', 'Servo drive', 'Encoder', 'Home switch', 'Travel limit', 'Holding brake')),
    ('motion.stepper', 'Stepper axis', 'Motion', ('motion_profile', 'load_inertia', 'gear_ratio', 'position_tolerance', 'home_method', 'limit_arrangement', 'control_method', 'environment'), ('Stepper motor', 'Driver', 'Home switch', 'Travel limit')),
    ('transport.conveyor', 'Conveyor', 'Material transport', ('belt_speed', 'conveyed_load', 'incline', 'gearing', 'start_stop_time', 'direction_indexing', 'jam_detection', 'zero_speed_detection', 'load_holding'), ('Motor', 'Drive or starter', 'Photoeye', 'Jam sensor', 'E-stop interface')),
    ('fluid.process_pump', 'Process pump', 'Fluid power', ('flow', 'head', 'system_losses', 'pump_curve', 'fluid_properties', 'speed_control', 'dry_run_detection', 'process_feedback'), ('Pump', 'Motor', 'Drive or starter', 'Pressure or flow sensor')),
    ('fluid.hydraulic_pump', 'Hydraulic power unit', 'Fluid power', ('flow', 'pressure', 'displacement', 'pump_efficiency', 'duty_cycle', 'unloading', 'stored_energy', 'pressure_monitoring', 'temperature_monitoring'), ('Pump', 'Motor', 'Valve', 'Pressure transducer', 'Temperature sensor')),
    ('fluid.valve', 'Pneumatic or hydraulic valve', 'Fluid power', ('valve_arrangement', 'coil_supply', 'coil_demand', 'deenergized_state', 'actuator_feedback', 'stored_energy'), ('Solenoid valve', 'Position switch')),
    ('thermal.heater', 'Heater or thermal zone', 'Thermal', ('heater_supply', 'element_demand', 'zones', 'switching_method', 'temperature_feedback', 'overtemperature_function', 'cooling'), ('Heater', 'Switching device', 'Temperature sensor', 'Overtemperature device')),
    ('operator.control', 'Operator control or annunciation', 'Operator', ('control_type', 'contact_arrangement', 'normal_state', 'indication', 'supply'), ('Pushbutton', 'Selector', 'Indicator', 'Horn', 'HMI')),
    ('external.machine', 'Robot or packaged machine', 'External equipment', ('vendor_interface', 'operating_modes', 'handshake', 'fault_reset', 'safety_interface', 'network_role'), ('Robot controller', 'Packaged machine', 'Vision system')),
    ('network.device', 'Networked or remote I/O device', 'Communication', ('protocol', 'device_role', 'station', 'update_requirement', 'device_description', 'diagnostics', 'power'), ('Remote I/O', 'IO-Link master', 'Gateway')),
    ('safety.function', 'Safety-related function', 'Safety', ('hazard_reference', 'demand_trigger', 'safe_state', 'reset_restart', 'safety_architecture', 'review_evidence'), ('E-stop', 'Guard interlock', 'Light curtain', 'Safety relay')),
    ('power.auxiliary', 'Power or panel auxiliary', 'Power', ('supply', 'load_demand', 'starting_behavior', 'duty_cycle', 'branch', 'environment'), ('Power supply', 'UPS', 'Transformer', 'Fan', 'Panel light')),
    ('discrete.ultrasonic', 'Ultrasonic sensor', 'Detection', ('condition', 'sensing_range', 'electrical_output', 'update_requirement'), ('Ultrasonic sensor',)),
    ('discrete.float_switch', 'Float or level switch', 'Detection', ('condition', 'contact_arrangement', 'normal_state', 'actuated_state'), ('Float switch',)),
    ('measurement.flow', 'Flow measurement', 'Measurement', ('process_range', 'process_units', 'electrical_output', 'power_arrangement', 'accuracy'), ('Flow meter',)),
    ('measurement.level', 'Level measurement', 'Measurement', ('process_range', 'process_units', 'electrical_output', 'power_arrangement', 'accuracy'), ('Level transmitter',)),
    ('measurement.force', 'Force or load measurement', 'Measurement', ('process_range', 'process_units', 'electrical_output', 'power_arrangement', 'accuracy'), ('Load cell', 'Signal conditioner')),
    ('measurement.vibration', 'Vibration or condition monitoring', 'Measurement', ('measurand', 'process_range', 'process_units', 'electrical_output', 'update_requirement'), ('Vibration sensor', 'Condition monitor')),
    ('motion.encoder', 'Encoder or speed feedback', 'Motion', ('encoder_type', 'resolution', 'maximum_frequency', 'electrical_output', 'power_arrangement'), ('Encoder',)),
    ('motion.reversing_starter', 'Reversing motor starter', 'Motion', ('load_mechanism', 'supply', 'direction_control', 'stop_behavior', 'duty_cycle'), ('Motor', 'Forward contactor', 'Reverse contactor', 'Overload device')),
    ('transport.feeder', 'Feeder or indexing table', 'Material transport', ('feed_rate', 'indexing', 'position_feedback', 'jam_detection', 'stop_behavior'), ('Drive', 'Position sensor', 'Jam sensor')),
    ('transport.sorter', 'Sorter or transfer', 'Material transport', ('transfer_method', 'zones', 'detection_points', 'actuators', 'fault_response'), ('Drive', 'Sensor', 'Actuator')),
    ('fluid.cylinder', 'Pneumatic or hydraulic cylinder', 'Fluid power', ('actuator_motion', 'valve_arrangement', 'end_position_feedback', 'deenergized_state', 'stored_energy'), ('Cylinder', 'Valve', 'Extend sensor', 'Retract sensor')),
    ('fluid.valve_manifold', 'Valve manifold', 'Fluid power', ('valve_count', 'coil_supply', 'control_interface', 'feedback', 'deenergized_state'), ('Valve manifold', 'Pressure sensor')),
    ('fluid.vacuum', 'Vacuum system', 'Fluid power', ('vacuum_source', 'setpoint', 'sensing', 'release_method', 'deenergized_state'), ('Vacuum generator', 'Vacuum switch', 'Release valve')),
    ('thermal.fan', 'Cooling fan or blower', 'Thermal', ('airflow_requirement', 'supply', 'control_method', 'run_feedback', 'fault_response'), ('Fan', 'Starter or drive', 'Airflow switch')),
    ('thermal.chiller', 'Chiller or cooling interface', 'Thermal', ('cooling_requirement', 'vendor_interface', 'temperature_feedback', 'flow_feedback', 'fault_response'), ('Chiller', 'Temperature sensor', 'Flow switch')),
    ('operator.pushbutton', 'Pushbutton', 'Operator', ('command', 'contact_arrangement', 'normal_state', 'illumination', 'supply'), ('Pushbutton',)),
    ('operator.selector', 'Selector or key switch', 'Operator', ('positions', 'contact_arrangement', 'operating_modes', 'normal_state'), ('Selector switch',)),
    ('operator.stack_light', 'Stack light or beacon', 'Operator', ('indications', 'segments', 'supply', 'control_method'), ('Stack light',)),
    ('operator.horn', 'Horn or audible alarm', 'Operator', ('alarm_purpose', 'supply', 'control_method', 'silence_behavior'), ('Horn',)),
    ('operator.hmi', 'HMI or operator panel', 'Operator', ('operator_functions', 'communication_interface', 'supply', 'mounting_location'), ('HMI',)),
    ('external.robot', 'Robot controller', 'External equipment', ('vendor_interface', 'operating_modes', 'handshake', 'fault_reset', 'safety_interface'), ('Robot controller', 'Tool interface')),
    ('external.vision', 'Vision or inspection system', 'External equipment', ('inspection_purpose', 'trigger_method', 'result_interface', 'fault_response', 'network_role'), ('Camera', 'Vision controller', 'Lighting')),
    ('external.packaged', 'Packaged machine interface', 'External equipment', ('vendor_interface', 'operating_modes', 'handshake', 'fault_reset', 'safety_interface'), ('Packaged machine',)),
    ('network.io_link', 'IO-Link device or master', 'Communication', ('device_role', 'ports', 'update_requirement', 'device_description', 'diagnostics', 'power'), ('IO-Link master', 'IO-Link device')),
    ('power.psu', 'DC power supply', 'Power', ('input_supply', 'output_voltage', 'output_current', 'downstream_groups', 'fault_behavior'), ('Power supply',)),
    ('power.ups', 'UPS or backup power', 'Power', ('input_supply', 'output_supply', 'backup_load', 'ride_through', 'monitoring'), ('UPS',)),
    ('power.transformer', 'Transformer', 'Power', ('primary_supply', 'secondary_supply', 'load_demand', 'grounding_arrangement', 'monitoring'), ('Transformer',)),
    ('safety.estop', 'Emergency stop function', 'Safety', ('hazard_reference', 'demand_trigger', 'safe_state', 'reset_restart', 'safety_architecture'), ('E-stop actuator', 'Safety controller or relay')),
    ('safety.guard', 'Guard or interlock function', 'Safety', ('hazard_reference', 'guard_type', 'safe_state', 'reset_restart', 'safety_architecture'), ('Guard switch', 'Safety controller or relay')),
    ('safety.light_curtain', 'Light curtain or scanner', 'Safety', ('hazard_reference', 'protective_device_type', 'safe_state', 'reset_restart', 'safety_architecture'), ('Light curtain', 'Safety controller or relay')),
    ('custom', 'Custom machine function', 'Custom', ('purpose', 'interface_description'), ()),
)

_LABELS = {
    'sensor_technology': 'Sensor technology (thermistor, RTD, thermocouple, transmitter...)',
    'sensor_part_or_curve': 'Sensor part or resistance-temperature curve',
    'lead_arrangement': 'Physical lead arrangement (2, 3, 4... plus roles)',
    'connection_path': 'Direct compatible module, transmitter, or protection relay',
    'brake_type': 'Holding brake, dynamic braking, regenerative braking, or none',
    'limit_arrangement': 'Physical/software limits and where each connects',
    'control_method': 'Starter, hardwired, pulse, analog, or network control',
    'electrical_output': 'Electrical output (4-20 mA, 0-10 V, RTD, TC...)',
    'power_arrangement': 'Loop powered, external supply, or passive',
}
_CHOICES = {
    'sensor_technology': ('Unknown', 'NTC thermistor', 'PTC thermistor', 'RTD', 'Thermocouple', 'Transmitter', 'Other'),
    'connection_path': ('Unknown', 'Direct module: compatibility unverified', 'Transmitter', 'Protection relay', 'Other'),
    'power_arrangement': ('Unknown', 'Passive', 'Loop powered', 'Externally powered', 'Other'),
    'existing_or_new': ('Unknown', 'Existing', 'New selection'),
    'control_method': ('Unknown', 'Starter', 'Hardwired discrete', 'Analog', 'PTO', 'Network', 'Other'),
    'brake_type': ('Unknown', 'None', 'Holding', 'Dynamic', 'Regenerative', 'Multiple'),
}


def profile_catalog() -> tuple[dict[str, Any], ...]:
    """Return independent, versionable display metadata for the intake dialog."""
    return tuple({
        'id': key, 'label': label, 'family': family,
        'fields': [{'key': field, 'label': _LABELS.get(field, field.replace('_', ' ').capitalize()),
                    'kind': 'choice' if field in _CHOICES else 'text',
                    **({'choices': list(_CHOICES[field])} if field in _CHOICES else {})}
                   for field in fields],
        'suggested_devices': list(devices),
    } for key, label, family, fields, devices in _PROFILES)


def new_intake(profile_id: str) -> dict[str, Any]:
    """Create an incomplete draft; suggestions never add implicit I/O."""
    if profile_id not in {row[0] for row in _PROFILES}:
        raise ValueError('Unknown intake profile; use custom for an unlisted function')
    return {
        'schema_version': 1, 'profile_id': profile_id,
        'function': {'name': '', 'area': '', 'description': '', 'operating_modes': []},
        'device': {'name': '', 'subtype': '', 'selection_state': 'unknown',
                   'manufacturer': '', 'article_number': '', 'source': '', 'requirements': {},
                   'suggested_dispositions': {}},
        'signals': [], 'io_scope_confirmed': False, 'safety_function_id': None, 'source_refs': [],
        'review_status': 'unreviewed',
    }


_PHYSICAL_CLASSES = {'DI', 'DO', 'AI', 'AO', 'FDI', 'FDO', 'HSC', 'PTO', 'RTD', 'TC'}
_DIGITAL = {'DI', 'DO', 'FDI', 'FDO', 'HSC', 'PTO'}
_ANALOG = {'AI', 'AO'}
_INTERFACE_CLASS = {
    'dry_contact': {'DI', 'FDI'}, 'pnp': {'DI', 'FDI'}, 'npn': {'DI', 'FDI'},
    'relay': {'DO', 'FDO'}, 'sourcing': {'DO', 'FDO'}, 'sinking': {'DO', 'FDO'},
    'current_loop': {'AI', 'AO'}, 'voltage': {'AI', 'AO'},
    'rtd': {'RTD'}, 'thermocouple': {'TC'}, 'pulse': {'HSC', 'PTO'},
    'encoder': {'HSC'}, 'other': _PHYSICAL_CLASSES,
}

# Stage 2 deliberately excludes managed loads.  Motors, drives, heaters and
# their branch circuits are collected later by the Managed Loads stage.
_ACTUAL_IO_DEVICE_TYPES = (
    'Pushbutton', 'Selector switch', 'Key switch', 'Emergency-stop actuator',
    'Guard interlock', 'Light curtain', 'Safety mat', 'Pilot light', 'Stack light',
    'Horn', 'HMI', 'Proximity sensor', 'Photoelectric sensor', 'Ultrasonic sensor',
    'Limit switch', 'Float switch', 'Pressure switch', 'Pressure transmitter',
    'Flow switch', 'Flow transmitter', 'Level switch', 'Level transmitter',
    'Temperature sensor', 'Thermistor', 'RTD', 'Thermocouple', 'Encoder',
    'Solenoid valve', 'Pneumatic valve manifold', 'Hydraulic valve', 'Relay',
    'Contactor auxiliary contact', 'Power supply monitor', 'VFD status/control',
    'Servo drive status/control', 'Robot controller', 'Vision system',
    'IO-Link device', 'Network device', 'Other',
)


def actual_io_device_types() -> tuple[str, ...]:
    """Device choices for Actual I/O, excluding managed-load circuits."""
    return _ACTUAL_IO_DEVICE_TYPES


def actual_io_type_options() -> tuple[str, ...]:
    """The compact Stage 2 channel-type selector."""
    return ('AI', 'AO', 'DI', 'DO', 'Other')


def actual_io_interfaces(io_type: str) -> tuple[str, ...]:
    """Show only the electrical choices that apply to the selected I/O type."""
    return {
        'AI': ('4-20 mA', '0-20 mA', '0-10 V', '1-5 V', '±10 V'),
        'AO': ('4-20 mA', '0-20 mA', '0-10 V', '1-5 V', '±10 V'),
        'DI': ('Dry contact', 'PNP / sourcing sensor', 'NPN / sinking sensor'),
        'DO': ('Relay', 'Sourcing', 'Sinking'),
        'Other': (),
    }.get(str(io_type), ())


def new_actual_io_intake() -> dict[str, Any]:
    """Create the streamlined Stage 2 intake with explicit I/O only."""
    return {
        'schema_version': 2,
        'signals': [],
        'io_scope_confirmed': False,
        'safety_function_id': None,
        'review_status': 'unreviewed',
    }


def _capability_key(signal: dict[str, Any]) -> str:
    """Express a physical requirement in the catalog's exact mode vocabulary.

    This demand label does not prove module compatibility. Other ranges remain
    distinct and cannot match a narrower catalog entry by accident.
    """
    cls = str(signal['signal_class']).upper()
    interface = str(signal['interface']).lower()
    supply = signal.get('supply') or {}
    voltage = str(supply.get('voltage_v') or '').strip()
    if interface == 'pnp' and cls in {'DI', 'FDI'}:
        return cls + (':PNP' if voltage in {'24', '24.0'} else f':pnp:{voltage}V')
    if interface == 'sourcing' and cls in {'DO', 'FDO'}:
        return cls + (':PNP' if voltage in {'24', '24.0'} else f':sourcing:{voltage}V')
    if interface in {'current_loop', 'voltage'}:
        raw = str((signal.get('measurement') or {}).get('electrical_range') or '').strip()
        normalized = raw.lower().replace(' ', '').replace('..', '-').replace('–', '-')
        if normalized in {'4-20ma', '0-20ma', '0-10v', '±10v', '+/-10v'}:
            units = 'mA' if normalized.endswith('ma') else 'V'
            return f'{cls}:{normalized[:-2] if units == "mA" else normalized[:-1]}{units}'
        return f'{cls}:{interface}:{normalized}'
    return f'{cls}:{interface}'


def _text(value):
    """Return stripped text, treating None as blank (str(None) would read as 'None')."""
    return '' if value is None else str(value).strip()


def _validate_actual_io_intake(payload: dict[str, Any]) -> dict[str, Any]:
    """Validate direct channel entry without a separate function/device record."""
    issues: list[str] = []
    counts: Counter[str] = Counter()
    if payload.get('io_scope_confirmed') is not True:
        issues.append('Confirm that every required physical I/O and network data item has been entered')
    signals = payload.get('signals')
    if not isinstance(signals, list) or not signals:
        issues.append('Add each required physical I/O or network data item explicitly')
        signals = []
    ids: set[str] = set()
    for index, signal in enumerate(signals, 1):
        prefix = f'Signal {index}'
        if not isinstance(signal, dict):
            issues.append(f'{prefix}: expected a signal object')
            continue
        identity = str(signal.get('id', '')).strip()
        if not identity or identity in ids:
            issues.append(f'{prefix}: unique stable ID required')
        ids.add(identity)
        if not str(signal.get('name', '')).strip():
            issues.append(f'{prefix}: name its command, status, or measurement')
        transport = str(signal.get('transport', 'local')).lower()
        if transport == 'network':
            network = signal.get('network') or {}
            if not isinstance(network, dict) or not _text(network.get('protocol')):
                issues.append(f'{prefix}: network protocol required')
            if not isinstance(network, dict) or not _text(network.get('interface')):
                issues.append(f'{prefix}: network interface required')
            continue
        device_type = str(signal.get('device_type', '')).strip()
        if not device_type:
            issues.append(f'{prefix}: select a device type')
        elif device_type not in _ACTUAL_IO_DEVICE_TYPES and device_type != 'Custom':
            issues.append(f'{prefix}: select a listed device type or Custom')
        if transport not in {'local', 'remote'}:
            issues.append(f'{prefix}: select local, remote physical I/O, or network')
            continue
        cls = str(signal.get('signal_class', 'unknown')).upper()
        interface = str(signal.get('interface', 'unknown')).lower()
        direction = str(signal.get('direction', 'unknown')).lower()
        if cls == 'OTHER':
            if not str(signal.get('other_io_type', '')).strip():
                issues.append(f'{prefix}: describe the Other I/O type')
            continue
        if cls not in {'DI', 'DO', 'AI', 'AO'}:
            issues.append(f'{prefix}: select AI, AO, DI, DO, or Other')
            continue
        if direction not in {'input', 'output'}:
            issues.append(f'{prefix}: specify direction relative to controller')
            continue
        expected_direction = 'input' if cls in {'DI', 'AI'} else 'output'
        if direction != expected_direction:
            issues.append(f'{prefix}: {cls} must use {expected_direction} direction')
            continue
        compatible = {
            'DI': {'dry_contact', 'pnp', 'npn'},
            'DO': {'relay', 'sourcing', 'sinking'},
            'AI': {'current_loop', 'voltage'},
            'AO': {'current_loop', 'voltage'},
        }
        if interface not in compatible[cls]:
            issues.append(f'{prefix}: select a compatible circuit interface for {cls}')
            continue
        wire_count = signal.get('wire_count')
        if cls in {'AI', 'AO'} and (not isinstance(wire_count, int) or isinstance(wire_count, bool) or wire_count < 1):
            issues.append(f'{prefix}: analog I/O requires a positive conductor count')
            continue
        if wire_count is not None and (not isinstance(wire_count, int) or isinstance(wire_count, bool) or wire_count < 1):
            issues.append(f'{prefix}: conductor count must be a positive whole number when provided')
            continue
        if cls in {'AI', 'AO'}:
            electrical_range = str((signal.get('measurement') or {}).get('electrical_range', '')).strip().lower().replace(' ', '')
            permitted = {'4-20ma', '0-20ma'} if interface == 'current_loop' else {'0-10v', '1-5v', '±10v', '+/-10v'}
            if electrical_range not in permitted:
                issues.append(f'{prefix}: select a supported {"current" if interface == "current_loop" else "voltage"} range')
                continue
        station = str(signal.get('station_id', '')).strip() if transport == 'remote' else 'local'
        if transport == 'remote' and (not station or station.lower() == 'local'):
            issues.append(f'{prefix}: identify a remote I/O station distinct from local')
            continue
        counts[f'{station}:{_capability_key(signal)}'] += 1
    return {'status': 'draft' if issues else 'ready_for_hardware',
            'issues': issues, 'channel_counts': dict(counts)}

def validate_intake(payload: dict[str, Any]) -> dict[str, Any]:
    """Check a draft without discarding unknown facts or assigning hardware.

    `channel_counts` contains only individually defined physical channels.
    Network data remains separate and remote physical channels retain station IDs.
    """
    issues: list[str] = []
    counts: Counter[str] = Counter()
    if not isinstance(payload, dict):
        return {'status': 'draft', 'issues': ['Unsupported or missing intake schema version'], 'channel_counts': {}}
    if payload.get('schema_version') == 2:
        return _validate_actual_io_intake(payload)
    if payload.get('schema_version') != 1:
        return {'status': 'draft', 'issues': ['Unsupported or missing intake schema version'], 'channel_counts': {}}
    profiles = {row[0] for row in _PROFILES}
    if payload.get('profile_id') not in profiles:
        issues.append('Select a known function profile or Custom')
    function = payload.get('function') or {}
    device = payload.get('device') or {}
    if not isinstance(function, dict) or not str(function.get('name', '')).strip():
        issues.append('Name the machine function')
    if not isinstance(device, dict) or not str(device.get('name', '')).strip():
        issues.append('Name the physical device or assembly')
    requirements = device.get('requirements') if isinstance(device, dict) else {}
    if not isinstance(requirements, dict):
        issues.append('Device requirements must be a field map')
        requirements = {}
    profile_id = payload.get('profile_id')
    profile_fields = next((row[3] for row in _PROFILES if row[0] == profile_id), ())
    for field in profile_fields:
        answer = str(requirements.get(field, '')).strip()
        if not answer or answer.lower() == 'unknown':
            issues.append(f'{_LABELS.get(field, field.replace("_", " ").capitalize())}: answer or mark Not applicable')
    if not str(device.get('source', '')).strip() and not payload.get('source_refs'):
        issues.append('Identify the machine requirement or device datasheet source')
    if profile_id == 'measurement.temperature':
        technology = str(requirements.get('sensor_technology', '')).strip().lower()
        if technology in {'', 'unknown'}:
            issues.append('Temperature: select thermistor, RTD, thermocouple, or transmitter technology')
        if not str(requirements.get('lead_arrangement', '')).strip():
            issues.append('Temperature: record lead arrangement; three-wire thermistor is not an RTD')
        if 'thermistor' in technology:
            if str(requirements.get('sensor_part_or_curve', '')).strip() in {'', 'Not applicable'}:
                issues.append('Thermistor: identify the part or resistance-temperature curve')
            path = str(requirements.get('connection_path', '')).strip()
            if path in {'', 'Unknown', 'Direct module: compatibility unverified'}:
                issues.append('Thermistor: choose a sourced transmitter, protection relay, or verified direct-module path')
            if path == 'Documented direct module' and any(
                str(requirements.get(key, '')).strip().lower() in {'', 'unknown', 'not applicable'}
                for key in ('compatible_module_article', 'compatibility_source')
            ):
                issues.append('Thermistor: direct-module compatibility needs exact article and manufacturer source')
    if profile_id == 'measurement.pressure':
        if not str(requirements.get('electrical_output', '')).strip():
            issues.append('Pressure: specify electrical output separately from wire count')
        if str(requirements.get('power_arrangement', '')).strip() in {'', 'Unknown'}:
            issues.append('Pressure: select loop, external, or passive power arrangement')
    dispositions = device.get('suggested_dispositions', {}) if isinstance(device, dict) else {}
    if not isinstance(dispositions, dict):
        issues.append('Suggested device dispositions must be a field map')
        dispositions = {}
    if payload.get('io_scope_confirmed') is not True:
        issues.append('Confirm that every required I/O and network data item has been entered')
    profile_suggestions = next((row[4] for row in _PROFILES if row[0] == profile_id), ())
    allowed_dispositions = {'required', 'not_applicable', 'no_controller_io'}
    for suggestion in profile_suggestions:
        if dispositions.get(suggestion) not in allowed_dispositions:
            issues.append(f'{suggestion}: mark Required, No controller I/O, or Not applicable')
    signals = payload.get('signals')
    if not isinstance(signals, list) or not signals:
        issues.append('Add each required physical I/O or network data item explicitly')
        signals = []
    for suggestion in profile_suggestions:
        if dispositions.get(suggestion) == 'required' and not any(
            isinstance(item, dict) and item.get('device_ref') == suggestion for item in signals
        ):
            issues.append(f'{suggestion}: add its physical channel or network data item')
    ids: set[str] = set()
    for index, signal in enumerate(signals, 1):
        prefix = f'Signal {index}'
        if not isinstance(signal, dict):
            issues.append(f'{prefix}: expected a signal object')
            continue
        identity = str(signal.get('id', '')).strip()
        if not identity or identity in ids:
            issues.append(f'{prefix}: unique stable ID required')
        ids.add(identity)
        if not str(signal.get('name', '')).strip():
            issues.append(f'{prefix}: name its command, status, or measurement')
        transport = str(signal.get('transport', 'unknown')).lower()
        direction = str(signal.get('direction', 'unknown')).lower()
        cls = str(signal.get('signal_class', 'unknown')).upper()
        interface = str(signal.get('interface', 'unknown')).lower()
        if direction not in {'input', 'output', 'bidirectional', 'none'}:
            issues.append(f'{prefix}: specify direction relative to controller')
        if transport == 'network':
            network = signal.get('network') or {}
            if not _text(network.get('protocol')):
                issues.append(f'{prefix}: network protocol or device interface required')
            elif not _text(network.get('interface')):
                issues.append(f'{prefix}: network interface required')
            if cls in _PHYSICAL_CLASSES:
                issues.append(f'{prefix}: network data must not claim a physical channel class')
            continue
        if transport not in {'local', 'remote'}:
            issues.append(f'{prefix}: select local, remote physical I/O, or network')
            continue
        if cls not in _PHYSICAL_CLASSES:
            issues.append(f'{prefix}: select a physical channel class')
            continue
        if interface not in _INTERFACE_CLASS or cls not in _INTERFACE_CLASS[interface]:
            issues.append(f'{prefix}: interface {interface} is incompatible or unverified for {cls}')
            continue
        if direction == 'input' and cls in {'DO', 'AO', 'FDO', 'PTO'}:
            issues.append(f'{prefix}: output channel conflicts with input direction')
            continue
        if direction == 'output' and cls in {'DI', 'AI', 'FDI', 'HSC', 'RTD', 'TC'}:
            issues.append(f'{prefix}: input channel conflicts with output direction')
            continue
        wire_count = signal.get('wire_count')
        if wire_count is not None and (not isinstance(wire_count, int) or isinstance(wire_count, bool) or wire_count < 1):
            issues.append(f'{prefix}: conductor count must be a positive whole number when provided')
            continue
        if cls in {'RTD', 'TC'} and wire_count is None:
            issues.append(f'{prefix}: direct sensor module compatibility needs lead count')
            continue
        roles = signal.get('conductor_roles') or []
        if roles and (not isinstance(roles, list) or wire_count is None or len(roles) != wire_count or any(not str(role).strip() for role in roles)):
            issues.append(f'{prefix}: conductor roles must match the stated conductor count')
            continue
        supply = signal.get('supply') or {}
        measurement_values = signal.get('measurement') or {}
        for field, value in (('voltage_v', supply.get('voltage_v') if isinstance(supply, dict) else None),
                             ('current_a', supply.get('current_a') if isinstance(supply, dict) else None),
                             ('impedance_ohm', measurement_values.get('impedance_ohm') if isinstance(measurement_values, dict) else None)):
            if value not in (None, ''):
                try:
                    number = float(value)
                    if not math.isfinite(number) or number <= 0:
                        raise ValueError
                except (TypeError, ValueError):
                    issues.append(f'{prefix}: {field} must be a positive finite value when provided')
                    break
        else:
            pass
        if issues and issues[-1].startswith(prefix + ':') and 'positive finite value' in issues[-1]:
            continue
        if interface in {'current_loop', 'voltage'}:
            measurement = signal.get('measurement') or {}
            electrical_range = str(measurement.get('electrical_range', '')).strip().lower() if isinstance(measurement, dict) else ''
            expected_unit = 'ma' if interface == 'current_loop' else 'v'
            if not electrical_range or not electrical_range.replace(' ', '').endswith(expected_unit):
                issues.append(f'{prefix}: exact {expected_unit} electrical range required for {interface} module compatibility')
                continue
        if cls in _ANALOG | {'RTD', 'TC'}:
            measurement = signal.get('measurement') or {}
            if not isinstance(measurement, dict) or not str(measurement.get('range', '')).strip() or not str(measurement.get('unit', '')).strip():
                issues.append(f'{prefix}: measurement range and engineering unit required')
                continue
        if cls in {'FDI', 'FDO'} and not payload.get('safety_function_id'):
            issues.append(f'{prefix}: link the safety function')
            continue
        if not str(signal.get('source', '')).strip():
            issues.append(f'{prefix}: identify a requirement or datasheet source')
            continue
        station = str(signal.get('station_id', '')).strip() if transport == 'remote' else 'local'
        if transport == 'remote' and (not station or station.lower() == 'local'):
            issues.append(f'{prefix}: identify a remote I/O station distinct from local')
            continue
        counts[f'{station}:{_capability_key(signal)}'] += 1
    return {'status': 'draft' if issues else 'ready_for_hardware',
            'issues': issues, 'channel_counts': dict(counts)}


def hardware_requirements(payload: dict[str, Any]) -> dict[str, Any]:
    """Expose reviewed physical demand while keeping missing facts explicit."""
    result = validate_intake(payload)
    return deepcopy(result)
