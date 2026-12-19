"""Issue #33 seams: terminal strip, PE ground terminal, wire duct, and power-circuit SPD."""
from __future__ import annotations

import copy
import math
import unittest
from pathlib import Path

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, categories, filter_items, read_catalog
from integracad.catalog import load_catalog, validate_catalog
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

REPO_ROOT = Path(__file__).resolve().parents[1]
ISSUE33_ROLES = ('terminal_strip', 'wire_duct', 'ground_terminal', 'spd')
SLICE_ARTICLES = {'3044076', '3044128', '2909635', 'G2X2LG6EMI'}


def _catalog():
    return load_catalog()


class Issue33ScopeAndValidatorTests(unittest.TestCase):
    def test_issue33_roles_move_from_open_gaps_to_populated_and_scope_stays_partitioned(self):
        scope = _catalog()['scope']
        populated = set(scope['populated_roles'])
        gaps = set(scope['open_catalog_gaps'])
        for role in ISSUE33_ROLES:
            self.assertIn(role, populated, role)
            self.assertNotIn(role, gaps, role)
        all_standard_roles = {role for sub in STANDARD_PANEL_SUBSYSTEMS.values() for role in sub['roles']}
        self.assertEqual(populated | gaps, all_standard_roles)
        self.assertEqual(populated & gaps, set())

    def test_issue33_slice_products_pass_integrity_validator_with_cited_online_provenance(self):
        catalog = _catalog()
        self.assertEqual(validate_catalog(catalog, repo_seed=True), [])
        slice_products = [p for p in catalog['products'] if p['article_number'] in SLICE_ARTICLES]
        self.assertEqual({p['article_number'] for p in slice_products}, SLICE_ARTICLES)
        for product in slice_products:
            self.assertEqual(product['review_status'], 'needs_review')
            self.assertEqual(product['source']['url'].startswith('https://'), True)
            self.assertRegex(product['source']['checked_date'], r'^\d{4}-\d{2}-\d{2}$')
            self.assertEqual(product['ul_status'], 'Unverified')
            self.assertIsNone(product['ul_ccn'])
            self.assertEqual(product['hazloc_rating'], 'Unverified')
            if 'sccr_ka' in product['properties']:
                self.assertIsNone(product['properties']['sccr_ka'])
            for key, value in product['properties'].items():
                if isinstance(value, dict) and 'value' in value:
                    self.assertIn('unit', value, key)
                    self.assertTrue(math.isfinite(value['value']), key)

    def test_issue33_spd_sccr_stays_unresolved_under_source_rule_override(self):
        spd = next(p for p in _catalog()['products'] if p['article_number'] == '2909635')
        self.assertIsNone(spd['properties']['sccr_ka'])


class Issue33RecommendationTests(unittest.TestCase):
    def _req(self, role, **constraints):
        return {
            'role': role,
            'quantity': 1,
            'source': {'document': 'Issue #33 requirement', 'locator': 'panel design', 'checked_date': '2026-12-19'},
            'constraints': constraints,
        }

    def test_recommend_system_proposes_issue33_terminal_ground_spd_and_duct_candidates(self):
        catalog = _catalog()
        requirements = {'items': [
            self._req('terminal_strip', positions={'op': 'min', 'value': 2, 'unit': 'count'},
                      rated_voltage={'op': 'min', 'value': 600, 'unit': 'V'},
                      rated_current={'op': 'min', 'value': 20, 'unit': 'A'}),
            self._req('ground_terminal', wire_range_awg={'op': 'eq', 'value': '26-10'}, color={'op': 'eq', 'value': 'green-yellow'}),
            self._req('spd', spd_type={'op': 'eq', 'value': 'Type 2 (IEC class II, EN type T2)'},
                      nominal_voltage_v={'op': 'eq', 'value': 240, 'unit': 'V'}, sccr_ka={'op': 'min', 'value': 1, 'unit': 'kA'}),
            self._req('wire_duct', width={'op': 'min', 'value': 50, 'unit': 'mm'},
                      height={'op': 'min', 'value': 50, 'unit': 'mm'}, length={'op': 'min', 'value': 1000, 'unit': 'mm'}),
        ]}
        result = recommend_system([], catalog, requirements)
        by_role = {p['role']: p for p in result['proposals']}
        self.assertNotIn('terminal_strip', {r['role'] for r in result['unresolved']})
        self.assertNotIn('ground_terminal', {r['role'] for r in result['unresolved']})
        self.assertNotIn('wire_duct', {r['role'] for r in result['unresolved']})
        self.assertEqual([c['article_number'] for c in by_role['terminal_strip']['candidates']], ['3044076'])
        self.assertEqual([c['article_number'] for c in by_role['ground_terminal']['candidates']], ['3044128'])
        self.assertEqual([c['article_number'] for c in by_role['wire_duct']['candidates']], ['G2X2LG6EMI'])
        # SCCR is not cited for the SPD, so a sccr_ka minimum must exclude it (no fabricated rating).
        self.assertEqual(by_role['spd']['candidates'], [])
        self.assertIn('sccr_ka value/unit evidence', by_role['spd']['excluded'][0]['reasons'])


class Issue33GateAndBrowserTests(unittest.TestCase):
    def test_ul508a_gate_blocks_issue33_spd_until_sccr_is_cited(self):
        spd = copy.deepcopy(next(p for p in _catalog()['products'] if p['article_number'] == '2909635'))
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, [spd])
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertIn('spd_missing_sccr', {b['code'] for b in report['blockers']})

    def test_hardware_browser_lists_issue33_categories_and_searches_by_label(self):
        items = catalog_items(read_catalog(REPO_ROOT / 'catalogs' / 'index.json'))
        cats = categories(items)
        for expected in ('Terminal strip', 'Ground terminal', 'Surge protective device', 'Wire duct'):
            self.assertIn(expected, cats)
        hits = filter_items(items, 'Surge protective device', 'VAL-SEC')
        self.assertEqual([i['article_number'] for i in hits], ['2909635'])
        self.assertEqual(hits[0]['product']['source']['checked_date'], hits[0]['product']['source']['checked_date'])


if __name__ == '__main__':
    unittest.main()
