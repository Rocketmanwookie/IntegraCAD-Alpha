"""Direct Stage 2 Actual I/O entry; no separate function/device page."""
from copy import deepcopy
from uuid import uuid4


_VALUES = {
    '4-20 mA': ('current_loop', '4-20 mA'), '0-20 mA': ('current_loop', '0-20 mA'),
    '0-10 V': ('voltage', '0-10 V'), '1-5 V': ('voltage', '1-5 V'),
    '±10 V': ('voltage', '±10 V'), 'Dry contact': ('dry_contact', None),
    'PNP / sourcing sensor': ('pnp', None), 'NPN / sinking sensor': ('npn', None),
    'Relay': ('relay', None), 'Sourcing': ('sourcing', None), 'Sinking': ('sinking', None),
}


def _migrate(existing, factory):
    if not existing or existing.get('schema_version') == 2:
        return deepcopy(existing) if existing else factory()
    result = factory()
    result.update(signals=deepcopy(existing.get('signals') or []),
                  io_scope_confirmed=bool(existing.get('io_scope_confirmed', False)),
                  safety_function_id=existing.get('safety_function_id'),
                  legacy_function_device=deepcopy({key: existing.get(key) for key in
                      ('profile_id', 'function', 'device', 'source_refs')}))
    return result


def edit_intake(existing=None):
    """Create one explicit controller I/O row at a time."""
    from integracad.intake import (actual_io_device_types, actual_io_interfaces,
                                   actual_io_type_options, new_actual_io_intake,
                                   validate_intake)
    from .commands import qt
    W, _ = qt()
    payload = _migrate(existing, new_actual_io_intake)
    payload.setdefault('signals', [])
    dialog = W.QDialog()
    dialog.setWindowTitle('Actual I/O definition')
    dialog.resize(740, 680)
    layout = W.QVBoxLayout(dialog)
    intro = W.QLabel('Add every controller channel here. Select the I/O type first; only relevant fields appear. Motors and managed-load circuits are entered later.')
    intro.setWordWrap(True)
    layout.addWidget(intro)
    listing = W.QListWidget()
    layout.addWidget(listing)
    actions = W.QHBoxLayout()
    add = W.QPushButton('Add channel')
    remove = W.QPushButton('Remove selected')
    actions.addWidget(add)
    actions.addWidget(remove)
    layout.addLayout(actions)
    group = W.QGroupBox('Selected channel')
    form = W.QFormLayout(group)
    layout.addWidget(group)
    name = W.QLineEdit()
    device = W.QComboBox()
    device.setEditable(True)
    device.addItems(list(actual_io_device_types()) + ['Custom'])
    io_type = W.QComboBox()
    io_type.addItems(['Select I/O type'] + list(actual_io_type_options()))
    interface = W.QComboBox()
    conductors = W.QSpinBox()
    conductors.setRange(0, 32)
    conductors.setSpecialValueText('Select')
    other = W.QLineEdit()
    other.setPlaceholderText('Describe the special I/O or data item')
    station = W.QLineEdit()
    station.setPlaceholderText('Optional remote station; blank is local')
    for label, widget in (('Channel / data item name', name), ('Device type', device),
                          ('I/O type', io_type), ('Circuit interface / signal range', interface),
                          ('Conductors / leads', conductors), ('Other I/O type', other),
                          ('Remote station, if applicable', station)):
        form.addRow(label, widget)
    scope = W.QCheckBox('I have entered every required controller I/O point')
    scope.setChecked(bool(payload.get('io_scope_confirmed', False)))
    layout.addWidget(scope)
    state = W.QLabel('Add a channel to begin.')
    state.setWordWrap(True)
    layout.addWidget(state)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    layout.addWidget(buttons)
    current, loading = [-1], [False]

    def select(combo, value):
        index = combo.findText(str(value))
        if index < 0 and value:
            combo.addItem(str(value))
            index = combo.findText(str(value))
        combo.setCurrentIndex(index if index >= 0 else 0)

    def kind():
        return io_type.currentText() if io_type.currentText() in actual_io_type_options() else ''

    def refresh_fields(*_):
        selected = kind()
        prior = interface.currentText()
        interface.blockSignals(True)
        interface.clear()
        interface.addItems(['Select'] + list(actual_io_interfaces(selected)))
        select(interface, prior)
        interface.blockSignals(False)
        analog, is_other = selected in {'AI', 'AO'}, selected == 'Other'
        for widget, visible in ((interface, not is_other), (conductors, analog), (other, is_other)):
            widget.setVisible(visible)
            label = form.labelForField(widget)
            if label:
                label.setVisible(visible)

    def save_row():
        index = current[0]
        if loading[0] or not (0 <= index < len(payload['signals'])):
            return
        selected = kind()
        circuit, electrical_range = _VALUES.get(interface.currentText(), ('unknown', None))
        row = payload['signals'][index]
        row.update(name=name.text().strip(), device_type=device.currentText().strip(),
                   device_ref=device.currentText().strip(), signal_class=selected or 'unknown',
                   interface=circuit, direction='input' if selected in {'AI', 'DI'} else
                   'output' if selected in {'AO', 'DO'} else 'none',
                   transport='remote' if station.text().strip() else 'local',
                   station_id=station.text().strip() or None,
                   wire_count=conductors.value() or None,
                   other_io_type=other.text().strip() or None)
        row.setdefault('measurement', {})['electrical_range'] = electrical_range
        row.setdefault('supply', {})
        row.setdefault('network', {})
        listing.item(index).setText(row['name'] or 'Unnamed I/O point')

    def load_row(index):
        loading[0], current[0] = True, index
        enabled = 0 <= index < len(payload['signals'])
        for widget in (name, device, io_type, interface, conductors, other, station):
            widget.setEnabled(enabled)
        row = payload['signals'][index] if enabled else {}
        name.setText(row.get('name', ''))
        select(device, row.get('device_type') or row.get('device_ref') or '')
        select(io_type, row.get('signal_class', ''))
        refresh_fields()
        value = (row.get('measurement') or {}).get('electrical_range')
        label = next((label for label, stored in _VALUES.items()
                      if stored == (row.get('interface'), value)), 'Select')
        select(interface, label)
        conductors.setValue(row.get('wire_count') or 0)
        other.setText(row.get('other_io_type') or '')
        station.setText(row.get('station_id') or '')
        loading[0] = False
        refresh_fields()

    def pick(index):
        if not loading[0]:
            save_row()
            load_row(index)

    def add_row():
        save_row()
        payload['signals'].append({'id': str(uuid4()), 'name': '', 'device_type': '', 'device_ref': '',
            'signal_class': 'unknown', 'interface': 'unknown', 'direction': 'unknown',
            'transport': 'local', 'station_id': None, 'wire_count': None, 'measurement': {},
            'supply': {}, 'network': {}, 'other_io_type': None})
        listing.addItem('Unnamed I/O point')
        listing.setCurrentRow(len(payload['signals']) - 1)

    def remove_row():
        index = listing.currentRow()
        if index >= 0:
            loading[0], current[0] = True, -1
            payload['signals'].pop(index)
            listing.takeItem(index)
            loading[0] = False
            load_row(min(index, len(payload['signals']) - 1) if payload['signals'] else -1)

    def report(*_):
        save_row()
        payload['io_scope_confirmed'] = scope.isChecked()
        result = validate_intake(payload)
        state.setText('Ready for hardware: ' + str(result['channel_counts']) if not result['issues']
                      else 'Needs information: ' + '; '.join(result['issues'][:3]))
        return result

    listing.currentRowChanged.connect(pick)
    add.clicked.connect(add_row)
    remove.clicked.connect(remove_row)
    io_type.currentTextChanged.connect(refresh_fields)
    for widget in (name, other, station):
        widget.textChanged.connect(report)
    for widget in (device, interface):
        widget.currentTextChanged.connect(report)
    conductors.valueChanged.connect(report)
    scope.toggled.connect(report)
    for row in payload['signals']:
        listing.addItem(row.get('name') or 'Unnamed I/O point')
    load_row(0 if payload['signals'] else -1)
    report()

    def save():
        result = report()
        if result['issues']:
            W.QMessageBox.warning(dialog, 'Actual I/O needs information', '\n'.join(result['issues']))
            return
        payload['readiness_status'], payload['readiness_issues'] = result['status'], result['issues']
        dialog.accept()

    buttons.accepted.connect(save)
    buttons.rejected.connect(dialog.reject)
    return payload if dialog.exec_() else None
