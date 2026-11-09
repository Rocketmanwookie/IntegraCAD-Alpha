"""Project discovery form for supply facts, optional equipment, and review.

The form records requirements before selecting products. Missing electrical facts
remain unknown; the grounding checkbox records an assumption, not a test result.
"""
from __future__ import annotations

from copy import deepcopy
import math


EQUIPMENT_CHOICES = (
    ('motor_starter', 'Motor starter / contactor'),
    ('vfd', 'Variable-frequency drive'),
    ('servo', 'Servo drive / axis'),
    ('conveyor', 'Conveyor / material handling'),
    ('process_pump', 'Process pump'),
    ('hydraulic', 'Hydraulic power unit'),
    ('pneumatic', 'Pneumatic actuator / valves'),
    ('heating', 'Heating / temperature control'),
    ('instrumentation', 'Sensors / instrumentation'),
    ('hmi', 'HMI / operator controls'),
    ('remote_io', 'Remote I/O / networked equipment'),
    ('safety', 'Safety devices / functions'),
    ('robot_vision', 'Robot / vision / packaged machine'),
    ('panel_auxiliary', 'Panel power / auxiliaries'),
)

DISTANCE_LABEL = 'Estimated facility supply point to machine disconnect/control panel distance (m)'
DISTANCE_HELP = ('Optional estimated run from the facility supply connection to the machine main '
                 'disconnect or control panel. It is not a motor, sensor, or machine-device cable length. '
                 'Device cable routing is defined after panel and machine layout.')


def project_defaults():
    """Start with explicit assumptions and no invented infeed measurements."""
    return dict(label='Controls project', voltage_v=None, electrical_type=None,
                phases=None, frequency_hz=None, amps=None, delta_wye=None,
                distance_m=None, grounding_assumed_adequate=True,
                planned_equipment=[], equipment_note='',
                electrical_profile='US NFPA79', naming_profile='IEC',
                standards_editions={'NFPA79': '2024', 'UL508A': None},
                ul508a_enabled=False, spare_fraction=0.2,
                engineering_review='pending', verified_by='',
                requirement_source='')


def validate_project_data(data):
    """Return human-readable issues before saving a project record."""
    issues = []
    if not str(data.get('label', '')).strip():
        issues.append('Project name is required')
    for field, label in (('voltage_v', 'Supply voltage'), ('frequency_hz', 'Supply frequency'),
                         ('amps', 'Available or expected current'), ('distance_m', 'Infeed distance')):
        value = data.get(field)
        if value in (None, ''):
            continue
        try:
            number = float(value)
            if not math.isfinite(number) or number <= 0:
                raise ValueError
        except (TypeError, ValueError):
            issues.append(label + ' must be a positive finite number when entered')
    if data.get('phases') not in (None, 1, 3):
        issues.append('Supply phases must be 1, 3, or unknown')
    if data.get('electrical_type') not in (None, 'AC', 'DC'):
        issues.append('Supply type must be AC, DC, or unknown')
    if data.get('electrical_type') == 'DC' and data.get('phases') is not None:
        issues.append('DC supply does not use AC phase count')
    if data.get('engineering_review') == 'verified' and not str(data.get('verified_by', '')).strip():
        issues.append('Enter the name of the person in Verified by before marking verified')
    try:
        spare = float(data.get('spare_fraction', 0.2))
        if not math.isfinite(spare) or spare < 0.2:
            raise ValueError
    except (TypeError, ValueError):
        issues.append('I/O spare fraction must be at least 0.20 (20%)')
    return issues


