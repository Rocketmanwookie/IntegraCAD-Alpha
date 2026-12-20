"""Vertical-slice tests for Ticket #30: local Siemens S7-1200 G2, SITOP, HMI, and SCALANCE catalog slices."""
from __future__ import annotations

import unittest

from freecad.IntegraCADAlpha.hardware_browser import (
    catalog_items,
    categories,
    default_hardware_catalog_path,
    filter_items,
    read_catalog,
)
from integracad.catalog import load_catalog, require_valid_catalog, validate_catalog
from integracad.configurator import run_s7_1200_configurator
from integracad.engineering import BLOCKED, PROPOSED
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

CLASSIC_SB_ARTICLES = frozenset({
    '6ES7221-3AD30-0XB0',
    '6ES7221-3BD30-0XB0',
    '6ES7222-1AD30-0XB0',
    '6ES7222-1BD30-0XB0',
    '6ES7223-0BD30-0XB0',
})

EXPECTED_G2_CPUS = frozenset({
    '6ES7212-1AG50-0XB0',
    '6ES7212-1BG50-0XB0',
    '6ES7212-1HG50-0XB0',
    '6ES7214-1AF50-0XB0',
    '6ES7214-1AH50-0XB0',
    '6ES7214-1HF50-0XB0',
    '6ES7214-1HH50-0XB0',
})

EXPECTED_G2_F_CPUS = frozenset({
    '6ES7214-1AF50-0XB0',
    '6ES7214-1HF50-0XB0',
})

EXPECTED_G2_SBS = frozenset({
    '6ES7221-3BF50-0XB0',
    '6ES7222-5BF50-0XB0',
    '6ES7223-7AF50-0XB0',
    '6ES7223-7BF50-0XB0',
    '6ES7231-4HD50-0XB0',
    '6ES7232-4HD50-0XB0',
    '6ES7233-4HD50-0XB0',
})

EXPECTED_SITOP_PSUS = frozenset({
    '6EP3333-4SB00-3AX0',
    '6EP3333-4SC00-3AX0',
    '6EP3333-7SB00-0AX0',
    '6EP3336-7SB00-3AX0',
    '6EP3337-8SB00-0AY0',
    '6EP3337-8SC00-0AY0',
    '6EP3433-7SC00-0AX0',
    '6EP3434-7SB00-3AX0',
})

EXPECTED_HMIS = frozenset({
    '6AV2123-2DB03-0AX0',
    '6AV2123-2JB03-0AX0',
    '6AV2123-3GB32-0AW0',
    '6AV2123-3KB32-0AW0',
})

EXPECTED_SCALANCE = frozenset({
    '6GK5005-0BA00-1AB2',
    '6GK5206-2BS00-2FC2',
    '6GK5206-2GS00-2AC2',
    '6GK5206-2GS00-2TC2',
    '6GK5208-0BA00-2FC2',
    '6GK5216-4GS00-2AC2',
    '6GK5216-4GS00-2TC2',
})


