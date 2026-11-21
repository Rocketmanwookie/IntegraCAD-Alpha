"""Guided project discovery and infeed review for IntegraCAD Alpha.

Intake facts are requests and estimates. Product, hazardous-location, safety and
conductor selections require later source-backed designer review.
"""
from __future__ import annotations

from copy import deepcopy
import math
from pathlib import Path


EQUIPMENT_GROUPS = (
    ('Controls and operator devices', (
        ('plc', 'PLC / controller'), ('hmi', 'HMI / operator panel'),
        ('operator_control', 'Pushbuttons / selectors'), ('indicator', 'Indicators / stack lights'),
        ('instrumentation', 'Sensors / instrumentation'), ('safety', 'Safety devices / functions'),
        ('panel_auxiliary', 'Panel power / auxiliaries'),
    )),
    ('Motors and drives', (
        ('motor_starter', 'Motor starter / contactor'), ('vfd', 'Variable-frequency drive'),
        ('servo', 'Servo drive / axis'), ('stepper', 'Stepper motor / driver'),
        ('motor_brake', 'Motor brake / holding brake'),
    )),
    ('Machine and process equipment', (
        ('conveyor', 'Conveyor / material handling'), ('process_pump', 'Process pump'),
        ('hydraulic', 'Hydraulic power unit'), ('pneumatic', 'Pneumatic actuator / valves'),
        ('heating', 'Heating / temperature control'),
        ('robot_vision', 'Robot / vision / packaged machine'),
    )),
)
EQUIPMENT_CHOICES = tuple(item for _, items in EQUIPMENT_GROUPS for item in items)
PROTOCOL_CHOICES = ('PROFINET', 'PROFIBUS DP', 'CAN bus', 'Modbus TCP', 'Modbus RTU',
                    'EtherNet/IP', 'IO-Link', 'OPC UA', 'Other')
VOLTAGE_CHOICES = (12, 24, 48, 120, 208, 230, 240, 277, 400, 460, 480, 575, 600)
BREAKER_CHOICES = (15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 110,
                   125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500, 600,
                   800, 1000, 1200, 1600, 2000, 2500, 3000, 4000)
NFPA79_EDITIONS = ('2024', '2021', '2018', '2015', '2012', '2007')
UL508A_EDITIONS = ('3 (revision 2025-06-26)', '3 (revision 2022-07-28)',
                   '3 (revision 2022-07-21)', '3 (revision 2021-08-05)',
                   '3 (revision 2020-08-06)')

DISTANCE_LABEL = 'Breaker to machine disconnect/control panel: one-way length (ft)'
DISTANCE_HELP = ('Optional estimated routed length from the upstream breaker to the machine main '
                 'disconnect or control panel, in feet. It is not a motor or sensor cable length. '
                 'Wire size needs the load, wiring method and a sourced project rule.')


def project_defaults():
    """Unknown inputs stay unknown; selected checkboxes are design requests."""
    return dict(label='Controls project', voltage_v=None, electrical_type=None,
                phases=None, frequency_hz=None, amps=None, upstream_breaker_a=None,
                available_fault_current_ka=None, load_current_basis=None, load_duty=None,
                delta_wye=None, infeed_length_ft=None,
                distance_m=None, grounding_assumed_adequate=True,
                planned_equipment=[], planned_equipment_counts={}, equipment_note='',
                communication_protocols=[], communication_other='',
                safety_category_3_requested=False, explosion_proof_requested=False,
                harsh_environment_requested=False, environment_notes='',
                hazardous_location_classification='',
                infeed_sizing_rule_path='', electrical_profile='US NFPA79',
                naming_profile='IEC', standards_editions={'NFPA79': '2024', 'UL508A': None},
                ul508a_enabled=False, spare_fraction=0.2,
                engineering_review='pending', verified_by='', requirement_source='')


