"""Vertical-slice tests for #31: enclosures, backplates, pilot devices, stack lights, 3SK safety relays.

Seams used (public functions only):
- integracad.catalog.validate_catalog / load_catalog            (validator seam)
- integracad.panel_configurator.recommend_system                 (recommendation seam)
- integracad.configurator.run_s7_1200_configurator               (3SK pairing seam)
- integracad.standards.evaluate_ul508a_listing_gate              (UL 508A gate seam)
- freecad.IntegraCADAlpha.hardware_browser catalog/filter API    (browser seam)

Expected values are transcribed from the local vendor PDFs cited in each
product's source block, not recomputed from the code under test.
"""
from __future__ import annotations

import unittest

from freecad.IntegraCADAlpha.hardware_browser import (
    catalog_items,
    categories,
    default_hardware_catalog_path,
    filter_items,
    read_catalog,
)
from integracad.catalog import load_catalog, validate_catalog
from integracad.configurator import run_s7_1200_configurator
from integracad.engineering import PROPOSED
from integracad.panel_configurator import STANDARD_PANEL_SUBSYSTEMS, recommend_system
from integracad.standards import UL508A_BLOCKED, evaluate_ul508a_listing_gate

SRC = {'document': 'Fixture requirement', 'locator': 'test', 'checked_date': '2026-12-19'}

ENCLOSURE_HAMMOND = 'EN4SD30368GY'
ENCLOSURE_HOFFMAN = 'A604808SSlP'
BACKPLATE_HAMMOND = 'EP3036'
BACKPLATE_HOFFMAN = 'A60P48'
PUSHBUTTON_ESTOP = '3SU1000-1HB20-0AA0'
INDICATOR_BLUE_24V = '3SU1102-6AA50-1AA0'
INDICATOR_RED_230V = '3SU1106-6AA20-1AA0'
STACK_LIGHT_RED_24V = '8WD4420-5AB'
SAFETY_BASIC_UNIT = '3SK2112-1AA10'
NEW_ARTICLES = (
    ENCLOSURE_HAMMOND, ENCLOSURE_HOFFMAN, BACKPLATE_HAMMOND, BACKPLATE_HOFFMAN,
    PUSHBUTTON_ESTOP, INDICATOR_BLUE_24V, INDICATOR_RED_230V, STACK_LIGHT_RED_24V,
    SAFETY_BASIC_UNIT,
)


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


def _catalog():
    return load_catalog()


def _by_article(catalog):
    return {p['article_number']: p for p in catalog['products']}


def _exclusion_reasons(proposal, article):
    for excluded in proposal['excluded']:
        if excluded['article_number'] == article:
            return excluded['reasons']
    return None


def _proposal(result, role):
    return next(p for p in result['proposals'] if p['role'] == role)


def _candidates(result, role):
    return [c['article_number'] for c in _proposal(result, role)['candidates']]


class CatalogRegistrationTests(unittest.TestCase):
    """Validator seam: every new entry is structured, needs_review, and unresolved where uncited."""

    def test_new_entries_validate_with_provenance_and_unresolved_markers(self):
        catalog = _catalog()
        self.assertEqual(validate_catalog(catalog, repo_seed=True), [])
        by = _by_article(catalog)
        for article in NEW_ARTICLES:
            self.assertIn(article, by, f'{article} not registered')
            product = by[article]
            self.assertEqual(product['review_status'], 'needs_review')
            self.assertIs(product['coa_reviewed'], False)
            self.assertTrue(product['source']['locator'])
            self.assertEqual(product['source']['checked_date'], '2026-12-19')
            self.assertEqual(product['hazloc_rating'], 'Unverified')

    def test_uncited_ul_identifiers_are_null_not_invented(self):
        by = _by_article(_catalog())
        for article in NEW_ARTICLES:
            if article == ENCLOSURE_HOFFMAN:
                continue
            self.assertIsNone(by[article]['ul_ccn'], article)
            self.assertIsNone(by[article]['ul_file_number'], article)
        self.assertEqual(by[ENCLOSURE_HOFFMAN]['ul_file_number'], 'E61997')
        self.assertEqual(by[ENCLOSURE_HOFFMAN]['ul_status'], 'UL_Listed')
        self.assertIsNone(by[ENCLOSURE_HOFFMAN]['ul_ccn'])

    def test_din_rail_is_populated_by_din_rail_accessory_slice_and_populated_roles_grow(self):
        scope = _catalog()['scope']
        self.assertNotIn('din_rail', scope['open_catalog_gaps'])
        self.assertNotIn('din_accessory', scope['open_catalog_gaps'])
        self.assertIn('din_rail', scope['populated_roles'])
        self.assertIn('din_accessory', scope['populated_roles'])
        for role in ('enclosure', 'backplate', 'pushbutton', 'indicator', 'stack_light', 'safety_controller'):
            self.assertIn(role, scope['populated_roles'])
        all_roles = {r for sub in STANDARD_PANEL_SUBSYSTEMS.values() for r in sub['roles']}
        self.assertEqual(set(scope['populated_roles']) | set(scope['open_catalog_gaps']), all_roles)


