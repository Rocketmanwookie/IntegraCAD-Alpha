"""End-to-end tests for the Sourced Hardware Catalog vertical slice (#29)."""
from __future__ import annotations

import copy
import json
from pathlib import Path
import tempfile
import unittest

from freecad.IntegraCADAlpha.hardware_browser import (
    catalog_items,
    categories,
    default_hardware_catalog_path,
    filter_items,
    read_catalog,
)
from integracad.catalog import (
    DEFAULT_CATALOG_MANIFEST,
    CatalogValidationError,
    default_catalog_path,
    load_catalog,
    require_valid_catalog,
    validate_catalog,
)
from integracad.configurator import run_s7_1200_configurator
from integracad.engineering import BLOCKED, PROPOSED
from integracad.panel_configurator import ROLE_FACTS, STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, UL508A_READY, evaluate_ul508a_listing_gate

REPO_ROOT = Path(__file__).resolve().parents[1]
LEGACY_SAMPLE = REPO_ROOT / 'examples' / 'siemens-g2-catalog.json'


class SourcedCatalogLoaderTests(unittest.TestCase):
    def test_default_catalog_manifest_loads_merged_seed_products_deterministically(self):
        self.assertEqual(default_catalog_path(), DEFAULT_CATALOG_MANIFEST)
        self.assertTrue(DEFAULT_CATALOG_MANIFEST.is_file())

        catalog = load_catalog()
        self.assertIsInstance(catalog, dict)
        self.assertTrue(catalog.get('description'))
        self.assertIsInstance(catalog.get('scope'), dict)
        self.assertIn('open_catalog_gaps', catalog['scope'])
        self.assertGreater(len(catalog['scope']['open_catalog_gaps']), 0)

        articles = [p['article_number'] for p in catalog['products']]
        # Seed order is stable: the five original seed entries come first.
        self.assertEqual(
            articles[:5],
            [
                '6ES7214-1AH50-0XB0',
                '6ES7221-1BH50-0XB0',
                '6ES7222-5BH50-0XB0',
                '6ES7231-4HF50-0XB0',
                '6ES7232-4HF50-0XB0',
            ],
        )
        self.assertEqual(len(articles), 74)
        self.assertEqual(len(set(articles)), len(articles))

    def test_load_catalog_reads_untouched_legacy_single_file_catalog(self):
        legacy = load_catalog(LEGACY_SAMPLE)
        self.assertEqual(len(legacy['products']), 5)
        self.assertEqual(legacy['products'][0]['id'], '6ES7214-1AH50-0XB0')

    def test_load_catalog_rejects_nonfinite_json_constants(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / 'bad.json'
            bad.write_text('{"products": [{"id": "X", "width": NaN}]}', encoding='utf-8')
            with self.assertRaises(ValueError):
                load_catalog(bad)

            bad_inf = Path(tmp) / 'bad_inf.json'
            bad_inf.write_text('{"products": [{"id": "X", "width": Infinity}]}', encoding='utf-8')
            with self.assertRaises(ValueError):
                load_catalog(bad_inf)

    def test_load_catalog_rejects_duplicate_manufacturer_article_across_manifest_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            slice_a = root / 'a.json'
            slice_b = root / 'b.json'
            manifest = root / 'index.json'
            slice_a.write_text(
                json.dumps({'products': [{'manufacturer': 'Siemens', 'article_number': '6ES7214-1AH50-0XB0'}]}),
                encoding='utf-8',
            )
            slice_b.write_text(
                json.dumps({'products': [{'manufacturer': 'siemens', 'article_number': '6es7214-1ah50-0xb0'}]}),
                encoding='utf-8',
            )
            manifest.write_text(
                json.dumps({'manifest_version': 1, 'description': 'dup test', 'files': ['a.json', 'b.json']}),
                encoding='utf-8',
            )
            with self.assertRaises(CatalogValidationError):
                load_catalog(manifest)


class SourcedCatalogValidationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()

    def test_shipped_seed_catalog_passes_repo_seed_validation_and_declares_gaps(self):
        self.assertEqual(validate_catalog(self.catalog, repo_seed=True), [])
        self.assertIs(require_valid_catalog(self.catalog, repo_seed=True), self.catalog)

        all_standard_roles = {
            role
            for sub in STANDARD_PANEL_SUBSYSTEMS.values()
            for role in sub['roles']
        }
        populated = set(self.catalog['scope'].get('populated_roles', []))
        gaps = set(self.catalog['scope'].get('open_catalog_gaps', []))
        self.assertEqual(populated | gaps, all_standard_roles)
        self.assertEqual(populated & gaps, set())

    def test_validator_rejects_missing_or_malformed_provenance_and_identity(self):
        for mutation in ('no_source', 'missing_locator', 'missing_article', 'id_mismatch', 'missing_manufacturer', 'dup'):
            bad = copy.deepcopy(self.catalog)
            if mutation == 'no_source':
                bad['products'][0].pop('source')
            elif mutation == 'missing_locator':
                bad['products'][0]['source'] = {'url': 'https://example.invalid/doc'}
            elif mutation == 'missing_article':
                bad['products'][0]['article_number'] = ''
            elif mutation == 'id_mismatch':
                bad['products'][0]['id'] = 'WRONG-ID'
            elif mutation == 'missing_manufacturer':
                bad['products'][0]['manufacturer'] = '   '
            elif mutation == 'dup':
                bad['products'].append(copy.deepcopy(bad['products'][0]))
            errors = validate_catalog(bad, repo_seed=True)
            self.assertTrue(errors, f'Expected validation failure for {mutation}')

    def test_validator_rejects_unknown_roles_and_unitless_or_nonfinite_measurements(self):
        bad_role = copy.deepcopy(self.catalog)
        bad_role['products'][0]['roles'] = ['invented_widget']
        self.assertTrue(validate_catalog(bad_role, repo_seed=True))

        unitless = copy.deepcopy(self.catalog)
        unitless['products'][0]['properties']['expansion_power_ma'] = 1600
        self.assertTrue(validate_catalog(unitless, repo_seed=True))

        nonfinite = copy.deepcopy(self.catalog)
        nonfinite['products'][0]['properties']['expansion_power_ma'] = {'value': float('inf'), 'unit': 'mA'}
        self.assertTrue(validate_catalog(nonfinite, repo_seed=True))

        inverted_interval = copy.deepcopy(self.catalog)
        inverted_interval['products'][0]['properties']['input_voltage'] = {'min': 264, 'max': 85, 'unit': 'V'}
        self.assertTrue(validate_catalog(inverted_interval, repo_seed=True))

    def test_validator_enforces_strict_s7_1200_classic_vs_g2_segregation(self):
        classic_mod = copy.deepcopy(self.catalog['products'][1])
        classic_mod['id'] = '6ES7221-1BH32-0XB0'
        classic_mod['article_number'] = '6ES7221-1BH32-0XB0'
        classic_mod['generation'] = 'S7-1200 Classic'
        classic_mod['properties']['generation'] = 'S7-1200 Classic'
        classic_mod['compatible_cpu_ids'] = ['6ES7214-1AG40-0XB0']

        # Case 1: G2 CPU lists Classic module in supported_modules
        mixed_supported = copy.deepcopy(self.catalog)
        mixed_supported['products'][0]['supported_modules'].append('6ES7221-1BH32-0XB0')
        mixed_supported['products'].append(copy.deepcopy(classic_mod))
        errors_sup = validate_catalog(mixed_supported, repo_seed=True)
        self.assertTrue(any('generation' in e.lower() for e in errors_sup), errors_sup)

        # Case 2: Classic module lists G2 CPU in compatible_cpu_ids
        mixed_compat = copy.deepcopy(self.catalog)
        bad_compat_mod = copy.deepcopy(classic_mod)
        bad_compat_mod['compatible_cpu_ids'] = ['6ES7214-1AH50-0XB0']
        mixed_compat['products'].append(bad_compat_mod)
        errors_compat = validate_catalog(mixed_compat, repo_seed=True)
        self.assertTrue(any('generation' in e.lower() for e in errors_compat), errors_compat)

    def test_validator_enforces_repo_seed_review_ul_coa_and_hazloc_invariants(self):
        approved = copy.deepcopy(self.catalog)
        approved['products'][0]['review_status'] = 'engineer_approved'
        self.assertTrue(validate_catalog(approved, repo_seed=True))
        # Local engineer-reviewed catalogs allow engineer_approved when repo_seed=False
        self.assertEqual(validate_catalog(approved, repo_seed=False), [])

        recognized_pre_reviewed = copy.deepcopy(self.catalog)
        recognized_pre_reviewed['products'][0]['ul_status'] = 'UL_Recognized'
        recognized_pre_reviewed['products'][0]['coa_reviewed'] = True
        self.assertTrue(validate_catalog(recognized_pre_reviewed, repo_seed=True))
        self.assertEqual(validate_catalog(recognized_pre_reviewed, repo_seed=False), [])

        missing_ul = copy.deepcopy(self.catalog)
        missing_ul['products'][0].pop('ul_status')
        self.assertTrue(validate_catalog(missing_ul, repo_seed=True))

        missing_hazloc = copy.deepcopy(self.catalog)
        missing_hazloc['products'][0].pop('hazloc_rating')
        self.assertTrue(validate_catalog(missing_hazloc, repo_seed=True))

        with self.assertRaises(CatalogValidationError):
            require_valid_catalog(approved, repo_seed=True)


class ExtendedRoleRecommendationTests(unittest.TestCase):
    def test_recommend_system_evaluates_extended_roles_without_changing_21_role_baseline(self):
        source = {'document': 'Fixture datasheet', 'locator': 'table 1', 'checked_date': '2026-12-14'}
        catalog = {
            'products': [
                {
                    'id': '3SK1111-1AB30',
                    'article_number': '3SK1111-1AB30',
                    'manufacturer': 'Siemens',
                    'roles': ['safety_controller'],
                    'source': source,
                    'properties': {
                        'controller_type': 'safety_relay',
                        'max_category': 'Cat 4',
                        'max_pl': 'PLe',
                    },
                },
                {
                    'id': '6GK5008-0BA10-1AB2',
                    'article_number': '6GK5008-0BA10-1AB2',
                    'manufacturer': 'Siemens',
                    'roles': ['network_switch'],
                    'source': source,
                    'properties': {
                        'port_count_copper': {'value': 8, 'unit': 'count'},
                        'managed': False,
                    },
                },
                {
                    'id': 'VFD-480-10A',
                    'article_number': 'VFD-480-10A',
                    'manufacturer': 'FixtureDrive',
                    'roles': ['vfd'],
                    'source': source,
                    'properties': {
                        'input_voltage_v': {'value': 480, 'unit': 'V'},
                        'rated_output_current_a': {'value': 10.5, 'unit': 'A'},
                        'sccr_ka': {'value': 100, 'unit': 'kA'},
                    },
                },
                {
                    'id': 'SPD-480-PLAIN',
                    'article_number': 'SPD-480-PLAIN',
                    'manufacturer': 'FixtureSPD',
                    'roles': ['spd'],
                    'source': source,
                    'properties': {
                        'spd_type': 'Type 1',
                        'nominal_voltage_v': 480,
                        'sccr_ka': 200,
                    },
                },
            ]
        }
        requirements = {
            'items': [
                {
                    'role': 'safety_controller',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'controller_type': {'op': 'eq', 'value': 'safety_relay'},
                        'max_category': {'op': 'eq', 'value': 'Cat 4'},
                        'max_pl': {'op': 'eq', 'value': 'PLe'},
                    },
                },
                {
                    'role': 'network_switch',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'port_count_copper': {'op': 'min', 'value': 8, 'unit': 'count'},
                        'managed': {'op': 'eq', 'value': False},
                    },
                },
                {
                    'role': 'vfd',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'input_voltage_v': {'op': 'eq', 'value': 480, 'unit': 'V'},
                        'rated_output_current_a': {'op': 'min', 'value': 7.6, 'unit': 'A'},
                        'sccr_ka': {'op': 'min', 'value': 65, 'unit': 'kA'},
                    },
                },
                {
                    'role': 'spd',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'spd_type': {'op': 'eq', 'value': 'Type 1'},
                        'nominal_voltage_v': {'op': 'eq', 'value': 480, 'unit': 'V'},
                        'sccr_ka': {'op': 'min', 'value': 50, 'unit': 'kA'},
                    },
                },
            ]
        }
        result = recommend_system([], catalog, requirements)
        by_role = {p['role']: p for p in result['proposals']}
        self.assertEqual([c['article_number'] for c in by_role['safety_controller']['candidates']], ['3SK1111-1AB30'])
        self.assertEqual([c['article_number'] for c in by_role['network_switch']['candidates']], ['6GK5008-0BA10-1AB2'])
        self.assertEqual([c['article_number'] for c in by_role['vfd']['candidates']], ['VFD-480-10A'])
        self.assertEqual([c['article_number'] for c in by_role['spd']['candidates']], ['SPD-480-PLAIN'])
        # Baseline 21-role missing applicability audit remains unchanged
        self.assertEqual(set(result['missing_roles']), set(ROLE_FACTS))

    def test_recommend_system_checks_extended_role_required_facts_and_preserves_role_facts_unit_strictness(self):
        source = {'document': 'Fixture datasheet', 'locator': 'table 2'}
        catalog = {
            'products': [
                {
                    'article_number': 'PSU-UNITLESS',
                    'manufacturer': 'Fixture',
                    'roles': ['power_supply'],
                    'source': source,
                    'properties': {
                        'input_voltage': {'min': 85, 'max': 264, 'unit': 'V'},
                        'output_voltage': {'value': 24, 'unit': 'V'},
                        'rated_current': 5,  # Unitless on a ROLE_FACTS key must remain rejected!
                    },
                },
            ]
        }
        requirements = {
            'items': [
                {
                    'role': 'spd',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'spd_type': {'op': 'eq', 'value': 'Type 1'},
                        'nominal_voltage_v': {'op': 'eq', 'value': 480, 'unit': 'V'},
                        # sccr_ka intentionally omitted
                    },
                },
                {
                    'role': 'power_supply',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'input_voltage': {'op': 'covers', 'value': 120, 'unit': 'V'},
                        'output_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                        'rated_current': {'op': 'min', 'value': 3, 'unit': 'A'},
                    },
                },
            ]
        }
        result = recommend_system([], catalog, requirements)
        unresolved_by_role = {u['role']: u for u in result['unresolved']}
        self.assertIn('sccr_ka', unresolved_by_role['spd']['missing'])
        psu_prop = next(p for p in result['proposals'] if p['role'] == 'power_supply')
        self.assertEqual(psu_prop['candidates'], [])

    def test_recommend_system_matches_shipped_s7_1200_g2_plc_cpu_and_module(self):
        source = {'document': 'Project spec', 'locator': 'section 3'}
        catalog = load_catalog()
        requirements = {
            'cpu_id': '6ES7214-1AH50-0XB0',
            'generation': 'S7-1200 G2',
            'items': [
                {
                    'role': 'plc_cpu',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'generation': {'op': 'eq', 'value': 'S7-1200 G2'},
                        'capacities': {'op': 'capacity', 'value': {'DI:PNP': 14, 'DO:PNP': 10}, 'unit': 'count'},
                        'expansion_power_ma': {'op': 'min', 'value': 1000, 'unit': 'mA'},
                    },
                },
                {
                    'role': 'plc_module',
                    'quantity': 1,
                    'source': source,
                    'constraints': {
                        'generation': {'op': 'eq', 'value': 'S7-1200 G2'},
                        'capacities': {'op': 'capacity', 'value': {'DI:PNP': 16}, 'unit': 'count'},
                        'power_ma': {'op': 'max', 'value': 100, 'unit': 'mA'},
                        'power_rail_v': {'op': 'eq', 'value': 5, 'unit': 'V'},
                    },
                },
            ],
        }
        result = recommend_system([], catalog, requirements)
        by_role = {p['role']: p for p in result['proposals']}
        # The requirement is capacity-only (14 DI / 10 DO PNP, >=1000 mA), so the 1214FC F-CPU with the same I/O also qualifies.
        self.assertEqual(
            sorted(c['article_number'] for c in by_role['plc_cpu']['candidates']),
            ['6ES7214-1AF50-0XB0', '6ES7214-1AH50-0XB0'],
        )
        self.assertEqual([c['article_number'] for c in by_role['plc_module']['candidates']], ['6ES7221-1BH50-0XB0'])