def validate_project_data(data):
    """Check typed intake facts without treating breaker size as load current."""
    issues = []
    if not str(data.get('label', '')).strip():
        issues.append('Project name is required')
    positive_fields = (
        ('voltage_v', 'Supply voltage'), ('frequency_hz', 'Supply frequency'),
        ('amps', 'Expected running/load current'), ('upstream_breaker_a', 'Upstream breaker size'),
        ('available_fault_current_ka', 'Available fault current'),
        ('infeed_length_ft', 'Infeed length'), ('distance_m', 'Legacy infeed distance'),
    )
    for field, label in positive_fields:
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
    if data.get('naming_profile') != 'IEC':
        issues.append('Device naming must use IEC')
    editions = data.get('standards_editions') or {}
    if not isinstance(editions, dict) or not str(editions.get('NFPA79') or '').strip():
        issues.append('Choose the adopted NFPA 79 edition')
    if data.get('ul508a_enabled') and (not isinstance(editions, dict) or not str(editions.get('UL508A') or '').strip()):
        issues.append('Choose the adopted UL 508A edition or revision')
    if data.get('engineering_review') == 'verified' and not str(data.get('verified_by', '')).strip():
        issues.append('Enter the name of the person in Verified by before marking verified')
    try:
        spare = float(data.get('spare_fraction', 0.2))
        if not math.isfinite(spare) or spare < 0.2:
            raise ValueError
    except (TypeError, ValueError):
        issues.append('I/O spare fraction must be at least 0.20 (20%)')
    known = {key for key, _ in EQUIPMENT_CHOICES}
    counts = data.get('planned_equipment_counts', {})
    if not isinstance(counts, dict):
        issues.append('Equipment quantities must be a map')
    else:
        for key, value in counts.items():
            if key not in known:
                continue  # Preserve historical/custom keys without interpreting them.
            if not isinstance(value, int) or isinstance(value, bool) or value < 1:
                issues.append(f'Equipment quantity for {key} must be a positive whole number')
    protocols = data.get('communication_protocols', [])
    if not isinstance(protocols, list) or any(not isinstance(item, str) for item in protocols):
        issues.append('Communication protocols must be a list of names')
    return issues


def _numeric_combo(W, options, value):
    """Common values in a dropdown, with explicit Custom and Unknown paths."""
    combo = W.QComboBox()
    combo.addItem('Unknown', None)
    for item in options:
        combo.addItem(str(item), item)
    combo.addItem('Custom…', 'custom')
    custom = W.QLineEdit()
    custom.setPlaceholderText('Enter a sourced value')
    try:
        number = float(value)
    except (TypeError, ValueError):
        number = None
    index = combo.findData(number) if number is not None else -1
    if index >= 0:
        combo.setCurrentIndex(index)
    elif value not in (None, ''):
        combo.setCurrentIndex(combo.findData('custom'))
        custom.setText(str(value))
    custom.setVisible(combo.currentData() == 'custom')
    combo.currentIndexChanged.connect(lambda _=None: custom.setVisible(combo.currentData() == 'custom'))
    return combo, custom


def _numeric_value(combo, custom):
    value = combo.currentData()
    if value == 'custom':
        return custom.text().strip() or None
    return value


def _edition_combo(W, options, value):
    combo = W.QComboBox()
    for item in options:
        combo.addItem(item, item)
    combo.addItem('Other adopted edition / revision…', 'custom')
    custom = W.QLineEdit()
    custom.setPlaceholderText('Enter the adopted edition and revision')
    index = combo.findData(value)
    if index >= 0:
        combo.setCurrentIndex(index)
    elif value:
        combo.setCurrentIndex(combo.findData('custom'))
        custom.setText(str(value))
    custom.setVisible(combo.currentData() == 'custom')
    combo.currentIndexChanged.connect(lambda _=None: custom.setVisible(combo.currentData() == 'custom'))
    return combo, custom


def _edition_value(combo, custom):
    return custom.text().strip() if combo.currentData() == 'custom' else combo.currentData()


