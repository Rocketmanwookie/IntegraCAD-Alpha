"""Tests for Controlled Loads, Motor Plate schema, legacy migration, and branch mapping (#5)."""
import csv
from pathlib import Path
import tempfile
import unittest

from integracad.controlled_loads import (
    BLOCKED,
    CONTROLLED_LOAD_CATEGORIES,
    PROPOSED,
    controlled_load_defaults,
    derive_controlled_load_requirements,
    normalize_controlled_load,
    validate_controlled_load,
)
from integracad.exports import export_csv, schedule_rows
import integracad.engineering as engineering


class ControlledLoadsTests(unittest.TestCase):
    def test_legacy_ci_managed_load_record_migrates_without_data_loss(self):
        legacy = {
            'id': 'legacy-m1',
            'kind': 'CI_ManagedLoad',
            'label': 'Conveyor Motor M1',
            'properties': {
                'tag': 'M1',
                'load_type': 'motor',
                'drive_method': 'vfd',
                'data_source': 'manual',
                'voltage_v': 480,
                'phases': 3,
                'current_a': 14.2,
                'electrical_type': 'AC',
                'source': 'nameplate',
            },
        }
        norm = normalize_controlled_load(legacy)
        self.assertEqual(norm['branch_category'], 'vfd_motor')
        self.assertEqual(norm['motor_plate']['connected_voltage_v'], 480)
        self.assertEqual(norm['motor_plate']['nameplate_fla_a'], 14.2)
        self.assertEqual(validate_controlled_load(norm)['status'], 'ready')
        # Legacy CI_ManagedLoad also works in infeed_power_review & load_totals
        project = {'electrical_type': 'AC', 'voltage_v': 480, 'phases': 3, 'upstream_breaker_a': 100}
        review = engineering.infeed_power_review([legacy], project)
        self.assertEqual(review['status'], engineering.PROPOSED)
        self.assertAlmostEqual(review['recorded_fla_a'], 14.2)

    def test_all_seven_controlled_load_categories_derive_expected_roles(self):
        self.assertEqual(len(CONTROLLED_LOAD_CATEGORIES), 7)
        for category in CONTROLLED_LOAD_CATEGORIES:
            load = controlled_load_defaults()
            load.update(
                tag=f'LOAD-{category}',
                branch_category=category,
                voltage_v=480 if category != 'solenoid_valve_contactor' else 24,
                phases=3 if category != 'solenoid_valve_contactor' else None,
                fla=12.0 if category != 'solenoid_valve_contactor' else 1.2,
            )
            load['motor_plate'].update(
                supply_type='DC' if category == 'solenoid_valve_contactor' else 'AC',
                connected_voltage_v=load['voltage_v'],
                phases=load['phases'],
                nameplate_fla_a=load['fla'],
                nec_table_flc_a=14.0 if category in {'dol_motor', 'hydraulic_power_unit', 'pump_motor'} else None,
                nec_flc_source='NEC Table 430.250' if category in {'dol_motor', 'hydraulic_power_unit', 'pump_motor'} else '',
            )
            if category == 'servo_axis':
                load['motor_plate'].update(has_holding_brake=True, brake_voltage_v=24, brake_current_a=0.8)
            if category == 'resistive_heater':
                load['switching_method'] = 'ssr'
            derived = derive_controlled_load_requirements(load, {'machinery_standard': 'NFPA_79_2024'})
            self.assertEqual(derived['status'], PROPOSED, f'{category}: {derived}')
            self.assertFalse(derived['certified'])
            self.assertTrue(derived['required_panel_roles'])
            if category == 'servo_axis':
                self.assertAlmostEqual(derived['dc_24v_demand_a'], 0.8)
                self.assertIn('relay', derived['required_panel_roles'])
            if category == 'resistive_heater':
                self.assertIn('ssr', derived['required_panel_roles'])
                self.assertIn('contactor', derived['required_panel_roles'])
                self.assertIn('NOT a motor overload', derived['overload_basis'])
            if category == 'solenoid_valve_contactor':
                self.assertIn('relay', derived['required_panel_roles'])
                self.assertAlmostEqual(derived['dc_24v_demand_a'], 1.2)

    def test_missing_motor_plate_facts_block_branch_protection_without_guessing(self):
        load = controlled_load_defaults()
        load.update(tag='M-MISSING', branch_category='dol_motor', voltage_v=480, phases=3, fla=None)
        derived = derive_controlled_load_requirements(load, {'machinery_standard': 'NFPA_79_2024'})
        self.assertEqual(derived['status'], BLOCKED)
        self.assertTrue(any('FLA' in m for m in derived['missing_motor_plate_fields']))
        self.assertTrue(any('nec_table_flc_a' in m for m in derived['missing_motor_plate_fields']))

    def test_ptc_thermistor_and_holding_brake_guardrails(self):
        load = controlled_load_defaults()
        load.update(tag='M-PTC', branch_category='vfd_motor', voltage_v=480, phases=3, fla=7.6)
        load['motor_plate'].update(
            connected_voltage_v=480, phases=3, nameplate_fla_a=7.6,
            embedded_thermal_sensor='ptc_thermistor', has_holding_brake=True,
        )
        derived = derive_controlled_load_requirements(load)
        self.assertEqual(derived['status'], BLOCKED)  # missing brake V/A
        self.assertIn('signal_conditioner', derived['required_panel_roles'])
        self.assertTrue(any('PTC thermistor' in g for g in derived['guardrail_notes']))

    def test_controlled_loads_schedule_exports_motor_plate_and_roles(self):
        rec = {
            'id': 'cl-1',
            'kind': 'CI_ControlledLoad',
            'label': 'Hydraulic Unit HPU-1',
            'properties': {
                'tag': 'HPU-1',
                'branch_category': 'hydraulic_power_unit',
                'voltage_v': 480,
                'phases': 3,
                'current_a': 18.0,
                'electrical_type': 'AC',
                'source': 'nameplate',
                'motor_plate': {
                    'connected_voltage_v': 480,
                    'phases': 3,
                    'nameplate_fla_a': 18.0,
                    'nec_table_flc_a': 21.0,
                    'nec_flc_source': 'NEC Table 430.250',
                    'rated_shaft_power_value': 15,
                    'rated_shaft_power_unit': 'HP',
                    'service_factor': 1.15,
                    'nema_code_letter': 'G',
                },
            },
        }
        rows = schedule_rows([rec], 'controlled_loads')
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['branch_category'], 'hydraulic_power_unit')
        self.assertEqual(rows[0]['rated_shaft_power'], '15 HP')
        self.assertEqual(rows[0]['status'], PROPOSED)
        with tempfile.TemporaryDirectory() as d:
            path = export_csv([rec], Path(d) / 'controlled_loads.csv', 'controlled_loads')
            with path.open(newline='') as f:
                row = next(csv.DictReader(f))
            self.assertEqual(row['nema_code_letter'], 'G')


if __name__ == '__main__':
    unittest.main()
