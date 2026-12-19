"""Issue #33 remainder: safety_contactor, safety_device, and ground_bar seams.

Seams covered: scope partition, catalog integrity validator, panel recommender,
UL 508A Listing Gate, and the Hardware Browser. Every value is sourced from a
manufacturer page checked 2026-12-19; UL, SCCR, HazLoc and PFHd stay unresolved.
"""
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
ROLES = ('safety_contactor', 'safety_device', 'ground_bar')
SLICE_ARTICLES = {'3TF6833-8DB4', '630740', 'NS750', '103011892'}
ESTOP_ARTICLE = '3SU1000-1HB20-0AA0'
GUARD_ARTICLE = '103011892'


def _catalog():
    return load_catalog()


def _product(article):
    return next(p for p in _catalog()['products'] if p['article_number'] == article)


def _req(role, **constraints):
    return {
        'role': role,
        'quantity': 1,
        'source': {'document': 'Issue #33 requirement', 'locator': 'panel design', 'checked_date': '2026-12-19'},
        'constraints': constraints,
    }


class Issue33SafetyScopeTests(unittest.TestCase):
    def test_safety_and_ground_roles_move_to_populated_and_partition_holds(self):
        scope = _catalog()['scope']
        populated = set(scope['populated_roles'])
        gaps = set(scope['open_catalog_gaps'])
        for role in ROLES:
            self.assertIn(role, populated, role)
            self.assertNotIn(role, gaps, role)
        all_roles = {r for sub in STANDARD_PANEL_SUBSYSTEMS.values() for r in sub['roles']}
        self.assertEqual(populated | gaps, all_roles)
        self.assertEqual(populated & gaps, set())


class Issue33SafetySliceValidatorTests(unittest.TestCase):
    def test_slice_products_pass_validator_with_cited_manufacturer_provenance(self):
        catalog = _catalog()
        self.assertEqual(validate_catalog(catalog, repo_seed=True), [])
        slice_products = [p for p in catalog['products'] if p['article_number'] in SLICE_ARTICLES]
        self.assertEqual({p['article_number'] for p in slice_products}, SLICE_ARTICLES)
        for product in slice_products:
            src = product['source']
            self.assertTrue(src['url'].startswith('https://'), product['id'])
            self.assertEqual(src['checked_date'], '2026-12-19')
            self.assertEqual(product['review_status'], 'needs_review')
            self.assertFalse(product['coa_reviewed'])
            self.assertEqual(product['ul_status'], 'Unverified')
            self.assertIsNone(product['ul_ccn'])
            self.assertIsNone(product['ul_file_number'])
            self.assertEqual(product['hazloc_rating'], 'Unverified')
            for key, value in product['properties'].items():
                if isinstance(value, dict) and 'value' in value:
                    self.assertIn('unit', value, key)
                    self.assertTrue(math.isfinite(value['value']), key)

    def test_safety_contactor_missing_mirror_fact_is_rejected(self):
        catalog = _catalog()
        broken = copy.deepcopy(catalog)
        product = next(p for p in broken['products'] if p['article_number'] == '3TF6833-8DB4')
        del product['properties']['force_guided_mirror_nc']
        errors = validate_catalog(broken, repo_seed=True)
        self.assertTrue(any("force_guided_mirror_nc" in e for e in errors), errors)

    def test_guard_interlock_is_cited_safety_device_with_printed_data_only(self):
        guard = _product(GUARD_ARTICLE)
        self.assertEqual(guard['manufacturer'], 'Schmersal')
        self.assertEqual(guard['roles'], ['safety_device'])
        self.assertEqual(guard['source']['checked_date'], '2026-12-19')
        self.assertTrue(guard['source']['url'].startswith('https://products.schmersal.com/'))
        self.assertEqual(guard['properties']['holding_force_fzh'], {'value': 1150, 'unit': 'N'})
        self.assertEqual(guard['properties']['iso_13849_performance_level'], 'PL e')
        self.assertIsNone(guard['properties']['pfhd_iso13849'])
        self.assertEqual(guard['ul_status'], 'Unverified')
        self.assertIsNone(guard['ul_ccn'])
        self.assertEqual(guard['hazloc_rating'], 'Unverified')
        self.assertFalse(guard['coa_reviewed'])
        self.assertEqual(guard['review_status'], 'needs_review')

    def test_guard_interlock_missing_safety_fact_is_rejected(self):
        broken = copy.deepcopy(_catalog())
        product = next(p for p in broken['products'] if p['article_number'] == GUARD_ARTICLE)
        del product['properties']['safe_state']
        errors = validate_catalog(broken, repo_seed=True)
        self.assertTrue(any("'safe_state'" in e for e in errors), errors)

    def test_estop_device_role_is_added_to_existing_pushbutton_entry(self):
        estop = _product(ESTOP_ARTICLE)
        self.assertIn('pushbutton', estop['roles'])
        self.assertIn('safety_device', estop['roles'])
        self.assertEqual(estop['properties']['safe_state'], 'positive opening')