def edit_project(existing=None):
    """Return edited project properties or None on Cancel; preserve legacy keys."""
    from .commands import qt
    W, _ = qt()
    data = deepcopy(project_defaults())
    if existing is not None:
        data.update(deepcopy(existing))
    data['standards_editions'] = dict(data.get('standards_editions') or {})
    if data.get('infeed_length_ft') is None and data.get('distance_m') not in (None, ''):
        try:
            data['infeed_length_ft'] = round(float(data['distance_m']) / 0.3048, 3)
        except (ValueError, TypeError):
            pass  # Validation keeps a malformed legacy value visible to review.
    prior_counts = dict(data.get('planned_equipment_counts') or {})
    prior_selected = set(data.get('planned_equipment') or [])
    for key in prior_selected:
        prior_counts.setdefault(key, 1)
    dialog = W.QDialog()
    dialog.setWindowTitle('Project intake and infeed')
    dialog.resize(780, 820)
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

    project_fields = section('Project and upstream supply')
    name = W.QLineEdit(str(data.get('label') or ''))
    project_fields.addRow('Project name', name)
    supply_type = W.QComboBox()
    supply_type.addItems(['Unknown', 'AC', 'DC'])
    supply_type.setCurrentText(data.get('electrical_type') or 'Unknown')
    project_fields.addRow('Infeed supply type', supply_type)
    voltage, custom_voltage = _numeric_combo(W, VOLTAGE_CHOICES, data.get('voltage_v'))
    project_fields.addRow('Nominal supply voltage (V)', voltage)
    project_fields.addRow('Custom supply voltage (V)', custom_voltage)
    phases = W.QComboBox()
    phases.addItems(['Unknown', '1', '3'])
    phases.setCurrentText(str(data.get('phases') or 'Unknown'))
    project_fields.addRow('AC phases', phases)
    frequency = W.QLineEdit('' if data.get('frequency_hz') is None else str(data['frequency_hz']))
    project_fields.addRow('AC frequency (Hz)', frequency)
    breaker, custom_breaker = _numeric_combo(W, BREAKER_CHOICES, data.get('upstream_breaker_a'))
    project_fields.addRow('Upstream breaker size (A)', breaker)
    project_fields.addRow('Custom breaker size (A)', custom_breaker)
    breaker_explanation = W.QLabel('Breaker rating is separate from expected load current and available fault current. Confirm the actual protective device later.')
    breaker_explanation.setWordWrap(True)
    project_fields.addRow('', breaker_explanation)
    current = W.QLineEdit('' if data.get('amps') is None else str(data['amps']))
    current.setPlaceholderText('Optional expected running/load current, not breaker size')
    current_edited = [False]
    current.textEdited.connect(lambda _text: current_edited.__setitem__(0, True))
    project_fields.addRow('Expected running/load current (A)', current)
    duty = W.QComboBox()
    duty.addItems(['Unknown', 'Continuous', 'Intermittent', 'Other'])
    prior_duty = data.get('load_duty') or 'Unknown'
    if prior_duty not in ('Unknown', 'Continuous', 'Intermittent', 'Other'):
        duty.addItem(str(prior_duty))
    duty.setCurrentText(prior_duty)
    project_fields.addRow('Expected load duty', duty)
    fault_current = W.QLineEdit('' if data.get('available_fault_current_ka') is None else str(data['available_fault_current_ka']))
    project_fields.addRow('Available fault current (kA), if known', fault_current)
    delta_wye = W.QComboBox()
    delta_wye.addItems(['Unknown', 'Delta', 'Wye'])
    delta_wye.setCurrentText(data.get('delta_wye') or 'Unknown')
    project_fields.addRow('AC supply arrangement', delta_wye)
    distance = W.QLineEdit('' if data.get('infeed_length_ft') is None else str(data['infeed_length_ft']))
    distance.setPlaceholderText('Optional; feet from breaker to machine panel')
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
    nfpa, custom_nfpa = _edition_combo(W, NFPA79_EDITIONS, data['standards_editions'].get('NFPA79') or '2024')
    standards.addRow('NFPA 79 edition', nfpa)
    standards.addRow('Other NFPA 79 edition', custom_nfpa)
    ul = W.QCheckBox('Include UL 508A panel requirements for this project')
    ul.setChecked(bool(data.get('ul508a_enabled', False)))
    standards.addRow('UL 508A (optional)', ul)
    ul_edition, custom_ul = _edition_combo(W, UL508A_EDITIONS,
                                           data['standards_editions'].get('UL508A') or UL508A_EDITIONS[0])
    ul_edition.setEnabled(ul.isChecked())
    custom_ul.setEnabled(ul.isChecked())
    ul.toggled.connect(ul_edition.setEnabled)
    ul.toggled.connect(custom_ul.setEnabled)
    standards.addRow('UL 508A edition / revision', ul_edition)
    standards.addRow('Other UL 508A edition / revision', custom_ul)
    naming = W.QLabel('IEC device naming (used for every project)')
    standards.addRow('Device naming', naming)

    constraints = section('Design requests for later designer review')
    cat3 = W.QCheckBox('Safety Category 3 requested')
    cat3.setChecked(bool(data.get('safety_category_3_requested', False)))
    cat3.setToolTip('This is a requested safety architecture; risk assessment and validation remain separate.')
    constraints.addRow('', cat3)
    explosion = W.QCheckBox('Hazardous-location / explosion-proof equipment requested')
    explosion.setChecked(bool(data.get('explosion_proof_requested', False)))
    explosion.setToolTip('Record area classification and select rated enclosure, wiring and devices later.')
    constraints.addRow('', explosion)
    classification = W.QLineEdit(str(data.get('hazardous_location_classification') or ''))
    classification.setPlaceholderText('Class/division or zone and source, if known; designer review required')
    constraints.addRow('Classified-area details', classification)
    harsh = W.QCheckBox('Harsh environment / extra enclosure protection requested')
    harsh.setChecked(bool(data.get('harsh_environment_requested', False)))
    constraints.addRow('', harsh)
    environment_notes = W.QLineEdit(str(data.get('environment_notes') or ''))
    environment_notes.setPlaceholderText('Area classification, washdown, dust, temperature, vibration, etc.')
    constraints.addRow('Environment / hazard notes', environment_notes)

    equipment_info = W.QLabel('Select anticipated categories and quantities. This is a planning list, not product or CAD selection.')
    equipment_info.setWordWrap(True)
    equipment_boxes = {}
    equipment_quantities = {}
    for group_name, group_items in EQUIPMENT_GROUPS:
        fields = section(group_name + ' (optional quantities)')
        fields.addRow('', equipment_info if group_name == EQUIPMENT_GROUPS[0][0] else W.QLabel(''))
        for key, label in group_items:
            box = W.QCheckBox(label)
            count = W.QSpinBox()
            count.setRange(1, 9999)
            count.setValue(int(prior_counts.get(key) or 1))
            box.setChecked(key in prior_selected or key in prior_counts)
            count.setEnabled(box.isChecked())
            box.toggled.connect(count.setEnabled)
            row = W.QWidget()
            row_layout = W.QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.addWidget(box)
            row_layout.addWidget(count)
            fields.addRow('', row)
            equipment_boxes[key] = box
            equipment_quantities[key] = count
    other_equipment = W.QLineEdit(str(data.get('equipment_note') or ''))
    other_equipment.setPlaceholderText('Other equipment or project notes (optional)')
    form.addWidget(other_equipment)

    communication = section('Requested communication protocols (optional)')
    protocol_note = W.QLabel('Select interfaces the machine may need. This does not imply the chosen controller supports them.')
    protocol_note.setWordWrap(True)
    communication.addRow('', protocol_note)
    protocol_boxes = {}
    previous_protocols = list(data.get('communication_protocols') or [])
    for item in PROTOCOL_CHOICES:
        box = W.QCheckBox(item)
        box.setChecked(item in previous_protocols)
        communication.addRow('', box)
        protocol_boxes[item] = box
    other_protocol = W.QLineEdit(str(data.get('communication_other') or ''))
    other_protocol.setPlaceholderText('Other protocol / network requirements')
    communication.addRow('Other details', other_protocol)

    wire_section = section('Preliminary infeed conductor review')
    wire_note = W.QLabel('A conductor size is proposed only when load/breaker facts and a sourced project rule are available. Length alone cannot determine wire size.')
    wire_note.setWordWrap(True)
    wire_section.addRow('', wire_note)
    wire_rule = W.QLineEdit(str(data.get('infeed_sizing_rule_path') or ''))
    wire_rule.setPlaceholderText('Optional sourced infeed sizing rule JSON path')
    browse_rule = W.QPushButton('Browse…')
    wire_rule_row = W.QWidget()
    wire_rule_layout = W.QHBoxLayout(wire_rule_row)
    wire_rule_layout.setContentsMargins(0, 0, 0, 0)
    wire_rule_layout.addWidget(wire_rule)
    wire_rule_layout.addWidget(browse_rule)
    wire_section.addRow('Project wire rule', wire_rule_row)
    wire_status = W.QLabel('Wire size: unresolved')
    wire_status.setWordWrap(True)
    wire_section.addRow('Suggestion status', wire_status)

    def browse_wire_rule():
        path, _ = W.QFileDialog.getOpenFileName(dialog, 'Sourced infeed sizing rule', '', 'JSON (*.json)')
        if path:
            wire_rule.setText(path)

    browse_rule.clicked.connect(browse_wire_rule)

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

    def collected():
        result = deepcopy(data)
        result.update(
            label=name.text().strip(),
            electrical_type=None if supply_type.currentText() == 'Unknown' else supply_type.currentText(),
            voltage_v=_numeric_value(voltage, custom_voltage),
            phases=None if phases.currentText() == 'Unknown' else int(phases.currentText()),
            frequency_hz=frequency.text().strip() or None,
            amps=current.text().strip() or None,
            load_duty=None if duty.currentText() == 'Unknown' else duty.currentText(),
            load_current_basis=('expected_running_load' if current_edited[0] and current.text().strip()
                                else data.get('load_current_basis') if current.text().strip() else None),
            upstream_breaker_a=_numeric_value(breaker, custom_breaker),
            available_fault_current_ka=fault_current.text().strip() or None,
            delta_wye=None if delta_wye.currentText() == 'Unknown' else delta_wye.currentText(),
            infeed_length_ft=distance.text().strip() or None,
            grounding_assumed_adequate=grounding.isChecked(),
            planned_equipment=[key for key, box in equipment_boxes.items() if box.isChecked()] +
                              [key for key in prior_selected if key not in equipment_boxes],
            planned_equipment_counts={**{key: value for key, value in prior_counts.items() if key not in equipment_boxes},
                                      **{key: equipment_quantities[key].value() for key, box in equipment_boxes.items() if box.isChecked()}},
            equipment_note=other_equipment.text().strip(),
            communication_protocols=[item for item, box in protocol_boxes.items() if box.isChecked()] +
                                    [item for item in previous_protocols if item not in protocol_boxes],
            communication_other=other_protocol.text().strip(),
            safety_category_3_requested=cat3.isChecked(),
            explosion_proof_requested=explosion.isChecked(),
            harsh_environment_requested=harsh.isChecked(),
            environment_notes=environment_notes.text().strip(),
            hazardous_location_classification=classification.text().strip(),
            infeed_sizing_rule_path=wire_rule.text().strip(),
            naming_profile='IEC',
            electrical_profile='US NFPA79' + (' / UL508A' if ul.isChecked() else ''),
            engineering_review=status.currentText(),
            verified_by=verified_by.text().strip(),
            requirement_source=requirement_source.text().strip(),
            spare_fraction=spare.text().strip(),
        )
        result['standards_editions'] = dict(
            result.get('standards_editions') or {},
            NFPA79=_edition_value(nfpa, custom_nfpa),
            UL508A=_edition_value(ul_edition, custom_ul) if ul.isChecked() else None,
        )
        result['ul508a_enabled'] = ul.isChecked()
        # Keep the old metre field synchronized for older readers. Clearing the
        # displayed feet value must clear it too, or a stale legacy distance
        # would reappear the next time this project is opened.
        result['distance_m'] = None
        if result['infeed_length_ft'] not in (None, ''):
            try:
                result['distance_m'] = float(result['infeed_length_ft']) * 0.3048
            except (ValueError, TypeError):
                pass  # Validation reports the invalid feet value.
        return result

    def refresh_wire_status(*_):
        try:
            from integracad.infeed_proposal import review_infeed
            report = review_infeed(collected())
            if report.get('selected_size'):
                selected = report['selected_size']
                wire_status.setText('Candidate: ' + str(selected) + ' — engineer review required')
            else:
                issues = report.get('issues') or ['Enter a sourced rule and required load facts.']
                wire_status.setText('Unresolved: ' + '; '.join(map(str, issues[:3])) +
                                    (f' (+{len(issues)-3} more)' if len(issues) > 3 else ''))
                wire_status.setToolTip('\n'.join(map(str, issues)))
        except (ImportError, OSError, ValueError) as exc:
            wire_status.setText('Unresolved: ' + str(exc))

    for widget in (voltage, breaker):
        widget.currentIndexChanged.connect(refresh_wire_status)
    for widget in (supply_type, phases, duty):
        widget.currentTextChanged.connect(refresh_wire_status)
    for widget in (explosion, harsh):
        widget.toggled.connect(refresh_wire_status)
    for widget in (custom_voltage, custom_breaker, current, distance, wire_rule,
                   fault_current, classification):
        widget.textChanged.connect(refresh_wire_status)
    refresh_wire_status()

    def save():
        result = collected()
        issues = validate_project_data(result)
        if issues:
            W.QMessageBox.warning(dialog, 'Project intake needs correction', '\n'.join(issues))
            return
        for key in ('voltage_v', 'frequency_hz', 'amps', 'upstream_breaker_a',
                    'available_fault_current_ka', 'infeed_length_ft', 'distance_m'):
            if result.get(key) is not None:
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
