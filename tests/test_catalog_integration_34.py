"""End-to-end integration checks for Ticket #34 against the loaded Sourced Hardware Catalog.

Runs the Configurator, panel recommender, UL 508A Listing Gate, and Hardware
Browser directly on the shipped manifest (no mocked provenance or ratings).
Roles without sourced products are asserted as explicit open gaps rather than
silently passing.
"""
from __future__ import annotations

import unittest
from pathlib import Path

from freecad.IntegraCADAlpha.hardware_browser import (
    catalog_items,
    categories,
    default_hardware_catalog_path,
    filter_items,
    read_catalog,
)
from integracad.catalog import (
    LEGACY_SAMPLE_CATALOG,
    REPO_ROOT,
    load_catalog,
)
from integracad.configurator import run_s7_1200_configurator
from integracad.engineering import BLOCKED, PROPOSED
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

SRC = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-14'}

CASE1_ROLES = ('remote_io', 'terminal_strip', 'wire_duct', 'din_rail', 'pushbutton', 'indicator', 'stack_light')
CASE2_ROLES = (
    'disconnect', 'interlock', 'power_distribution_block', 'circuit_breaker', 'fuse_assembly',
    'supplementary_protector', 'motor_starter', 'contactor', 'overload_relay', 'vfd', 'relay',
)
CASE3_ROLES = ('safety_controller', 'safety_contactor', 'safety_device', 'spd')


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


def _by_req(result):
    return {p['requirement_id']: p for p in result['proposals']}


def _articles(proposal):
    return {c['article_number'] for c in proposal['candidates']}


class CatalogCoverageAuditTests(unittest.TestCase):
    """Maps populated core roles and open gaps against the 13 Control Panel Standard subsystems."""

    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.scope = cls.catalog['scope']
        cls.populated = set(cls.scope['populated_roles'])
        cls.gaps = set(cls.scope['open_catalog_gaps'])

    def test_every_subsystem_role_is_populated_or_listed_as_gap(self):
        self.assertEqual(len(STANDARD_PANEL_SUBSYSTEMS), 13)
        for key, sub in STANDARD_PANEL_SUBSYSTEMS.items():
            for role in sub['roles']:
                self.assertTrue(
                    role in self.populated or role in self.gaps,
                    f'{key}: role {role!r} is neither populated nor an open gap',
                )

    def test_populated_roles_have_at_least_one_catalog_product_and_gaps_have_none(self):
        roles_in_products = {r for p in self.catalog['products'] for r in p['roles']}
        self.assertTrue(self.populated.issubset(roles_in_products))
        self.assertEqual(roles_in_products & self.gaps, set())

    def test_case_roles_are_accounted_for_as_populated_or_open_gaps(self):
        for role in CASE1_ROLES + CASE2_ROLES + CASE3_ROLES:
            self.assertTrue(role in self.populated or role in self.gaps, role)


