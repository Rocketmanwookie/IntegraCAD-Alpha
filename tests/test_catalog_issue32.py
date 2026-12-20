"""Issue #32 seams: controlled loads and protection slice (manufacturer-cited).

Seams covered: catalog validator + manifest scope, recommend_system,
evaluate_ul508a_listing_gate, and the Hardware Browser. Each populated role
is backed by a SiePortal (Siemens official product page) citation with the
checked date 2026-12-19; unprinted ratings stay null/Unverified.
"""
from __future__ import annotations

import copy
import unittest

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, filter_items
from integracad.catalog import load_catalog, validate_catalog
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

SRC = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-19'}
SLICE_ROLES = ('interlock', 'circuit_breaker', 'motor_starter', 'contactor', 'overload_relay', 'vfd', 'disconnect')
SLICE_ARTICLES = {
    '3SE5324-0SD21-1AE4', '5SY6303-7', '3RV2011-1JA10', '3RT2026-1AB00',
    '3RB3016-2SB0', '6SL3210-5BE21-5UV0', '3LD2030-0TK11',
}
OPEN_GAPS = ('soft_starter', 'servo_drive')  # fuse_assembly/remote_io populated in io_fuse_gap_roles_32; power_distribution_block etc. in distribution_relay_protection_32
ALL_ROLES = {role for group in STANDARD_PANEL_SUBSYSTEMS.values() for role in group['roles']}


def _catalog():
    return load_catalog()


def _by_article(catalog):
    return {p['article_number']: p for p in catalog['products']}


def _articles(proposal):
    return [c['article_number'] for c in proposal['candidates']]


def _req(item_id, role, constraints, quantity=1):
    return {'id': item_id, 'role': role, 'quantity': quantity, 'source': SRC, 'constraints': constraints}


def _by_req(result):
    return {p['requirement_id']: p for p in result['proposals']}


class Issue32ScopeAndProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = _catalog()
        cls.by_article = _by_article(cls.catalog)
        cls.scope = cls.catalog['scope']

    def test_slice_is_registered_in_manifest_and_scope_partitions_all_roles(self):
        self.assertIn('controlled_loads_protection_32.json', [Path_name for Path_name in self._files()])
        populated = set(self.scope['populated_roles'])
        gaps = set(self.scope['open_catalog_gaps'])
        self.assertTrue(set(SLICE_ROLES) <= populated)
        for role in OPEN_GAPS:
            self.assertIn(role, gaps)
            self.assertNotIn(role, populated)
        self.assertEqual(populated | gaps, ALL_ROLES)
        self.assertEqual(populated & gaps, set())

    def _files(self):
        import json
        from integracad.catalog import DEFAULT_CATALOG_MANIFEST
        return json.loads(DEFAULT_CATALOG_MANIFEST.read_text(encoding='utf-8'))['files']

    def test_slice_products_are_present_with_expected_articles(self):
        self.assertTrue(SLICE_ARTICLES <= set(self.by_article))

    def test_every_slice_product_has_siemens_online_provenance_and_unresolved_markers(self):
        for article in SLICE_ARTICLES:
            p = self.by_article[article]
            with self.subTest(article=article):
                src = p['source']
                self.assertTrue(src['url'].startswith('https://sieportal.siemens.com/'), src)
                self.assertTrue(src['locator'].strip())
                self.assertEqual(src['checked_date'], '2026-12-19')
                self.assertEqual(p['review_status'], 'needs_review')
                self.assertIs(p['coa_reviewed'], False)
                self.assertEqual(p['ul_status'], 'Unverified')
                self.assertIsNone(p['ul_ccn'])
                self.assertEqual(p['hazloc_rating'], 'Unverified')

    def test_full_default_manifest_passes_validator_with_zero_errors(self):
        self.assertEqual(validate_catalog(self.catalog), [])

    def test_validator_rejects_unitless_rating_in_slice_product(self):
        bad = copy.deepcopy(self.catalog)
        target = next(p for p in bad['products'] if p['article_number'] == '3RV2011-1JA10')
        target['properties']['starter_type'] = 'motor starter protector'
        target['properties']['trip_class_test'] = 10
        errors = validate_catalog(bad)
        self.assertTrue(any('unitless numeric rating' in e for e in errors), errors)


