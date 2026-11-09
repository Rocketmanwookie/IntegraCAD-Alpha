import math
import unittest
from integracad.engineering import (signal_requirements, configure_hardware, wire_schedule, wire_schedule_review, load_totals, safety_summary, layout_fit)


def record(identity, kind, **props):
    return {'id':identity,'kind':kind,'label':identity,'properties':props,'parent_id':None}


class EngineeringTests(unittest.TestCase):
    def test_wire_schedule_review_requires_resolved_wire_rows_before_bom(self):
        records = [record('a', 'CI_Terminal'), record('b', 'CI_Terminal'),
                   record('w', 'CI_Wire', from_id='a', to_id='b', circuit_id='c',
                          wire_rule={'profile': 'project', 'source': 'rule', 'color': 'blue',
                                     'size': 18, 'size_unit': 'AWG'})]
        report = wire_schedule_review(records)
        self.assertTrue(report['ready_for_bom'])
        self.assertEqual(report['row_count'], 1)

    def test_spare_rounding_separates_types_and_interfaces(self):
        records=[record('s1','signal',signal_class='DI',quantity=5),record('s2','signal',signal_class='DO'),record('s3','signal',signal_class='AI',interface='4-20mA'),record('s4','signal',signal_class='AI',interface='RTD'),record('s5','signal',signal_class='FDI')]
        self.assertEqual(signal_requirements(records)['required'],{'DI':6,'DO':2,'AI:4-20mA':2,'AI:RTD':2,'FDI':2})
        self.assertEqual(signal_requirements([record('s','signal',signal_class='DI',quantity=100)])['required']['DI'],120)

    def test_bad_quantities_and_nonfinite_spare_fail(self):
        self.assertEqual(signal_requirements([record('s','signal',signal_class='DI',quantity=1.5)])['status'],'blocked_missing_input')
        with self.assertRaises(ValueError):
            signal_requirements([],float('nan'))

    def catalog(self):
        return [dict(id='cpu',kind='cpu',source='Vendor manual revision A, page 2',capacities={'DI':2},supported_modules=['small','large','forbidden'],max_modules=2,expansion_power_ma=100,expansion_power_rail_v=5),dict(id='small',kind='module',source='manual page 3',capacities={'DI':4},power_ma=20,power_rail_v=5),dict(id='large',kind='module',source='manual page 4',capacities={'DI':8},power_ma=80,power_rail_v=5)]

    def test_configuration_enforces_channel_slot_power_limits(self):
        signals=[record('s','signal',signal_class='DI',quantity=8)]
        result=configure_hardware(signals,self.catalog())
        self.assertEqual(result['required']['DI'],10)
        self.assertEqual(result['selected']['modules'],['large'])
        self.assertEqual(result['selected']['sources'][0],'Vendor manual revision A, page 2')
        catalog=self.catalog()
        catalog[0]['expansion_power_ma']=50
        self.assertEqual(configure_hardware(signals,catalog)['selected']['modules'],['small','small'])
        catalog[0]['max_modules']=1
        self.assertIsNone(configure_hardware(signals,catalog)['selected'])

    def test_configuration_never_guesses_compatibility_or_source(self):
        signals=[record('s','signal',signal_class='DI',quantity=8)]
        catalog=self.catalog()
        del catalog[0]['supported_modules']
        self.assertIsNone(configure_hardware(signals,catalog)['selected'])
        catalog=self.catalog()
        catalog[0]['supported_modules']=[]
        self.assertIsNone(configure_hardware(signals,catalog)['selected'])
        catalog=self.catalog()
        del catalog[0]['source']
        self.assertIsNone(configure_hardware(signals,catalog)['selected'])

    def test_configuration_requires_exact_analog_interface(self):
        sig=[record('a','signal',signal_class='AI',interface='RTD')]
        catalog=[dict(id='c',kind='cpu',source='manual',capacities={'AI:4-20mA':8},supported_modules=[],max_modules=0,expansion_power_ma=0)]
        self.assertIsNone(configure_hardware(sig,catalog)['selected'])

    def test_onboard_only_does_not_require_expansion_parameters(self):
        result=configure_hardware([record('s','signal',signal_class='DI')],[dict(id='c',kind='cpu',source='manual',capacities={'DI':2})])
        self.assertEqual(result['selected']['modules'],[])

    def test_wire_rule_missing_is_explicit_and_endpoints_must_exist(self):
        records=[record('a','terminal'),record('b','terminal'),record('w','wire',from_id='a',to_id='b',circuit_id='c')]
        self.assertEqual(wire_schedule(records)['status'],'blocked_missing_input')
        rules={'c':{'profile':'company US rev A','source':'Owner-approved rule 2','color':'blue','size':18,'size_unit':'AWG'}}
        row=wire_schedule(records,rules)['rows'][0]
        self.assertEqual(row['color'],'blue')
        self.assertEqual(row['status'],'needs_engineering_decision')
        self.assertEqual(wire_schedule(records[1:],rules)['status'],'blocked_missing_input')
        del rules['c']['source']
        self.assertEqual(wire_schedule(records,rules)['status'],'blocked_missing_input')

    def test_native_circuit_with_null_optional_current_uses_supplied_watts(self):
        r=record('c','CI_Circuit',load_type='heater',electrical_type='AC',phases=1,voltage_v=120,electrical_input_w=1200,current_a=None,power_factor=1,source='nameplate')
        self.assertEqual(load_totals([r])['rows'][0]['current_a'],10)

    def test_load_three_phase_and_dc_domains_stay_separate(self):
        records=[record('m','motor',electrical_type='AC',phases=3,voltage_v=480,electrical_input_w=10000,power_factor=.8,source='motor nameplate'),record('d','load',electrical_type='DC',voltage_v=24,current_a=2,source='sensor datasheet')]
        report=load_totals(records)
        self.assertFalse(report['partial'])
        self.assertAlmostEqual(report['connected_input_w'],10048)
        self.assertAlmostEqual(report['current_by_supply_domain']['AC:480V:3ph'],10000/(math.sqrt(3)*480*.8))
        self.assertEqual(report['current_by_supply_domain']['DC:24V:0ph'],2)

    def test_load_rejects_shaft_watts_wrong_units_and_unknown_pf(self):
        records=[record('m','motor',electrical_type='AC',phases=3,voltage_v=480,power_w=4000,power_factor=.8),record('d','load',electrical_type='DC',voltage_v={'value':24,'unit':'kV'},current_a=2),record('a','load',electrical_type='AC',phases=1,voltage_v=120,current_a=2)]
        report=load_totals(records)
        self.assertTrue(report['partial'])
        self.assertEqual(report['connected_input_w'],0)
        self.assertEqual(len(report['issues']),3)

    def test_load_missing_source_and_disagreement_remain_open(self):
        r=record('l','load',electrical_type='DC',voltage_v=24,current_a=2)
        self.assertEqual(load_totals([r])['status'],'blocked_missing_input')
        r['properties'].update(source='manual',electrical_input_w=1000)
        self.assertEqual(load_totals([r])['connected_input_w'],0)

    def test_safety_cannot_become_certified_from_metadata(self):
        r=record('s','safety_circuit',function='E-stop',safe_state='stopped',reset_behavior='manual reset, separate start',reviewer='Owner',source='RA rev1',review_status='approved',required_performance='PLd')
        report=safety_summary([r])
        self.assertFalse(report['certified'])
        self.assertEqual(report['status'],'needs_engineering_decision')

    def test_layout_composes_din_parent_local_positions(self):
        p=record('p','CI_Panel',width_mm=300,height_mm=200)
        rail=record('rail','CI_DINRail',layout={'x':100,'y':50,'width':180,'height':10})
        rail['parent_id']='p'
        child=record('child','CI_Device',layout={'x':5,'y':5,'width':20,'height':20})
        child['parent_id']='rail'
        result=layout_fit([p,rail,child])
        self.assertEqual(result['rectangles'][1]['x'],105)
        self.assertEqual(result['rectangles'][1]['y'],55)
        self.assertEqual(result['issues'],[])

    def test_layout_bounds_clearances_and_rail_overlap(self):
        p=record('p','panel',width_mm=300,height_mm=200)
        a=record('a','device',layout={'x':10,'y':20,'width':50,'height':50,'clearance':5})
        rail=record('r','rail',layout={'x':0,'y':30,'width':300,'height':10})
        self.assertEqual(layout_fit([p,a,rail])['issues'],[])
        b=record('b','device',layout={'x':60,'y':20,'width':50,'height':50,'clearance':5})
        self.assertIn('a overlaps b including clearance',layout_fit([p,a,b])['issues'])
        a['properties']['layout']['x']=280
        self.assertEqual(layout_fit([p,a])['status'],'blocked_missing_input')