class ProjectCase1ConveyorIntegrationTests(unittest.TestCase):
    """Conveyor + mixed local/remote/network I/O + HMI."""

    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.by_article = {p['article_number']: p for p in cls.catalog['products']}

    def test_g2_station_budgets_and_proposals_from_loaded_catalog(self):
        records = [
            _rec('p1', 'CI_Project', ul508a_enabled=False, spare_fraction=0.2),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec('s3', 'CI_Signal', signal_class='AI', interface='4-20mA', quantity=4),
            _rec('hmi1', 'CI_Device', 'KTP900 Basic', dc_power_included=True,
                 current_a={'value': 0.23, 'unit': 'A'}, quantity=1),
        ]
        res = run_s7_1200_configurator(records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(res['status'], PROPOSED, res['issues'])
        self.assertEqual(res['plc_station']['selected']['cpu'], '6ES7214-1AH50-0XB0')
        self.assertEqual(res['power_budgets']['backplane_5v_dc_ma'], 75.0)
        self.assertAlmostEqual(res['power_budgets']['field_and_load_24v_dc_a'], 0.23)
        self.assertGreaterEqual(res['power_budgets']['recommended_24v_psu_min_a'], 0.28)

    def test_hmi_switch_psu_and_enclosure_proposals_resolve_to_sourced_candidates(self):
        reqs = {
            'cpu_id': '6ES7214-1AH50-0XB0',
            'generation': 'S7-1200 G2',
            'items': [
                {'id': 'hmi_main', 'role': 'hmi', 'quantity': 1, 'source': SRC,
                 'constraints': {'protocols': {'op': 'contains', 'value': ['PROFINET']},
                                 'power_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'}}},
                {'id': 'sw', 'role': 'network_switch', 'quantity': 1, 'source': SRC,
                 'constraints': {'port_count_copper': {'op': 'min', 'value': 5, 'unit': 'count'},
                                 'managed': {'op': 'eq', 'value': False}}},
                {'id': 'psu', 'role': 'power_supply', 'quantity': 1, 'source': SRC,
                 'constraints': {'input_voltage': {'op': 'covers', 'value': 120, 'unit': 'V'},
                                 'output_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                                 'rated_current': {'op': 'min', 'value': 7.5, 'unit': 'A'}}},
            ],
        }
        result = recommend_system([], self.catalog, reqs)
        proposals = _by_req(result)
        self.assertTrue(_articles(proposals['hmi_main']))
        self.assertEqual(_articles(proposals['sw']), {'6GK5005-0BA00-1AB2'})
        self.assertTrue(_articles(proposals['psu']))
        for proposal in proposals.values():
            for cand in proposal['candidates']:
                self.assertEqual(cand['review_status'], 'needs_review')

    def test_remote_io_is_populated_by_issue32_gap_slice_not_a_gap(self):
        # Issue #32 gap roles: remote_io is now populated (io_fuse_gap_roles_32.json) and no longer a gap.
        self.assertNotIn('remote_io', self.catalog['scope']['open_catalog_gaps'])
        self.assertIn('remote_io', self.catalog['scope']['populated_roles'])
        self.assertTrue([p for p in self.catalog['products'] if 'remote_io' in p['roles']])

    def test_ul508a_gate_reports_blocked_for_case1_parts_without_certifying(self):
        parts = [
            self.by_article['6ES7214-1AH50-0XB0'],
            self.by_article['6EP3336-7SB00-3AX0'],
            self.by_article['6AV2123-2DB03-0AX0'],
            self.by_article['6GK5005-0BA00-1AB2'],
        ]
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, parts)
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])
        self.assertEqual(report['compliant_parts'], [])


class ProjectCase2ControlledLoadIntegrationTests(unittest.TestCase):
    """Multi-load Controlled-Load panel: roles with no sourced products yet are explicit gaps."""

    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.gaps = set(cls.catalog['scope']['open_catalog_gaps'])

    def test_controlled_load_and_protection_roles_are_listed_as_open_gaps(self):
        # Issue #32 populated the 7 roles with manufacturer-cited entries; the rest stay open gaps.
        populated_now = {'disconnect', 'interlock', 'circuit_breaker', 'motor_starter', 'contactor', 'overload_relay', 'vfd',
                        'power_distribution_block', 'supplementary_protector', 'relay', 'fuse_assembly'}
        still_gaps = [r for r in CASE2_ROLES if r not in populated_now]
        missing = [r for r in still_gaps if r not in self.gaps]
        self.assertEqual(missing, [], 'Case 2 roles populated: move them out of gaps and add tests')
        self.assertEqual(sorted(set(CASE2_ROLES) & self.gaps), sorted(still_gaps))

    def test_controlled_load_roles_have_only_issue32_candidates(self):
        populated_case2 = sorted(
            {r for p in self.catalog['products'] for r in p['roles']} & set(CASE2_ROLES)
        )
        self.assertEqual(populated_case2, ['circuit_breaker', 'contactor', 'disconnect', 'fuse_assembly', 'interlock',
                                           'motor_starter', 'overload_relay', 'power_distribution_block',
                                           'relay', 'supplementary_protector', 'vfd'])

    def test_recommender_reports_unresolved_not_silent_proposal_for_controlled_load_requirement(self):
        reqs = {'items': [{'id': 'vfd_1', 'role': 'vfd', 'quantity': 1, 'source': SRC,
                           'constraints': {}}]}
        result = recommend_system([], self.catalog, reqs)
        self.assertEqual(result['status'], 'blocked_missing_input')
        self.assertTrue(any(u['role'] == 'vfd' for u in result['unresolved']))


