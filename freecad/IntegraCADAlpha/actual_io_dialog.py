"""Direct Stage 2 Actual I/O entry; no separate function/device page."""
from copy import deepcopy
from typing import NamedTuple
from uuid import uuid4


_VALUES = {
    '4-20 mA': ('current_loop', '4-20 mA'), '0-20 mA': ('current_loop', '0-20 mA'),
    '0-10 V': ('voltage', '0-10 V'), '1-5 V': ('voltage', '1-5 V'),
    '±10 V': ('voltage', '±10 V'), 'Dry contact': ('dry_contact', None),
    'PNP / sourcing sensor': ('pnp', None), 'NPN / sinking sensor': ('npn', None),
    'Relay': ('relay', None), 'Sourcing': ('sourcing', None), 'Sinking': ('sinking', None),
}


class _EditorFields(NamedTuple):
    name: str
    device_type: str
    io_type: str
    interface: str
    wire_count: int
    other_io_type: str
    station_id: str
    network_protocol: str
    network_interface: str


def _identity_changes(values, previous):
    """Return shared name and device edits for either I/O Point kind."""
    changes = {}
    if values.name != previous.name:
        changes['name'] = values.name
    if values.device_type != previous.device_type:
        changes.update(device_type=values.device_type, device_ref=values.device_type)
    return changes


def _migrate(existing, factory):
    if not existing or existing.get('schema_version') == 2:
        return deepcopy(existing) if existing else factory()
    result = factory()
    result.update(signals=deepcopy(existing.get('signals') or []),
                  io_scope_confirmed=bool(existing.get('io_scope_confirmed', False)),
                  safety_function_id=existing.get('safety_function_id'),
                  review_status=existing.get('review_status', 'unreviewed'),
                  legacy_function_device=deepcopy({key: value for key, value in existing.items()
                      if key not in ('schema_version', 'signals', 'io_scope_confirmed',
                                     'safety_function_id', 'review_status')}))
    return result


class ActualIODraft:
    """Own the editable copy of an intake and its channel changes."""

    def __init__(self, existing=None):
        from integracad.intake import new_actual_io_intake
        self.payload = _migrate(existing, new_actual_io_intake)
        self.payload.setdefault('signals', [])

    def update(self, index, values):
        self.payload['signals'][index].update(values)

    def apply_fields(self, index, values, previous):
        """Change only fields the user edited, preserving unrepresented data."""
        row = self.payload['signals'][index]
        if values.io_type == 'Network':
            changes = {'transport': 'network'}
            if values.io_type != previous.io_type:
                # A point becoming a Network Data Point claims no physical class or device type,
                # but keeps its device reference so switching back does not lose that identity.
                changes.update(signal_class='unknown', direction='none', station_id=None, device_type='')
                if row.get('device_type'):
                    changes['prior_device_type'] = row['device_type']
            else:
                # An existing network point keeps its stored classification; fill gaps with unknown defaults.
                changes.update(signal_class=row.get('signal_class') or 'unknown',
                               direction=row.get('direction') or 'none')
            changes.update(_identity_changes(values, previous))
            network = deepcopy(row.get('network') or {})
            if values.network_protocol != previous.network_protocol:
                network['protocol'] = values.network_protocol or None
            if values.network_interface != previous.network_interface:
                network['interface'] = values.network_interface or None
            changes['network'] = network
            self.update(index, changes)
            return
        changes = _identity_changes(values, previous)
        if values.io_type != previous.io_type:
            selected = values.io_type
            changes.update(signal_class=selected or 'unknown', direction='input' if selected in {'AI', 'DI'} else
                           'output' if selected in {'AO', 'DO'} else 'none')
        if values.io_type != 'Other' and (values.interface != previous.interface or values.io_type != previous.io_type):
            circuit, electrical_range = _VALUES.get(values.interface, ('unknown', None))
            changes['interface'] = circuit
            if values.io_type in {'AI', 'AO'}:
                row.setdefault('measurement', {})['electrical_range'] = electrical_range
        if values.wire_count != previous.wire_count:
            changes['wire_count'] = values.wire_count or None
        if values.other_io_type != previous.other_io_type:
            changes['other_io_type'] = values.other_io_type or None
        if values.station_id != previous.station_id:
            changes.update(transport='remote' if values.station_id else 'local',
                           station_id=values.station_id or None)
        if previous.io_type == 'Network' and values.io_type != previous.io_type:
            changes.update(transport='local', station_id=None)
            prior = row.get('prior_device_type')
            if not row.get('device_type') and 'device_type' not in changes:
                changes['device_type'] = prior or values.device_type
        self.update(index, changes)
        if previous.io_type == 'Network' and values.io_type != previous.io_type:
            row.pop('prior_device_type', None)  # the stash is single-use; do not leave it stale

    def add(self, row):
        self.payload['signals'].append(row)

    def remove(self, index):
        self.payload['signals'].pop(index)