class ConfiguratorAndUL508ASeamTests(unittest.TestCase):
    def test_configurator_and_ul508a_gate_evaluate_default_sourced_catalog(self):
        catalog = load_catalog()
        records_no_ul = [
            {'id': 'p1', 'kind': 'CI_Project', 'label': 'Proj', 'properties': {'ul508a_enabled': False, 'spare_fraction': 0.2}},
            {'id': 's1', 'kind': 'CI_Signal', 'label': 'DI', 'properties': {'signal_class': 'DI', 'interface': 'PNP', 'quantity': 10}},
            {'id': 's2', 'kind': 'CI_Signal', 'label': 'AI', 'properties': {'signal_class': 'AI', 'interface': '4-20mA', 'quantity': 4}},
        ]
        result = run_s7_1200_configurator(records_no_ul, catalog, generation='S7-1200 G2')
        self.assertEqual(result['status'], PROPOSED, result['issues'])
        self.assertFalse(result['certified'])
        self.assertEqual(result['plc_station']['selected']['cpu'], '6ES7214-1AH50-0XB0')
        self.assertEqual(result['plc_station']['selected']['modules'], ['6ES7231-4HF50-0XB0'])

        records_ul = copy.deepcopy(records_no_ul)
        records_ul[0]['properties']['ul508a_enabled'] = True
        ul_result = run_s7_1200_configurator(records_ul, catalog, generation='S7-1200 G2')
        self.assertEqual(ul_result['status'], BLOCKED)
        self.assertEqual(ul_result['ul508a_review']['status'], UL508A_BLOCKED)
        codes = {b['code'] for b in ul_result['ul508a_review']['blockers']}
        self.assertIn('unlisted_or_unverified', codes)
        # Audit rows must retain top-level unified catalog article_number and manufacturer
        row_articles = {row['article_number'] for row in ul_result['ul508a_review']['rows']}
        self.assertIn('6ES7214-1AH50-0XB0', row_articles)
        self.assertTrue(all(row['manufacturer'] == 'Siemens' for row in ul_result['ul508a_review']['rows']))

    def test_ul508a_gate_reads_unified_catalog_products_with_properties_and_unit_sccr(self):
        source = {'document': 'UL Product iQ', 'locator': 'VZCA.E330181', 'checked_date': '2026-12-14'}
        spd_valid = {
            'id': 'SPD-50KA',
            'article_number': 'SPD-50KA',
            'manufacturer': 'FixtureSPD',
            'label': 'Power SPD 50kA',
            'roles': ['spd'],
            'review_status': 'needs_review',
            'ul_status': 'UL_Listed',
            'ul_ccn': 'VZCA',
            'ul_file_number': 'E330181',
            'ul_standard': 'UL 1449',
            'listing_source': source,
            'coa_reviewed': False,
            'hazloc_rating': 'ordinary',
            'source': source,
            'properties': {
                'spd_type': 'Type 1',
                'nominal_voltage_v': {'value': 480, 'unit': 'V'},
                'sccr_ka': {'value': 50, 'unit': 'kA'},
            },
        }
        report_ok = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, [spd_valid])
        self.assertEqual(report_ok['status'], UL508A_READY, report_ok['blockers'])
        self.assertFalse(report_ok['certified'])
        self.assertEqual(report_ok['rows'][0]['article_number'], 'SPD-50KA')
        self.assertEqual(report_ok['rows'][0]['manufacturer'], 'FixtureSPD')

        spd_missing_sccr = copy.deepcopy(spd_valid)
        spd_missing_sccr['properties']['sccr_ka'] = None
        report_blocked = evaluate_ul508a_listing_gate({'ul508a_enabled': True}, [spd_missing_sccr])
        self.assertEqual(report_blocked['status'], UL508A_BLOCKED)
        self.assertIn('spd_missing_sccr', {b['code'] for b in report_blocked['blockers']})


