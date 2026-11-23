"""Stage 3 Controlled Load and Motor Plate intake, separate from Actual I/O."""
from copy import deepcopy


def edit_controlled_load(existing=None):
    from integracad.controlled_loads import (
        CONTROLLED_LOAD_CATEGORIES,
        THERMAL_SENSOR_TYPES,
        controlled_load_defaults,
        normalize_controlled_load,
        validate_controlled_load,
    )
    from .commands import qt
    W, _ = qt()
    data = normalize_controlled_load(existing) if existing else controlled_load_defaults()
    plate = data['motor_plate']
    dialog = W.QDialog()
    dialog.setWindowTitle('Controlled Load & Motor Plate')
    layout = W.QVBoxLayout(dialog)
    note = W.QLabel(
        'Enter driven power-circuit Controlled Loads (motors, VFDs, servos, hydraulics, pumps, '
        'heat strips, solenoids) with Motor Plate facts. This never auto-creates PLC I/O or certifies protection ratings.'
    )
    note.setWordWrap(True)
    layout.addWidget(note)
    form = W.QFormLayout()
    layout.addLayout(form)

    tag = W.QLineEdit(str(data.get('tag') or ''))
    branch_category = W.QComboBox()
    branch_category.addItems(list(CONTROLLED_LOAD_CATEGORIES))
    branch_category.setCurrentText(str(data.get('branch_category') or 'vfd_motor'))
    drive = W.QComboBox()
    drive.addItems(['vfd', 'contactor', 'motor_starter', 'driver'])
    drive.setCurrentText(str(data.get('drive_method') or 'vfd'))
    source = W.QComboBox()
    source.addItems(['manual', 'datasheet'])
    source.setCurrentText(str(data.get('data_source') or 'manual'))
    datasheet = W.QLineEdit(str(data.get('datasheet_file') or ''))
    browse = W.QPushButton('Browse…')
    datasheet_row = W.QWidget()
    datasheet_layout = W.QHBoxLayout(datasheet_row)
    datasheet_layout.setContentsMargins(0, 0, 0, 0)
    datasheet_layout.addWidget(datasheet)
    datasheet_layout.addWidget(browse)
    voltage = W.QLineEdit('' if data.get('voltage_v') is None else str(data['voltage_v']))
    phases = W.QComboBox()
    phases.addItems(['Select', '1', '3'])
    phases.setCurrentText(str(data.get('phases') or 'Select'))
    fla = W.QLineEdit('' if data.get('fla') is None else str(data['fla']))
    nec_flc = W.QLineEdit('' if plate.get('nec_table_flc_a') is None else str(plate['nec_table_flc_a']))
    nec_flc_source = W.QLineEdit(str(plate.get('nec_flc_source') or ''))
    shaft_power = W.QLineEdit('' if plate.get('rated_shaft_power_value') is None else str(plate['rated_shaft_power_value']))
    shaft_unit = W.QComboBox()
    shaft_unit.addItems(['HP', 'kW'])
    shaft_unit.setCurrentText(str(plate.get('rated_shaft_power_unit') or 'HP'))
    service_factor = W.QLineEdit('' if plate.get('service_factor') is None else str(plate['service_factor']))
    code_letter = W.QLineEdit(str(plate.get('nema_code_letter') or ''))
    thermal_sensor = W.QComboBox()
    thermal_sensor.addItems(list(THERMAL_SENSOR_TYPES))
    thermal_sensor.setCurrentText(str(plate.get('embedded_thermal_sensor') or 'none'))
    has_brake = W.QCheckBox('Motor includes holding brake')
    has_brake.setChecked(bool(plate.get('has_holding_brake', False)))
    brake_v = W.QLineEdit('' if plate.get('brake_voltage_v') is None else str(plate['brake_voltage_v']))
    brake_a = W.QLineEdit('' if plate.get('brake_current_a') is None else str(plate['brake_current_a']))
    continuous = W.QCheckBox('Continuous duty')
    continuous.setChecked(bool(data.get('continuous', True)))
    length = W.QLineEdit('' if data.get('wire_length_ft') is None else str(data['wire_length_ft']))

    for label, widget in (
        ('Controlled load tag', tag),
        ('Branch category', branch_category),
        ('Driven by', drive),
        ('Data source', source),
        ('Datasheet', datasheet_row),
        ('Motor Plate voltage (V)', voltage),
        ('Phase', phases),
        ('Motor Plate FLA (A)', fla),
        ('NEC Table FLC (A, optional)', nec_flc),
        ('NEC FLC source citation', nec_flc_source),
        ('Rated shaft power', shaft_power),
        ('Shaft power unit', shaft_unit),
        ('Service factor', service_factor),
        ('NEMA code letter', code_letter),
        ('Embedded thermal sensor', thermal_sensor),
        ('Holding brake', has_brake),
        ('Brake voltage (V)', brake_v),
        ('Brake current (A)', brake_a),
        ('Duty', continuous),
        ('Wire length estimate (ft)', length),
    ):
        form.addRow(label, widget)

    status = W.QLabel()
    status.setWordWrap(True)
    layout.addWidget(status)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    layout.addWidget(buttons)

    _category_to_load_type = {
        'dol_motor': 'motor',
        'vfd_motor': 'motor',
        'servo_axis': 'motor',
        'hydraulic_power_unit': 'motor',
        'pump_motor': 'motor',
        'resistive_heater': 'heater',
        'solenoid_valve_contactor': 'solenoid',
    }

    def _opt_float(text):
        cleaned = text.strip()
        return cleaned or None

    def collect():
        cat = branch_category.currentText()
        v_raw = _opt_float(voltage.text())
        p_raw = None if phases.currentText() == 'Select' else int(phases.currentText())
        f_raw = _opt_float(fla.text())
        mp = deepcopy(plate)
        mp.update(
            connected_voltage_v=v_raw,
            phases=p_raw,
            nameplate_fla_a=f_raw,
            nec_table_flc_a=_opt_float(nec_flc.text()),
            nec_flc_source=nec_flc_source.text().strip(),
            rated_shaft_power_value=_opt_float(shaft_power.text()),
            rated_shaft_power_unit=shaft_unit.currentText(),
            service_factor=_opt_float(service_factor.text()),
            nema_code_letter=code_letter.text().strip(),
            embedded_thermal_sensor=thermal_sensor.currentText(),
            has_holding_brake=has_brake.isChecked(),
            brake_voltage_v=_opt_float(brake_v.text()),
            brake_current_a=_opt_float(brake_a.text()),
            continuous_duty=continuous.isChecked(),
        )
        return dict(
            tag=tag.text().strip(),
            branch_category=cat,
            load_type=_category_to_load_type.get(cat, 'other'),
            drive_method=drive.currentText(),
            data_source=source.currentText(),
            datasheet_file=datasheet.text().strip(),
            voltage_v=v_raw,
            phases=p_raw,
            fla=f_raw,
            continuous=continuous.isChecked(),
            wire_length_ft=_opt_float(length.text()),
            motor_plate=mp,
        )

    def refresh(*_):
        manual = source.currentText() == 'manual'
        datasheet_row.setVisible(not manual)
        form.labelForField(datasheet_row).setVisible(not manual)
        for widget in (voltage, phases, fla):
            widget.setEnabled(manual)
        for widget in (brake_v, brake_a):
            widget.setEnabled(has_brake.isChecked())
        result = validate_controlled_load(collect())
        status.setText('Ready to save.' if not result['issues'] else 'Needs information: ' + '; '.join(result['issues'][:3]))
        return result

    def browse_file():
        path, _ = W.QFileDialog.getOpenFileName(dialog, 'Load datasheet', '', 'Datasheets (*.pdf *.PDF);;All files (*)')
        if path:
            datasheet.setText(path)

    def save():
        result = refresh()
        if result['issues']:
            W.QMessageBox.warning(dialog, 'Controlled load needs information', '\n'.join(result['issues']))
            return
        payload = collect()
        for key in ('voltage_v', 'fla', 'wire_length_ft'):
            if payload[key] is not None:
                payload[key] = float(payload[key])
        for key in ('connected_voltage_v', 'nameplate_fla_a', 'nec_table_flc_a', 'rated_shaft_power_value', 'service_factor', 'brake_voltage_v', 'brake_current_a'):
            if payload['motor_plate'].get(key) not in (None, ''):
                payload['motor_plate'][key] = float(payload['motor_plate'][key])
        dialog._load_data = payload
        dialog.accept()

    source.currentTextChanged.connect(refresh)
    branch_category.currentTextChanged.connect(refresh)
    has_brake.toggled.connect(refresh)
    for widget in (tag, datasheet, voltage, fla, nec_flc, nec_flc_source, shaft_power, service_factor, brake_v, brake_a, length):
        widget.textChanged.connect(refresh)
    phases.currentTextChanged.connect(refresh)
    thermal_sensor.currentTextChanged.connect(refresh)
    browse.clicked.connect(browse_file)
    buttons.accepted.connect(save)
    buttons.rejected.connect(dialog.reject)
    refresh()
    return dialog._load_data if dialog.exec_() else None


# Backward-compatible alias during expand-contract migration.
edit_managed_load = edit_controlled_load