def edit_intake(existing=None):
    """Create one explicit controller I/O row at a time."""
    from integracad.intake import (actual_io_device_types, actual_io_interfaces,
                                   actual_io_type_options,
                                   validate_intake)
    from .commands import qt
    W, _ = qt()
    draft = ActualIODraft(existing)
    payload = draft.payload
    dialog = W.QDialog()
    dialog.setWindowTitle('Actual I/O definition')
    dialog.resize(740, 680)
    layout = W.QVBoxLayout(dialog)
    intro = W.QLabel('Add every required I/O Point here. Select the point type first; only relevant fields appear. Motors and managed-load circuits are entered later.')
    intro.setWordWrap(True)
    layout.addWidget(intro)
    listing = W.QListWidget()
    layout.addWidget(listing)
    actions = W.QHBoxLayout()
    add = W.QPushButton('Add I/O Point')
    remove = W.QPushButton('Remove selected')
    actions.addWidget(add)
    actions.addWidget(remove)
    layout.addLayout(actions)
    group = W.QGroupBox('Selected I/O Point')
    form = W.QFormLayout(group)
    layout.addWidget(group)
    name = W.QLineEdit()
    device = W.QComboBox()
    device.setEditable(True)
    device.addItems(list(actual_io_device_types()) + ['Custom'])
    io_type = W.QComboBox()
    io_type.addItems(['Select I/O type'] + list(actual_io_type_options()) + ['Network'])
    interface = W.QComboBox()
    network_protocol = W.QLineEdit()
    network_protocol.setPlaceholderText('e.g. PROFINET, Modbus TCP')
    network_interface = W.QLineEdit()
    network_interface.setPlaceholderText('e.g. PLC device, holding register')
    conductors = W.QSpinBox()
    conductors.setRange(0, 32)
    conductors.setSpecialValueText('Select')
    other = W.QLineEdit()
    other.setPlaceholderText('Describe the special I/O or data item')
    station = W.QLineEdit()
    station.setPlaceholderText('Optional remote station; blank is local')
    for label, widget in (('I/O Point name', name), ('Physical device type', device),
                          ('I/O Point type', io_type), ('Physical Channel interface / signal range', interface),
                          ('Conductors / leads', conductors), ('Other I/O type', other),
                          ('Remote station, if applicable', station),
                          ('Network protocol', network_protocol), ('Network interface / data item', network_interface)):
        form.addRow(label, widget)
    scope = W.QCheckBox('I have entered every required controller I/O point')
    scope.setChecked(bool(payload.get('io_scope_confirmed', False)))
    layout.addWidget(scope)
    state = W.QLabel('Add an I/O Point to begin.')
    state.setWordWrap(True)
    layout.addWidget(state)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    layout.addWidget(buttons)
    current, loading, loaded = [-1], [False], [None]

    def select(combo, value):
        index = combo.findText(str(value))
        if index < 0 and value:
            combo.addItem(str(value))
            index = combo.findText(str(value))
        combo.setCurrentIndex(index if index >= 0 else 0)

    def kind():
        selected = io_type.currentText()
        return selected if selected in (*actual_io_type_options(), 'Network') else ''

    def field_values():
        return _EditorFields(name.text().strip(), device.currentText().strip(), kind(),
                             interface.currentText(), conductors.value(), other.text().strip(),
                             station.text().strip(), network_protocol.text().strip(),
                             network_interface.text().strip())

    def refresh_fields(*_):
        selected = kind()
        prior = interface.currentText()
        interface.blockSignals(True)
        interface.clear()
        interface.addItems(['Select'] + list(actual_io_interfaces(selected)))
        index = interface.findText(prior)
        interface.setCurrentIndex(index if index >= 0 else 0)
        interface.blockSignals(False)
        analog, is_other, is_network = selected in {'AI', 'AO'}, selected == 'Other', selected == 'Network'
        for widget, visible in ((device, not is_network), (interface, not is_other and not is_network),
                                (conductors, analog), (other, is_other),
                                (network_protocol, is_network), (network_interface, is_network)):
            widget.setVisible(visible)
            label = form.labelForField(widget)
            if label:
                label.setVisible(visible)

    def save_row():
        index = current[0]
        if loading[0] or not (0 <= index < len(payload['signals'])):
            return
        row = payload['signals'][index]
        values = field_values()
        previous = loaded[0]
        if previous is None:
            return
        draft.apply_fields(index, values, previous)
        loaded[0] = values
        listing.item(index).setText(row['name'] or 'Unnamed I/O Point')

    def load_row(index):
        loading[0], current[0] = True, index
        enabled = 0 <= index < len(payload['signals'])
        for widget in (name, device, io_type, interface, conductors, other, station, network_protocol, network_interface):
            widget.setEnabled(enabled)
        row = payload['signals'][index] if enabled else {}
        name.setText(row.get('name', ''))
        select(device, row.get('device_type') or row.get('device_ref') or '')
        select(io_type, 'Network' if row.get('transport') == 'network' else row.get('signal_class', ''))
        refresh_fields()
        value = (row.get('measurement') or {}).get('electrical_range')
        label = next((label for label, stored in _VALUES.items()
                      if stored == (row.get('interface'), value)), 'Select')
        select(interface, label)
        conductors.setValue(row.get('wire_count') or 0)
        other.setText(row.get('other_io_type') or '')
        station.setText(row.get('station_id') or '')
        network = row.get('network') or {}
        network_protocol.setText(str(network.get('protocol') or ''))
        network_interface.setText(str(network.get('interface') or ''))
        loading[0] = False
        refresh_fields()
        loaded[0] = field_values()

    def pick(index):
        if not loading[0]:
            save_row()
            load_row(index)

    def add_row():
        save_row()
        default_device = actual_io_device_types()[0]
        draft.add({'id': str(uuid4()), 'name': '', 'device_type': default_device, 'device_ref': default_device,
            'signal_class': 'unknown', 'interface': 'unknown', 'direction': 'unknown',
            'transport': 'local', 'station_id': None, 'wire_count': None, 'measurement': {},
            'supply': {}, 'network': {}, 'other_io_type': None})
        listing.addItem('Unnamed I/O Point')
        listing.setCurrentRow(len(payload['signals']) - 1)

    def remove_row():
        index = listing.currentRow()
        if index >= 0:
            loading[0], current[0] = True, -1
            draft.remove(index)
            listing.takeItem(index)
            loading[0] = False
            next_row = min(index, len(payload['signals']) - 1) if payload['signals'] else -1
            listing.setCurrentRow(next_row)
            load_row(next_row)

    def report(*_):
        if loading[0]:
            return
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
    io_type.currentTextChanged.connect(lambda *_: report())
    for widget in (name, other, station, network_protocol, network_interface):
        widget.textChanged.connect(report)
    for widget in (device, interface):
        widget.currentTextChanged.connect(report)
    conductors.valueChanged.connect(report)
    scope.toggled.connect(report)
    for row in payload['signals']:
        listing.addItem(row.get('name') or 'Unnamed I/O point')
    if payload['signals']:
        listing.setCurrentRow(0)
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
