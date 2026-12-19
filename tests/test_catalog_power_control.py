"""Power & control catalog slice: sourced roles populated, the rest stay explicit open gaps.

Seams: validate_catalog (governance + schema), recommend_system (per-role candidates),
and the Hardware Browser default manifest path.
"""
from __future__ import annotations

import unittest

from freecad.IntegraCADAlpha.hardware_browser import catalog_items, default_hardware_catalog_path, read_catalog
from integracad.catalog import REPO_ROOT, load_catalog, validate_catalog
from integracad.panel_configurator import recommend_system

SRC = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-19'}
CHECKED = '2026-12-19'

NEW_ROLES = ('dc_ups', 'dc_circuit_protector', 'thermal_ac_hx', 'door_interface_port')
STILL_OPEN = (
    'control_transformer', 'power_meter', 'power_monitor_relay', 'signal_conditioner', 'ssr',
    'soft_starter', 'servo_drive', 'communications', 'network_gateway', 'thin_client', 'horn',
    'thermal_control', 'thermal_cooling',
)


class PowerControlScopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.scope = cls.catalog['scope']
        cls.by_article = {p['article_number']: p for p in cls.catalog['products']}

    def test_new_roles_move_from_gaps_to_populated(self):
        for role in NEW_ROLES:
            self.assertIn(role, self.scope['populated_roles'], role)
            self.assertNotIn(role, self.scope['open_catalog_gaps'], role)

    def test_unsourced_roles_stay_open_gaps(self):
        for role in STILL_OPEN:
            self.assertIn(role, self.scope['open_catalog_gaps'], role)
            self.assertNotIn(role, self.scope['populated_roles'], role)

    def test_every_populated_role_has_a_product_and_no_gap_has_one(self):
        roles_in_products = {r for p in self.catalog['products'] for r in p['roles']}
        self.assertTrue(set(self.scope['populated_roles']).issubset(roles_in_products))
        self.assertEqual(roles_in_products & set(self.scope['open_catalog_gaps']), set())

    def test_validator_reports_zero_errors(self):
        self.assertEqual(validate_catalog(self.catalog), [])


class PowerControlProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.products = [p for p in cls.catalog['products'] if set(p['roles']) & set(NEW_ROLES)]

    def test_new_products_are_cited_to_manufacturer_pages_with_checked_date(self):
        self.assertGreaterEqual(len(self.products), 4)
        for product in self.products:
            src = product['source']
            self.assertTrue(src.get('url') or src.get('document'), product['id'])
            self.assertTrue(src.get('locator'), product['id'])
            self.assertEqual(src.get('checked_date'), CHECKED, product['id'])
            self.assertIn(product['manufacturer'], ('Siemens', 'Phoenix Contact', 'Rittal', 'Grace Technologies'))

    def test_governance_fields_are_not_certified(self):
        for product in self.products:
            self.assertEqual(product['review_status'], 'needs_review', product['id'])
            self.assertFalse(product['coa_reviewed'], product['id'])
            self.assertIsNone(product.get('ul_ccn'), product['id'])
            self.assertEqual(product['hazloc_rating'], 'Unverified', product['id'])

    def test_no_unitless_numeric_ratings(self):
        for product in self.products:
            for key, value in product['properties'].items():
                self.assertFalse(
                    isinstance(value, (int, float)) and not isinstance(value, bool),
                    f"{product['id']}.{key} is unitless",
                )


class PowerControlRecommenderSeamTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()

    def _articles(self, role, constraints):
        req = {'items': [{'id': 'r1', 'role': role, 'quantity': 1, 'source': SRC, 'constraints': constraints}]}
        result = recommend_system([], self.catalog, req)
        proposals = [p for p in result['proposals'] if p['requirement_id'] == 'r1']
        return {c['article_number'] for c in proposals[0]['candidates']} if proposals else set()

    def test_dc_ups_requirement_resolves_to_sourced_siemens_buffer_module(self):
        found = self._articles('dc_ups', {
            'ups_type': {'op': 'eq', 'value': 'DC UPS buffer module'},
            'rated_voltage_dc': {'op': 'eq', 'value': 24, 'unit': 'V'},
            'rated_current_a': {'op': 'min', 'value': 20, 'unit': 'A'},
        })
        self.assertIn('6EP4136-3AB00-0AY0', found)

    def test_dc_circuit_protector_requirement_resolves_to_phoenix_cbmc(self):
        found = self._articles('dc_circuit_protector', {
            'channels': {'op': 'min', 'value': 4, 'unit': 'count'},
            'rated_voltage_dc': {'op': 'eq', 'value': 24, 'unit': 'V'},
        })
        self.assertIn('2910410', found)

    def test_open_role_requirement_stays_unresolved_not_silently_proposed(self):
        req = {'items': [{'id': 'ss', 'role': 'soft_starter', 'quantity': 1, 'source': SRC, 'constraints': {
            'input_voltage_v': {'op': 'covers', 'value': 480, 'unit': 'V'},
            'rated_output_current_a': {'op': 'min', 'value': 40, 'unit': 'A'},
        }}]}
        result = recommend_system([], self.catalog, req)
        self.assertTrue(any(u['role'] == 'soft_starter' for u in result['unresolved']))


class PowerControlHardwareBrowserSeamTests(unittest.TestCase):
    def test_default_manifest_loads_new_sourced_products(self):
        path = default_hardware_catalog_path(root=REPO_ROOT)
        items = catalog_items(read_catalog(path))
        ids = {i.get('article_number') or i.get('id') for i in items}
        for article in ('6EP4136-3AB00-0AY0', '2910410', '3187930'):
            self.assertIn(article, ids, article)


if __name__ == '__main__':
    unittest.main()
