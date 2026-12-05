"""Regression coverage for Actual I/O drafts and their persisted labels."""
import copy
import os
import sys
import tempfile
import types
import unittest
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

from freecad.IntegraCADAlpha import actual_io_dialog, commands

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
try:
    from PySide6 import QtCore, QtWidgets
except ImportError:
    QtCore = QtWidgets = None


class ActualIODraftTests(unittest.TestCase):
    def test_channel_edits_and_removal_are_isolated_from_the_original(self):
        original = {'schema_version': 2, 'signals': [
            {'id': 'one', 'name': 'Start', 'signal_class': 'DI'},
            {'id': 'two', 'name': 'Stop', 'signal_class': 'DI'},
        ], 'io_scope_confirmed': False}
        before = copy.deepcopy(original)
        self.assertTrue(hasattr(actual_io_dialog, 'ActualIODraft'))
        draft = actual_io_dialog.ActualIODraft(original)
        draft.update(0, {'name': 'Run'})
        draft.update(1, {'name': 'Halt'})
        draft.remove(0)
        self.assertEqual([row['name'] for row in draft.payload['signals']], ['Halt'])
        self.assertEqual(original, before)

    def test_legacy_intake_retains_function_and_unknown_channel_data(self):
        original = {'schema_version': 1, 'function': {'name': 'Line'},
                    'device': {'name': 'Motor'}, 'review_status': 'verified',
                    'extra_provenance': 'keep', 'signals': [
                        {'id': 'one', 'name': 'Start', 'custom': 'keep'}]}
        self.assertTrue(hasattr(actual_io_dialog, 'ActualIODraft'))
        draft = actual_io_dialog.ActualIODraft(original)
        draft.update(0, {'name': 'Run'})
        self.assertEqual(draft.payload['legacy_function_device']['function']['name'], 'Line')
        self.assertEqual(draft.payload['legacy_function_device']['extra_provenance'], 'keep')
        self.assertEqual(draft.payload['review_status'], 'verified')
        self.assertEqual(draft.payload['signals'][0]['custom'], 'keep')
        self.assertEqual(original['signals'][0]['name'], 'Start')

    def test_updated_record_uses_current_intake_label_and_preserves_properties(self):
        record = {'label': 'Old', 'properties': {'intake': {}, 'other': 4}}
        intake = {'schema_version': 2, 'signals': [{'name': 'Run request'}]}
        self.assertTrue(hasattr(commands, 'actual_io_update'))
        label, properties = commands.actual_io_update(record, intake)
        self.assertEqual(label, 'Run request')
        self.assertEqual(properties, {'intake': intake, 'other': 4})
        self.assertEqual(record['properties']['intake'], {})


