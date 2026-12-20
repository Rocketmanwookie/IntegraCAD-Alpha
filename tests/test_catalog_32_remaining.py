"""Issue #32 remaining roles: distribution block, supplementary protector, relay.

Seams: catalog validator + manifest scope, recommend_system, evaluate_ul508a_listing_gate
(UL 1077 hard-block in branch/feeder slots), and the Hardware Browser. Every populated
product cites a manufacturer product page checked 2026-12-19; unprinted ratings stay null.
fuse_assembly and remote_io remain open gaps (no cited assembly rating / S7-1200 G2 compatibility yet).
"""
from __future__ import annotations

import copy
import json
import unittest

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, filter_items
from integracad.catalog import DEFAULT_CATALOG_MANIFEST, load_catalog, validate_catalog
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

NEW_ARTICLES = {'2966171', '3273198', 'FAZ-D10/2'}
NEW_ROLES = ('power_distribution_block', 'supplementary_protector', 'relay')
STILL_OPEN = ('soft_starter', 'servo_drive')
SRC = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-19'}


def _req(item_id, role, constraints, quantity=1):
    return {'id': item_id, 'role': role, 'quantity': quantity, 'source': SRC, 'constraints': constraints}


def _by_req(result):
    return {p['requirement_id']: p for p in result['proposals']}


def _articles(proposal):
    return [c['article_number'] for c in proposal['candidates']]


class Issue32RemainingScopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.by_article = {p['article_number']: p for p in cls.catalog['products']}

    def test_scope_moves_new_roles_to_populated_and_keeps_remaining_gaps_open(self):
        scope = self.catalog['scope']
        populated, gaps = set(scope['populated_roles']), set(scope['open_catalog_gaps'])
        self.assertTrue(set(NEW_ROLES) <= populated)
        self.assertTrue(set(STILL_OPEN) <= gaps)
        self.assertEqual(populated & gaps, set())

    def test_new_slice_is_registered_in_manifest(self):
        files = json.loads(DEFAULT_CATALOG_MANIFEST.read_text(encoding='utf-8'))['files']
        self.assertIn('distribution_relay_protection_32.json', files)

    def test_new_products_present_with_cited_manufacturer_provenance(self):
        self.assertTrue(NEW_ARTICLES <= set(self.by_article))
        expected_host = {
            '2966171': 'https://www.phoenixcontact.com/',
            '3273198': 'https://www.phoenixcontact.com/',
            'FAZ-D10/2': 'https://www.eaton.com/',
        }
        for article in NEW_ARTICLES:
            with self.subTest(article=article):
                p = self.by_article[article]
                self.assertTrue(p['source']['url'].startswith(expected_host[article]), p['source'])
                self.assertTrue(p['source']['locator'].strip())
                self.assertEqual(p['source']['checked_date'], '2026-12-19')
                self.assertEqual(p['review_status'], 'needs_review')
                self.assertIs(p['coa_reviewed'], False)
                self.assertEqual(p['hazloc_rating'], 'Unverified')

    def test_full_manifest_validates_with_zero_errors(self):
        self.assertEqual(validate_catalog(self.catalog), [])

    def test_validator_rejects_unitless_relay_coil_voltage(self):
        bad = copy.deepcopy(self.catalog)
        target = next(p for p in bad['products'] if p['article_number'] == '2966171')
        target['properties']['coil_voltage'] = 24
        self.assertTrue(any('unitless numeric rating' in e for e in validate_catalog(bad)))

    def test_validator_rejects_missing_required_fact_for_distribution_block(self):
        bad = copy.deepcopy(self.catalog)
        target = next(p for p in bad['products'] if p['article_number'] == '3273198')
        del target['properties']['sccr_ka']
        self.assertTrue(any("missing required property 'sccr_ka'" in e for e in validate_catalog(bad)))