def edit_project(existing=None):
    """Return edited project properties or None on Cancel; preserve legacy keys."""
    from .commands import qt
    W, _ = qt()
    data = deepcopy(project_defaults())
    if existing is not None:
        data.update(deepcopy(existing))
    data['standards_editions'] = dict(data.get('standards_editions') or {})
    dialog = W.QDialog()
    dialog.setWindowTitle('Project intake and infeed')
    dialog.resize(720, 760)
    outer = W.QVBoxLayout(dialog)
    scroll = W.QScrollArea()
    scroll.setWidgetResizable(True)
    body = W.QWidget()
    form = W.QVBoxLayout(body)

    def section(title):
        group = W.QGroupBox(title)
        fields = W.QFormLayout(group)
        form.addWidget(group)
        return fields

    project_fields = section('Project and supply information')
    name = W.QLineEdit(str(data.get('label') or ''))
    project_fields.addRow('Project name', name)
    supply_type = W.QComboBox()
    supply_type.addItems(['Unknown', 'AC', 'DC'])
    supply_type.setCurrentText(data.get('electrical_type') or 'Unknown')
    project_fields.addRow('Infeed supply type', supply_type)
    voltage = W.QLineEdit('' if data.get('voltage_v') is None else str(data['voltage_v']))
    voltage.setPlaceholderText('Unknown until supplied')
    project_fields.addRow('Nominal supply voltage (V)', voltage)
    phases = W.QComboBox()
    phases.addItems(['Unknown', '1', '3'])
    phases.setCurrentText(str(data.get('phases') or 'Unknown'))
    project_fields.addRow('AC phases', phases)
    frequency = W.QLineEdit('' if data.get('frequency_hz') is None else str(data['frequency_hz']))
    project_fields.addRow('AC frequency (Hz)', frequency)
    current = W.QLineEdit('' if data.get('amps') is None else str(data['amps']))
    project_fields.addRow('Available / expected current (A)', current)
    delta_wye = W.QComboBox()
    delta_wye.addItems(['Unknown', 'Delta', 'Wye'])
    delta_wye.setCurrentText(data.get('delta_wye') or 'Unknown')
    project_fields.addRow('AC supply arrangement', delta_wye)
    distance = W.QLineEdit('' if data.get('distance_m') is None else str(data['distance_m']))
    distance.setPlaceholderText('Optional; leave blank if unknown')
    distance.setToolTip(DISTANCE_HELP)
    project_fields.addRow(DISTANCE_LABEL, distance)
    distance_explanation = W.QLabel(DISTANCE_HELP)
    distance_explanation.setWordWrap(True)
    project_fields.addRow('', distance_explanation)
    grounding = W.QCheckBox('Assume existing equipment grounding is adequate for intake')
    grounding.setChecked(bool(data.get('grounding_assumed_adequate', True)))
    grounding.setToolTip('This is an assumption to verify later, not an electrical inspection or approval.')
    project_fields.addRow('Grounding assumption', grounding)

    def sync_ac_fields(_=None):
        is_ac = supply_type.currentText() != 'DC'
        for widget in (phases, frequency, delta_wye):
            widget.setEnabled(is_ac)
        if not is_ac:
            phases.setCurrentText('Unknown')
            frequency.clear()
            delta_wye.setCurrentText('Unknown')

    supply_type.currentTextChanged.connect(sync_ac_fields)
    sync_ac_fields()

    standards = section('Standards and naming')
    nfpa = W.QLineEdit(str(data['standards_editions'].get('NFPA79') or '2024'))
    standards.addRow('NFPA 79 edition', nfpa)
    ul = W.QCheckBox('Include UL 508A panel requirements for this project')
    ul.setChecked(bool(data.get('ul508a_enabled', False)))
    standards.addRow('UL 508A (optional)', ul)
    ul_edition = W.QLineEdit(str(data['standards_editions'].get('UL508A') or '3 (revision 2025-06-26)'))
    ul_edition.setEnabled(ul.isChecked())
    ul.toggled.connect(ul_edition.setEnabled)
    standards.addRow('UL 508A edition / revision', ul_edition)
    iec = W.QCheckBox('Use IEC device naming')
    iec.setChecked(data.get('naming_profile') == 'IEC')
    standards.addRow('Device naming', iec)

    equipment = section('Equipment this machine may need (optional)')
    equipment_note = W.QLabel('Check any expected equipment. These are planning prompts; exact products and CAD are selected after the complete I/O and equipment list.')
    equipment_note.setWordWrap(True)
    equipment.addRow('', equipment_note)
    previous_equipment = list(data.get('planned_equipment') or [])
    selected = set(previous_equipment)
    equipment_boxes = {}
    for key, label in EQUIPMENT_CHOICES:
        box = W.QCheckBox(label)
        box.setChecked(key in selected)
        equipment.addRow('', box)
        equipment_boxes[key] = box
    other_equipment = W.QLineEdit(str(data.get('equipment_note') or ''))
    other_equipment.setPlaceholderText('Other equipment or project notes (optional)')
    equipment.addRow('Other / notes', other_equipment)

    review = section('Source and review')
    requirement_source = W.QLineEdit(str(data.get('requirement_source') or ''))
    requirement_source.setPlaceholderText('Customer brief / survey / source (optional)')
    review.addRow('Requirement source', requirement_source)
    status = W.QComboBox()
    status.addItems(['pending', 'verified'])
    status.setCurrentText(data.get('engineering_review', 'pending'))
    review.addRow('Review status', status)
    verified_by = W.QLineEdit(str(data.get('verified_by') or ''))
    verified_by.setPlaceholderText('Person who verified these project facts')
    review.addRow('Verified by', verified_by)
    spare = W.QLineEdit(str(data.get('spare_fraction', 0.2)))
    review.addRow('Minimum I/O spare fraction (0.20 = 20%)', spare)

    form.addStretch(1)
    scroll.setWidget(body)
    outer.addWidget(scroll)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    outer.addWidget(buttons)
    buttons.rejected.connect(dialog.reject)

    def save():
        result = deepcopy(data)
        result.update(label=name.text().strip(), electrical_type=None if supply_type.currentText() == 'Unknown' else supply_type.currentText(),
                      voltage_v=voltage.text().strip() or None,
                      phases=None if phases.currentText() == 'Unknown' else int(phases.currentText()),
                      frequency_hz=frequency.text().strip() or None,
                      amps=current.text().strip() or None,
                      delta_wye=None if delta_wye.currentText() == 'Unknown' else delta_wye.currentText(),
                      distance_m=distance.text().strip() or None,
                      grounding_assumed_adequate=grounding.isChecked(),
                      planned_equipment=[key for key, box in equipment_boxes.items() if box.isChecked()] +
                                        [key for key in previous_equipment if key not in equipment_boxes],
                      equipment_note=other_equipment.text().strip(),
                      ul508a_enabled=ul.isChecked(), naming_profile='IEC' if iec.isChecked() else 'Unspecified',
                      electrical_profile='US NFPA79' + (' / UL508A' if ul.isChecked() else ''),
                      engineering_review=status.currentText(), verified_by=verified_by.text().strip(),
                      requirement_source=requirement_source.text().strip(), spare_fraction=spare.text().strip())
        result['standards_editions'] = dict(result.get('standards_editions') or {},
                                             NFPA79=nfpa.text().strip() or '2024',
                                             UL508A=(ul_edition.text().strip() or None) if ul.isChecked() else None)
        issues = validate_project_data(result)
        if issues:
            W.QMessageBox.warning(dialog, 'Project intake needs correction', '\n'.join(issues))
            return
        for key in ('voltage_v', 'frequency_hz', 'amps', 'distance_m'):
            if result[key] is not None:
                result[key] = float(result[key])
        result['spare_fraction'] = float(result['spare_fraction'])
        if result['electrical_type'] == 'DC':
            result['phases'] = None
            result['frequency_hz'] = None
            result['delta_wye'] = None
        dialog._project_data = result
        dialog.accept()

    buttons.accepted.connect(save)
    if not dialog.exec_():
        return None
    return dialog._project_data
