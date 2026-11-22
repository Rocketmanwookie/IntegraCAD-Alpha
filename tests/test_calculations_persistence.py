"""Tests for Gate 3 versioned CI_Calculation persistence, staleness, SCCR preconditions, exports, and bundles."""
import csv
import json
from pathlib import Path
import tempfile
import unittest

from integracad.project import ProjectStore
from integracad.engineering import load_totals, sccr_report
from integracad.calculations import (
    record_calculation,
    evaluate_staleness,
    set_calculation_review,
)
from integracad.exports import export_package, schedule_rows
from integracad.bundle import export_bundle, import_bundle
from integracad.parts import bom_candidates


class CalculationPersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.project = ProjectStore(self.root / 'proj' / 'project.sqlite')
        self.proj_rec = self.project.create('CI_Project', 'Conveyor Cell', {
            'electrical_type': 'AC', 'voltage_v': 480, 'phases': 3, 'upstream_breaker_a': 50,
        })
        self.motor = self.project.create('CI_Circuit', 'M1 Conveyor', {
            'load_type': 'motor', 'electrical_type': 'AC', 'voltage_v': 480, 'phases': 3,
            'current_a': 10.0, 'power_factor': 0.85, 'quantity': 1, 'source': 'nameplate',
        })

    def tearDown(self):
        self.project.close()
        self.temp.cleanup()

    def test_versioned_persistence_stale_detection_and_review_guards(self):
        result = load_totals(self.project.list())
        calc1 = record_calculation(self.project, 'load_totals', result)
        self.assertEqual(calc1['properties']['calc_version'], 1)
        self.assertIsNone(calc1['properties']['supersedes_id'])
        self.assertFalse(calc1['properties']['certified'])

        # Excluded from physical BOM
        self.assertNotIn(calc1['id'], {r['id'] for r in bom_candidates(self.project.list())})

        # Fresh immediately after recording
        st1 = evaluate_staleness(calc1, self.project.list())
        self.assertFalse(st1['stale'])
        self.assertEqual(st1['freshness'], 'current')

        # Unrelated object edit does NOT mark load_totals stale
        self.project.create('CI_SafetyCircuit', 'E-Stop', {'function': 'stop'})
        st_unrelated = evaluate_staleness(calc1, self.project.list())
        self.assertFalse(st_unrelated['stale'])

        # Review acceptance works while current
        reviewed = set_calculation_review(self.project, calc1['id'], 'accepted_for_design', 'E. Engineer', 'Checked nameplate')
        self.assertEqual(reviewed['properties']['reviewer'], 'E. Engineer')

        # Mutating upstream motor current marks calc1 stale AND invalidates prior acceptance
        self.project.update(self.motor['id'], {'current_a': 14.0})
        st_after = evaluate_staleness(reviewed, self.project.list())
        self.assertTrue(st_after['stale'])
        self.assertEqual(st_after['freshness'], 'stale')
        self.assertTrue(st_after['review_invalidated'])
        self.assertTrue(any(self.motor['id'] in reason for reason in st_after['stale_reasons']))

        # Cannot accept a stale calculation
        with self.assertRaisesRegex(ValueError, 'stale'):
            set_calculation_review(self.project, calc1['id'], 'accepted_for_design', 'E. Engineer')

        # Re-running creates v2 superseding v1
        calc2 = record_calculation(self.project, 'load_totals', load_totals(self.project.list()))
        self.assertEqual(calc2['properties']['calc_version'], 2)
        self.assertEqual(calc2['properties']['supersedes_id'], calc1['id'])
        self.assertFalse(evaluate_staleness(calc2, self.project.list())['stale'])

        # Blocked results cannot be accepted
        blocked = record_calculation(self.project, 'thermal_budget', {'status': 'blocked_missing_input', 'issues': ['missing']})
        with self.assertRaisesRegex(ValueError, 'blocked_missing_input'):
            set_calculation_review(self.project, blocked['id'], 'accepted_for_design', 'E. Engineer')

    def test_sccr_voltage_grounding_and_precondition_guards(self):
        q = self.project.create('CI_Device', 'Main Breaker', {
            'sccr_ka': 65, 'sccr_source': 'breaker datasheet', 'sccr_rated_voltage_v': 480, 'voltage_rating_type': 'straight',
        })
        v = self.project.create('CI_Device', 'Drive', {
            'sccr_ka': 5, 'sccr_source': 'drive datasheet', 'sccr_rated_voltage_v': 480, 'voltage_rating_type': 'straight',
        })
        self.project.connect(q['id'], v['id'], {'connection_type': 'power'})
        records = self.project.list() + [
            {'id': c['id'], 'kind': 'connection', 'label': 'P1', 'parent_id': None,
             'properties': dict(c['properties'], from_id=c['source_id'], to_id=c['target_id'])}
            for c in self.project.connections()
        ]

        method = {
            'profile': 'UL508A SB', 'source': 'panel study', 'reviewer': 'Controls Eng',
            'approved': True, 'algorithm': 'minimum_verified_ratings',
            'available_fault_ka': 10, 'fault_source': 'utility letter 2026',
            'system_voltage_v': 480, 'fault_voltage_v': 480,
            'grounding_arrangement': 'solidly_grounded_wye',
            'method_preconditions': [{'condition': 'no feeder uplift assumed', 'verified': True, 'evidence_source': 'study p.4'}],
        }
        res = sccr_report(records, method)
        self.assertEqual(res['sccr_ka'], 5)
        self.assertEqual(res['missing_preconditions'], [])

        # Mismatched fault voltage blocks SCCR
        bad_fault = dict(method, fault_voltage_v=240)
        self.assertEqual(sccr_report(records, bad_fault)['status'], 'blocked_missing_input')

        # Under-rated component voltage blocks SCCR
        self.project.update(v['id'], {'sccr_rated_voltage_v': 240})
        records2 = self.project.list() + [records[-1]]
        self.assertEqual(sccr_report(records2, method)['status'], 'blocked_missing_input')

        # Slash-rated component on ungrounded delta blocks SCCR
        self.project.update(v['id'], {'sccr_rated_voltage_v': 480, 'voltage_rating_type': 'slash'})
        records3 = self.project.list() + [records[-1]]
        delta_method = dict(method, grounding_arrangement='ungrounded_delta')
        self.assertEqual(sccr_report(records3, delta_method)['status'], 'blocked_missing_input')

        # Unverified method precondition blocks SCCR
        unverified_pre = dict(method, method_preconditions=[{'condition': 'unverified', 'verified': False, 'evidence_source': 'x'}])
        self.assertEqual(sccr_report(records, unverified_pre)['status'], 'blocked_missing_input')

    def test_export_package_and_portable_bundle_include_calculations_and_rule_assets(self):
        rules_file = self.root / 'rules.json'
        rules_file.write_text(json.dumps({'profile': 'test', 'source': 'doc p.1'}))
        managed_rule = self.project.import_asset(rules_file)
        calc = record_calculation(
            self.project, 'load_totals', load_totals(self.project.list()),
            rule_snapshot={'profile': 'test', 'source': 'doc p.1'},
            rule_asset_path=managed_rule,
        )

        # Mutate input so export reports stale_count == 1
        self.project.update(self.motor['id'], {'current_a': 18.0})
        out_dir = self.root / 'exports'
        pkg = export_package(self.project.list(), out_dir)
        calc_csv = out_dir / 'calculations.csv'
        self.assertTrue(calc_csv.is_file())
        with calc_csv.open(encoding='utf-8') as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['id'], calc['id'])
        self.assertEqual(rows[0]['freshness'], 'stale')
        self.assertEqual(pkg['review']['calculation_review']['stale_count'], 1)
        self.assertEqual(len(schedule_rows(self.project.list(), 'calculations')), 1)

        # Portable bundle automatically carries rule_asset_path
        bundle_zip = self.root / 'project.zip'
        export_bundle(self.project, bundle_zip)
        restored_db = import_bundle(bundle_zip, self.root / 'restored')
        self.assertTrue((restored_db.parent / managed_rule).is_file())


if __name__ == '__main__':
    unittest.main()
