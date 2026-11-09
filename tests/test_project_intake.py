"""Project discovery contract without a FreeCAD process."""
import unittest

from freecad.IntegraCADAlpha.project_intake_dialog import (
    DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES,
    project_defaults, validate_project_data,
)


class ProjectIntakeTests(unittest.TestCase):
    def test_new_project_assumptions_are_explicit_and_no_conduit_is_required(self):
        data = project_defaults()
        self.assertTrue(data['grounding_assumed_adequate'])
        self.assertNotIn('conduit', data)
        self.assertIsNone(data['distance_m'])
        self.assertFalse(data['ul508a_enabled'])
        self.assertIsNone(data['standards_editions']['UL508A'])
        self.assertEqual(data['verified_by'], '')
        self.assertEqual(validate_project_data(data), [])
        self.assertIn('facility supply', DISTANCE_LABEL.lower())
        self.assertIn('not a motor', DISTANCE_HELP)

    def test_equipment_prompts_are_optional_and_not_product_selections(self):
        data = project_defaults()
        labels = {key for key, _ in EQUIPMENT_CHOICES}
        self.assertTrue({'vfd', 'servo', 'conveyor', 'hydraulic', 'instrumentation', 'safety'} <= labels)
        self.assertEqual(data['planned_equipment'], [])
        self.assertNotIn('manufacturer', data)
        self.assertNotIn('article_number', data)

    def test_verified_state_names_reviewer(self):
        data = project_defaults()
        data['engineering_review'] = 'verified'
        self.assertTrue(any('Verified by' in issue for issue in validate_project_data(data)))
        data['verified_by'] = 'E. Grant'
        self.assertEqual(validate_project_data(data), [])

    def test_optional_infeed_measurements_are_bounded(self):
        data = project_defaults()
        for value in ('bad', '-2', 'nan', 'inf'):
            data['distance_m'] = value
            self.assertTrue(any('Infeed distance' in issue for issue in validate_project_data(data)))
        data['distance_m'] = 30
        self.assertEqual(validate_project_data(data), [])
        data['spare_fraction'] = .1
        self.assertTrue(any('at least' in issue for issue in validate_project_data(data)))


if __name__ == '__main__':
    unittest.main()