class EnclosureSizingTests(unittest.TestCase):
    """Recommendation seam: enclosure sizing is derived from explicit layout extents plus policy clearances."""

    def _requirements(self):
        policy = {
            'clearance': {'value': 50, 'unit': 'mm'},
            'depth_clearance': {'value': 25, 'unit': 'mm'},
            'source': SRC,
        }
        return {
            'items': [{
                'role': 'enclosure', 'quantity': 1, 'source': SRC,
                'constraints': {'lockable': {'op': 'eq', 'value': True}},
            }],
            'policies': {'enclosure': policy},
        }

    def _records(self):
        return [_rec('c1', 'CI_Device', 'Layout part', article_number='FIXTURE-1', manufacturer='Fixture',
                     layout={'x': 0, 'y': 0, 'width': 600, 'height': 900, 'unit': 'mm'},
                     depth={'value': 150, 'unit': 'mm'}, source=SRC)]

    def test_derived_dimensions_select_only_enclosures_large_enough_from_datasheet_values(self):
        catalog = _catalog()
        result = recommend_system(self._records(), catalog, self._requirements())
        derived = [d for d in result['derived'] if d['role'] == 'enclosure'][0]
        # 600+2*50, 900+2*50, 150+25 (inputs from the fixture layout and policy above)
        self.assertEqual(derived['required_dimensions_mm'], {'width': 700.0, 'height': 1000.0, 'depth': 175.0})
        # Hoffman A604808SSlP: 1221 x 1526 x 205 mm (Spec 00379). Hammond EN4SD30368GY: 914.4 x 762 x 203.2 mm.
        self.assertEqual(_candidates(result, 'enclosure'), [ENCLOSURE_HOFFMAN])
        reasons = _exclusion_reasons(_proposal(result, 'enclosure'), ENCLOSURE_HAMMOND)
        self.assertIn('height constraint', reasons)
        self.assertIn('lockable constraint', reasons)  # Hammond lockability is not printed (null)


class BackplateRecommendationTests(unittest.TestCase):
    """Backplate depth is not printed for Hammond EP or Hoffman panels, so depth stays unresolved."""

    def test_backplate_candidates_are_excluded_for_unprinted_depth_not_for_size(self):
        requirements = {'items': [{
            'role': 'backplate', 'quantity': 1, 'source': SRC,
            'constraints': {
                'width': {'op': 'min', 'value': 1000, 'unit': 'mm'},
                'height': {'op': 'min', 'value': 1400, 'unit': 'mm'},
                'depth': {'op': 'min', 'value': 0, 'unit': 'mm'},
            },
        }]}
        result = recommend_system([], _catalog(), requirements)
        proposal = _proposal(result, 'backplate')
        self.assertEqual(proposal['candidates'], [])
        for article in (BACKPLATE_HOFFMAN, BACKPLATE_HAMMOND):
            reasons = _exclusion_reasons(proposal, article)
            self.assertIn('depth value/unit evidence', reasons)
        self.assertIn('backplate', [u['role'] for u in result['unresolved']])


class PilotDeviceRecommendationTests(unittest.TestCase):

    def test_indicator_recommendation_matches_24v_pilot_light_and_excludes_230v(self):
        requirements = {'items': [{
            'role': 'indicator', 'quantity': 1, 'source': SRC,
            'constraints': {
                'power_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                'function': {'op': 'contains', 'value': ['Indicator light']},
            },
        }]}
        result = recommend_system([], _catalog(), requirements)
        self.assertEqual(_candidates(result, 'indicator'), [INDICATOR_BLUE_24V])
        self.assertIn('power_voltage constraint', _exclusion_reasons(_proposal(result, 'indicator'), INDICATOR_RED_230V))

    def test_pushbutton_is_not_recommended_while_contact_ratings_are_unprinted(self):
        requirements = {'items': [{
            'role': 'pushbutton', 'quantity': 1, 'source': SRC,
            'constraints': {
                'contact_voltage': {'op': 'min', 'value': 24, 'unit': 'V'},
                'contact_current': {'op': 'min', 'value': 1, 'unit': 'A'},
                'function': {'op': 'contains', 'value': ['EMERGENCY-STOP']},
            },
        }]}
        result = recommend_system([], _catalog(), requirements)
        proposal = _proposal(result, 'pushbutton')
        self.assertEqual(proposal['candidates'], [])
        self.assertIn('contact_voltage value/unit evidence', _exclusion_reasons(proposal, PUSHBUTTON_ESTOP))

    def test_stack_light_recommendation_matches_24v_continuous_red_light(self):
        requirements = {'items': [{
            'role': 'stack_light', 'quantity': 1, 'source': SRC,
            'constraints': {
                'power_voltage': {'op': 'eq', 'value': 24, 'unit': 'V'},
                'function': {'op': 'contains', 'value': ['continuous light']},
            },
        }]}
        result = recommend_system([], _catalog(), requirements)
        self.assertEqual(_candidates(result, 'stack_light'), [STACK_LIGHT_RED_24V])


