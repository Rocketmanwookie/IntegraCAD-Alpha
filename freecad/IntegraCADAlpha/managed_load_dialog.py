"""Stage 3 managed-load intake, separate from Actual I/O."""
from copy import deepcopy


def edit_managed_load(existing=None):
    from integracad.engineering import managed_load_defaults, validate_managed_load
    from .commands import qt
    W, _ = qt()
    data = managed_load_defaults()
    if existing:
        data.update(deepcopy(existing))
    dialog = W.QDialog()
    dialog.setWindowTitle('Managed load')
    layout = W.QVBoxLayout(dialog)
    note = W.QLabel('Use this stage for loads driven by a VFD, contactor, starter, or driver. It does not create controller I/O, conductor, or protection selections.')
    note.setWordWrap(True)
    layout.addWidget(note)
    form = W.QFormLayout()
    layout.addLayout(form)
    tag = W.QLineEdit(str(data.get('tag') or ''))
    load_type = W.QComboBox()
    load_type.addItems(['motor', 'heater', 'solenoid', 'valve', 'other'])
    load_type.setCurrentText(str(data.get('load_type') or 'motor'))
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
    continuous = W.QCheckBox('Continuous duty')
    continuous.setChecked(bool(data.get('continuous', True)))
    length = W.QLineEdit('' if data.get('wire_length_ft') is None else str(data['wire_length_ft']))
    for label, widget in (('Load tag / name', tag), ('Load type', load_type),
                          ('Driven by', drive), ('Data source', source),
                          ('Datasheet', datasheet_row), ('Rated voltage (V)', voltage),
                          ('Phase', phases), ('Full load amps (FLA)', fla),
                          ('Duty', continuous), ('Wire length estimate (ft)', length)):
        form.addRow(label, widget)
    status = W.QLabel()
    status.setWordWrap(True)
    layout.addWidget(status)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    layout.addWidget(buttons)

    def collect():
        return dict(tag=tag.text().strip(), load_type=load_type.currentText(),
                    drive_method=drive.currentText(), data_source=source.currentText(),
                    datasheet_file=datasheet.text().strip(), voltage_v=voltage.text().strip() or None,
                    phases=None if phases.currentText() == 'Select' else int(phases.currentText()),
                    fla=fla.text().strip() or None, continuous=continuous.isChecked(),
                    wire_length_ft=length.text().strip() or None)

    def refresh(*_):
        manual = source.currentText() == 'manual'
        datasheet_row.setVisible(not manual)
        form.labelForField(datasheet_row).setVisible(not manual)
        for widget in (voltage, phases, fla):
            widget.setEnabled(manual)
        result = validate_managed_load(collect())
        status.setText('Ready to save.' if not result['issues'] else 'Needs information: ' + '; '.join(result['issues'][:3]))
        return result

    def browse_file():
        path, _ = W.QFileDialog.getOpenFileName(dialog, 'Load datasheet', '', 'Datasheets (*.pdf *.PDF);;All files (*)')
        if path:
            datasheet.setText(path)

    def save():
        result = refresh()
        if result['issues']:
            W.QMessageBox.warning(dialog, 'Managed load needs information', '\n'.join(result['issues']))
            return
        result = collect()
        for key in ('voltage_v', 'fla', 'wire_length_ft'):
            if result[key] is not None:
                result[key] = float(result[key])
        dialog._load_data = result
        dialog.accept()

    source.currentTextChanged.connect(refresh)
    for widget in (tag, datasheet, voltage, fla, length):
        widget.textChanged.connect(refresh)
    phases.currentTextChanged.connect(refresh)
    browse.clicked.connect(browse_file)
    buttons.accepted.connect(save)
    buttons.rejected.connect(dialog.reject)
    refresh()
    return dialog._load_data if dialog.exec_() else None
