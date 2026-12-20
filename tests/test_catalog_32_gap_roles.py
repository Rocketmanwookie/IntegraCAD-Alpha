"""Issue #32 final gap roles: remote_io (PROFINET ET 200SP head) and fuse_assembly (UL 248 cylindrical fuse links).

Seams: catalog validator + manifest scope, recommend_system, Hardware Browser categories.
Every entry cites a Siemens online page checked 2026-12-19; unprinted ratings stay null.
"""
from __future__ import annotations

import json
import unittest

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, categories, filter_items
from integracad.catalog import DEFAULT_CATALOG_MANIFEST, load_catalog, validate_catalog
from integracad.panel_configurator import recommend_system

NEW_REMOTE_IO = '6ES7155-6AU01-0BN0'
NEW_FUSES = ('3NW6004-1', '3NW6104-1')
S7_1200_G2_CPUS = (
    '6ES7212-1AG50-0XB0', '6ES7212-1BG50-0XB0', '6ES7212-1HG50-0XB0', '6ES7214-1AF50-0XB0',
    '6ES7214-1AH50-0XB0', '6ES7214-1HF50-0XB0', '6ES7214-1HH50-0XB0',
)
SRC = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-19'}


def _req(item_id, role, constraints, quantity=1):
    return {'id': item_id, 'role': role, 'quantity': quantity, 'source': SRC, 'constraints': constraints}


def _by_req(result):
    return {p['requirement_id']: p for p in result['proposals']}


def _articles(proposal):
    return [c['article_number'] for c in proposal['candidates']]


class GapRolesScopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.by_article = {p['article_number']: p for p in cls.catalog['products']}

    def test_scope_moves_remote_io_and_fuse_assembly_to_populated(self):
        scope = self.catalog['scope']
        populated, gaps = set(scope['populated_roles']), set(scope['open_catalog_gaps'])
        self.assertTrue({'remote_io', 'fuse_assembly'} <= populated)
        self.assertFalse({'remote_io', 'fuse_assembly'} & gaps)
        self.assertEqual(populated & gaps, set())

    def test_new_slice_registered_in_manifest(self):
        files = json.loads(DEFAULT_CATALOG_MANIFEST.read_text(encoding='utf-8'))['files']
        self.assertIn('io_fuse_gap_roles_32.json', files)

    def test_manifest_validates_with_zero_errors(self):
        self.assertEqual(validate_catalog(self.catalog), [])

    def test_remote_io_entry_cites_siemens_and_keeps_review_gates(self):
        p = self.by_article[NEW_REMOTE_IO]
        self.assertIn('remote_io', p['roles'])
        self.assertTrue(p['source']['url'].startswith('https://mall.industry.siemens.com/'))
        self.assertEqual(p['source']['checked_date'], '2026-12-19')
        self.assertEqual(p['generation'], 'S7-1200 G2')
        self.assertEqual(p['review_status'], 'needs_review')
        self.assertIs(p['coa_reviewed'], False)
        self.assertEqual(p['ul_status'], 'Unverified')
        self.assertEqual(p['hazloc_rating'], 'Unverified')
        self.assertEqual(sorted(p['compatible_cpu_ids']), sorted(S7_1200_G2_CPUS))

    def test_fuse_entries_cite_siemens_lv10_and_keep_ul_unresolved(self):
        for article in NEW_FUSES:
            with self.subTest(article=article):
                p = self.by_article[article]
                self.assertIn('fuse_assembly', p['roles'])
                self.assertTrue(p['source']['url'].startswith('https://cache.industry.siemens.com/'))
                self.assertEqual(p['source']['checked_date'], '2026-12-19')
                self.assertEqual(p['review_status'], 'needs_review')
                self.assertIs(p['coa_reviewed'], False)
                self.assertEqual(p['ul_status'], 'Unverified')
                self.assertIsNone(p['ul_ccn'])
                self.assertIsNone(p['ul_file_number'])
                self.assertEqual(p['properties']['fuse_class'], 'gG')
                self.assertEqual(p['properties']['rated_voltage'], {'value': 500 if article == NEW_FUSES[0] else 690, 'unit': 'V'})
                self.assertEqual(p['properties']['rated_current'], {'value': 4, 'unit': 'A'})
                self.assertIsNone(p['properties']['poles'])

    def test_validator_rejects_cpu_role_without_compatible_cpu_ids(self):
        import copy
        bad = copy.deepcopy(self.catalog)
        target = next(p for p in bad['products'] if p['article_number'] == NEW_REMOTE_IO)
        target['compatible_cpu_ids'] = []
        self.assertTrue(any('compatible_cpu_ids' in e for e in validate_catalog(bad)))


class GapRolesRecommenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()

    def test_fuse_assembly_unresolved_when_poles_not_stated(self):
        # Poles are not printed for 3NW6 links, so a requirement must still state them explicitly.
        reqs = {'items': [_req('f1', 'fuse_assembly', {
            'fuse_class': {'op': 'eq', 'value': 'gG'},
            'rated_voltage': {'op': 'min', 'value': 500, 'unit': 'V'},
            'rated_current': {'op': 'min', 'value': 4, 'unit': 'A'},
        })]}
        result = recommend_system([], self.catalog, reqs)
        self.assertTrue(any(u['role'] == 'fuse_assembly' and 'poles' in u['missing'] for u in result['unresolved']))

    def test_fuse_assembly_not_silently_met_when_printed_poles_absent(self):
        reqs = {'items': [_req('f2', 'fuse_assembly', {
            'fuse_class': {'op': 'eq', 'value': 'gG'},
            'poles': {'op': 'eq', 'value': 1, 'unit': 'poles'},
            'rated_voltage': {'op': 'min', 'value': 500, 'unit': 'V'},
            'rated_current': {'op': 'min', 'value': 4, 'unit': 'A'},
        })]}
        proposal = _by_req(recommend_system([], self.catalog, reqs))['f2']
        self.assertNotIn('3NW6004-1', _articles(proposal))
        reasons = [r for e in proposal['excluded'] if e['article_number'] == '3NW6004-1' for r in e['reasons']]
        self.assertTrue(any('poles' in r for r in reasons), reasons)

    def test_remote_io_power_voltage_covers_24V_and_still_excludes_without_it(self):
        reqs = {'cpu_id': '6ES7214-1AH50-0XB0', 'generation': 'S7-1200 G2', 'items': [_req('rio1', 'remote_io', {
            'protocols': {'op': 'contains', 'value': 'PROFINET'},
            'channel_capacity': {'op': 'capacity', 'value': {'io_modules': 16}, 'unit': 'count'},
            'power_voltage': {'op': 'covers', 'value': 24, 'unit': 'V'},
        })]}
        proposal = _by_req(recommend_system([], self.catalog, reqs))['rio1']
        self.assertIn(NEW_REMOTE_IO, _articles(proposal))
        reqs48 = {'cpu_id': '6ES7214-1AH50-0XB0', 'generation': 'S7-1200 G2', 'items': [_req('rio1b', 'remote_io', {
            'protocols': {'op': 'contains', 'value': 'PROFINET'},
            'channel_capacity': {'op': 'capacity', 'value': {'io_modules': 16}, 'unit': 'count'},
            'power_voltage': {'op': 'covers', 'value': 48, 'unit': 'V'},
        })]}
        proposal48 = _by_req(recommend_system([], self.catalog, reqs48))['rio1b']
        self.assertNotIn(NEW_REMOTE_IO, _articles(proposal48))
        reasons = [r for e in proposal48['excluded'] if e['article_number'] == NEW_REMOTE_IO for r in e['reasons']]
        self.assertTrue(any('power_voltage' in r for r in reasons), reasons)

    def test_remote_io_cpu_and_protocol_match_is_evaluated_before_power(self):
        # Compatibility with a listed S7-1200 G2 CPU must pass; only the unprinted power fact excludes.
        reqs = {'cpu_id': '6ES7214-1AH50-0XB0', 'generation': 'S7-1200 G2', 'items': [_req('rio2', 'remote_io', {
            'protocols': {'op': 'contains', 'value': 'PROFINET'},
            'channel_capacity': {'op': 'capacity', 'value': {'io_modules': 16}, 'unit': 'count'},
            'power_voltage': {'op': 'covers', 'value': 24, 'unit': 'V'},
        })]}
        proposal = _by_req(recommend_system([], self.catalog, reqs))['rio2']
        reasons = [r for e in proposal['excluded'] if e['article_number'] == NEW_REMOTE_IO for r in e['reasons']]
        self.assertNotIn('exact CPU compatibility', reasons)
        self.assertNotIn('protocols constraint', reasons)
        self.assertNotIn('channel_capacity constraint', reasons)


class GapRolesHardwareBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = catalog_items(load_catalog())

    def test_categories_include_remote_io_and_fuse_assembly(self):
        cats = categories(self.items)
        self.assertIn('Remote I/O', cats)
        self.assertIn('Fuse assembly', cats)

    def test_remote_io_and_fuse_browsable_by_category(self):
        remote = filter_items(self.items, 'Remote I/O', '')
        self.assertTrue(any(h['article_number'] == NEW_REMOTE_IO for h in remote))
        fuses = filter_items(self.items, 'Fuse assembly', '')
        self.assertEqual({h['article_number'] for h in fuses}, set(NEW_FUSES))


if __name__ == '__main__':
    unittest.main()
