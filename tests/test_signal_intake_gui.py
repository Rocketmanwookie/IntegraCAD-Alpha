"""Pure adapter checks for the guided Signal/I-O manager."""
import unittest

from freecad.IntegraCADAlpha.commands import signal_manager_rows


class SignalManagerRowsTests(unittest.TestCase):
    def test_guided_io_points_are_individual_rows_with_one_owner(self):
        record = {
            'id': 'assembly-1', 'kind': 'CI_Signal', 'label': 'Conveyor',
            'properties': {'intake': {
                'function': {'name': 'Feed conveyor'},
                'device': {'name': 'Drive group'},
                'signals': [
                    {'id': 'run', 'name': 'Run request', 'device_ref': 'VFD',
                     'plc_label': 'Q0.0', 'signal_class': 'DO', 'interface': 'sourcing',
                     'transport': 'local', 'review_status': 'proposed'},
                    {'id': 'fault', 'name': 'Fault status', 'device_ref': 'VFD',
                     'signal_class': 'DI', 'interface': 'dry_contact',
                     'transport': 'local', 'review_status': 'unreviewed'},
                ],
            }},
        }
        rows = signal_manager_rows([record])
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(owner is record for owner, _ in rows))
        self.assertEqual([values[2] for _, values in rows], ['Run request', 'Fault status'])
        self.assertEqual(rows[0][1][0:4], ['Feed conveyor', 'VFD', 'Run request', 'Q0.0'])

    def test_empty_guided_draft_and_legacy_record_remain_visible(self):
        draft = {'id': 'draft', 'label': 'Pump', 'properties': {
            'intake': {'function': {'name': 'Hydraulic pump'},
                       'device': {'name': 'Power unit'}, 'signals': []}}}
        legacy = {'id': 'legacy', 'label': 'Old sensor', 'properties': {
            'plc_label': 'I0.0', 'signal_class': 'DI', 'interface': 'PNP'}}
        rows = signal_manager_rows([draft, legacy])
        self.assertEqual(rows[0][1][2], 'No I/O Points entered')
        self.assertEqual(rows[0][1][7], 'draft')
        self.assertEqual(rows[1][1][2:7], ['Old sensor', 'I0.0', 'DI', 'PNP', 'legacy'])


if __name__ == '__main__':
    unittest.main()
