"""Stage 3 managed-load contract."""
import unittest

import integracad.engineering as engineering


class ManagedLoadsTests(unittest.TestCase):
    def test_power_review_compares_recorded_fla_to_the_entered_infeed_breaker(self):
        self.assertTrue(hasattr(engineering, 'infeed_power_review'))
        project = {'electrical_type': 'AC', 'voltage_v': 480, 'phases': 3,
                   'upstream_breaker_a': 100}
        records = [
            {'id': 'm1', 'kind': 'CI_Circuit', 'properties': {'current_a': 42, 'quantity': 1,
                'voltage_v': 480, 'phases': 3, 'electrical_type': 'AC', 'source': 'nameplate'}},
            {'id': 'm2', 'kind': 'CI_Circuit', 'properties': {'current_a': 18, 'quantity': 1,
                'voltage_v': 480, 'phases': 3, 'electrical_type': 'AC', 'source': 'nameplate'}},
        ]
        report = engineering.infeed_power_review(records, project)
        self.assertEqual(report['recorded_fla_a'], 60)
        self.assertEqual(report['utilization_pct'], 60)
        self.assertEqual(report['status'], engineering.PROPOSED)

    def test_manual_motor_load_is_ready_with_required_power_facts(self):
        self.assertTrue(hasattr(engineering, 'managed_load_defaults'))
        self.assertTrue(hasattr(engineering, 'validate_managed_load'))
        load = engineering.managed_load_defaults()
        load.update(tag='M1 Conveyor', load_type='motor', drive_method='vfd',
                    data_source='manual', voltage_v=480, phases=3, fla=4.2)
        self.assertEqual(engineering.validate_managed_load(load)['status'], 'ready')

    def test_datasheet_load_requires_a_selected_file_and_managed_loads_exclude_io(self):
        load = engineering.managed_load_defaults()
        load.update(tag='YV1', load_type='solenoid', drive_method='contactor', data_source='datasheet')
        self.assertEqual(engineering.validate_managed_load(load)['status'], 'draft')
        self.assertTrue(any('datasheet' in item.lower() for item in engineering.validate_managed_load(load)['issues']))
        self.assertNotIn('io_type', engineering.managed_load_defaults())


if __name__ == '__main__':
    unittest.main()
