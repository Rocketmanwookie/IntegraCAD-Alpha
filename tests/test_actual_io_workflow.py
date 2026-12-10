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
    print('NOTICE: PySide6 is unavailable, so the Actual I/O and project-intake dialog tests '
          'are SKIPPED and this run does not cover them. Run them with '
          'scripts/run_qt_tests.py under FreeCAD (see docs/QUICK_START.md).', file=sys.stderr)


class ActualIODraftTests(unittest.TestCase):
    @staticmethod
    def _fields(**changes):
        base = dict(name='Status', device_type='VFD status/control', io_type='Network', interface='Select',
                    wire_count=0, other_io_type='', station_id='', network_protocol='PROFINET',
                    network_interface='Status word')
        base.update(changes)
        return actual_io_dialog._EditorFields(**base)

    def test_saving_an_unchanged_network_data_point_keeps_its_class_and_direction(self):
        for direction in ('input', 'output', 'bidirectional', 'none'):
            with self.subTest(direction=direction):
                row = {'id': 'n1', 'name': 'Status', 'device_type': 'VFD status/control',
                       'signal_class': 'unknown', 'direction': direction, 'transport': 'network',
                       'interface': 'unknown', 'network': {'protocol': 'PROFINET', 'interface': 'Status word'}}
                draft = actual_io_dialog.ActualIODraft({'schema_version': 2, 'signals': [row]})
                fields = self._fields()
                draft.apply_fields(0, fields, fields)
                saved = draft.payload['signals'][0]
                self.assertEqual((saved['signal_class'], saved['direction']), ('unknown', direction))

    def test_network_data_point_without_stored_classification_uses_unknown_defaults(self):
        row = {'id': 'n1', 'name': 'Status', 'transport': 'network',
               'network': {'protocol': 'PROFINET', 'interface': 'Status word'}}
        draft = actual_io_dialog.ActualIODraft({'schema_version': 2, 'signals': [row]})
        fields = self._fields()
        draft.apply_fields(0, fields, fields)
        saved = draft.payload['signals'][0]
        self.assertEqual((saved['signal_class'], saved['direction']), ('unknown', 'none'))

    def test_switching_to_network_and_back_keeps_the_device_identity(self):
        row = {'id': 'p1', 'name': 'Start', 'device_type': 'Pushbutton', 'device_ref': 'Pushbutton-7',
               'signal_class': 'DI', 'direction': 'input', 'transport': 'local', 'interface': 'dry_contact'}
        draft = actual_io_dialog.ActualIODraft({'schema_version': 2, 'signals': [row]})
        physical = self._fields(name='Start', device_type='Pushbutton', io_type='DI', interface='Dry contact',
                                network_protocol='', network_interface='')
        network = physical._replace(io_type='Network', network_protocol='PROFINET', network_interface='Status word')
        draft.apply_fields(0, network, physical)
        saved = draft.payload['signals'][0]
        self.assertEqual((saved['device_type'], saved['device_ref'], saved['transport']),
                         ('', 'Pushbutton-7', 'network'))
        draft.apply_fields(0, physical, network)
        saved = draft.payload['signals'][0]
        self.assertEqual((saved['device_type'], saved['device_ref'], saved['transport']),
                         ('Pushbutton', 'Pushbutton-7', 'local'))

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


