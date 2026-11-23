"""Tests for Siemens S7-1200 Configurator covering Actual I/O, Controlled Loads, and 13 panel subsystems (#6)."""
import json
from pathlib import Path
import unittest

from integracad.configurator import run_s7_1200_configurator
from integracad.engineering import BLOCKED, PROPOSED
from integracad.panel_configurator import EXTENDED_ROLE_FACTS, STANDARD_PANEL_SUBSYSTEMS

CATALOG_PATH = Path(__file__).resolve().parents[1] / 'examples' / 'siemens-g2-catalog.json'


def _rec(rid, kind, label=None, **props):
    return {'id': rid, 'kind': kind, 'label': label or rid, 'properties': props, 'parent_id': None}


class SiemensConfiguratorTests(unittest.TestCase):
    def setUp(self):
        self.g2_catalog = json.loads(CATALOG_PATH.read_text(encoding='utf-8'))

    def test_configurator_coordinates_io_controlled_loads_budgets_and_13_subsystems(self):
        self.assertEqual(len(STANDARD_PANEL_SUBSYSTEMS), 13)
        self.assertIn('spd', EXTENDED_ROLE_FACTS)
        self.assertIn('power_distribution_block', EXTENDED_ROLE_FACTS)

        records = [
            _rec('p1', 'CI_Project', electrical_profile='US NFPA79', ul508a_enabled=False, spare_fraction=0.2),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10),
            _rec('s2', 'CI_Signal', signal_class='DO', interface='PNP', quantity=6),
            _rec('s3', 'CI_Signal', signal_class='AI', interface='4-20mA', quantity=4),
            _rec('cl1', 'CI_ControlledLoad', 'Conveyor VFD', branch_category='vfd_motor',
                 voltage_v=480, phases=3, fla=7.6,
                 motor_plate={'connected_voltage_v': 480, 'phases': 3, 'nameplate_fla_a': 7.6, 'inverter_duty_rated': True}),
            _rec('cl2', 'CI_ControlledLoad', 'Servo Z', branch_category='servo_axis',
                 voltage_v=480, phases=3, fla=4.5,
                 motor_plate={'connected_voltage_v': 480, 'phases': 3, 'nameplate_fla_a': 4.5,
                              'has_holding_brake': True, 'brake_voltage_v': 24, 'brake_current_a': 0.8}),
            _rec('cl3', 'CI_ControlledLoad', 'Heater Zone 1', branch_category='resistive_heater',
                 switching_method='ssr', voltage_v=480, phases=3, fla=20.0),
        ]
        result = run_s7_1200_configurator(records, self.g2_catalog, generation='S7-1200 G2')
        self.assertEqual(result['status'], PROPOSED, result['issues'])
        self.assertFalse(result['certified'])
        # >=20% spare preserved: 10 DI -> 12, 6 DO -> 8, 4 AI -> 5 (requires 1x SM 1231 AI 8ch)
        self.assertEqual(result['io_demand']['required'], {'DI:PNP': 12, 'DO:PNP': 8, 'AI:4-20mA': 5})
        self.assertEqual(result['plc_station']['selected']['cpu'], '6ES7214-1AH50-0XB0')
        self.assertEqual(result['plc_station']['selected']['modules'], ['6ES7231-4HF50-0XB0'])
        # Dual power-rail separation: 5 V backplane (75 mA) vs 24 V field/brake (0.8 A -> >=1.0 A PSU)
        self.assertEqual(result['power_budgets']['backplane_5v_dc_ma'], 75.0)
        self.assertAlmostEqual(result['power_budgets']['field_and_load_24v_dc_a'], 0.8)
        self.assertGreaterEqual(result['power_budgets']['recommended_24v_psu_min_a'], 1.0)
        # All 13 subsystems audited and missing load-driven roles surfaced
        self.assertEqual(len(result['panel_subsystems']), 13)
        missing_motor_roles = result['panel_subsystems']['motor_controlled_loads']['missing_required_from_loads']
        self.assertIn('vfd', missing_motor_roles)
        self.assertIn('servo_drive', missing_motor_roles)
        self.assertIn('ssr', missing_motor_roles)
        # Proposed I/O from loads is surfaced for user review, not auto-added to io_demand
        self.assertTrue(len(result['proposed_io_from_loads']) >= 6)

    def test_classic_and_g2_generations_cannot_mix(self):
        mixed = json.loads(CATALOG_PATH.read_text(encoding='utf-8'))
        mixed['products'][0]['supported_modules'].append('6ES7221-1BH32-0XB0')
        mixed['products'].append({
            'id': '6ES7221-1BH32-0XB0', 'kind': 'module', 'generation': 'S7-1200 Classic',
            'capacities': {'DI:PNP': 16}, 'power_ma': 100, 'power_rail_v': 5,
            'source': {'document': 'Classic manual', 'locator': 'p1'},
        })
        records = [_rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=10)]
        result = run_s7_1200_configurator(records, mixed, generation='S7-1200 G2')
        self.assertEqual(result['status'], BLOCKED)
        self.assertTrue(any('Generation conflict blocked' in i for i in result['issues']))

    def test_category3_blocks_standard_s7_1200_cpu_and_ul508a_blocks_unlisted_candidates(self):
        records = [
            _rec('p1', 'CI_Project', ul508a_enabled=True, safety_category_3_requested=True),
            _rec('s1', 'CI_Signal', signal_class='DI', interface='PNP', quantity=4),
        ]
        result = run_s7_1200_configurator(records, self.g2_catalog, generation='S7-1200 G2')
        self.assertEqual(result['status'], BLOCKED)
        self.assertTrue(any('safety_rated=False' in i for i in result['issues']))
        self.assertTrue(any('UL508A' in i for i in result['issues']))


if __name__ == '__main__':
    unittest.main()