@unittest.skipIf(QtWidgets is None, 'PySide6 is unavailable')
class ManagerTests(unittest.TestCase):
    def test_switching_io_type_does_not_offer_incompatible_interface(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        observed = []

        def interact():
            dialog = app.activeModalWidget()
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Add channel').click()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            io_type = form.itemAt(2, QtWidgets.QFormLayout.FieldRole).widget()
            interface = form.itemAt(3, QtWidgets.QFormLayout.FieldRole).widget()
            io_type.setCurrentText('DI')
            interface.setCurrentText('Dry contact')
            io_type.setCurrentText('DO')
            observed.extend(interface.itemText(i) for i in range(interface.count()))
            dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)):
            QtCore.QTimer.singleShot(0, interact)
            actual_io_dialog.edit_intake()
        self.assertNotIn('Dry contact', observed)

    def test_new_channel_can_be_saved_with_default_device(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])

        def interact():
            dialog = app.activeModalWidget()
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Add channel').click()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            def field(index):
                return form.itemAt(index, QtWidgets.QFormLayout.FieldRole).widget()
            field(0).setText('Start')
            field(2).setCurrentText('DI')
            field(3).setCurrentText('Dry contact')
            dialog.findChild(QtWidgets.QCheckBox).setChecked(True)
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake()
        self.assertIsNotNone(result)
        self.assertEqual(result['signals'][0]['name'], 'Start')

    def test_saving_untouched_network_channel_preserves_its_data(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        channel = {'id': 'net', 'name': 'Drive data', 'device_type': 'Custom',
                   'signal_class': 'unknown', 'transport': 'network',
                   'network': {'protocol': 'PROFINET'}, 'measurement': {},
                   'interface': 'unknown', 'direction': 'none'}
        existing = {'schema_version': 2, 'signals': [channel], 'io_scope_confirmed': True}
        original = copy.deepcopy(channel)

        def save():
            dialog = app.activeModalWidget()
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, save)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNotNone(result)
        self.assertEqual(result['signals'][0], original)

    def test_changing_analog_point_to_digital_preserves_unrepresented_measurement(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        channel = {'id': 'analog', 'name': 'Pressure', 'device_type': 'Pressure transmitter',
                   'signal_class': 'AI', 'interface': 'current_loop', 'direction': 'input',
                   'transport': 'local', 'wire_count': 2,
                   'measurement': {'electrical_range': '4-20 mA', 'calibration': 'keep'},
                   'supply': {'voltage_v': 24}, 'network': {}}
        existing = {'schema_version': 2, 'signals': [channel], 'io_scope_confirmed': True}

        def interact():
            dialog = app.activeModalWidget()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            def field(index):
                return form.itemAt(index, QtWidgets.QFormLayout.FieldRole).widget()
            field(0).setText('Pressure switch')
            field(2).setCurrentText('DI')
            field(3).setCurrentText('Dry contact')
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNotNone(result)
        self.assertEqual(result['signals'][0]['signal_class'], 'DI')
        self.assertEqual(result['signals'][0]['measurement'], channel['measurement'])
        self.assertEqual(result['signals'][0]['supply'], channel['supply'])

    def test_channel_switch_remove_and_cancel_preserve_original(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'one', 'name': 'Start', 'device_type': 'Pushbutton', 'signal_class': 'DI',
             'interface': 'dry_contact', 'measurement': {}},
            {'id': 'two', 'name': 'Stop', 'device_type': 'Pushbutton', 'signal_class': 'DI',
             'interface': 'dry_contact', 'measurement': {}},
        ], 'io_scope_confirmed': False}
        original = copy.deepcopy(existing)
        observed = []

        def interact():
            dialog = app.activeModalWidget()
            listing = dialog.findChild(QtWidgets.QListWidget)
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            name = form.itemAt(0, QtWidgets.QFormLayout.FieldRole).widget()
            listing.setCurrentRow(0)
            name.setText('Run')
            listing.setCurrentRow(1)
            observed.append(name.text())
            listing.setCurrentRow(0)
            observed.append(name.text())
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Remove selected').click()
            observed.append((listing.currentRow(), name.text()))
            dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNone(result)
        self.assertEqual(observed, ['Stop', 'Run', (0, 'Stop')])
        self.assertEqual(existing, original)

    def test_general_edit_saves_or_cancels_the_same_actual_io_record(self):
        from integracad.project import ProjectStore
        with tempfile.TemporaryDirectory() as temp:
            with ProjectStore(Path(temp) / 'project.sqlite') as db:
                original = {'schema_version': 2, 'signals': [{'name': 'Start'}]}
                record = db.create('CI_Signal', 'Start', {'intake': original, 'other': 4})

                @contextmanager
                def transaction(_doc, _title):
                    yield db

                changed = {'schema_version': 2, 'signals': [{'name': 'Run'}]}
                with patch.object(commands, 'choose_record', return_value=record), \
                     patch.object(commands, 'document', return_value=object()), \
                     patch('freecad.IntegraCADAlpha.lifecycle.transaction', transaction), \
                     patch('freecad.IntegraCADAlpha.objects.bind'), \
                     patch.object(actual_io_dialog, 'edit_intake', side_effect=[changed, None]):
                    commands.edit_record()
                    updated = db.list('CI_Signal')[0]
                    self.assertEqual(updated['label'], 'Run')
                    self.assertEqual(updated['properties']['other'], 4)
                    commands.edit_record()
                    self.assertEqual(db.list('CI_Signal')[0], updated)

    def test_reopening_and_editing_reuses_dock_and_refreshes_rows(self):
        from integracad.project import ProjectStore
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        main = QtWidgets.QMainWindow()
        gui = types.SimpleNamespace(getMainWindow=lambda: main)
        with tempfile.TemporaryDirectory() as temp:
            with ProjectStore(Path(temp) / 'project.sqlite') as db:
                intake = {'schema_version': 2, 'signals': [{'name': 'Start'}]}
                db.create('CI_Signal', 'Start', {'intake': intake})

                @contextmanager
                def transaction(_doc, _title):
                    yield db

                changed = {'schema_version': 2, 'signals': [{'name': 'Run'}]}
                with patch.dict(sys.modules, {'FreeCADGui': gui}), \
                     patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
                     patch.object(commands, 'store', return_value=db), \
                     patch.object(commands, 'document', return_value=object()), \
                     patch('freecad.IntegraCADAlpha.lifecycle.transaction', transaction), \
                     patch('freecad.IntegraCADAlpha.objects.bind'), \
                     patch.object(actual_io_dialog, 'edit_intake', side_effect=[changed, None]):
                    commands.manager()
                    dock = main.findChild(QtWidgets.QDockWidget, 'IntegraCADIOManager')
                    table = dock.widget()
                    commands.manager()
                    self.assertEqual(len(main.findChildren(QtWidgets.QDockWidget, 'IntegraCADIOManager')), 1)
                    table.cellDoubleClicked.emit(0, 0)
                    self.assertEqual(table.item(0, 2).text(), 'Run')
                    self.assertEqual(db.list('CI_Signal')[0]['label'], 'Run')
                    table.cellDoubleClicked.emit(0, 0)
                    self.assertEqual(table.item(0, 2).text(), 'Run')
                    self.assertEqual(len(main.findChildren(QtWidgets.QDockWidget, 'IntegraCADIOManager')), 1)
        main.close()


if __name__ == '__main__':
    unittest.main()
