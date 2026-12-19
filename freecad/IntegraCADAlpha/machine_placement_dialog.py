"""Optional Stage 8 machine-placement facts and estimate basis."""
from copy import deepcopy


def edit_machine_placement(existing=None):
    from integracad.engineering import machine_placement_defaults, wire_length_plan
    from .commands import qt
    W, _ = qt()
    data = machine_placement_defaults()
    if existing:
        data.update(deepcopy(existing))
    dialog = W.QDialog()
    dialog.setWindowTitle('Machine placement and wire-length basis')
    layout = W.QVBoxLayout(dialog)
    note = W.QLabel('Machine CAD is optional. Without it, the entered field and managed-load run estimates are retained as estimates for later wire scheduling.')
    note.setWordWrap(True)
    layout.addWidget(note)
    form = W.QFormLayout()
    layout.addLayout(form)
    drawing = W.QLineEdit(str(data.get('machine_drawing') or ''))
    browse = W.QPushButton('Browse…')
    row = W.QWidget()
    row_layout = W.QHBoxLayout(row)
    row_layout.setContentsMargins(0, 0, 0, 0)
    row_layout.addWidget(drawing)
    row_layout.addWidget(browse)
    mcc = W.QLineEdit(str(data.get('mcc_location') or ''))
    field_run = W.QLineEdit(str(data.get('field_run_ft', 25)))
    load_run = W.QLineEdit(str(data.get('load_run_ft', 30)))
    slack = W.QLineEdit(str(data.get('slack_pct', 10)))
    source = W.QLineEdit(str(data.get('placement_source') or ''))
    for label, widget in (('Machine drawing (optional)', row), ('MCC / panel location', mcc),
                          ('Default field-device run (ft)', field_run),
                          ('Default managed-load run (ft)', load_run),
                          ('Routing slack (%)', slack), ('Placement source / note', source)):
        form.addRow(label, widget)
    summary = W.QLabel()
    summary.setWordWrap(True)
    layout.addWidget(summary)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Save | W.QDialogButtonBox.Cancel)
    layout.addWidget(buttons)

    def collect():
        return dict(machine_drawing=drawing.text().strip(), mcc_location=mcc.text().strip(),
                    field_run_ft=field_run.text().strip(), load_run_ft=load_run.text().strip(),
                    slack_pct=slack.text().strip(), placement_source=source.text().strip())

    def refresh(*_):
        try:
            plan = wire_length_plan(collect(), field_devices=0, managed_loads=0)
            summary.setText('Length basis: ' + plan['method'].replace('_', ' ') + '; review required: ' + str(plan['review_required']))
            return plan
        except ValueError as exc:
            summary.setText('Needs correction: ' + str(exc))
            return None

    def choose_drawing():
        path, _ = W.QFileDialog.getOpenFileName(dialog, 'Machine drawing', '', 'Machine drawing (*.dxf *.dwg *.step *.stp *.pdf *.PDF);;All files (*)')
        if path:
            drawing.setText(path)

    def save():
        if refresh() is None:
            return
        result = collect()
        for key in ('field_run_ft', 'load_run_ft', 'slack_pct'):
            result[key] = float(result[key])
        dialog._placement = result
        dialog.accept()

    browse.clicked.connect(choose_drawing)
    for widget in (drawing, mcc, field_run, load_run, slack, source):
        widget.textChanged.connect(refresh)
    buttons.accepted.connect(save)
    buttons.rejected.connect(dialog.reject)
    refresh()
    return dialog._placement if dialog.exec_() else None