class HardwareBrowserCatalogSeamTests(unittest.TestCase):
    def test_default_hardware_catalog_path_prefers_manifest_honors_saved_and_falls_back(self):
        self.assertEqual(default_hardware_catalog_path(''), DEFAULT_CATALOG_MANIFEST)
        self.assertEqual(default_hardware_catalog_path('/nonexistent/catalog.json'), DEFAULT_CATALOG_MANIFEST)
        self.assertEqual(default_hardware_catalog_path(str(LEGACY_SAMPLE)), LEGACY_SAMPLE)

        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            legacy_file = fake_root / 'examples' / 'siemens-g2-catalog.json'
            legacy_file.parent.mkdir(parents=True)
            legacy_file.write_text('{"products": []}', encoding='utf-8')
            self.assertEqual(default_hardware_catalog_path('', root=fake_root), legacy_file)

    def test_hardware_browser_reads_default_manifest_and_legacy_sample_losslessly(self):
        default_cat = read_catalog(default_hardware_catalog_path())
        items = catalog_items(default_cat)
        self.assertEqual(len(items), 74)
        self.assertEqual(categories(items), ['Backplate', 'Circuit breaker', 'Contactor', 'CPU', 'Dc circuit protector', 'Dc ups', 'Din accessory', 'Din rail', 'Disconnect', 'Door interface port', 'Enclosure', 'Fuse assembly', 'Ground bar', 'Ground terminal', 'HMI', 'Indicator', 'Interlock', 'Motor starter', 'Network switch', 'Overload relay', 'Power distribution block', 'Power supply', 'Pushbutton', 'Relay', 'Remote I/O', 'Safety contactor', 'Safety controller', 'Safety device', 'Signal module', 'Stack light', 'Supplementary protector', 'Surge protective device', 'Terminal strip', 'Thermal ac hx', 'Vfd', 'Wire duct'])
        cpu_matches = filter_items(items, 'CPU', '1214C DC/DC/DC')
        self.assertEqual([i['article_number'] for i in cpu_matches], ['6ES7214-1AH50-0XB0'])
        self.assertEqual(cpu_matches[0]['product']['review_status'], 'needs_review')
        self.assertTrue(cpu_matches[0]['product']['source']['url'].startswith('https://docs.tia.siemens.cloud/'))

        legacy_cat = read_catalog(LEGACY_SAMPLE)
        legacy_items = catalog_items(legacy_cat)
        self.assertEqual(len(legacy_items), 5)
        self.assertEqual(legacy_items[0]['article_number'], '6ES7214-1AH50-0XB0')


if __name__ == '__main__':
    unittest.main()