class SafetyControllerRecommendationTests(unittest.TestCase):

    def _requirements(self, max_pl):
        return {'items': [{
            'role': 'safety_controller', 'quantity': 1, 'source': SRC,
            'constraints': {
                'controller_type': {'op': 'eq', 'value': 'safety_relay'},
                'max_category': {'op': 'eq', 'value': 'Cat 4'},
                'max_pl': {'op': 'eq', 'value': max_pl},
            },
        }]}

    def test_standalone_3sk_basic_unit_is_recommended_for_pl_e_category_4(self):
        result = recommend_system([], _catalog(), self._requirements('PLe'))
        self.assertEqual(_candidates(result, 'safety_controller'), [SAFETY_BASIC_UNIT])

    def test_3sk_basic_unit_is_excluded_for_unsupported_pl_d(self):
        result = recommend_system([], _catalog(), self._requirements('PLd'))
        self.assertEqual(_candidates(result, 'safety_controller'), [])
        self.assertIn('max_pl constraint', _exclusion_reasons(_proposal(result, 'safety_controller'), SAFETY_BASIC_UNIT))


class ConfiguratorSafetyPairingTests(unittest.TestCase):
    """Configurator seam: Category 3 with a 3SK safety controller pairs with a standard CPU."""

    def test_standalone_3sk_controller_pairs_with_standard_cpu_for_category_3(self):
        catalog = _catalog()
        records = [
            _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=False,
                 safety_category_3_requested=True),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec('sc1', 'CI_SafetyCircuit', 'E-Stop Zone 1', function='estop', stop_category='Category 0',
                 target_category='Category 3', dual_channel=True, edm_monitored=True, ccf_score=70,
                 reset_behavior='monitored_manual'),
            _rec('spd1', 'CI_Device', 'Main SPD', device_role='spd', ul_ccn='VZCA', sccr_ka=50),
            _rec('sk1', 'CI_Device', 'Safety relay', article_number=SAFETY_BASIC_UNIT, manufacturer='Siemens',
                 device_role='safety_controller', safety_rated=True, include_in_bom=True, source=SRC),
        ]
        res = run_s7_1200_configurator(records, catalog, generation='S7-1200 G2')
        self.assertEqual(res['status'], PROPOSED, res['issues'])
        self.assertFalse(res['certified'])
        selected = res['plc_station']['selected']['cpu']
        self.assertNotIn(selected, {'6ES7214-1AF50-0XB0', '6ES7214-1HF50-0XB0'})  # standard, not F-CPU
        self.assertFalse(any('Category 3' in issue and 'cannot' in issue for issue in res['issues']))


class UL508AListingGateReportingTests(unittest.TestCase):

    def _part(self, article):
        product = _by_article(_catalog())[article]
        return dict(product, id=article, label=article)

    def test_hoffman_listed_enclosure_reports_only_the_uncited_ccn(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=True)
        report = evaluate_ul508a_listing_gate(proj, [self._part(ENCLOSURE_HOFFMAN)])
        codes = {b['code'] for b in report['blockers']}
        self.assertEqual(codes, {'missing_ul_ccn'})
        self.assertEqual(report['status'], UL508A_BLOCKED)
        self.assertFalse(report['certified'])

    def test_hammond_enclosure_is_blocked_as_unverified_with_no_file_number(self):
        proj = _rec('p1', 'CI_Project', ul508a_enabled=True)
        report = evaluate_ul508a_listing_gate(proj, [self._part(ENCLOSURE_HAMMOND)])
        codes = {b['code'] for b in report['blockers']}
        self.assertIn('unlisted_or_unverified', codes)
        self.assertIn('missing_ul_file_number', codes)
        self.assertEqual(report['compliant_parts'], [])


class HardwareBrowserCategorySearchTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        catalog = read_catalog(default_hardware_catalog_path(root=None))
        cls.items = catalog_items(catalog)

    def test_new_categories_are_derived_from_canonical_kinds(self):
        cats = categories(self.items)
        for category in ('Enclosure', 'Backplate', 'Pushbutton', 'Indicator', 'Stack light', 'Safety controller'):
            self.assertIn(category, cats)

    def test_category_filter_isolates_each_new_slice(self):
        self.assertEqual([i['article_number'] for i in filter_items(self.items, 'Stack light')], [STACK_LIGHT_RED_24V])
        self.assertEqual([i['article_number'] for i in filter_items(self.items, 'Safety controller')], [SAFETY_BASIC_UNIT])
        enclosure_articles = {i['article_number'] for i in filter_items(self.items, 'Enclosure')}
        self.assertEqual(enclosure_articles, {ENCLOSURE_HAMMOND, ENCLOSURE_HOFFMAN})

    def test_search_matches_source_technical_data_within_category(self):
        hits = filter_items(self.items, 'Enclosure', 'E61997')
        self.assertEqual([i['article_number'] for i in hits], [ENCLOSURE_HOFFMAN])
        self.assertEqual(filter_items(self.items, 'Pushbutton', 'continuous light'), [])
        self.assertEqual([i['article_number'] for i in filter_items(self.items, '', 'EMERGENCY-STOP')],
                         [PUSHBUTTON_ESTOP])


if __name__ == '__main__':
    unittest.main()
