"""Tests for UL 508A Listing Gate across parts DB, CSV, SVG, review JSON, and TechDraw tables (#3)."""
import csv
import json
from pathlib import Path
import tempfile
import unittest

from integracad.exports import export_package, export_svg
from integracad.standards import (
    UL508A_BLOCKED,
    UL508A_BLOCKED_BANNER,
    UL508A_READY,
    UL508A_REVIEW_DISCLAIMER,
    evaluate_ul508a_listing_gate,
)
from freecad.IntegraCADAlpha.drawings import _schedule_symbols


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class UL508AListingGateTests(unittest.TestCase):
    def test_non_ul508a_project_is_not_applicable_and_unblocked(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=False)
        part = _rec('d1', 'CI_Device', article_number='PART-1')
        report = evaluate_ul508a_listing_gate(proj, [part])
        self.assertFalse(report['enabled'])
        self.assertEqual(report['status'], 'not_applicable')
        self.assertEqual(report['blockers'], [])

    def test_ul508a_project_blocks_unlisted_and_unreviewed_recognized_parts(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=True)
        listed = _rec(
            'cb1', 'CI_Device', 'Main Breaker',
            article_number='3VA5110', manufacturer='Siemens',
            ul_status='UL_Listed', ul_ccn='DIVQ', ul_file_number='E359056',
            ul_standard='UL 489', circuit_zone='feeder',
            source={'document': 'UL Product iQ', 'locator': 'DIVQ.E359056'},
        )
        unlisted = _rec('d2', 'CI_Device', 'Mystery Relay', article_number='NO-UL-99')
        unreviewed_ur = _rec(
            'tb1', 'CI_TerminalStrip', 'Terminal Block X1',
            article_number='PT 2,5', manufacturer='Phoenix Contact',
            ul_status='UL_Recognized', ul_ccn='XCFR2', ul_file_number='E60425',
            ul_standard='UL 1059', ul_conditions_of_acceptability=['Use end cover'],
            coa_reviewed=False,
            source={'document': 'UL Product iQ', 'locator': 'XCFR2.E60425'},
        )
        records = [proj, listed, unlisted, unreviewed_ur]
        report = evaluate_ul508a_listing_gate(proj, [listed, unlisted, unreviewed_ur])
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertEqual(report['compliant_parts'], ['cb1'])
        codes = {b['code'] for b in report['blockers']}
        self.assertIn('unlisted_or_unverified', codes)
        self.assertIn('unreviewed_recognized_coa', codes)
        self.assertFalse(report['certified'])

        with tempfile.TemporaryDirectory() as d:
            pkg = export_package(records, d)
            self.assertTrue((Path(d) / 'ul508a_audit.csv').is_file())
            review = json.loads((Path(d) / 'engineering_review.json').read_text(encoding='utf-8'))
            self.assertEqual(review['ul508a_review']['status'], UL508A_BLOCKED)
            svg_text = (Path(d) / 'panel.svg').read_text(encoding='utf-8')
            self.assertIn(UL508A_BLOCKED_BANNER, svg_text)
            self.assertIn('UL 508A Component Audit Schedule', svg_text)
            td_text = '\n'.join(line for chunk in _schedule_symbols(None, None, records, 0) for line in chunk)
            self.assertIn('E359056', td_text)
            self.assertIn('BLOCKED', td_text)

    def test_ul1077_in_branch_slot_and_spd_without_sccr_are_blocked(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=True)
        ul1077 = _rec(
            'sp1', 'CI_Device', 'Supp Protector',
            article_number='CB-1077', device_role='circuit_breaker', circuit_zone='branch',
            ul_status='UL_Recognized', ul_ccn='QVNU2', ul_file_number='E111111',
            ul_standard='UL 1077', ul_conditions_of_acceptability=['Downstream only'],
            coa_reviewed=True, source={'document': 'UL', 'locator': 'QVNU2.E111111'},
        )
        spd = _rec(
            'spd1', 'CI_Device', 'Surge Arrester',
            article_number='VAL-MS', device_role='spd', circuit_zone='feeder',
            ul_status='UL_Listed', ul_ccn='VZCA', ul_file_number='E330181',
            ul_standard='UL 1449', source={'document': 'UL', 'locator': 'VZCA.E330181'},
        )
        report = evaluate_ul508a_listing_gate(proj, [ul1077, spd])
        self.assertEqual(report['status'], UL508A_BLOCKED)
        codes = {b['code'] for b in report['blockers']}
        self.assertIn('ul1077_in_branch_or_feeder_slot', codes)
        self.assertIn('spd_missing_sccr', codes)

    def test_fully_verified_ul508a_parts_pass_gate_without_claiming_certification(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=True)
        cb = _rec(
            'cb1', 'CI_Device', 'Main Breaker',
            article_number='3VA5110', manufacturer='Siemens',
            ul_status='UL_Listed', ul_ccn='DIVQ', ul_file_number='E359056',
            ul_standard='UL 489', circuit_zone='feeder',
            source={'document': 'UL Product iQ', 'locator': 'DIVQ.E359056'},
        )
        tb = _rec(
            'tb1', 'CI_TerminalStrip', 'Terminal Block X1',
            article_number='PT 2,5', manufacturer='Phoenix Contact',
            ul_status='UL_Recognized', ul_ccn='XCFR2', ul_file_number='E60425',
            ul_standard='UL 1059', ul_conditions_of_acceptability=['Use end cover'],
            coa_reviewed=True, coa_reviewer_disposition='End cover included',
            source={'document': 'UL Product iQ', 'locator': 'XCFR2.E60425'},
        )
        report = evaluate_ul508a_listing_gate(proj, [cb, tb])
        self.assertEqual(report['status'], UL508A_READY)
        self.assertEqual(report['blockers'], [])
        self.assertFalse(report['certified'])
        self.assertEqual(report['banner'], UL508A_REVIEW_DISCLAIMER)
        with tempfile.TemporaryDirectory() as d:
            svg = export_svg([proj, cb, tb], Path(d) / 'panel.svg')
            text = svg.read_text(encoding='utf-8')
            self.assertIn('E359056', text)
            self.assertIn('E60425', text)
            self.assertIn('UL_Listed', text)
            self.assertIn('UL_Recognized', text)
            self.assertIn('does NOT confer UL Listing', text)


if __name__ == '__main__':
    unittest.main()
