"""Panel-accessory slice seams: DIN rail and DIN rail end clamp (Phoenix / Weidmuller online sources).

Seams covered: scope partition (validator-visible roles), the integrity validator, the
recommend_system candidate path, and the hardware browser listing.
"""
from __future__ import annotations

import copy
import math
import unittest
from pathlib import Path

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, categories, filter_items, read_catalog
from integracad.catalog import load_catalog, validate_catalog
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system

REPO_ROOT = Path(__file__).resolve().parents[1]
ACCESSORY_ROLES = ('din_rail', 'din_accessory')
SLICE_ARTICLES = {'0801733', '0383400000', '3022276'}


def _catalog():
    return load_catalog()


class PanelAccessoryScopeAndValidatorTests(unittest.TestCase):
    def test_din_rail_and_din_accessory_move_from_open_gaps_to_populated(self):
        scope = _catalog()['scope']
        populated = set(scope['populated_roles'])
        gaps = set(scope['open_catalog_gaps'])
        for role in ACCESSORY_ROLES:
            self.assertIn(role, populated, role)
            self.assertNotIn(role, gaps, role)
        all_standard_roles = {role for sub in STANDARD_PANEL_SUBSYSTEMS.values() for role in sub['roles']}
        self.assertEqual(populated | gaps, all_standard_roles)
        self.assertEqual(populated & gaps, set())

    def test_slice_products_pass_integrity_validator_with_cited_manufacturer_provenance(self):
        catalog = _catalog()
        self.assertEqual(validate_catalog(catalog, repo_seed=True), [])
        slice_products = [p for p in catalog['products'] if p['article_number'] in SLICE_ARTICLES]
        self.assertEqual({p['article_number'] for p in slice_products}, SLICE_ARTICLES)
        for product in slice_products:
            self.assertEqual(product['review_status'], 'needs_review')
            self.assertFalse(product['coa_reviewed'])
            self.assertTrue(product['source']['url'].startswith('https://'))
            self.assertIn(product['manufacturer'], ('Phoenix Contact', 'Weidmuller'))
            self.assertEqual(product['source']['checked_date'], '2026-12-19')
            self.assertEqual(product['ul_status'], 'Unverified')
            self.assertIsNone(product['ul_ccn'])
            self.assertIsNone(product['ul_file_number'])
            self.assertEqual(product['hazloc_rating'], 'Unverified')
            for key, value in product['properties'].items():
                if isinstance(value, dict) and 'value' in value:
                    self.assertIn('unit', value, key)
                    self.assertTrue(math.isfinite(value['value']), key)

    def test_validator_rejects_din_accessory_without_required_accessory_type(self):
        catalog = _catalog()
        bad = copy.deepcopy(next(p for p in catalog['products'] if p['article_number'] == '3022276'))
        del bad['properties']['accessory_type']
        errors = validate_catalog({'products': [bad]}, repo_seed=True)
        self.assertTrue(any("missing required property 'accessory_type'" in e for e in errors), errors)

    def test_validator_rejects_din_rail_without_checked_date(self):
        catalog = _catalog()
        bad = copy.deepcopy(next(p for p in catalog['products'] if p['article_number'] == '0801733'))
        bad['source'].pop('checked_date')
        bad['source'].pop('revision', None)
        bad['source'].pop('locator', None)
        errors = validate_catalog({'products': [bad]}, repo_seed=True)
        self.assertTrue(any('structured source provenance' in e for e in errors), errors)


class PanelAccessoryRecommendationTests(unittest.TestCase):
    def _req(self, role, **constraints):
        return {
            'role': role,
            'quantity': 1,
            'source': {'document': 'Panel accessory requirement', 'locator': 'panel design', 'checked_date': '2026-12-19'},
            'constraints': constraints,
        }

    def test_recommend_system_proposes_sourced_din_rail_and_end_clamp_candidates(self):
        requirements = {'items': [
            self._req('din_rail', length={'op': 'min', 'value': 2000, 'unit': 'mm'},
                      profile={'op': 'eq', 'value': 'TS35x7.5'}),
            self._req('din_accessory', accessory_type={'op': 'eq', 'value': 'end_clamp'},
                      compatible_rail_profiles={'op': 'eq', 'value': ['TS35x7.5', 'TS35x15']}),
        ]}
        result = recommend_system([], _catalog(), requirements)
        by_role = {p['role']: p for p in result['proposals']}
        unresolved_roles = {r['role'] for r in result['unresolved']}
        self.assertNotIn('din_rail', unresolved_roles)
        self.assertNotIn('din_accessory', unresolved_roles)
        rail_ids = sorted(c['article_number'] for c in by_role['din_rail']['candidates'])
        self.assertEqual(rail_ids, ['0383400000', '0801733'])
        self.assertEqual([c['article_number'] for c in by_role['din_accessory']['candidates']], ['3022276'])


class PanelAccessoryBrowserTests(unittest.TestCase):
    def test_hardware_browser_lists_din_rail_and_end_clamp_categories_and_searches_by_label(self):
        items = catalog_items(read_catalog(REPO_ROOT / 'catalogs' / 'index.json'))
        cats = categories(items)
        self.assertIn('Din rail', cats)
        self.assertIn('Din accessory', cats)
        hits = filter_items(items, 'Din accessory', 'CLIPFIX')
        self.assertEqual([i['article_number'] for i in hits], ['3022276'])


if __name__ == '__main__':
    unittest.main()