def _rec(rid: str, kind: str, label: str | None = None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class SiemensLocalCatalogIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()
        self.by_article = {p['article_number']: p for p in self.catalog['products']}

    def test_manifest_slices_validate_and_populate_expected_siemens_articles(self):
        self.assertEqual(validate_catalog(self.catalog, repo_seed=True), [])
        self.assertIs(require_valid_catalog(self.catalog, repo_seed=True), self.catalog)

        self.assertIn('s7_1200_g2.json', self.catalog['source_files'])
        self.assertIn('power_supply.json', self.catalog['source_files'])
        self.assertIn('hmi_network.json', self.catalog['source_files'])

        articles = set(self.by_article)
        for expected in (
            EXPECTED_G2_CPUS,
            EXPECTED_G2_SBS,
            EXPECTED_SITOP_PSUS,
            EXPECTED_HMIS,
            EXPECTED_SCALANCE,
        ):
            self.assertTrue(expected.issubset(articles), f'Missing articles: {sorted(expected - articles)}')

        # S7-1200 Classic Signal Boards (...30-0XB0) must NEVER be mixed into S7-1200 G2 catalog
        self.assertEqual(articles & CLASSIC_SB_ARTICLES, set())

        # Manifest role scope remains disjoint and complete across all 62 canonical roles
        all_standard_roles = {
            role
            for sub in STANDARD_PANEL_SUBSYSTEMS.values()
            for role in sub['roles']
        }
        populated = set(self.catalog['scope']['populated_roles'])
        gaps = set(self.catalog['scope']['open_catalog_gaps'])
        self.assertEqual(populated | gaps, all_standard_roles)
        self.assertEqual(populated & gaps, set())
        self.assertTrue({'plc_cpu', 'plc_module', 'power_supply', 'hmi', 'network_switch'}.issubset(populated))

    def test_only_verified_fail_safe_f_cpus_have_safety_rated_true(self):
        for art in EXPECTED_G2_CPUS:
            prod = self.by_article[art]
            if art in EXPECTED_G2_F_CPUS:
                self.assertTrue(prod['safety_rated'], f'{art} should be safety_rated=True')
                self.assertEqual(prod['properties'].get('max_pl'), 'PLe')
                self.assertEqual(prod['properties'].get('max_sil'), 'SIL 3')
            else:
                self.assertFalse(prod['safety_rated'], f'{art} is a standard CPU and must have safety_rated=False')


class SiemensLocalConfiguratorSeamTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()

    def test_configurator_selects_standard_g2_cpus_and_modules_with_dual_power_budgets(self):
        # Compact 1212C station (onboard 8 DI / 6 DO satisfies 6 DI + 4 DO with 20% spare -> 8 DI + 5 DO)
        small_records = [
            _rec('p1', 'CI_Project', ul508a_enabled=False, spare_fraction=0.2),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=6),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=4),
        ]
        small = run_s7_1200_configurator(small_records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(small['status'], PROPOSED, small['issues'])
        self.assertEqual(small['plc_station']['selected']['cpu'], '6ES7212-1AG50-0XB0')
        self.assertEqual(small['plc_station']['selected']['modules'], [])
        self.assertEqual(small['power_budgets']['backplane_5v_dc_ma'], 0.0)

        # Standard 1214C station with local SM 1231 analog module and 24 V field load
        med_records = [
            _rec('p1', 'CI_Project', ul508a_enabled=False, spare_fraction=0.2),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec('s3', 'CI_Signal', signal_class='AI', interface='4-20mA', quantity=4),
            _rec(
                'hmi1',
                'CI_Device',
                'KTP900 Basic',
                dc_power_included=True,
                current_a={'value': 0.23, 'unit': 'A'},
                quantity=1,
            ),
        ]
        med = run_s7_1200_configurator(med_records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(med['status'], PROPOSED, med['issues'])
        self.assertEqual(med['plc_station']['selected']['cpu'], '6ES7214-1AH50-0XB0')
        self.assertEqual(med['plc_station']['selected']['modules'], ['6ES7231-4HF50-0XB0'])
        self.assertEqual(med['power_budgets']['backplane_5v_dc_ma'], 75.0)
        self.assertAlmostEqual(med['power_budgets']['field_and_load_24v_dc_a'], 0.23)
        self.assertGreaterEqual(med['power_budgets']['recommended_24v_psu_min_a'], 0.28)

    def test_configurator_selects_verified_f_cpu_for_category_3_safety_and_never_invents_onboard_f_io(self):
        cat3_records = [
            _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=False, safety_category_3_requested=True),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec(
                'sc1',
                'CI_SafetyCircuit',
                'E-Stop Zone 1',
                function='estop',
                stop_category='Category 0',
                target_category='Category 3',
                dual_channel=True,
                edm_monitored=True,
                ccf_score=70,
                reset_behavior='monitored_manual',
            ),
            _rec('spd1', 'CI_Device', 'Main SPD', device_role='spd', ul_ccn='VZCA', sccr_ka=50),
        ]
        res = run_s7_1200_configurator(cat3_records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(res['status'], PROPOSED, res['issues'])
        self.assertFalse(res['certified'])
        self.assertEqual(res['plc_station']['selected']['cpu'], '6ES7214-1AF50-0XB0')

        # Requesting fail-safe FDI channels must NOT fabricate onboard FDI channels on CPU 1214FC
        fdi_records = list(cat3_records) + [
            _rec('s_fdi', 'CI_Signal', signal_class='FDI', interface='24VDC', quantity=4),
        ]
        fdi_res = run_s7_1200_configurator(fdi_records, self.catalog, generation='S7-1200 G2')
        self.assertEqual(fdi_res['status'], BLOCKED)
        self.assertIsNone(fdi_res['plc_station']['selected'])


class SiemensLocalPanelRecommenderSeamTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()
        self.src = {'document': 'Project basis', 'locator': 'Rev A', 'checked_date': '2026-12-14'}

    def test_recommend_system_matches_sitop_psus_with_dc_power_policy_and_3phase_input(self):
        dc_loads = [
            _rec(
                'd1',
                'CI_Device',
                '24V Load Group',
                dc_power_included=True,
                power_voltage={'value': 24, 'unit': 'V'},
                current_a={'value': 6.0, 'unit': 'A'},
                quantity=1,
                source=self.src,
            ),
        ]
        # 6 A * 1.25 / 1.0 = 7.5 A required -> matches 20 A and 40 A 1-phase PSUs (excludes 5 A models)
        reqs_1ac = {
            'policies': {
                'dc_power': {
                    'voltage': {'value': 24, 'unit': 'V'},
                    'headroom_fraction': 0.25,
                    'derating': 1.0,
                    'source': self.src,
                }
            },
            'items': [
                {
                    'role': 'power_supply',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'input_voltage': {'op': 'covers', 'value': 120, 'unit': 'V'},
                    },
                },
            ],
        }
        res_1ac = recommend_system(dc_loads, self.catalog, reqs_1ac)
        psu_1ac = next(p for p in res_1ac['proposals'] if p['role'] == 'power_supply')
        arts_1ac = {c['article_number'] for c in psu_1ac['candidates']}
        self.assertEqual(arts_1ac, {'6EP3336-7SB00-3AX0', '6EP3337-8SB00-0AY0', '6EP3337-8SC00-0AY0'})

        # 480 V 3-phase input with 8 A min -> matches SITOP PSU6200 3AC/24VDC/10A
        reqs_3ac = {
            'items': [
                {
                    'role': 'power_supply',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'input_voltage': {'op': 'covers', 'value': 480, 'unit': 'V'},
                        'output_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                        'rated_current': {'op': 'min', 'value': 8, 'unit': 'A'},
                    },
                },
            ],
        }
        res_3ac = recommend_system([], self.catalog, reqs_3ac)
        psu_3ac = next(p for p in res_3ac['proposals'] if p['role'] == 'power_supply')
        self.assertEqual([c['article_number'] for c in psu_3ac['candidates']], ['6EP3434-7SB00-3AX0'])

    def test_recommend_system_matches_ktp_mtp_hmis_scalance_switches_and_g2_signal_boards(self):
        reqs = {
            'cpu_id': '6ES7214-1AF50-0XB0',
            'generation': 'S7-1200 G2',
            'items': [
                {
                    'id': 'hmi_main',
                    'role': 'hmi',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'protocols': {'op': 'contains', 'value': ['PROFINET']},
                        'power_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                    },
                },
                {
                    'id': 'sw_unmanaged',
                    'role': 'network_switch',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'port_count_copper': {'op': 'min', 'value': 5, 'unit': 'count'},
                        'managed': {'op': 'eq', 'value': False},
                    },
                },
                {
                    'id': 'sw_managed',
                    'role': 'network_switch',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'port_count_copper': {'op': 'min', 'value': 8, 'unit': 'count'},
                        'managed': {'op': 'eq', 'value': True},
                    },
                },
                {
                    'id': 'sb_analog',
                    'role': 'plc_module',
                    'quantity': 1,
                    'source': self.src,
                    'constraints': {
                        'generation': {'op': 'eq', 'value': 'S7-1200 G2'},
                        'capacities': {'op': 'capacity', 'value': {'AI:4-20mA': 2, 'AO:0-10V': 2}, 'unit': 'count'},
                        'power_ma': {'op': 'max', 'value': 40, 'unit': 'mA'},
                        'power_rail_v': {'op': 'eq', 'value': 5, 'unit': 'V'},
                    },
                },
            ],
        }
        result = recommend_system([], self.catalog, reqs)
        by_req = {p['requirement_id']: p for p in result['proposals']}
        self.assertEqual({c['article_number'] for c in by_req['hmi_main']['candidates']}, EXPECTED_HMIS)
        self.assertEqual([c['article_number'] for c in by_req['sw_unmanaged']['candidates']], ['6GK5005-0BA00-1AB2'])
        self.assertEqual(
            {c['article_number'] for c in by_req['sw_managed']['candidates']},
            {'6GK5208-0BA00-2FC2', '6GK5216-4GS00-2AC2', '6GK5216-4GS00-2TC2'},
        )
        self.assertEqual([c['article_number'] for c in by_req['sb_analog']['candidates']], ['6ES7233-4HD50-0XB0'])


