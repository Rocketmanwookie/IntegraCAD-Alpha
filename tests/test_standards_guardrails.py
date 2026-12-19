"""Tests for Standards Profile Guardrails: NFPA 79, UL 508A, IEC isolation, Cat 3, and HazLoc (#4)."""
import json
from pathlib import Path
import tempfile
import unittest

from integracad.exports import export_package
from integracad.standards import (
    evaluate_is_entity_loop,
    evaluate_standards_guardrails,
    standards_profile_tuple,
)


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class StandardsProfileGuardrailsTests(unittest.TestCase):
    def test_cross_standard_wire_profile_and_blue_neutral_collision_are_blocked(self):
        proj = _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=True, naming_profile='IEC')
        w1 = _rec(
            'w1', 'CI_Wire', from_id='a', to_id='b', conductor_role='ac_neutral',
            wire_rule={'profile': 'IEC 60204-1', 'color': 'light_blue', 'size': 2.5, 'size_unit': 'mm2', 'source': 'IEC table'},
        )
        profile = standards_profile_tuple(proj)
        self.assertTrue(profile['machinery_standard'].startswith('NFPA_79'))
        self.assertEqual(profile['device_naming_convention'], 'IEC_81346')
        report = evaluate_standards_guardrails([proj, w1])
        self.assertEqual(report['status'], 'blocked_guardrail_defect')
        codes = {f['code'] for f in report['findings']}
        self.assertIn('cross_standard_wire_profile_conflict', codes)
        self.assertIn('cross_standard_unit_conflict', codes)
        self.assertIn('nfpa79_iec_blue_neutral_collision', codes)
        self.assertFalse(report['certified'])

    def test_nfpa79_mandates_spd_for_safety_circuits_and_blocks_cat2_estop(self):
        proj = _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=True)
        sc = _rec('sc1', 'CI_SafetyCircuit', function='E-Stop', stop_category='Category 2')
        report = evaluate_standards_guardrails([proj, sc])
        codes = {f['code'] for f in report['findings']}
        self.assertIn('nfpa79_7_8_1_missing_spd', codes)
        self.assertIn('nfpa79_cat2_estop_prohibited', codes)

    def test_category3_blocks_standard_non_safety_s7_1200_and_missing_edm_ccf(self):
        proj = _rec('p1', 'CI_Project', safety_category_3_requested=True)
        std_cpu = _rec('cpu1', 'CI_SiemensS71200', 'CPU 1214C', article_number='6ES7214-1AH50-0XB0', safety_rated=False)
        spd = _rec('spd1', 'CI_Device', device_role='spd', ul_ccn='VZCA')
        bad_sc = _rec(
            'sc1', 'CI_SafetyCircuit', function='E-Stop', stop_category='Category 0',
            target_category='Cat_3', channels=1, edm_monitored=False, ccf_score=40,
            reset_behavior='auto', logic_solver_id='cpu1',
        )
        report = evaluate_standards_guardrails([proj, std_cpu, spd, bad_sc])
        codes = {f['code'] for f in report['findings']}
        self.assertIn('cat3_single_channel_prohibited', codes)
        self.assertIn('cat3_missing_edm_monitoring', codes)
        self.assertIn('cat3_ccf_below_65_or_missing', codes)
        self.assertIn('cat3_missing_manual_reset', codes)
        self.assertIn('cat3_standard_plc_prohibited', codes)

        # Now replace with safety-rated F-CPU/relay + dual-channel + EDM + CCF >= 65 + manual reset
        f_cpu = _rec('fcpu1', 'CI_SiemensS71200', 'CPU 1214FC', article_number='6ES7214-1AF50-0XB0', safety_rated=True)
        good_sc = _rec(
            'sc2', 'CI_SafetyCircuit', function='E-Stop', stop_category='Category 0',
            target_category='Cat_3', channels=2, edm_monitored=True, ccf_score=70,
            reset_behavior='monitored_manual_reset', logic_solver_id='fcpu1',
        )
        clean = evaluate_standards_guardrails([proj, f_cpu, spd, good_sc])
        self.assertEqual(clean['status'], 'ready_for_engineering_review')
        self.assertEqual(clean['blocker_count'], 0)

    def test_hazardous_location_blocks_ordinary_parts_and_type_y_and_checks_is_entities(self):
        # Type Y purge lowers Div 1 -> Div 2, so ordinary-location parts MUST remain blocked!
        proj_y = _rec(
            'p1', 'CI_Project', explosion_proof_requested=True,
            hazardous_location={
                'classified': True, 'code_system': 'NEC_500_Class_Div',
                'class': 'Class_I', 'division': 'Div_1', 'groups': ['C', 'D'], 't_code': 'T4',
                'protection_strategy': 'nfpa496_type_y',
            },
        )
        std_cpu = _rec('cpu1', 'CI_SiemensS71200', 'CPU 1214C', hazloc_rating='ordinary')
        rep_y = evaluate_standards_guardrails([proj_y, std_cpu])
        self.assertIn('hazloc_ordinary_part_blocked', {f['code'] for f in rep_y['findings']})

        # Validated Type X purge with automatic power cut-off + conduit seals allows ordinary internals
        proj_x = _rec(
            'p2', 'CI_Project', explosion_proof_requested=True,
            hazardous_location={
                'classified': True, 'code_system': 'NEC_500_Class_Div',
                'class': 'Class_I', 'division': 'Div_1', 'groups': ['C', 'D'], 't_code': 'T4',
                'protection_strategy': 'nfpa496_type_x',
                'purge_power_cutoff_interlock': True,
                'conduit_seals_present': True,
                'is_loops': [{
                    'id': 'IS-1',
                    'barrier': {'Uo': 28, 'Io': 93, 'Po': 0.65, 'Co': 83, 'Lo': 4.2},
                    'field_device': {'Ui': 30, 'Ii': 100, 'Pi': 0.75, 'Ci': 10, 'Li': 0.1},
                    'cable': {'C_cable': 20, 'L_cable': 0.5},
                }],
            },
        )
        rep_x = evaluate_standards_guardrails([proj_x, std_cpu])
        self.assertEqual(rep_x['status'], 'ready_for_engineering_review')

        # Missing cable parameters or violated entity inequality fails IS check
        bad_is = evaluate_is_entity_loop(
            {'Uo': 32, 'Io': 93, 'Po': 0.65, 'Co': 83, 'Lo': 4.2},
            {'Ui': 30, 'Ii': 100, 'Pi': 0.75, 'Ci': 10, 'Li': 0.1},
            {},
        )
        self.assertFalse(bad_is['valid'])
        self.assertTrue(any('Uo' in i for i in bad_is['issues']))
        self.assertTrue(any('C_cable' in i for i in bad_is['issues']))

    def test_export_package_embeds_standards_guardrails_section(self):
        proj = _rec('p1', 'CI_Project', explosion_proof_requested=True)
        with tempfile.TemporaryDirectory() as d:
            export_package([proj], d)
            review = json.loads((Path(d) / 'engineering_review.json').read_text(encoding='utf-8'))
            self.assertIn('standards_guardrails', review)
            self.assertEqual(review['standards_guardrails']['status'], 'blocked_guardrail_defect')


if __name__ == '__main__':
    unittest.main()