if __name__=='__main__':
    unittest.main()

from integracad.engineering import operating_cases, branch_proposals, conductor_sizing, sccr_report, thermal_budget


class GovernedCalculationTests(unittest.TestCase):
    def rule(self,**values):
        return {'profile':'Owner project US rev 1','source':'Approved project method rev 1 section 2',**values}

    def motor(self):
        return record('m','motor',electrical_type='AC',phases=3,voltage_v=480,current_a=10,power_factor=.8,source='Nameplate',quantity=2)

    def test_aliases_are_explicit_and_spare_does_not_change(self):
        self.assertEqual(signal_requirements([record('s','signal',signal_type='DI')])['required'],{'DI':2})
        report=load_totals([record('d','load',electrical_type='DC',voltage_v=24,input_kw=.048,source='manual')])
        self.assertEqual(report['rows'][0]['current_a'],2)

    def test_operating_and_starting_cases_require_coefficients(self):
        case=self.rule(id='start',loads={'m':{'quantity':1,'factor':.5,'starting_multiplier':6}})
        result=operating_cases([self.motor()],[case])['rows'][0]
        domain='AC:480V:3ph'
        self.assertEqual(result['running_current_by_domain'][domain],5)
        self.assertEqual(result['starting_current_by_domain'][domain],30)
        del case['loads']['m']['starting_multiplier']
        self.assertEqual(operating_cases([self.motor()],[case])['status'],'blocked_missing_input')

    def test_branch_proposes_only_explicit_approved_catalog_set(self):
        rule=self.rule(protection_factor=2.5,conductor_factor=1.25,minimum_protection_a=10,standard_ratings_a=[15,20,25,30],rating_policy='not_exceed',required_roles=['protection','drive'],approved_catalog_sets=[{'protection':'q','drive':'v'}])
        catalog=[{'id':'q','source':'vendor tested table','supported_load_types':['motor'],'voltages_v':[480],'rated_current_a':25},{'id':'v','source':'vendor table','supported_load_types':['motor'],'voltages_v':[480],'rated_current_a':12}]
        result=branch_proposals([self.motor()],catalog,{'motor':rule})
        row=result['rows'][0]
        self.assertEqual(row['protection_rating_a'],25)
        self.assertEqual(row['conductor_required_a'],12.5)
        self.assertEqual(row['instances'],2)
        self.assertEqual(len(row['required_consultations']),2)
        rule['approved_catalog_sets']=[]
        self.assertEqual(branch_proposals([self.motor()],catalog,{'motor':rule})['status'],'blocked_missing_input')

    def test_heater_branch_uses_rule_not_motor_constants(self):
        heater=record('h','heater',electrical_type='AC',phases=1,voltage_v=120,current_a=8,power_factor=1,source='nameplate')
        rule=self.rule(protection_factor=1.1,conductor_factor=1.05,minimum_protection_a=0,standard_ratings_a=[8,10,12],rating_policy='at_least',required_roles=['protection'],approved_catalog_sets=[{'protection':'q'}])
        catalog=[{'id':'q','source':'manual','supported_load_types':['heater'],'voltages_v':[120],'rated_current_a':10}]
        row=branch_proposals([heater],catalog,{'heater':rule})['rows'][0]
        self.assertEqual(row['protection_rating_a'],10)
        self.assertAlmostEqual(row['conductor_required_a'],8.4)
        del rule['source']
        self.assertEqual(branch_proposals([heater],catalog,{'heater':rule})['status'],'blocked_missing_input')

    def test_conductor_derating_and_voltage_drop_select_larger_entry(self):
        wire=record('w','wire',circuit_id='c',current_a=10,length_m=20,voltage_v=24)
        rule=self.rule(required_current_factor=1.25,correction_factors=[.8],voltage_drop_multiplier=2,max_drop_percent=3,ampacity_table=[{'size':18,'size_unit':'AWG','ampacity_a':20,'resistance_ohm_km':10,'source':'table A'},{'size':12,'size_unit':'AWG','ampacity_a':30,'resistance_ohm_km':1,'source':'table A'}])
        row=conductor_sizing([wire],{'c':rule})['rows'][0]
        self.assertEqual(row['selected']['size'],12)
        self.assertAlmostEqual(row['selected']['voltage_drop_v'],.4)
        self.assertEqual(row['selected']['corrected_ampacity_a'],24)
        del rule['correction_factors']
        self.assertEqual(conductor_sizing([wire],{'c':rule})['status'],'blocked_missing_input')

    def graph(self):
        return [record('q','device',sccr_ka=65,sccr_source='breaker datasheet'),record('v','device',sccr_ka=5,sccr_source='drive datasheet'),record('e','connection',from_id='q',to_id='v',connection_type='power')]

    def test_sccr_plain_minimum_and_explicit_combination(self):
        method=self.rule(algorithm='minimum_verified_ratings',approved=True,reviewer='Owner',available_fault_ka=10,fault_source='site study')
        result=sccr_report(self.graph(),method)
        self.assertEqual(result['sccr_ka'],5)
        self.assertFalse(result['adequate_for_supplied_fault'])
        method['combinations']=[{'component_ids':['q','v'],'sccr_ka':65,'source':'tested exact combination table','conditions_verified':True}]
        result=sccr_report(self.graph(),method)
        self.assertEqual(result['sccr_ka'],65)
        self.assertTrue(result['adequate_for_supplied_fault'])
        method['combinations'][0]['conditions_verified']=False
        self.assertEqual(sccr_report(self.graph(),method)['status'],'blocked_missing_input')

    def test_sccr_missing_rating_never_defaulted(self):
        method=self.rule(algorithm='minimum_verified_ratings',approved=True,reviewer='Owner',available_fault_ka=10,fault_source='study')
        graph=self.graph()
        del graph[1]['properties']['sccr_ka']
        self.assertIsNone(sccr_report(graph,method)['sccr_ka'])
        method['algorithm']='invented uplift'
        self.assertEqual(sccr_report(self.graph(),method)['status'],'blocked_missing_input')

    def test_thermal_budget_uses_loss_duty_capacity_and_derating(self):
        rules=self.rule(ambient_c=30,max_internal_c=40,cooling_capacity_w=100,enclosure_conductance_w_per_k=10,capacity_derating=.8)
        device=record('d','drive',heat_loss_w=200,heat_source='manufacturer losses curve',thermal_duty_factor=.5,quantity=2)
        result=thermal_budget([device],rules)
        self.assertEqual(result['total_heat_loss_w'],200)
        self.assertEqual(result['allowable_heat_w'],160)
        self.assertFalse(result['within_supplied_budget'])
        device['properties']['thermal_duty_factor']=.2
        self.assertTrue(thermal_budget([device],rules)['within_supplied_budget'])
        del device['properties']['heat_source']
        self.assertEqual(thermal_budget([device],rules)['status'],'blocked_missing_input')

