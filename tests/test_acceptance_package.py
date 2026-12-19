"""Tests for Acceptance Documentation Package disclaimers and blocker banners (#7)."""
import json
from pathlib import Path
import tempfile
import unittest

from integracad.calculations import record_calculation
from integracad.engineering import load_totals
from integracad.exports import (
    ACCEPTANCE_BLOCKED_BANNER,
    ACCEPTANCE_DISCLAIMER,
    ACCEPTANCE_READY_BANNER,
    acceptance_documentation_summary,
    export_package,
    export_svg,
)
from integracad.project import ProjectStore
from freecad.IntegraCADAlpha.drawings import _schedule_symbols, template


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class AcceptanceDocumentationPackageTests(unittest.TestCase):
    def test_clean_project_never_claims_certification_and_carries_disclaimer_everywhere(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=False, electrical_profile='US NFPA79')
        dev = _rec('d1', 'CI_Device', 'Breaker Q1', part_number='3VA5110')
        summary = acceptance_documentation_summary([proj, dev])
        self.assertEqual(summary['status'], 'ready_for_engineer_review')
        self.assertEqual(summary['blocker_count'], 0)
        self.assertEqual(summary['banner'], ACCEPTANCE_READY_BANNER)
        self.assertFalse(summary['certified'])
        self.assertFalse(summary['approved_by_software'])

        with tempfile.TemporaryDirectory() as d:
            pkg = export_package([proj, dev], d)
            review = json.loads((Path(d) / 'engineering_review.json').read_text(encoding='utf-8'))
            self.assertEqual(review['acceptance_summary']['banner'], ACCEPTANCE_READY_BANNER)
            self.assertFalse(review['acceptance_summary']['certified'])
            self.assertFalse(review['acceptance_summary']['approved_by_software'])
            for name in ('panel.svg', 'ladder.svg', 'single_line.svg', 'safety.svg'):
                svg_text = (Path(d) / name).read_text(encoding='utf-8')
                self.assertIn(ACCEPTANCE_READY_BANNER, svg_text)
                self.assertIn(ACCEPTANCE_DISCLAIMER, svg_text)
            tpl_path = Path(d) / 'sheet.svg'
            template(tpl_path, 'Test Panel', 1, total_sheets=3, banner=summary['banner'])
            tpl_text = tpl_path.read_text(encoding='utf-8')
            self.assertIn('Sheet 1 of 3', tpl_text)
            self.assertIn(ACCEPTANCE_READY_BANNER, tpl_text)

    def test_ul508a_guardrail_and_stale_calc_blockers_stamp_blocked_across_exports(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            with ProjectStore(base / 'proj.sqlite') as store:
                store.create('CI_Project', 'UL Panel', {
                    'ul508a_enabled': True, 'electrical_profile': 'US NFPA79',
                    'explosion_proof_requested': True,
                })
                load = store.create('CI_Circuit', 'Motor M1', {
                    'electrical_type': 'AC', 'voltage_v': 480, 'phases': 3,
                    'current_a': 10.0, 'power_factor': 0.85, 'source': 'nameplate',
                })
                store.create('CI_Device', 'Unlisted Relay', {'part_number': 'UNLISTED-1'})
                recs = store.list()
                record_calculation(store, 'load_totals', load_totals(recs), records=recs)
                # Mutate motor FLA so persisted calculation becomes stale
                store.update(load['id'], properties={**load['properties'], 'current_a': 15.0})
                live = store.list()

                summary = acceptance_documentation_summary(live)
                self.assertEqual(summary['status'], 'blocked_unresolved_defects')
                self.assertEqual(summary['banner'], ACCEPTANCE_BLOCKED_BANNER)
                sources = {b['source'] for b in summary['blockers']}
                self.assertEqual(sources, {'ul508a_listing_gate', 'standards_guardrails', 'calculation_staleness'})

                out = base / 'export'
                export_package(live, out)
                review = json.loads((out / 'engineering_review.json').read_text(encoding='utf-8'))
                self.assertEqual(review['acceptance_summary']['status'], 'blocked_unresolved_defects')
                svg_text = (out / 'panel.svg').read_text(encoding='utf-8')
                self.assertIn(ACCEPTANCE_BLOCKED_BANNER, svg_text)
                td_text = '\n'.join(line for chunk in _schedule_symbols(None, None, live, 0) for line in chunk)
                self.assertIn(ACCEPTANCE_BLOCKED_BANNER, td_text)
                self.assertIn('stale_calculation', td_text)


if __name__ == '__main__':
    unittest.main()