class ProjectCase3SafetyIntegrationTests(unittest.TestCase):
    """Category 3 safety panel: F-CPU, standalone 3SK safety controller, and SPD gaps."""

    @classmethod
    def setUpClass(cls):
        cls.catalog = load_catalog()
        cls.by_article = {p['article_number']: p for p in cls.catalog['products']}

    def test_fail_safe_cpu_selected_for_category3_and_no_onboard_fdi_fabricated(self):
        records = [
            _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=False,
                 safety_category_3_requested=True),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec('sc1', 'CI_SafetyCircuit', 'E-Stop Zone 1', function='estop', stop_category='Category 0',
                 target_category='Category 3', dual_channel=True, edm_monitored=True, ccf_score=70,
                 reset_behavior='monitored_manual'),
            _rec('spd1', 'CI_Device', 'Main SPD', device_role='spd', ul_ccn='VZCA', sccr_ka=50),
        ]
        res = run_s7_1200_configurator(records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(res['status'], PROPOSED, res['issues'])
        self.assertFalse(res['certified'])
        selected = res['plc_station']['selected']['cpu']
        self.assertTrue(self.by_article[selected]['safety_rated'], 'Cat 3 solver must be safety-rated')

        fdi = run_s7_1200_configurator(
            records + [_rec('fdi', 'CI_Signal', signal_class='FDI', interface='24VDC', quantity=4)],
            self.catalog, generation='S7-1200 G2',
        )
        self.assertEqual(fdi['status'], BLOCKED)
        self.assertIsNone(fdi['plc_station']['selected'])

    def test_standalone_3sk_safety_controller_proposed_with_sourced_ratings(self):
        reqs = {'items': [{'id': 'sc', 'role': 'safety_controller', 'quantity': 1, 'source': SRC,
                           'constraints': {'controller_type': {'op': 'eq', 'value': 'safety_relay'},
                                           'max_category': {'op': 'eq', 'value': 'Cat 4'},
                                           'max_pl': {'op': 'eq', 'value': 'PLe'}}}]}
        result = recommend_system([], self.catalog, reqs)
        proposal = _by_req(result)['sc']
        self.assertIn('3SK2112-1AA10', _articles(proposal))
        part = self.by_article['3SK2112-1AA10']
        self.assertEqual(part['ul_status'], 'Unverified')
        self.assertIsNone(part['ul_ccn'])

    def test_safety_contactor_is_populated_by_issue33_slice(self):
        # Issue #33 populated safety_contactor (Siemens 3TF6833-8DB4); it is no longer an open gap.
        gaps = set(self.catalog['scope']['open_catalog_gaps'])
        self.assertNotIn('safety_contactor', gaps)
        self.assertTrue([p for p in self.catalog['products'] if 'safety_contactor' in p['roles']])

    def test_ul508a_gate_blocks_safety_parts_without_certifying(self):
        parts = [self.by_article['6ES7214-1AF50-0XB0'], self.by_article['3SK2112-1AA10']]
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, parts)
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])


class LegacyAndBrowserCompatibilityTests(unittest.TestCase):
    def test_default_hardware_browser_resolves_to_manifest_and_loads_all_products(self):
        path = default_hardware_catalog_path(root=REPO_ROOT)
        self.assertEqual(Path(path).resolve(), (REPO_ROOT / 'catalogs' / 'index.json').resolve())
        catalog = read_catalog(path)
        items = catalog_items(catalog)
        self.assertEqual(len(items), len(load_catalog()['products']))
        self.assertIn('Network switch', categories(items))
        self.assertEqual(len(filter_items(items, 'Safety controller', '3SK')), 1)

    def test_saved_legacy_sample_path_is_honored_and_remains_untouched(self):
        self.assertTrue(LEGACY_SAMPLE_CATALOG.is_file())
        path = default_hardware_catalog_path(str(LEGACY_SAMPLE_CATALOG), root=REPO_ROOT)
        self.assertEqual(Path(path).resolve(), LEGACY_SAMPLE_CATALOG.resolve())
        legacy = read_catalog(path)
        items = catalog_items(legacy)
        self.assertEqual(len(items), 5)
        self.assertEqual(len(legacy['products']), 5)
        self.assertTrue(categories(items))


if __name__ == '__main__':
    unittest.main()