class Issue32RemainingRecommenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()

    def test_relay_recommended_from_printed_24vdc_coil_and_250v_6a_contact(self):
        reqs = {'items': [_req('r1', 'relay', {
            'coil_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
            'contact_voltage': {'op': 'min', 'value': 250, 'unit': 'V'},
            'contact_current': {'op': 'min', 'value': 5, 'unit': 'A'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertIn('2966171', _articles(_by_req(result)['r1']))

    def test_distribution_block_excluded_not_silent_when_printed_sccr_and_poles_absent(self):
        # 3273198 prints 690 V / 24 A only; poles and SCCR are null, so a full-requirement match must not pass.
        reqs = {'items': [_req('pdb1', 'power_distribution_block', {
            'poles': {'op': 'eq', 'value': 1, 'unit': 'poles'},
            'rated_voltage': {'op': 'min', 'value': 600, 'unit': 'V'},
            'rated_current': {'op': 'min', 'value': 20, 'unit': 'A'},
            'sccr_ka': {'op': 'min', 'value': 10, 'unit': 'kA'},
        })]}
        proposal = _by_req(recommend_system([], self.catalog, reqs))['pdb1']
        self.assertNotIn('3273198', _articles(proposal))
        reasons = [r for e in proposal['excluded'] if e['article_number'] == '3273198' for r in e['reasons']]
        self.assertTrue(any('poles' in r or 'sccr_ka' in r for r in reasons), reasons)

    def test_distribution_block_unresolved_without_full_fact_set(self):
        reqs = {'items': [_req('pdb2', 'power_distribution_block', {
            'rated_voltage': {'op': 'min', 'value': 600, 'unit': 'V'},
            'rated_current': {'op': 'min', 'value': 20, 'unit': 'A'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertTrue(any(u['role'] == 'power_distribution_block' for u in result['unresolved']))

    def test_supplementary_protector_excluded_when_printed_voltage_absent(self):
        # Voltage is not printed on the cited Eaton page: a voltage constraint must not be silently met.
        reqs = {'items': [_req('sp1', 'supplementary_protector', {
            'poles': {'op': 'eq', 'value': 2, 'unit': 'poles'},
            'rated_voltage': {'op': 'min', 'value': 240, 'unit': 'V'},
            'rated_current': {'op': 'eq', 'value': 10, 'unit': 'A'},
        })]}
        proposal = _by_req(recommend_system([], self.catalog, reqs))['sp1']
        self.assertNotIn('FAZ-D10/2', _articles(proposal))
        reasons = [r for e in proposal['excluded'] if e['article_number'] == 'FAZ-D10/2' for r in e['reasons']]
        self.assertTrue(any('rated_voltage' in r for r in reasons), reasons)


class Issue32RemainingUL508AGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.by_article = {p['article_number']: p for p in load_catalog()['products']}

    def _gate(self, zone):
        part = copy.deepcopy(self.by_article['FAZ-D10/2'])
        part['device_role'] = 'supplementary_protector'
        part['circuit_zone'] = zone
        return evaluate_ul508a_listing_gate({'ul508a_enabled': True}, [part])

    def test_gate_hard_blocks_sourced_ul1077_protector_in_branch_slot(self):
        report = self._gate('branch')
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])
        self.assertTrue(any(b['code'] == 'ul1077_in_branch_or_feeder_slot' for b in report['blockers']))

    def test_gate_hard_blocks_sourced_ul1077_protector_in_feeder_slot(self):
        report = self._gate('feeder')
        self.assertTrue(any(b['code'] == 'ul1077_in_branch_or_feeder_slot' for b in report['blockers']))


class Issue32RemainingHardwareBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = catalog_items(load_catalog())

    def test_new_slice_items_browsable_by_article(self):
        for article in ('2966171', '3273198', 'FAZ-D10/2'):
            with self.subTest(article=article):
                hits = filter_items(self.items, '', article)
                self.assertEqual(len(hits), 1)

    def test_new_slice_items_searchable_by_cited_host(self):
        hits = filter_items(self.items, '', 'eaton.com/us/en-us/skuPage')
        self.assertTrue(any(h['product']['article_number'] == 'FAZ-D10/2' for h in hits))


if __name__ == '__main__':
    unittest.main()