@unittest.skipIf(QtWidgets is None, 'PySide6 is unavailable; run scripts/run_qt_tests.py under FreeCAD')
class ManagerTests(unittest.TestCase):
    def test_point_switched_to_network_data_point_and_back_through_the_dialog_keeps_its_device(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'io_scope_confirmed': True, 'signals': [
            {'id': 'p1', 'name': 'Start', 'device_type': 'Pushbutton', 'device_ref': 'Pushbutton-7',
             'signal_class': 'DI', 'direction': 'input', 'transport': 'local', 'interface': 'dry_contact',
             'network': {}, 'measurement': {}, 'supply': {}}]}

        def edit(payload, change):
            def interact():
                dialog = app.activeModalWidget()
                dialog.findChild(QtWidgets.QListWidget).setCurrentRow(0)
                form = dialog.findChild(QtWidgets.QGroupBox).layout()
                change([form.itemAt(i, QtWidgets.QFormLayout.FieldRole).widget() for i in range(9)])
                dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
                if dialog.isVisible():
                    dialog.reject()
            with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
                 patch.object(QtWidgets.QMessageBox, 'warning'):
                QtCore.QTimer.singleShot(0, interact)
                return actual_io_dialog.edit_intake(copy.deepcopy(payload))

        def to_network(f):
            f[2].setCurrentText('Network')
            f[7].setText('PROFINET')
            f[8].setText('Status word')

        def to_physical(f):
            f[2].setCurrentText('DI')
            f[3].setCurrentText('Dry contact')

        as_network = edit(existing, to_network)
        self.assertIsNotNone(as_network)
        self.assertEqual(as_network['signals'][0]['device_ref'], 'Pushbutton-7')
        back = edit(as_network, to_physical)
        self.assertIsNotNone(back)
        row = back['signals'][0]
        self.assertEqual((row['device_type'], row['device_ref'], row['transport']),
                         ('Pushbutton', 'Pushbutton-7', 'local'))
        self.assertNotIn('prior_device_type', row)
        from integracad.intake import validate_intake
        self.assertEqual(validate_intake(as_network)['status'], 'ready_for_hardware')
        self.assertEqual(validate_intake(back)['status'], 'ready_for_hardware')

    def test_opening_and_saving_an_unchanged_network_data_point_through_the_dialog_keeps_its_direction(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'io_scope_confirmed': True, 'signals': [
            {'id': 'n1', 'name': 'Status', 'device_type': 'VFD status/control', 'signal_class': 'unknown',
             'direction': 'input', 'transport': 'network', 'interface': 'unknown',
             'network': {'protocol': 'PROFINET', 'interface': 'Status word'}}]}

        def interact():
            dialog = app.activeModalWidget()
            dialog.findChild(QtWidgets.QListWidget).setCurrentRow(0)
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(copy.deepcopy(existing))
        self.assertIsNotNone(result)
        self.assertEqual((result['signals'][0]['signal_class'], result['signals'][0]['direction']),
                         ('unknown', 'input'))

    def test_switching_io_type_does_not_offer_incompatible_interface(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        observed = []

        def interact():
            dialog = app.activeModalWidget()
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Add I/O Point').click()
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
                 if button.text() == 'Add I/O Point').click()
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

    def test_network_data_point_can_be_added_edited_saved_and_counted_separately(self):
        from integracad.intake import validate_intake
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'remote', 'name': 'Remote prox', 'device_type': 'Proximity sensor',
             'signal_class': 'DI', 'interface': 'pnp', 'direction': 'input', 'transport': 'remote',
             'station_id': 'R1', 'wire_count': 3, 'measurement': {},
             'supply': {'voltage_v': 24}, 'network': {}}],
            'io_scope_confirmed': True}

        def interact():
            dialog = app.activeModalWidget()
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Add I/O Point').click()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            def field(index):
                return form.itemAt(index, QtWidgets.QFormLayout.FieldRole).widget()
            field(0).setText('Drive speed reference')
            field(2).setCurrentText('Network')
            field(7).setText('PROFINET')
            field(8).setText('Drive device / speed setpoint')
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertEqual([row['transport'] for row in result['signals']], ['remote', 'network'])
        self.assertEqual(result['signals'][1]['network'], {
            'protocol': 'PROFINET', 'interface': 'Drive device / speed setpoint'})
        self.assertEqual(result['signals'][1]['device_type'], '')
        report = validate_intake(result)
        self.assertEqual(report['channel_counts'], {'R1:DI:PNP': 1})
        self.assertEqual(report['status'], 'ready_for_hardware')

    def test_network_data_point_without_physical_device_type_persists_from_both_edit_entry_points(self):
        from integracad.intake import validate_intake
        from integracad.project import ProjectStore
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        main = QtWidgets.QMainWindow()
        gui = types.SimpleNamespace(getMainWindow=lambda: main)

        @contextmanager
        def interact_dialog():
            def interact():
                dialog = app.activeModalWidget()
                form = dialog.findChild(QtWidgets.QGroupBox).layout()
                form.itemAt(0, QtWidgets.QFormLayout.FieldRole).widget().setText('Drive status')
                form.itemAt(2, QtWidgets.QFormLayout.FieldRole).widget().setCurrentText('Network')
                form.itemAt(7, QtWidgets.QFormLayout.FieldRole).widget().setText('PROFINET')
                form.itemAt(8, QtWidgets.QFormLayout.FieldRole).widget().setText('Status word')
                dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
                if dialog.isVisible():
                    dialog.reject()
            QtCore.QTimer.singleShot(0, interact)
            with patch.object(QtWidgets.QMessageBox, 'warning'):
                yield

        network = {'id': 'drive-status', 'name': 'Drive status', 'device_type': '',
                   'signal_class': 'unknown', 'direction': 'none', 'transport': 'network',
                   'interface': 'unknown', 'network': {}, 'measurement': {}, 'supply': {}}
        intake = {'schema_version': 2, 'signals': [network], 'io_scope_confirmed': True}

        with tempfile.TemporaryDirectory() as temp:
            with ProjectStore(Path(temp) / 'project.sqlite') as db:
                record = db.create('CI_Signal', 'Drive status', {'intake': intake, 'other': 4})

                @contextmanager
                def transaction(_doc, _title):
                    yield db

                with patch.object(commands, 'choose_record', return_value=record), \
                     patch.object(commands, 'document', return_value=object()), \
                     patch('freecad.IntegraCADAlpha.lifecycle.transaction', transaction), \
                     patch('freecad.IntegraCADAlpha.objects.bind'), \
                     patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
                     patch.dict(sys.modules, {'FreeCADGui': gui}):
                    with interact_dialog():
                        commands.edit_record()
                    saved = db.list('CI_Signal')[0]
                    self.assertEqual(saved['properties']['intake']['signals'][0]['device_type'], '')
                    self.assertEqual(saved['properties']['intake']['signals'][0]['network'],
                                     {'protocol': 'PROFINET', 'interface': 'Status word'})
                    self.assertEqual(saved['properties']['other'], 4)

                    with patch.object(commands, 'store', return_value=db):
                        commands.manager()
                        dock = main.findChild(QtWidgets.QDockWidget, 'IntegraCADIOManager')
                        with interact_dialog():
                            dock.widget().cellDoubleClicked.emit(0, 0)
                        saved = db.list('CI_Signal')[0]
                        self.assertEqual(saved['properties']['intake']['signals'][0]['network'],
                                         {'protocol': 'PROFINET', 'interface': 'Status word'})
                        self.assertEqual(validate_intake(saved['properties']['intake'])['channel_counts'], {})
        main.close()

    def test_network_edit_is_cancelled_without_changing_stored_payload(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'network', 'name': 'Drive status', 'device_type': 'VFD status/control',
             'signal_class': 'unknown', 'direction': 'none', 'transport': 'network',
             'interface': 'unknown', 'network': {'protocol': 'PROFINET', 'interface': 'Status word'}}],
            'io_scope_confirmed': True}
        original = copy.deepcopy(existing)

        def interact():
            dialog = app.activeModalWidget()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            form.itemAt(7, QtWidgets.QFormLayout.FieldRole).widget().setText('Modbus TCP')
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Cancel).click()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNone(result)
        self.assertEqual(existing, original)

    def test_name_and_device_edits_preserve_other_physical_and_network_data(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'physical', 'name': 'Start', 'device_type': 'Pushbutton', 'device_ref': 'Pushbutton',
             'signal_class': 'DI', 'direction': 'input', 'transport': 'local', 'interface': 'dry_contact',
             'measurement': {}, 'supply': {}, 'custom': 'keep'},
            {'id': 'network', 'name': 'Drive status', 'device_type': '', 'device_ref': '',
             'signal_class': 'unknown', 'direction': 'none', 'transport': 'network', 'interface': 'unknown',
             'network': {'protocol': 'PROFINET', 'interface': 'Status word'}, 'custom': 'also keep'}],
            'io_scope_confirmed': True}

        def interact():
            dialog = app.activeModalWidget()
            listing = dialog.findChild(QtWidgets.QListWidget)
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            def field(index):
                return form.itemAt(index, QtWidgets.QFormLayout.FieldRole).widget()
            listing.setCurrentRow(0)
            field(0).setText('Run request')
            field(1).setCurrentText('Selector switch')
            listing.setCurrentRow(1)
            field(0).setText('Drive ready')
            field(7).setText('Modbus TCP')
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNotNone(result)
        physical, network = result['signals']
        self.assertEqual((physical['name'], physical['device_type'], physical['device_ref']),
                         ('Run request', 'Selector switch', 'Selector switch'))
        self.assertEqual(physical['custom'], 'keep')
        self.assertEqual(network['name'], 'Drive ready')
        self.assertEqual(network['network'], {'protocol': 'Modbus TCP', 'interface': 'Status word'})
        self.assertEqual(network['custom'], 'also keep')

    def test_network_point_edit_selection_and_removal_preserve_remote_physical_point(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'network', 'name': 'Drive status', 'device_type': 'VFD status/control',
             'signal_class': 'unknown', 'direction': 'none', 'transport': 'network',
             'interface': 'unknown', 'network': {'protocol': 'PROFINET', 'interface': 'Status word'}},
            {'id': 'remote', 'name': 'Remote prox', 'device_type': 'Proximity sensor',
             'signal_class': 'DI', 'direction': 'input', 'transport': 'remote', 'station_id': 'R1',
             'interface': 'pnp', 'wire_count': 3, 'supply': {'voltage_v': 24}, 'measurement': {}}],
            'io_scope_confirmed': True}
        observed = []

        def interact():
            dialog = app.activeModalWidget()
            listing = dialog.findChild(QtWidgets.QListWidget)
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            network_interface = form.itemAt(8, QtWidgets.QFormLayout.FieldRole).widget()
            listing.setCurrentRow(0)
            network_interface.setText('Status word 1')
            listing.setCurrentRow(1)
            listing.setCurrentRow(0)
            observed.append(network_interface.text())
            next(button for button in dialog.findChildren(QtWidgets.QPushButton)
                 if button.text() == 'Remove selected').click()
            observed.append((listing.currentRow(), form.itemAt(0, QtWidgets.QFormLayout.FieldRole).widget().text()))
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNotNone(result)
        self.assertEqual([row['id'] for row in result['signals']], ['remote'])
        self.assertEqual(result['signals'][0]['transport'], 'remote')
        self.assertEqual(result['signals'][0]['station_id'], 'R1')
        self.assertEqual(observed, ['Status word 1', (0, 'Remote prox')])

    def test_changing_remote_physical_channel_class_preserves_its_station(self):
        from integracad.intake import validate_intake
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        existing = {'schema_version': 2, 'signals': [
            {'id': 'remote', 'name': 'Remote output', 'device_type': 'Solenoid valve',
             'signal_class': 'DI', 'direction': 'input', 'transport': 'remote', 'station_id': 'R2',
             'interface': 'pnp', 'wire_count': 3, 'supply': {'voltage_v': 24}, 'measurement': {}}],
            'io_scope_confirmed': True}

        def interact():
            dialog = app.activeModalWidget()
            form = dialog.findChild(QtWidgets.QGroupBox).layout()
            form.itemAt(2, QtWidgets.QFormLayout.FieldRole).widget().setCurrentText('DO')
            form.itemAt(3, QtWidgets.QFormLayout.FieldRole).widget().setCurrentText('Relay')
            dialog.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.Save).click()
            if dialog.isVisible():
                dialog.reject()

        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)), \
             patch.object(QtWidgets.QMessageBox, 'warning'):
            QtCore.QTimer.singleShot(0, interact)
            result = actual_io_dialog.edit_intake(existing)
        self.assertIsNotNone(result)
        self.assertEqual(result['signals'][0]['transport'], 'remote')
        self.assertEqual(result['signals'][0]['station_id'], 'R2')
        self.assertEqual(validate_intake(result)['channel_counts'], {'R2:DO:relay': 1})

    def test_saving_untouched_network_channel_preserves_its_data(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        channel = {'id': 'net', 'name': 'Drive data', 'device_type': 'Custom',
                   'signal_class': 'unknown', 'transport': 'network',
                   'network': {'protocol': 'PROFINET', 'interface': 'Drive status word'}, 'measurement': {},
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