class SiemensLocalUL508AAndBrowserSeamTests(unittest.TestCase):
    def test_ul508a_gate_blocks_unverified_and_missing_ccn_siemens_parts_without_certifying(self):
        catalog = load_catalog()
        by_art = {p['article_number']: p for p in catalog['products']}
        sample_parts = [
            by_art['6ES7214-1AF50-0XB0'],  # F-CPU: ul_status=Unverified
            by_art['6EP3336-7SB00-3AX0'],  # SITOP PSU6200: UL_Listed, File E197259, but ul_ccn=None
            by_art['6AV2123-2DB03-0AX0'],  # KTP400 Basic: ul_status=Unverified
            by_art['6GK5208-0BA00-2FC2'],  # SCALANCE XC208EEC: ul_status=Unverified, ul_ccn=None
        ]
        report = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, sample_parts)
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])
        self.assertEqual(report['compliant_parts'], [])
        by_part = {row['article_number']: row for row in report['rows']}
        self.assertEqual(by_part['6EP3336-7SB00-3AX0']['ul_status'], 'UL_Listed')
        self.assertEqual(by_part['6EP3336-7SB00-3AX0']['ul_file_number'], 'E197259')
        self.assertEqual(by_part['6EP3336-7SB00-3AX0']['gate_status'], 'blocked')
        self.assertIn('CCN', by_part['6EP3336-7SB00-3AX0']['issues'])

    def test_hardware_browser_surfaces_and_filters_all_newly_added_siemens_categories(self):
        catalog = read_catalog(default_hardware_catalog_path())
        items = catalog_items(catalog)
        self.assertEqual(len(items), 74)
        self.assertEqual(
            categories(items),
            ['Backplate', 'Circuit breaker', 'Contactor', 'CPU', 'Dc circuit protector', 'Dc ups', 'Din accessory', 'Din rail', 'Disconnect', 'Door interface port', 'Enclosure', 'Fuse assembly', 'Ground bar', 'Ground terminal', 'HMI', 'Indicator', 'Interlock', 'Motor starter', 'Network switch', 'Overload relay', 'Power distribution block', 'Power supply', 'Pushbutton', 'Relay', 'Remote I/O', 'Safety contactor', 'Safety controller', 'Safety device', 'Signal module', 'Stack light', 'Supplementary protector', 'Surge protective device', 'Terminal strip', 'Thermal ac hx', 'Vfd', 'Wire duct'],
        )
        self.assertEqual(len(filter_items(items, 'CPU', '1214FC')), 2)
        self.assertEqual(len(filter_items(items, 'Power supply', 'PSU6200')), 4)
        self.assertEqual(len(filter_items(items, 'HMI', 'KTP')), 2)
        self.assertEqual(len(filter_items(items, 'HMI', 'MTP')), 2)
        self.assertEqual(len(filter_items(items, 'Network switch', 'SCALANCE')), 7)
        self.assertEqual(len(filter_items(items, 'Signal module', 'SB 12')), 7)


if __name__ == '__main__':
    unittest.main()