class Issue32RecommenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = _catalog()

    def test_contactor_recommended_from_printed_ac3_rating_and_24vac_coil(self):
        reqs = {'items': [_req('k1', 'contactor', {
            'coil_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
            'contact_voltage': {'op': 'min', 'value': 400, 'unit': 'V'},
            'contact_current': {'op': 'min', 'value': 20, 'unit': 'A'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertIn('3RT2026-1AB00', _articles(_by_req(result)['k1']))

    def test_overload_relay_recommended_from_printed_electronic_class_20e(self):
        reqs = {'items': [_req('ol1', 'overload_relay', {
            'relay_type': {'op': 'eq', 'value': 'electronic'},
            'trip_class': {'op': 'eq', 'value': '20E'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertIn('3RB3016-2SB0', _articles(_by_req(result)['ol1']))

    def test_interlock_recommended_when_actuator_article_is_compatible(self):
        reqs = {'items': [_req('il1', 'interlock', {
            'compatible_articles': {'op': 'contains', 'value': ['3SE5000-0AV0']},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertIn('3SE5324-0SD21-1AE4', _articles(_by_req(result)['il1']))

    def test_circuit_breaker_recommendation_excludes_uncited_ul489_status_not_silently(self):
        reqs = {'items': [_req('cb1', 'circuit_breaker', {
            'rated_voltage': {'op': 'min', 'value': 400, 'unit': 'V'},
            'rated_current': {'op': 'min', 'value': 3, 'unit': 'A'},
            'poles': {'op': 'eq', 'value': 3, 'unit': 'poles'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        proposal = _by_req(result)['cb1']
        self.assertIn('5SY6303-7', _articles(proposal))
        self.assertEqual(proposal['source']['checked_date'], '2026-12-19')

    def test_motor_starter_and_vfd_stay_unresolved_without_printed_sccr(self):
        reqs = {'items': [
            _req('ms1', 'motor_starter', {
                'starter_type': {'op': 'eq', 'value': 'motor protector'},
                'sccr_ka': {'op': 'min', 'value': 10, 'unit': 'kA'},
            }),
            _req('vfd1', 'vfd', {
                'input_voltage_v': {'op': 'covers', 'value': 400, 'unit': 'V'},
                'rated_output_current_a': {'op': 'min', 'value': 3, 'unit': 'A'},
                'sccr_ka': {'op': 'min', 'value': 10, 'unit': 'kA'},
            }),
        ]}
        result = recommend_system([], self.catalog, reqs)
        proposals = _by_req(result)
        for rid, article in (('ms1', '3RV2011-1JA10'), ('vfd1', '6SL3210-5BE21-5UV0')):
            self.assertNotIn(article, _articles(proposals[rid]), rid)
            reasons = [r for e in proposals[rid]['excluded'] if e['article_number'] == article for r in e['reasons']]
            self.assertTrue(any('sccr_ka' in r for r in reasons), (rid, reasons))


class Issue32UL508AGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.by_article = _by_article(_catalog())

    def test_gate_blocks_sourced_circuit_breaker_without_uncited_ul489_listing(self):
        part = copy.deepcopy(self.by_article['5SY6303-7'])
        part['device_role'] = 'circuit_breaker'
        part['circuit_zone'] = 'branch'
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, [part])
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])


class Issue32HardwareBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = catalog_items(_catalog())

    def test_slice_items_are_browsable_by_article_and_search_text(self):
        hits = filter_items(self.items, '', '3RT2026-1AB00')
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]['product']['manufacturer'], 'Siemens')
        self.assertTrue(filter_items(self.items, '', 'sieportal.siemens.com'))


if __name__ == '__main__':
    unittest.main()
