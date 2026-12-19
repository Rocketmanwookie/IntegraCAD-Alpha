"""Project discovery contract without a FreeCAD process."""
import unittest

from freecad.IntegraCADAlpha.project_intake_dialog import (
    BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES,
    EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS,
    VOLTAGE_CHOICES, project_defaults, validate_project_data,
)


class ProjectIntakeTests(unittest.TestCase):
    def test_new_project_preserves_explicit_assumptions_and_unknown_supply(self):
        data = project_defaults()
        self.assertTrue(data['grounding_assumed_adequate'])
        self.assertNotIn('conduit', data)
        self.assertIsNone(data['infeed_length_ft'])
        self.assertIsNone(data['upstream_breaker_a'])
        self.assertIsNone(data['amps'])
        self.assertIsNone(data['load_duty'])
        self.assertFalse(data['ul508a_enabled'])
        self.assertIsNone(data['standards_editions']['UL508A'])
        self.assertEqual(data['naming_profile'], 'IEC')
        self.assertEqual(data['verified_by'], '')
        self.assertEqual(validate_project_data(data), [])
        self.assertIn('Breaker to machine', DISTANCE_LABEL)
        self.assertIn('not a motor', DISTANCE_HELP)

    def test_voltage_breaker_and_edition_dropdowns_have_custom_path(self):
        self.assertTrue({24, 120, 208, 240, 480, 600} <= set(VOLTAGE_CHOICES))
        self.assertTrue({15, 20, 100, 200, 400} <= set(BREAKER_CHOICES))
        self.assertEqual(NFPA79_EDITIONS[0], '2024')
        self.assertIn('2021', NFPA79_EDITIONS)
        self.assertTrue(any('2025-06-26' in item for item in UL508A_EDITIONS))

    def test_equipment_quantities_group_controls_and_motors_without_remote_io(self):
        groups = {name: {key for key, _ in items} for name, items in EQUIPMENT_GROUPS}
        self.assertIn('Controls and operator devices', groups)
        self.assertIn('Motors and drives', groups)
        self.assertTrue({'vfd', 'servo', 'motor_starter'} <= groups['Motors and drives'])
        labels = {key for key, _ in EQUIPMENT_CHOICES}
        self.assertNotIn('remote_io', labels)
        self.assertEqual(project_defaults()['planned_equipment_counts'], {})
        self.assertNotIn('manufacturer', project_defaults())
        self.assertNotIn('article_number', project_defaults())
        data = project_defaults()
        data['planned_equipment_counts'] = {'vfd': 2, 'hmi': 1}
        self.assertEqual(validate_project_data(data), [])
        data['planned_equipment_counts']['vfd'] = 0
        self.assertTrue(any('vfd' in issue for issue in validate_project_data(data)))

    def test_protocols_and_design_flags_are_requests(self):
        self.assertTrue({'PROFINET', 'PROFIBUS DP', 'CAN bus'} <= set(PROTOCOL_CHOICES))
        data = project_defaults()
        self.assertEqual(data['communication_protocols'], [])
        self.assertFalse(data['safety_category_3_requested'])
        self.assertFalse(data['explosion_proof_requested'])
        self.assertFalse(data['harsh_environment_requested'])
        self.assertEqual(data['hazardous_location_classification'], '')
        data['communication_protocols'] = ['PROFINET', 'CAN bus']
        data['safety_category_3_requested'] = True
        self.assertEqual(validate_project_data(data), [])

    def test_verified_state_names_reviewer(self):
        data = project_defaults()
        data['engineering_review'] = 'verified'
        self.assertTrue(any('Verified by' in issue for issue in validate_project_data(data)))
        data['verified_by'] = 'E. Grant'
        self.assertEqual(validate_project_data(data), [])

    def test_optional_infeed_measurements_are_bounded_and_distinct(self):
        data = project_defaults()
        for value in ('bad', '-2', 'nan', 'inf'):
            data['infeed_length_ft'] = value
            self.assertTrue(any('Infeed length' in issue for issue in validate_project_data(data)))
        data['infeed_length_ft'] = 30
        data['upstream_breaker_a'] = 100
        data['amps'] = 42
        data['available_fault_current_ka'] = 10
        self.assertEqual(validate_project_data(data), [])
        data['spare_fraction'] = .1
        self.assertTrue(any('at least' in issue for issue in validate_project_data(data)))

    def test_clearing_legacy_distance_clears_both_units_in_dialog(self):
        import os
        from unittest.mock import patch
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        try:
            from PySide6 import QtCore, QtWidgets
        except ImportError:
            self.skipTest('PySide6 is unavailable; run scripts/run_qt_tests.py under FreeCAD')
        from freecad.IntegraCADAlpha import commands
        from freecad.IntegraCADAlpha.project_intake_dialog import edit_project
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        legacy = project_defaults()
        legacy['distance_m'] = 30.48
        observed = []

        def clear_and_save():
            dialog = QtWidgets.QApplication.activeModalWidget()
            self.assertIsNotNone(dialog)
            distance = next(widget for widget in dialog.findChildren(QtWidgets.QLineEdit)
                            if 'feet from breaker' in widget.placeholderText())
            observed.append(distance.text())
            distance.clear()
            buttons = dialog.findChildren(QtWidgets.QDialogButtonBox)[0]
            buttons.button(QtWidgets.QDialogButtonBox.Save).click()

        QtCore.QTimer.singleShot(0, clear_and_save)
        with patch.object(commands, 'qt', return_value=(QtWidgets, QtCore)):
            result = edit_project(legacy)
        self.assertEqual(observed, ['100.0'])
        self.assertIsNone(result['infeed_length_ft'])
        self.assertIsNone(result['distance_m'])

    def test_iec_naming_is_fixed(self):
        data = project_defaults()
        data['naming_profile'] = 'other'
        self.assertIn('Device naming must use IEC', validate_project_data(data))


if __name__ == '__main__':
    unittest.main()