class Issue33SafetyRecommendationTests(unittest.TestCase):
    # The recommender blocks any role whose EXTENDED_ROLE_FACTS are not all constrained,
    # so each requirement supplies every fact for its role.
    def test_safety_contactor_recommendation_uses_cited_ac3_rating(self):
        constraints = {
            'force_guided_mirror_nc': {'op': 'eq', 'value': 'mirror contact Yes (IEC 60947-4-1); positively driven operation No (IEC 60947-5-1)'},
            'coil_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
            'ac3_current_a': {'op': 'min', 'value': 400, 'unit': 'A'},
        }
        result = recommend_system([], _catalog(), {'items': [_req('safety_contactor', **constraints)]})
        self.assertEqual([c['article_number'] for c in result['proposals'][0]['candidates']], ['3TF6833-8DB4'])
        constraints['ac3_current_a'] = {'op': 'min', 'value': 1000, 'unit': 'A'}
        none = recommend_system([], _catalog(), {'items': [_req('safety_contactor', **constraints)]})
        self.assertEqual(none['proposals'][0]['candidates'], [])

    def test_safety_device_recommendation_separates_estop_from_light_curtain(self):
        estop = recommend_system([], _catalog(), {'items': [_req(
            'safety_device',
            function={'op': 'contains', 'value': ['positive opening']},
            safe_state={'op': 'eq', 'value': 'positive opening'},
        )]})
        self.assertEqual({c['article_number'] for c in estop['proposals'][0]['candidates']}, {ESTOP_ARTICLE})
        curtain = recommend_system([], _catalog(), {'items': [_req(
            'safety_device',
            function={'op': 'contains', 'value': ['Type 4 safety light curtain, finger protection']},
            safe_state={'op': 'eq', 'value': None},
        )]})
        self.assertEqual({c['article_number'] for c in curtain['proposals'][0]['candidates']}, {'630740'})

    def test_guard_interlock_recommendation_selects_schmersal_guard_locking_device(self):
        result = recommend_system([], _catalog(), {'items': [_req(
            'safety_device',
            function={'op': 'contains', 'value': ['guard interlock with guard locking, solenoid interlock monitored (power to unlock)']},
            safe_state={'op': 'eq', 'value': None},
        )]})
        self.assertEqual({c['article_number'] for c in result['proposals'][0]['candidates']}, {GUARD_ARTICLE})

    def test_ground_bar_recommendation_matches_material_and_positions(self):
        result = recommend_system([], _catalog(), {'items': [_req(
            'ground_bar',
            material={'op': 'eq', 'value': 'Copper'},
            positions={'op': 'min', 'value': 50, 'unit': 'count'},
        )]})
        self.assertEqual([c['article_number'] for c in result['proposals'][0]['candidates']], ['NS750'])


class Issue33SafetyGateAndBrowserTests(unittest.TestCase):
    def test_ul508a_gate_blocks_new_safety_and_ground_parts_without_certifying(self):
        parts = [copy.deepcopy(_product(a)) for a in sorted(SLICE_ARTICLES)]
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, parts)
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])
        self.assertEqual(report['compliant_parts'], [])

    def test_hardware_browser_lists_and_searches_new_categories(self):
        items = catalog_items(read_catalog(REPO_ROOT / 'catalogs' / 'index.json'))
        cats = categories(items)
        for expected in ('Safety contactor', 'Safety device', 'Ground bar'):
            self.assertIn(expected, cats)
        hits = filter_items(items, 'Ground bar', 'NS750')
        self.assertEqual([i['article_number'] for i in hits], ['NS750'])
        self.assertEqual(hits[0]['product']['manufacturer'], 'nVent HOFFMAN')
        guard_hits = filter_items(items, 'Safety device', GUARD_ARTICLE)
        self.assertEqual([i['article_number'] for i in guard_hits], [GUARD_ARTICLE])
        self.assertEqual(guard_hits[0]['product']['manufacturer'], 'Schmersal')


if __name__ == '__main__':
    unittest.main()
