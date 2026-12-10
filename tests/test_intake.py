"""Behavioral coverage for guided intake and the hardware handoff."""
import unittest
from uuid import uuid4

import integracad.intake as intake_api
from integracad.intake import new_intake, profile_catalog, validate_intake
from integracad.engineering import configure_hardware, signal_requirements
from freecad.IntegraCADAlpha.commands import actual_io_label


def signal(name, signal_class='DI', interface='pnp', transport='local', **changes):
    item = dict(id=str(uuid4()), name=name, direction='input', transport=transport,
                signal_class=signal_class, interface=interface, wire_count=3,
                conductor_roles=['supply', 'return', 'signal'], supply={'voltage_v': 24},
                measurement={}, network={}, source='Machine requirement rev A',
                review_status='unreviewed')
    item.update(changes)
    return item


def record(intake):
    return dict(id='intake-1', kind='CI_Signal', label='Function', properties={'intake': intake})


class GuidedIntakeTests(unittest.TestCase):
    def test_actual_io_record_label_uses_first_channel_without_legacy_function(self):
        self.assertEqual(actual_io_label({'signals': [{'name': 'Start request'}]}), 'Start request')
        self.assertEqual(actual_io_label({'signals': []}), 'Actual I/O draft')

    def test_actual_io_intake_needs_no_function_device_record(self):
        self.assertTrue(hasattr(intake_api, 'new_actual_io_intake'))
        self.assertTrue(hasattr(intake_api, 'actual_io_device_types'))
        intake = intake_api.new_actual_io_intake()
        self.assertNotIn('function', intake)
        self.assertNotIn('device', intake)
        self.assertIn('Pushbutton', intake_api.actual_io_device_types())
        self.assertNotIn('Motor', intake_api.actual_io_device_types())
        intake['signals'] = [signal('Start request', interface='dry_contact', wire_count=2,
                                    conductor_roles=['contact', 'return'], device_type='Pushbutton')]
        intake['io_scope_confirmed'] = True
        self.assertEqual(validate_intake(intake)['status'], 'ready_for_hardware')

    def test_null_network_protocol_or_interface_is_incomplete(self):
        for key in ('protocol', 'interface'):
            for bad in (None, '', '   '):
                with self.subTest(key=key, value=bad):
                    intake = intake_api.new_actual_io_intake()
                    intake['io_scope_confirmed'] = True
                    network = {'protocol': 'PROFINET', 'interface': 'Status word'}
                    network[key] = bad
                    intake['signals'] = [
                        {'id': 'network-1', 'name': 'Drive status', 'signal_class': 'unknown',
                         'direction': 'none', 'transport': 'network', 'interface': 'unknown',
                         'network': network}]
                    report = validate_intake(intake)
                    self.assertEqual(report['status'], 'draft')
                    self.assertTrue(any(f'network {key}' in issue.lower() for issue in report['issues']))

    def test_legacy_schema_network_data_point_also_requires_an_interface(self):
        intake = new_intake('measurement.temperature')
        for interface, expect_issue in ((None, True), ('  ', True), ('Status word', False)):
            with self.subTest(interface=interface):
                intake['signals'] = [
                    {'id': 'network-1', 'name': 'Drive status', 'signal_class': 'unknown',
                     'direction': 'none', 'transport': 'network', 'interface': 'unknown',
                     'network': {'protocol': 'PROFINET', 'interface': interface}}]
                issues = validate_intake(intake)['issues']
                self.assertEqual(any('network interface required' in issue for issue in issues), expect_issue)

    def test_network_data_points_require_protocol_interface_and_skip_physical_counts(self):
        intake = intake_api.new_actual_io_intake()
        intake['io_scope_confirmed'] = True
        intake['signals'] = [
            {'id': 'network-1', 'name': 'Drive status', 'device_type': 'VFD status/control',
             'signal_class': 'unknown', 'direction': 'none', 'transport': 'network',
             'interface': 'unknown', 'network': {'protocol': 'PROFINET', 'interface': 'PLC device'}}]
        report = validate_intake(intake)
        self.assertEqual(report['status'], 'ready_for_hardware')
        self.assertEqual(report['channel_counts'], {})
        intake['signals'][0]['network']['protocol'] = ''
        report = validate_intake(intake)
        self.assertTrue(any('network protocol' in issue.lower() for issue in report['issues']))
        intake['signals'][0]['network']['protocol'] = 'PROFINET'
        intake['signals'][0]['network']['interface'] = ''
        report = validate_intake(intake)
        self.assertTrue(any('network interface' in issue.lower() for issue in report['issues']))

    def test_network_data_point_does_not_require_a_physical_device_type(self):
        intake = intake_api.new_actual_io_intake()
        intake['io_scope_confirmed'] = True
        intake['signals'] = [{
            'id': 'drive-status', 'name': 'Drive status', 'device_type': '',
            'signal_class': 'unknown', 'direction': 'none', 'transport': 'network',
            'interface': 'unknown', 'network': {'protocol': 'PROFINET', 'interface': 'Status word'},
        }]
        report = validate_intake(intake)
        self.assertEqual(report['issues'], [])
        self.assertEqual(report['channel_counts'], {})

    def test_actual_io_type_options_drive_only_relevant_choices(self):
        self.assertEqual(intake_api.actual_io_type_options(), ('AI', 'AO', 'DI', 'DO', 'Other'))
        self.assertEqual(intake_api.actual_io_interfaces('AI'), ('4-20 mA', '0-20 mA', '0-10 V', '1-5 V', '±10 V'))
        self.assertEqual(intake_api.actual_io_interfaces('DO'), ('Relay', 'Sourcing', 'Sinking'))

    def draft(self, profile='custom'):
        intake = new_intake(profile)
        intake['function']['name'] = 'Conveyor zone 1'
        intake['device']['name'] = 'PE-1'
        profile_row = next(item for item in profile_catalog() if item['id'] == profile)
        intake['device']['requirements'] = {field['key']: 'Not applicable' for field in profile_row['fields']}
        intake['device']['suggested_dispositions'] = {name: 'not_applicable' for name in profile_row['suggested_devices']}
        intake['source_refs'] = ['Machine requirements rev A']
        intake['io_scope_confirmed'] = True
        return intake

    def test_catalog_covers_user_instrumentation_and_machines(self):
        ids = {item['id'] for item in profile_catalog()}
        self.assertTrue({'measurement.temperature', 'measurement.pressure',
                         'transport.conveyor', 'fluid.hydraulic_pump',
                         'motion.servo', 'motion.vfd', 'custom'} <= ids)
        self.assertEqual(new_intake('transport.conveyor')['signals'], [])
        with self.assertRaises(ValueError):
            new_intake('imaginary')

    def test_expanded_function_menu_has_no_implicit_channels(self):
        ids = {item['id'] for item in profile_catalog()}
        self.assertTrue({
            'operator.pushbutton', 'operator.selector', 'operator.stack_light',
            'operator.horn', 'operator.hmi', 'motion.encoder',
            'measurement.flow', 'measurement.level', 'measurement.force',
            'measurement.vibration', 'fluid.cylinder', 'fluid.vacuum',
            'thermal.fan', 'thermal.chiller', 'external.robot',
            'external.vision', 'power.psu', 'power.ups', 'power.transformer',
            'safety.estop', 'safety.guard', 'safety.light_curtain', 'custom',
        } <= ids)
        for key in ids:
            self.assertEqual(new_intake(key)['signals'], [])

    def test_requirements_source_can_make_intake_ready_without_product_model(self):
        intake = self.draft('operator.pushbutton')
        intake['device']['name'] = 'Start pushbutton'
        intake['device']['manufacturer'] = ''
        intake['device']['article_number'] = ''
        intake['device']['source'] = ''
        intake['signals'] = [signal('Start request', interface='dry_contact', wire_count=2,
                                    conductor_roles=['contact', 'return'], device_ref='Pushbutton')]
        intake['device']['suggested_dispositions']['Pushbutton'] = 'required'
        self.assertEqual(validate_intake(intake)['status'], 'ready_for_hardware')

    def test_unknown_draft_never_becomes_default_di(self):
        intake = new_intake('measurement.temperature')
        report = validate_intake(intake)
        self.assertEqual(report['status'], 'draft')
        self.assertEqual(report['channel_counts'], {})
        self.assertEqual(signal_requirements([record(intake)])['required'], {})

    def test_three_wire_thermistor_needs_curve_and_verified_connection(self):
        intake = self.draft('measurement.temperature')
        intake['device']['requirements'].update(sensor_technology='NTC thermistor', lead_arrangement='3 wires',
                                               connection_path='Direct module: compatibility unverified')
        intake['signals'] = [signal('Winding temperature', 'AI', 'other',
                                    measurement={'range': '0..150', 'unit': 'degC'})]
        report = validate_intake(intake)
        self.assertIn('Thermistor: identify the part or resistance-temperature curve', report['issues'])
        self.assertTrue(any('verified direct-module path' in issue for issue in report['issues']))
        intake['device']['requirements'].update(sensor_part_or_curve='NTC part XYZ datasheet rev A',
                                               connection_path='Documented direct module',
                                               compatible_module_article='Verified article',
                                               compatibility_source='Manufacturer wiring table')
        self.assertEqual(validate_intake(intake)['status'], 'ready_for_hardware')

    def test_pressure_and_tc_are_distinct_channel_types(self):
        intake = self.draft('measurement.pressure')
        intake['device']['requirements'].update(electrical_output='4-20 mA', power_arrangement='Loop powered')
        intake['signals'] = [signal('Pressure', 'AI', 'current_loop', wire_count=2,
                                    conductor_roles=['loop+', 'loop-'],
                                    measurement={'range': '0..10', 'unit': 'bar', 'electrical_range': '4-20 mA'})]
        self.assertEqual(validate_intake(intake)['channel_counts'], {'local:AI:4-20mA': 1})
        intake['signals'].append(signal('Thermocouple', 'TC', 'thermocouple', wire_count=2,
                                        conductor_roles=['TC+', 'TC-'],
                                        measurement={'range': '0..600', 'unit': 'degC'}))
        report = signal_requirements([record(intake)])
        self.assertEqual(report['required'], {'AI:4-20mA': 2, 'TC:thermocouple': 2})

    def test_network_does_not_consume_local_io_and_remote_is_separate(self):
        intake = self.draft()
        intake['signals'] = [signal('Drive status', signal_class='network', interface='protocol',
                                    transport='network', direction='input', wire_count=None,
                                    conductor_roles=[], network={'protocol': 'PROFINET'}),
                             signal('Remote prox', transport='remote', station_id='R1')]
        report = signal_requirements([record(intake)])
        self.assertEqual(report['required'], {})
        self.assertEqual(report['remote_required'], {'R1:DI:PNP': 2})
        self.assertEqual(len(report['network_requirements']), 1)
        self.assertIsNone(configure_hardware([record(intake)], [])['selected'])

    def test_20_percent_spare_per_compatible_local_type(self):
        intake = self.draft()
        intake['signals'] = [signal(f'PE-{i}') for i in range(5)]
        intake['signals'] += [signal('Limit', interface='dry_contact', wire_count=2,
                                     conductor_roles=['contact', 'return'])]
        report = signal_requirements([record(intake)], spare=.2)
        self.assertEqual(report['required'], {'DI:PNP': 6, 'DI:dry_contact': 2})
        self.assertEqual(signal_requirements([record(intake)], spare=.05)['required'], report['required'])
        self.assertEqual(signal_requirements([record(intake)], spare=.4)['required']['DI:PNP'], 7)
        catalog = [dict(id='cpu', kind='cpu', source='Manufacturer manual page 1',
                        capacities={'DI:PNP': 6, 'DI:dry_contact': 2})]
        self.assertEqual(configure_hardware([record(intake)], catalog)['selected']['cpu'], 'cpu')
        catalog[0]['capacities']['DI:dry_contact'] = 1
        self.assertIsNone(configure_hardware([record(intake)], catalog)['selected'])

    def test_composite_profile_blocks_until_all_prompts_are_disposed(self):
        intake = new_intake('transport.conveyor')
        intake['function']['name'] = 'Conveyor'
        intake['device']['name'] = 'Belt drive'
        intake['signals'] = [signal('Start button')]
        report = validate_intake(intake)
        self.assertEqual(report['status'], 'draft')
        self.assertTrue(any('Motor:' in issue for issue in report['issues']))
        self.assertTrue(any('belt speed' in issue.lower() for issue in report['issues']))
        self.assertIsNone(configure_hardware([record(intake)], [])['selected'])

    def test_remote_local_alias_is_rejected(self):
        intake = self.draft()
        intake['signals'] = [signal('Remote point', transport='remote', station_id='local')]
        report = signal_requirements([record(intake)])
        self.assertEqual(report['required'], {})
        self.assertEqual(report['remote_required'], {})
        self.assertEqual(report['status'], 'blocked_missing_input')

    def test_guided_channels_appear_individually_in_printable_io_schedule(self):
        from integracad.exports import schedule_rows
        intake = self.draft()
        intake['signals'] = [signal('Start'), signal('Stop', interface='dry_contact')]
        rows = schedule_rows([record(intake)], 'signals')
        self.assertEqual(len(rows), 2)
        self.assertEqual([row['label'] for row in rows], ['Start', 'Stop'])
        self.assertEqual({row['intake_id'] for row in rows}, {'intake-1'})
        self.assertEqual(len({row['id'] for row in rows}), 2)

    def test_optional_electrical_facts_reject_invalid_values(self):
        intake = self.draft()
        intake['signals'] = [signal('Prox', wire_count=None, conductor_roles=[],
                                    supply={'voltage_v': 24, 'current_a': None},
                                    measurement={'impedance_ohm': None})]
        self.assertEqual(validate_intake(intake)['status'], 'ready_for_hardware')
        intake['signals'][0]['measurement']['impedance_ohm'] = -10
        self.assertTrue(any('impedance_ohm' in issue for issue in validate_intake(intake)['issues']))

    def test_inconsistent_analog_unit_cannot_match_catalog(self):
        intake = self.draft()
        intake['signals'] = [signal('Pressure', 'AI', 'current_loop', wire_count=2,
                                    conductor_roles=['loop+', 'loop-'],
                                    measurement={'range': '0..10', 'unit': 'bar', 'electrical_range': '0-10 V'})]
        report = validate_intake(intake)
        self.assertEqual(report['channel_counts'], {})
        self.assertTrue(any('exact ma electrical range' in issue for issue in report['issues']))

    def test_thermistor_direct_module_rejects_not_applicable_evidence(self):
        intake = self.draft('measurement.temperature')
        intake['device']['requirements'].update(sensor_technology='NTC thermistor',
            sensor_part_or_curve='Part curve rev A', lead_arrangement='3 wires',
            connection_path='Documented direct module',
            compatible_module_article='Not applicable', compatibility_source='Not applicable')
        intake['signals'] = [signal('Temperature', 'AI', 'other',
                                    measurement={'range': '0..150', 'unit': 'degC'})]
        self.assertTrue(any('direct-module compatibility' in issue
                            for issue in validate_intake(intake)['issues']))

    def test_guided_channels_match_only_documented_seed_modes(self):
        import json
        from pathlib import Path
        catalog = json.loads((Path(__file__).resolve().parents[1] / 'examples' / 'siemens-g2-catalog.json').read_text())
        intake = self.draft()
        intake['signals'] = [signal('Prox')]
        self.assertIsNotNone(configure_hardware([record(intake)], catalog)['selected'])
        intake['signals'] = [signal('Pressure', 'AI', 'current_loop', wire_count=2,
                                    conductor_roles=['loop+', 'loop-'],
                                    measurement={'range': '0..10', 'unit': 'bar', 'electrical_range': '4-20 mA'})]
        self.assertIsNotNone(configure_hardware([record(intake)], catalog)['selected'])
        intake['signals'][0]['measurement']['electrical_range'] = '0-20 mA'
        self.assertIsNone(configure_hardware([record(intake)], catalog)['selected'])

    def test_invalid_interface_and_duplicate_channel_id_block(self):
        intake = self.draft()
        first = signal('A', 'DI', 'thermocouple')
        intake['signals'] = [first, dict(first, name='B')]
        report = validate_intake(intake)
        self.assertEqual(report['status'], 'draft')
        self.assertTrue(any('unique stable ID' in issue for issue in report['issues']))
        self.assertTrue(any('incompatible' in issue for issue in report['issues']))
        self.assertEqual(report['channel_counts'], {})


if __name__ == '__main__':
    unittest.main()