class ControlsIntegrityRegressionTests(unittest.TestCase):
    def branch(self,protection):
        motor=record('m','motor',electrical_type='AC',phases=3,voltage_v=480,current_a=10,power_factor=.8,source='fixture nameplate')
        rule={'profile':'fixture reviewed method','source':'fixture method section 2','protection_factor':2.5,'conductor_factor':1.25,'minimum_protection_a':10,'standard_ratings_a':[25],'rating_policy':'not_exceed','required_roles':['protection'],'approved_catalog_sets':[{'protection':'q'}]}
        product={'id':'q','source':'fixture catalog','supported_load_types':['motor'],'voltages_v':[480],**protection}
        return branch_proposals([motor],[product],{'motor':rule})

    def test_oversized_fixed_protection_cannot_impersonate_required_rating(self):
        self.assertEqual(self.branch({'rated_current_a':100})['status'],'blocked_missing_input')
        result=self.branch({'rated_current_a':25})
        self.assertEqual(result['rows'][0]['protection_rating_a'],25)

    def test_adjustable_frame_needs_sourced_permitted_trip_setting(self):
        product={'rated_current_a':100,'protection_type':'adjustable','trip_settings_a':[20,25,30],'trip_source':'fixture manufacturer trip settings table'}
        self.assertEqual(self.branch(product)['status'],'needs_engineering_decision')
        product['trip_settings_a']=[20,30]
        self.assertEqual(self.branch(product)['status'],'blocked_missing_input')
        product['trip_settings_a']=[25]
        del product['trip_source']
        self.assertEqual(self.branch(product)['status'],'blocked_missing_input')

    def test_adjustable_range_requires_continuous_adjustment_evidence(self):
        product={'rated_current_a':100,'protection_type':'adjustable','trip_range_a':{'min':10,'max':30,'continuous':True},'trip_source':'fixture continuous adjustment specification'}
        self.assertEqual(self.branch(product)['status'],'needs_engineering_decision')
        del product['trip_range_a']['continuous']
        self.assertEqual(self.branch(product)['status'],'blocked_missing_input')

    def test_thermal_fraction_cannot_multiply_capacity_above_model(self):
        rules={'profile':'fixture model','source':'fixture heat transfer method','ambient_c':30,'max_internal_c':40,'cooling_capacity_w':100,'enclosure_conductance_w_per_k':10,'capacity_derating':2}
        device=record('d','device',heat_loss_w=150,heat_source='fixture loss curve',thermal_duty_factor=1)
        self.assertEqual(thermal_budget([device],rules)['status'],'blocked_missing_input')
        rules['capacity_derating']=1
        self.assertEqual(thermal_budget([device],rules)['allowable_heat_w'],200)
        rules['capacity_derating']=0
        self.assertEqual(thermal_budget([device],rules)['status'],'blocked_missing_input')

    def test_plc_currents_require_voltage_matched_explicit_bus_evidence(self):
        signals=[record('s','signal',signal_class='DI',quantity=3)]
        cpu={'id':'c','kind':'cpu','source':'fixture5V bus','capacities':{},'supported_modules':['m'],'max_modules':1,'expansion_power_ma':100,'expansion_power_rail_v':5}
        module={'id':'m','kind':'module','source':'fixture24V current','capacities':{'DI':8},'power_ma':90,'power_rail_v':24}
        self.assertIsNone(configure_hardware(signals,[cpu,module])['selected'])
        module['power_rail_v']=5
        result=configure_hardware(signals,[cpu,module])
        self.assertEqual(result['selected']['power_rail_v'],5)
        self.assertEqual(result['selected']['power_ma'],90)
        del module['power_rail_v']
        self.assertIsNone(configure_hardware(signals,[cpu,module])['selected'])
        module['power_rail_v']=5
        del cpu['expansion_power_rail_v']
        self.assertIsNone(configure_hardware(signals,[cpu,module])['selected'])
