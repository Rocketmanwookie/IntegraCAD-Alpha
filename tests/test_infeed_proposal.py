"""Engineering guard tests for preliminary breaker-to-panel sizing."""
import json
from pathlib import Path
import tempfile
import unittest

from integracad.infeed_proposal import review_infeed, load_infeed_rules

SOURCE = {'document': 'Designer-approved infeed method rev A', 'locator': 'section 2'}


def project():
    return dict(upstream_breaker_a=20, amps=10, load_current_basis='expected_running_load',
                infeed_length_ft=100, voltage_v=120, electrical_type='AC', phases=1, load_duty='continuous',
                available_fault_current_ka=None)


def rule():
    return dict(profile='Test design basis rev A', source=SOURCE, material='copper',
                insulation='sourced insulation system', installation_method='reviewed raceway',
                termination_temperature_c=75, ambient_c=30, current_carrying_conductors=2,
                required_current_factor=1, breaker_ampacity_factor=1,
                correction_factors=[], voltage_drop_multiplier=2, max_drop_percent=3,
                condition_basis={'ambient_c': 30, 'current_carrying_conductors': 2,
                                 'termination_temperature_c': 75, 'source': SOURCE},
                ampacity_table=[
                    dict(size=18, size_unit='AWG', ampacity_a=10, resistance_ohm_km=10, source=SOURCE),
                    dict(size=12, size_unit='AWG', ampacity_a=30, resistance_ohm_km=2, source=SOURCE),
                ])


class InfeedProposalTests(unittest.TestCase):
    def test_no_rule_or_legacy_current_never_guesses_awg(self):
        self.assertIsNone(review_infeed(project())['selected_size'])
        data = project()
        data.pop('load_current_basis')
        result = review_infeed(data, rule())
        self.assertEqual(result['status'], 'blocked_missing_input')
        self.assertIsNone(result['selected_size'])
        self.assertTrue(any('legacy' in issue for issue in result['issues']))

    def test_sourced_rule_yields_preliminary_candidate_and_feet_conversion(self):
        result = review_infeed(project(), rule())
        self.assertEqual(result['status'], 'needs_engineering_decision')
        self.assertEqual(result['selected_size'], '12 AWG')
        self.assertAlmostEqual(result['length_m'], 30.48)
        self.assertEqual(result['required_ampacity_a'], 20)
        self.assertIn('Available fault current', result['design_constraints'][0])

    def test_missing_source_or_environment_review_blocks_candidate(self):
        invalid = rule()
        invalid['ampacity_table'][1].pop('source')
        self.assertIsNone(review_infeed(project(), invalid)['selected_size'])
        data = project()
        data['harsh_environment_requested'] = True
        self.assertIsNone(review_infeed(data, rule())['selected_size'])
        data['explosion_proof_requested'] = True
        self.assertTrue(any('classified-location' in issue for issue in review_infeed(data, rule())['issues']))
        data['hazardous_location_classification'] = 'Class I Division 2 Group D'
        self.assertIsNone(review_infeed(data, rule())['selected_size'])
        reviewed = rule()
        reviewed['hazardous_location_reviewed'] = True
        reviewed['hazardous_location_classification'] = data['hazardous_location_classification']
        reviewed['environment_reviewed'] = True
        self.assertEqual(review_infeed(data, reviewed)['status'], 'needs_engineering_decision')

    def test_protocol_and_safety_flags_are_review_constraints(self):
        data = project()
        data.update(communication_protocols=['PROFINET', 'CAN bus'],
                    safety_category_3_requested=True, explosion_proof_requested=True)
        constraints = review_infeed(data)['design_constraints']
        self.assertTrue(any('Category 3' in item for item in constraints))
        self.assertTrue(any('Hazardous' in item for item in constraints))
        self.assertTrue(any('CAN bus' in item for item in constraints))

    def test_load_over_breaker_and_bad_length_block(self):
        data = project()
        data['amps'] = 30
        self.assertIsNone(review_infeed(data, rule())['selected_size'])
        data = project()
        data['infeed_length_ft'] = float('nan')
        self.assertEqual(review_infeed(data, rule())['status'], 'blocked_missing_input')

    def test_conditions_need_matching_sourced_basis_and_large_awg_names_work(self):
        invalid = rule()
        invalid['ambient_c'] = 40
        self.assertIsNone(review_infeed(project(), invalid)['selected_size'])
        self.assertTrue(any('condition_basis' in issue for issue in review_infeed(project(), invalid)['issues']))
        invalid = rule()
        invalid.pop('condition_basis')
        self.assertIsNone(review_infeed(project(), invalid)['selected_size'])
        large = rule()
        large['ampacity_table'][1]['size'] = '1/0'
        self.assertEqual(review_infeed(project(), large)['selected_size'], '1/0 AWG')

    def test_custom_protocol_and_planned_counts_are_handed_off(self):
        data = project()
        data.update(communication_other='EtherCAT', planned_equipment_counts={'vfd': 3})
        constraints = review_infeed(data)['design_constraints']
        self.assertTrue(any('EtherCAT' in item for item in constraints))
        self.assertTrue(any('3 planned vfd' in item for item in constraints))

    def test_selected_json_rule_file_is_loaded_without_defaults(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'rule.json'
            path.write_text(json.dumps({'infeed': rule()}))
            self.assertEqual(load_infeed_rules(path)['profile'], 'Test design basis rev A')
            data = project()
            data['infeed_sizing_rule_path'] = str(path)
            self.assertEqual(review_infeed(data)['selected_size'], '12 AWG')
            path.write_text('{}')
            self.assertIsNone(review_infeed(data)['selected_size'])


if __name__ == '__main__':
    unittest.main()
