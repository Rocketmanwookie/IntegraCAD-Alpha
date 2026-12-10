import copy, json, traceback
from PySide import QtCore, QtWidgets as W
OUT = '/home/egrantjr/Work/IntegraCAD-Alpha/docs/evidence/2026-12-09-actual-io-visible-window/'  # results.json and gui_*.png are written here
results = {'runtime': None, 'scenarios': {}}
try:
    import FreeCAD
    results['runtime'] = 'FreeCAD ' + '.'.join(FreeCAD.Version()[:3]) + ' R' + FreeCAD.Version()[3]
    import sys, freecad
    ROOT = '/home/egrantjr/Work/IntegraCAD-Alpha'
    if ROOT not in sys.path: sys.path.insert(0, ROOT)
    if ROOT + '/freecad' not in freecad.__path__: freecad.__path__.append(ROOT + '/freecad')
    from freecad.IntegraCADAlpha import actual_io_dialog as aid
    warnings = []
    W.QMessageBox.warning = staticmethod(lambda *a, **k: warnings.append(str(a[2:]) if len(a) > 2 else ''))

    def wait(ms):
        loop = QtCore.QEventLoop(); QtCore.QTimer.singleShot(ms, loop.quit); loop.exec_()

    def button(dialog, text):
        return next(b for b in dialog.findChildren(W.QPushButton) if b.text() == text)

    def fields(dialog):
        form = dialog.findChild(W.QGroupBox).layout()
        return [form.itemAt(i, W.QFormLayout.FieldRole).widget() for i in range(9)]

    def shot(dialog, name):
        dialog.grab().save(OUT + 'gui_' + name + '.png')

    def drive(name, existing, steps):
        """Open the real dialog, run steps(dialog) from a timer, return (result, notes)."""
        notes = {}
        def start():
            wait(1500)
            dialog = W.QApplication.activeModalWidget()
            notes['dialog_title'] = dialog.windowTitle(); notes['visible'] = dialog.isVisible()
            shot(dialog, name + '_1_open')
            try:
                steps(dialog, notes)
            except Exception:
                notes['error'] = traceback.format_exc()
                dialog.reject()
        QtCore.QTimer.singleShot(0, start)
        result = aid.edit_intake(existing)
        return result, notes

    def fill(dialog, name, kind, interface):
        button(dialog, 'Add I/O Point').click(); wait(800)
        f = fields(dialog)
        f[0].setText(name); wait(500)
        f[2].setCurrentText(kind); wait(500)
        f[3].setCurrentText(interface); wait(500)

    # A: create a new Actual I/O point and save
    def a(dialog, notes):
        fill(dialog, 'Start', 'DI', 'Dry contact')
        dialog.findChild(W.QCheckBox).setChecked(True); wait(500)
        shot(dialog, 'A_create_2_filled')
        dialog.findChild(W.QDialogButtonBox).button(W.QDialogButtonBox.Save).click()
    A, nA = drive('A', None, a)
    results['scenarios']['A_create'] = {'saved': A is not None, 'signals': [s.get('name') for s in (A or {}).get('signals', [])],
        'scope_confirmed': (A or {}).get('io_scope_confirmed'), 'notes': nA}

    # B: reopen the saved record, edit the name, save; id must be preserved
    original_B = copy.deepcopy(A)
    def b(dialog, notes):
        dialog.findChild(W.QListWidget).setCurrentRow(0); wait(800)
        f = fields(dialog); f[0].setText('Start edited'); wait(800)
        shot(dialog, 'B_edit_2_renamed')
        dialog.findChild(W.QDialogButtonBox).button(W.QDialogButtonBox.Save).click()
    B, nB = drive('B', A, b)
    results['scenarios']['B_edit'] = {'saved': B is not None, 'signals': [s.get('name') for s in (B or {}).get('signals', [])],
        'id_preserved': bool(A and B and A['signals'][0].get('id') == B['signals'][0].get('id')),
        'input_unmodified': A == original_B, 'notes': nB}

    # C: edit then Cancel; result must be None and the input record untouched
    before_C = copy.deepcopy(B)
    def c(dialog, notes):
        dialog.findChild(W.QListWidget).setCurrentRow(0); wait(800)
        f = fields(dialog); f[0].setText('SHOULD NOT SAVE'); wait(800)
        shot(dialog, 'C_cancel_2_edited')
        dialog.findChild(W.QDialogButtonBox).button(W.QDialogButtonBox.Cancel).click()
    C, nC = drive('C', B, c)
    results['scenarios']['C_cancel'] = {'returned_none': C is None, 'input_unmodified': B == before_C, 'notes': nC}

    # D: legacy-format record; open, rename the row, save; legacy data must be retained
    row = copy.deepcopy(A['signals'][0]); row['custom'] = 'keep'
    legacy = {'schema_version': 1, 'function': {'name': 'Line'}, 'device': {'name': 'Motor'},
              'review_status': 'verified', 'extra_provenance': 'keep', 'io_scope_confirmed': True, 'signals': [row]}
    before_D = copy.deepcopy(legacy); warnings.clear()
    def d(dialog, notes):
        dialog.findChild(W.QListWidget).setCurrentRow(0); wait(800)
        shot(dialog, 'D_legacy_2_loaded')
        f = fields(dialog); f[0].setText('Run'); wait(600)
        dialog.findChild(W.QCheckBox).setChecked(True); wait(500)
        shot(dialog, 'D_legacy_3_renamed')
        dialog.findChild(W.QDialogButtonBox).button(W.QDialogButtonBox.Save).click()
        wait(500)
        if dialog.isVisible():
            notes['stayed_open_after_save'] = True; shot(dialog, 'D_legacy_4_after_save'); dialog.reject()
    D, nD = drive('D', legacy, d)
    keep = (D or {}).get('legacy_function_device', {})
    results['scenarios']['D_legacy'] = {'saved': D is not None, 'input_unmodified': legacy == before_D,
        'legacy_function_kept': keep.get('function', {}).get('name') == 'Line',
        'legacy_extra_provenance_kept': keep.get('extra_provenance') == 'keep',
        'review_status_kept': (D or {}).get('review_status') == 'verified',
        'custom_row_data_kept': ((D or {}).get('signals') or [{}])[0].get('custom') == 'keep',
        'validation_warnings': list(warnings), 'notes': nD}
except Exception:
    results['fatal'] = traceback.format_exc()
json.dump(results, open(OUT + 'results.json', 'w'), indent=2, default=str)
