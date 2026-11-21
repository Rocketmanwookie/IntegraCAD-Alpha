"""Guided function/device/signal intake for native FreeCAD projects.

The UI records engineering requirements, not inferred PLC wiring. A machine
assembly suggests questions; only explicitly added channels count as I/O.
"""
from copy import deepcopy
from uuid import uuid4


def edit_intake(existing=None):
    """Return a saved draft/ready intake, or None when the user cancels."""
    from integracad.intake import profile_catalog, new_intake, validate_intake
    from .commands import qt

    W, C = qt()
    profiles = sorted(profile_catalog(), key=lambda item: (item['family'], item['label']))
    by_id = {item['id']: item for item in profiles}
    if not by_id:
        raise ValueError('No intake profiles are available')
    payload = deepcopy(existing) if existing is not None else new_intake('custom')
    payload.setdefault('signals', [])
    payload.setdefault('function', {})
    payload.setdefault('device', {})
    payload['device'].setdefault('requirements', {})
    dialog = W.QDialog()
    dialog.setWindowTitle('Signal / I/O requirements')
    dialog.resize(850, 780)
    outer = W.QVBoxLayout(dialog)
    notice = W.QLabel('Describe what the machine must do, then add each actual physical I/O or network data item. Choose manufacturer and model later, after the equipment list is complete. Unknown facts may be saved as a draft.')
    notice.setWordWrap(True)
    outer.addWidget(notice)
    tabs = W.QTabWidget()
    outer.addWidget(tabs)

    # Function and device are one assembly, not a fixed list of PLC points.
    function_page = W.QWidget()
    function_form = W.QFormLayout(function_page)
    profile = W.QComboBox()
    profile.setEditable(True)
    profile.setInsertPolicy(W.QComboBox.NoInsert)
    profile.lineEdit().setPlaceholderText('Search by function or family')
    profile.completer().setCompletionMode(W.QCompleter.PopupCompletion)
    profile.completer().setFilterMode(C.Qt.MatchContains)
    for item in profiles:
        profile.addItem(f"{item['family']} — {item['label']}", item['id'])
    selected = profile.findData(payload.get('profile_id'))
    profile.setCurrentIndex(selected if selected >= 0 else 0)
    last_valid_profile = [profile.currentIndex()]
    function_form.addRow('Function type (type to search)', profile)
    family = W.QLabel('')
    function_form.addRow('Family', family)
    function_name = W.QLineEdit(payload['function'].get('name', ''))
    area = W.QLineEdit(payload['function'].get('area', ''))
    description = W.QPlainTextEdit(payload['function'].get('description', ''))
    description.setMaximumHeight(90)
    modes = W.QLineEdit(', '.join(payload['function'].get('operating_modes', [])))
    function_form.addRow('Function name', function_name)
    function_form.addRow('Machine area', area)
    function_form.addRow('What must it do?', description)
    function_form.addRow('Operating modes', modes)
    device_name = W.QLineEdit(payload['device'].get('name', ''))
    subtype = W.QLineEdit(payload['device'].get('subtype', ''))
    selection_state = W.QComboBox()
    selection_state.addItems(['unknown', 'existing', 'proposed'])
    prior_state = payload['device'].get('selection_state', 'unknown')
    if prior_state not in ('unknown', 'existing', 'proposed'):
        selection_state.addItem(prior_state)  # Preserve an older saved value.
    selection_state.setCurrentText(prior_state)
    function_form.addRow('Device / assembly name', device_name)
    function_form.addRow('Device subtype', subtype)
    function_form.addRow('Equipment state', selection_state)
    suggestion_group = W.QGroupBox('Which pieces might this function need?')
    suggestion_form = W.QFormLayout(suggestion_group)
    function_form.addRow(suggestion_group)
    suggestion_widgets = {}
    device_ref_widget = [None]
    requirement_group = W.QGroupBox('Questions for this function')
    requirement_form = W.QFormLayout(requirement_group)
    function_form.addRow(requirement_group)
    function_scroll = W.QScrollArea()
    function_scroll.setWidgetResizable(True)
    function_scroll.setWidget(function_page)
    tabs.addTab(function_scroll, 'Function & device')
    requirement_widgets = {}

    def sync_suggestions():
        dispositions = payload['device'].setdefault('suggested_dispositions', {})
        for device, widget in suggestion_widgets.items():
            dispositions[device] = widget.currentData()

    def sync_requirements():
        """Keep entered answers when switching among function profiles."""
        requirements = payload['device']['requirements']
        for key, widget in requirement_widgets.items():
            requirements[key] = widget.currentText() if isinstance(widget, W.QComboBox) else widget.text()

    def render_profile():
        while requirement_form.count():
            item = requirement_form.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        requirement_widgets.clear()
        profile_id = profile.currentData()
        item = by_id.get(profile_id, {})
        family.setText(item.get('family', 'Custom'))
        while suggestion_form.count():
            row = suggestion_form.takeAt(0)
            if row.widget():
                row.widget().deleteLater()
        suggestion_widgets.clear()
        explanation = W.QLabel(
            'These are prompts for possible pieces of equipment, not selected products or automatic I/O. '
            'Include means it is needed; add each real signal on the next tab. '
            'No controller I/O means it exists without a controller channel. '
            'Does not apply excludes it from this function.')
        explanation.setWordWrap(True)
        suggestion_form.addRow(explanation)
        suggested = item.get('suggested_devices', [])
        dispositions = payload['device'].setdefault('suggested_dispositions', {})
        for device in suggested:
            widget = W.QComboBox()
            for label, value in (
                ('Not decided', 'unknown'), ('Include', 'required'),
                ('No controller I/O', 'no_controller_io'),
                ('Does not apply', 'not_applicable')):
                widget.addItem(label, value)
            selected = widget.findData(dispositions.get(str(device), 'unknown'))
            widget.setCurrentIndex(selected if selected >= 0 else 0)
            suggestion_form.addRow(str(device), widget)
            suggestion_widgets[str(device)] = widget
        for field in item.get('fields', []):
            key = field['key']
            value = payload['device']['requirements'].get(key, '')
            if field.get('choices'):
                widget = W.QComboBox()
                choices = ['Unknown', 'Not applicable'] + [str(x) for x in field['choices'] if str(x) not in ('Unknown', 'Not applicable')]
                if value and str(value) not in choices:
                    choices.insert(1, str(value))
                widget.addItems(choices)
                widget.setCurrentText(str(value) if value else 'Unknown')
            else:
                widget = W.QLineEdit('' if value is None else str(value))
                widget.setPlaceholderText('Enter value, or Not applicable with a reason')
            if field.get('help'):
                widget.setToolTip(field['help'])
            requirement_form.addRow(field.get('label', key.replace('_', ' ').title()), widget)
            requirement_widgets[key] = widget
        if profile_id == 'measurement.temperature':
            # A legacy record may already claim a documented direct module.
            # Show its evidence for review without asking new intake users to
            # choose an article before Hardware/CAD selection.
            evidence_widgets = []
            for key, label in (
                ('compatible_module_article', 'Documented compatible module article'),
                ('compatibility_source', 'Manufacturer compatibility source')):
                evidence = W.QLineEdit(str(payload['device']['requirements'].get(key, '')))
                requirement_form.addRow(label, evidence)
                requirement_widgets[key] = evidence
                evidence_widgets.append(evidence)
            def show_direct_evidence(_=None):
                show = requirement_widgets['connection_path'].currentText() == 'Documented direct module'
                for evidence in evidence_widgets:
                    evidence.setVisible(show)
                    row_label = requirement_form.labelForField(evidence)
                    if row_label is not None:
                        row_label.setVisible(show)
            requirement_widgets['connection_path'].currentTextChanged.connect(show_direct_evidence)
            show_direct_evidence()

    def change_profile(_=None):
        profile_id = profile.currentData()
        if profile_id not in by_id:
            return  # An unfinished search is never saved as a function ID.
        sync_requirements()
        sync_suggestions()
        payload['profile_id'] = profile_id
        last_valid_profile[0] = profile.currentIndex()
        render_profile()
        widget = device_ref_widget[0]
        if widget is not None:
            previous = widget.currentText()
            widget.clear()
            widget.addItems(['Custom'] + [str(x) for x in by_id[profile_id].get('suggested_devices', [])])
            if previous and widget.findText(previous) < 0:
                widget.addItem(previous)
            widget.setCurrentText(previous or 'Custom')

    def finish_profile_search():
        typed = profile.currentText().strip().casefold()
        match = next((index for index in range(profile.count())
                      if profile.itemText(index).casefold() == typed), -1)
        profile.setCurrentIndex(match if match >= 0 else last_valid_profile[0])

    render_profile()
    profile.currentIndexChanged.connect(change_profile)
    profile.lineEdit().editingFinished.connect(finish_profile_search)

    # One row per channel or network data point. Editing the row preserves its ID
    # and any data from a later schema version that this dialog does not display.
    signal_page = W.QWidget()
    signal_layout = W.QVBoxLayout(signal_page)
    signal_layout.addWidget(W.QLabel('Add each required controller channel separately. Wire count describes conductors; it never creates an I/O channel.'))
    list_widget = W.QListWidget()
    signal_layout.addWidget(list_widget)
    row_buttons = W.QHBoxLayout()
    add_button = W.QPushButton('Add channel / data item')
    remove_button = W.QPushButton('Remove selected')
    row_buttons.addWidget(add_button)
    row_buttons.addWidget(remove_button)
    signal_layout.addLayout(row_buttons)
    signal_form = W.QFormLayout()
    detail = W.QWidget()
    detail.setLayout(signal_form)
    detail_scroll = W.QScrollArea()
    detail_scroll.setWidgetResizable(True)
    detail_scroll.setWidget(detail)
    signal_layout.addWidget(detail_scroll)
    name = W.QLineEdit()
    plc_label = W.QLineEdit()
    plc_label.setPlaceholderText('Assign after hardware/station selection')
    device_ref = W.QComboBox()
    device_ref.addItems(['Custom'] + [str(x) for x in by_id[payload['profile_id']].get('suggested_devices', [])])
    device_ref.setEditable(True)
    device_ref_widget[0] = device_ref
    direction = W.QComboBox()
    direction.addItems(['unknown', 'input', 'output', 'bidirectional', 'none'])
    transport = W.QComboBox()
    transport.addItems(['unknown', 'local', 'remote', 'network'])
    signal_class = W.QComboBox()
    signal_class.addItems(['unknown', 'DI', 'DO', 'AI', 'AO', 'FDI', 'FDO', 'HSC', 'PTO', 'RTD', 'TC'])
    interface = W.QComboBox()
    interface.addItems(['unknown', 'dry_contact', 'pnp', 'npn', 'relay', 'sourcing', 'sinking', 'current_loop', 'voltage', 'rtd', 'thermocouple', 'pulse', 'encoder', 'other'])
    wire_count = W.QSpinBox()
    wire_count.setRange(0, 128)
    wire_count.setSpecialValueText('Unknown')
    roles = W.QLineEdit()
    roles.setPlaceholderText('e.g. +24 V, signal, 0 V; exclude shield/PE if separate')
    supply_voltage = W.QLineEdit()
    supply_voltage.setPlaceholderText('Voltage in V; blank if unknown or passive')
    supply_current = W.QLineEdit()
    supply_current.setPlaceholderText('Device or channel demand in A, if known')
    impedance = W.QLineEdit()
    impedance.setPlaceholderText('Matched load/input impedance in ohms, when required')
    supply_mode = W.QComboBox()
    supply_mode.addItems(['unknown', 'passive', 'loop_powered', 'externally_powered', 'module_powered'])
    station_id = W.QLineEdit()
    station_id.setPlaceholderText('Required for remote physical I/O')
    electrical_range = W.QLineEdit()
    electrical_range.setPlaceholderText('e.g. 4-20 mA or 0-10 V; exact module range')
    measure_range = W.QLineEdit()
    measure_range.setPlaceholderText('e.g. -20 to 150 °C; 0 to 10 bar')
    measure_unit = W.QLineEdit()
    measure_unit.setPlaceholderText('e.g. °C, bar, mm')
    sensor_technology = W.QComboBox()
    sensor_technology.addItems(['unknown', 'thermistor_NTC', 'thermistor_PTC', 'RTD', 'thermocouple', 'transmitter', 'other'])
    sensor_part_curve = W.QLineEdit()
    sensor_part_curve.setPlaceholderText('Exact sensor part, curve, or transmitter model')
    network_protocol = W.QLineEdit()
    network_address = W.QLineEdit()
    network_data_type = W.QLineEdit()
    terminal_refs = W.QLineEdit()
    terminal_refs.setPlaceholderText('Logical terminals/pins, comma separated; confirm later')
    signal_source = W.QLineEdit()
    signal_review = W.QComboBox()
    signal_review.addItems(['unreviewed', 'proposed', 'source_verified', 'engineer_approved'])
    for label, widget in [
        ('Signal / data item name', name), ('PLC label / address', plc_label),
        ('Constituent device', device_ref),
        ('Direction at controller', direction),
        ('Transport', transport), ('Remote station ID', station_id), ('Channel class', signal_class),
        ('Electrical interface', interface), ('Conductors / leads', wire_count),
        ('Conductor roles', roles), ('Supply voltage (V)', supply_voltage),
        ('Current / demand (A)', supply_current), ('Matched impedance (ohms)', impedance),
        ('Power arrangement', supply_mode), ('Electrical signal range', electrical_range),
        ('Measured range', measure_range), ('Engineering unit', measure_unit),
        ('Sensor technology', sensor_technology), ('Sensor part / curve', sensor_part_curve),
        ('Network protocol', network_protocol), ('Network data address', network_address),
        ('Network data type', network_data_type),
        ('Terminal / pin references', terminal_refs), ('Requirement / reference source', signal_source),
        ('Review state', signal_review),
    ]:
        signal_form.addRow(label, widget)
    tabs.addTab(signal_page, 'Actual I/O & data')
    current_index = [-1]
    loading = [False]

    def fields_enabled():
        is_network = transport.currentText() == 'network'
        for widget in (network_protocol, network_address, network_data_type):
            widget.setEnabled(is_network)
        station_id.setEnabled(transport.currentText() == 'remote')
        for widget in (wire_count, roles, supply_voltage, supply_current, impedance, supply_mode, terminal_refs, signal_class, interface):
            widget.setEnabled(not is_network)
        is_measurement = not is_network and (signal_class.currentText() in ('AI', 'AO', 'RTD', 'TC')
                          or interface.currentText() in ('rtd', 'thermocouple', 'current_loop', 'voltage'))
        for widget in (electrical_range, measure_range, sensor_technology, sensor_part_curve):
            widget.setEnabled(is_measurement)

    def save_signal():
        index = current_index[0]
        if loading[0] or index < 0 or index >= len(payload['signals']):
            return
        item = payload['signals'][index]
        item['name'] = name.text().strip()
        item['plc_label'] = plc_label.text().strip()
        item['device_ref'] = device_ref.currentText().strip()
        item['direction'] = direction.currentText()
        item['transport'] = transport.currentText()
        item['station_id'] = station_id.text().strip() or None
        is_network = item['transport'] == 'network'
        item['signal_class'] = 'unknown' if is_network else signal_class.currentText()
        item['interface'] = 'unknown' if is_network else interface.currentText()
        item['wire_count'] = None if is_network else (wire_count.value() or None)
        item['conductor_roles'] = [] if is_network else [x.strip() for x in roles.text().split(',') if x.strip()]
        supply = item.setdefault('supply', {})
        supply['voltage_v'] = None if is_network else (supply_voltage.text().strip() or None)
        supply['current_a'] = None if is_network else (supply_current.text().strip() or None)
        item.setdefault('measurement', {})['impedance_ohm'] = None if is_network else (impedance.text().strip() or None)
        supply['power_mode'] = supply_mode.currentText()
        measurement = item.setdefault('measurement', {})
        measurement['electrical_range'] = electrical_range.text().strip() or None
        measurement['range'] = measure_range.text().strip() or None
        measurement['unit'] = measure_unit.text().strip() or None
        measurement['sensor_technology'] = sensor_technology.currentText()
        measurement['part_or_curve'] = sensor_part_curve.text().strip() or None
        network = item.setdefault('network', {})
        network['protocol'] = network_protocol.text().strip() or None
        network['address'] = network_address.text().strip() or None
        network['data_type'] = network_data_type.text().strip() or None
        item['terminal_refs'] = [] if is_network else [x.strip() for x in terminal_refs.text().split(',') if x.strip()]
        item['source'] = signal_source.text().strip()
        item['review_status'] = signal_review.currentText()
        list_widget.item(index).setText(item['name'] or 'Unnamed channel / data item')

    def load_signal(index):
        loading[0] = True
        current_index[0] = index
        enabled = 0 <= index < len(payload['signals'])
        for widget in (name, plc_label, device_ref, direction, transport, signal_class, interface, wire_count,
                       roles, supply_voltage, supply_current, impedance, supply_mode, electrical_range, measure_range, measure_unit, station_id,
                       sensor_technology, sensor_part_curve, network_protocol,
                       network_address, network_data_type, terminal_refs, signal_source, signal_review):
            widget.setEnabled(enabled)
        item = payload['signals'][index] if enabled else {}
        name.setText(item.get('name', ''))
        plc_label.setText(item.get('plc_label', ''))
        ref = item.get('device_ref', 'Custom')
        if ref and device_ref.findText(ref) < 0:
            device_ref.addItem(ref)
        device_ref.setCurrentText(ref or 'Custom')
        direction.setCurrentText(item.get('direction', 'unknown'))
        transport.setCurrentText(item.get('transport', 'unknown'))
        station_id.setText(str(item.get('station_id') or ''))
        signal_class.setCurrentText(item.get('signal_class', 'unknown'))
        interface.setCurrentText(item.get('interface', 'unknown'))
        wire_count.setValue(item.get('wire_count') or 0)
        roles.setText(', '.join(item.get('conductor_roles', [])))
        supply = item.get('supply', {})
        supply_voltage.setText(str(supply.get('voltage_v') or ''))
        supply_current.setText(str(supply.get('current_a') or ''))
        supply_mode.setCurrentText(supply.get('power_mode', 'unknown'))
        measurement = item.get('measurement', {})
        impedance.setText(str(measurement.get('impedance_ohm') or ''))
        electrical_range.setText(str(measurement.get('electrical_range') or ''))
        measure_range.setText(str(measurement.get('range') or ''))
        measure_unit.setText(str(measurement.get('unit') or ''))
        sensor_technology.setCurrentText(measurement.get('sensor_technology', 'unknown'))
        sensor_part_curve.setText(str(measurement.get('part_or_curve') or ''))
        network = item.get('network', {})
        network_protocol.setText(str(network.get('protocol') or ''))
        network_address.setText(str(network.get('address') or ''))
        network_data_type.setText(str(network.get('data_type') or ''))
        terminal_refs.setText(', '.join(item.get('terminal_refs', [])))
        signal_source.setText(item.get('source', ''))
        signal_review.setCurrentText(item.get('review_status', 'unreviewed'))
        loading[0] = False
        if enabled:
            fields_enabled()

    def choose_signal(index):
        if loading[0]:
            return
        save_signal()
        load_signal(index)

    def add_signal():
        save_signal()
        item = {'id': str(uuid4()), 'name': '', 'plc_label': '', 'device_ref': 'Custom', 'direction': 'unknown',
                'transport': 'unknown', 'station_id': None, 'signal_class': 'unknown',
                'interface': 'unknown', 'wire_count': None, 'conductor_roles': [],
                'supply': {}, 'measurement': {}, 'network': {}, 'terminal_refs': [],
                'source': '', 'review_status': 'unreviewed'}
        payload['signals'].append(item)
        list_widget.addItem('Unnamed channel / data item')
        list_widget.setCurrentRow(len(payload['signals']) - 1)

    def remove_signal():
        index = list_widget.currentRow()
        if index < 0:
            return
        loading[0] = True
        current_index[0] = -1
        payload['signals'].pop(index)
        list_widget.takeItem(index)
        loading[0] = False
        if payload['signals']:
            list_widget.setCurrentRow(min(index, len(payload['signals']) - 1))
        else:
            load_signal(-1)

    list_widget.currentRowChanged.connect(choose_signal)
    add_button.clicked.connect(add_signal)
    remove_button.clicked.connect(remove_signal)
    transport.currentIndexChanged.connect(fields_enabled)
    signal_class.currentIndexChanged.connect(fields_enabled)
    interface.currentIndexChanged.connect(fields_enabled)
    for item in payload['signals']:
        list_widget.addItem(item.get('name') or 'Unnamed channel / data item')
    if payload['signals']:
        list_widget.setCurrentRow(0)
    else:
        load_signal(-1)

    # Review page makes incompleteness visible without discarding a draft.
    review_page = W.QWidget()
    review_form = W.QFormLayout(review_page)
    safety_function = W.QLineEdit(payload.get('safety_function_id') or '')
    source_refs = W.QPlainTextEdit('\n'.join(payload.get('source_refs', [])))
    source_refs.setMaximumHeight(100)
    scope_confirmed = W.QCheckBox('I have accounted for every required physical I/O and network data item')
    scope_confirmed.setChecked(bool(payload.get('io_scope_confirmed', False)))
    review_status = W.QComboBox()
    review_status.addItems(['unreviewed', 'proposed', 'source_verified', 'engineer_approved'])
    review_status.setCurrentText(payload.get('review_status', 'unreviewed'))
    report = W.QPlainTextEdit()
    report.setReadOnly(True)
    review_form.addRow('Safety function ID', safety_function)
    review_form.addRow('Project/source references (one per line)', source_refs)
    review_form.addRow('I/O scope check', scope_confirmed)
    review_form.addRow('Review state', review_status)
    review_form.addRow('Readiness & missing information', report)
    refresh = W.QPushButton('Check requirements')
    review_form.addRow(refresh)
    tabs.addTab(review_page, 'Review & save')

    def collect():
        finish_profile_search()
        save_signal()
        sync_requirements()
        sync_suggestions()
        payload['profile_id'] = profile.currentData()
        function = payload['function']
        function.update(name=function_name.text().strip(), area=area.text().strip(),
                        description=description.toPlainText().strip(),
                        operating_modes=[x.strip() for x in modes.text().split(',') if x.strip()])
        device = payload['device']
        # Manufacturer, article and datasheet fields are retained on old records,
        # but product selection belongs to the later Hardware/CAD stages.
        device.update(name=device_name.text().strip(), subtype=subtype.text().strip(),
                      selection_state=selection_state.currentText())
        payload['safety_function_id'] = safety_function.text().strip() or None
        payload['source_refs'] = [x.strip() for x in source_refs.toPlainText().splitlines() if x.strip()]
        payload['review_status'] = review_status.currentText()
        payload['io_scope_confirmed'] = scope_confirmed.isChecked()
        return validate_intake(payload)

    def show_report():
        result = collect()
        rows = ['State: ' + result['status'], 'Explicit channel counts: ' + str(result.get('channel_counts', {}))]
        rows.extend(['', 'Missing or conflicting information:'])
        rows.extend(['• ' + issue for issue in result.get('issues', [])] or ['None found. Engineering review is still required.'])
        report.setPlainText('\n'.join(rows))

    refresh.clicked.connect(show_report)
    tabs.currentChanged.connect(lambda _: show_report() if tabs.currentWidget() is review_page else None)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    def request_save():
        result = collect()
        if result['status'] == 'draft' and tabs.currentWidget() is not review_page:
            tabs.setCurrentWidget(review_page)
            show_report()
            return
        dialog.accept()

    buttons.accepted.connect(request_save)
    buttons.rejected.connect(dialog.reject)
    outer.addWidget(buttons)
    if not dialog.exec_():
        return None
    result = collect()
    payload['readiness_status'] = result['status']
    payload['readiness_issues'] = result['issues']
    return payload
