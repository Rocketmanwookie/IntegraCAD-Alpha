import copy
import unittest
from integracad.panel_configurator import recommend_system, ROLE_FACTS

SOURCE={'url':'https://example.invalid/explicit-test-profile','revision':'fixture'}

def catalog_and_requirements():
    products=[];items=[]
    for index,(role,facts) in enumerate(ROLE_FACTS.items()):
        props={};constraints={}
        for fact in facts:
            if fact in {'rated_current','contact_current'}:value,unit=5,'A'
            elif 'voltage' in fact:value,unit=24,'V'
            elif fact in {'width','height','depth','length','diameter'}:value,unit=100,'mm'
            elif fact=='positions':value,unit=12,'count'
            elif fact=='poles':value,unit=3,'count'
            elif fact=='lockable':value,unit=True,None
            elif fact in {'protocols','compatible_articles'}:value,unit=['PROFINET'] if fact=='protocols' else ['CPU-G2'],None
            elif fact=='channel_capacity':value,unit={'DI:PNP':16},'count'
            else:value,unit='explicit-fixture-value',None
            props[fact]={'value':value,'unit':unit} if unit and fact!='channel_capacity' else value
            constraints[fact]={'op':'capacity' if fact=='channel_capacity' else 'contains' if isinstance(value,list) else 'eq','value':value}
            if unit:constraints[fact]['unit']=unit
        products.append({'article_number':'PART-'+str(index),'manufacturer':'Fixture','roles':[role],'source':SOURCE,'properties':props,'generation':'G2','compatible_cpu_ids':['CPU-G2'],'mounting':'DIN'})
        items.append({'role':role,'quantity':1,'source':SOURCE,'constraints':constraints})
    return {'products':products},{'cpu_id':'CPU-G2','generation':'G2','items':items}

class PanelConfiguratorTests(unittest.TestCase):
    def test_every_role_accepts_only_sourced_matching_exact_article(self):
        catalog,requirements=catalog_and_requirements()
        result=recommend_system([],catalog,requirements)
        self.assertEqual(result['unresolved'],[])
        self.assertEqual(len(result['proposals']),len(ROLE_FACTS))
        for proposal in result['proposals']:
            self.assertEqual(len(proposal['candidates']),1)
            candidate=proposal['candidates'][0]
            self.assertTrue(candidate['article_number'])
            self.assertEqual(candidate['source'],SOURCE)
            self.assertEqual(candidate['mounting'],'DIN')
    def test_missing_roles_facts_and_catalog_evidence_are_actionable(self):
        result=recommend_system([],{'products':[]},{'items':[]})
        self.assertEqual(set(result['missing_roles']),set(ROLE_FACTS))
        self.assertEqual(result['status'],'blocked_missing_input')
        catalog,requirements=catalog_and_requirements()
        requirements['items'][0]['constraints'].pop('rated_current')
        catalog['products'][1].pop('source')
        result=recommend_system([],catalog,requirements)
        by_role={r['role']:r for r in result['unresolved']}
        self.assertIn('rated_current',by_role['power_supply']['missing'])
        self.assertIn('hmi',by_role)
    def test_cpu_generation_protocol_and_units_reject_incompatible_candidates(self):
        for mutation in ('cpu','generation','protocol','units'):
            catalog,requirements=catalog_and_requirements()
            remote=next(p for p in catalog['products'] if 'remote_io' in p['roles'])
            if mutation=='cpu':remote['compatible_cpu_ids']=['OTHER-CPU']
            if mutation=='generation':remote['generation']='S7-1200 classic'
            if mutation=='protocol':remote['properties']['protocols']=['PROFIBUS']
            if mutation=='units':remote['properties']['power_voltage']['unit']='mV'
            result=recommend_system([],catalog,requirements)
            proposal=next(p for p in result['proposals'] if p['role']=='remote_io')
            self.assertEqual(proposal['candidates'],[])
    def test_optional_role_requires_explicit_sourced_not_applicable_decision(self):
        catalog,requirements=catalog_and_requirements()
        item=next(i for i in requirements['items'] if i['role']=='thin_client')
        item.update(applicable=False,reason='No thin client in this project')
        result=recommend_system([],catalog,requirements)
        self.assertEqual(result['unresolved'],[])
        self.assertFalse(any(p['role']=='thin_client' for p in result['proposals']))
    def test_source_backed_derived_terminal_psu_and_enclosure_requirements(self):
        catalog,requirements=catalog_and_requirements()
        for item in requirements['items']:
            if item['role']=='power_supply':item['constraints'].pop('rated_current')
            if item['role']=='terminal_strip':item.pop('quantity');item['constraints'].pop('positions')
            if item['role']=='enclosure':
                for key in ('width','height','depth'):item['constraints'].pop(key)
        requirements['policies']={
          'dc_power':{'source':SOURCE,'voltage':{'value':24,'unit':'V'},'headroom_fraction':.2,'derating':.8},
          'field_terminals':{'source':SOURCE,'spare_fraction':.2,'positions_per_strip':12},
          'enclosure':{'source':SOURCE,'clearance':{'value':10,'unit':'mm'},'depth_clearance':{'value':10,'unit':'mm'}}}
        records=[{'id':'signal','kind':'CI_Signal','properties':{'wires':3,'quantity':5,'field_terminal_required':True,'source':SOURCE}},
          {'id':'load','kind':'CI_Device','properties':{'dc_power_included':True,'power_voltage':{'value':24,'unit':'V'},'current_a':{'value':2,'unit':'A'},'quantity':1,'source':SOURCE}},
          {'id':'part','kind':'CI_Device','properties':{'layout':{'x':0,'y':0,'width':50,'height':60},'depth':40,'source':SOURCE}}]
        result=recommend_system(records,catalog,requirements)
        proposals={p['role']:p for p in result['proposals']}
        self.assertAlmostEqual(proposals['power_supply']['constraints']['rated_current']['value'],3)
        self.assertEqual(proposals['terminal_strip']['quantity'],2)
        self.assertEqual(proposals['terminal_strip']['constraints']['positions']['value'],12)
        self.assertEqual(proposals['enclosure']['constraints']['width']['value'],70)
        self.assertEqual(proposals['enclosure']['constraints']['height']['value'],80)
        self.assertEqual(proposals['enclosure']['constraints']['depth']['value'],50)
    def test_missing_derived_load_source_or_policy_does_not_invent_ratings(self):
        catalog,requirements=catalog_and_requirements()
        item=next(i for i in requirements['items'] if i['role']=='power_supply')
        item['constraints'].pop('rated_current')
        requirements['policies']={'dc_power':{'voltage':{'value':24,'unit':'V'},'headroom_fraction':.2,'derating':.8}}
        result=recommend_system([],catalog,requirements)
        self.assertIn('power_supply',{r['role'] for r in result['unresolved']})

    def test_policy_minimums_cannot_be_silently_undercut_by_explicit_requirements(self):
        catalog,requirements=catalog_and_requirements()
        requirements['policies']={'dc_power':{'source':SOURCE,'voltage':{'value':24,'unit':'V'},'headroom_fraction':.2,'derating':.8}}
        item=next(i for i in requirements['items'] if i['role']=='power_supply')
        item['constraints']['rated_current']={'op':'min','value':1,'unit':'A'}
        records=[{'id':'load','kind':'CI_Device','properties':{'dc_power_included':True,'power_voltage':{'value':24,'unit':'V'},'current_a':{'value':2,'unit':'A'},'source':SOURCE}}]
        result=recommend_system(records,catalog,requirements)
        self.assertIn('power_supply',{r['role'] for r in result['unresolved']})
        self.assertFalse(any(p['role']=='power_supply' and p['candidates'] for p in result['proposals']))

    def test_enclosure_derivation_resolves_xz_ancestor_positions(self):
        catalog,requirements=catalog_and_requirements()
        item=next(i for i in requirements['items'] if i['role']=='enclosure')
        for key in ('width','height','depth'):item['constraints'].pop(key)
        requirements['policies']={'enclosure':{'source':SOURCE,'clearance':{'value':10,'unit':'mm'},'depth_clearance':{'value':10,'unit':'mm'}}}
        records=[{'id':'p','kind':'CI_Panel','properties':{},'parent_id':None},
          {'id':'r1','kind':'CI_DINRail','properties':{'position':[100,0,50]},'parent_id':'p'},
          {'id':'r2','kind':'CI_DINRail','properties':{'position':[300,0,150]},'parent_id':'p'},
          {'id':'d1','kind':'CI_Device','parent_id':'r1','properties':{'source':SOURCE,'layout_plane':'XZ','layout':{'x':-5,'y':5,'width':20,'height':30},'depth':10}},
          {'id':'d2','kind':'CI_Device','parent_id':'r2','properties':{'source':SOURCE,'layout_plane':'XZ','layout':{'x':5,'y':5,'width':20,'height':30},'depth':10}}]
        result=recommend_system(records,catalog,requirements)
        proposal=next(p for p in result['proposals'] if p['role']=='enclosure')
        self.assertEqual(proposal['constraints']['width']['value'],250)
        self.assertEqual(proposal['constraints']['height']['value'],150)

    def test_separately_named_requirements_allow_multiple_power_domains(self):
        catalog,requirements=catalog_and_requirements()
        first=next(i for i in requirements['items'] if i['role']=='power_supply');first['id']='dc-main'
        second=copy.deepcopy(first);second['id']='dc-aux';second['quantity']=2
        requirements['items'].append(second)
        result=recommend_system([],catalog,requirements)
        self.assertEqual(result['unresolved'],[])
        power=[p for p in result['proposals'] if p['role']=='power_supply']
        self.assertEqual({p['requirement_id'] for p in power},{'dc-main','dc-aux'})
        self.assertEqual(sorted(p['quantity'] for p in power),[1,2])

    def test_malformed_role_string_cannot_impersonate_a_role_list(self):
        catalog,requirements=catalog_and_requirements()
        supply=next(p for p in catalog['products'] if p['roles']==['power_supply'])
        supply['roles']='not_power_supply'
        result=recommend_system([],catalog,requirements)
        self.assertFalse(next(p for p in result['proposals'] if p['role']=='power_supply')['candidates'])

    def test_empty_protocol_and_malformed_source_cannot_claim_compatibility(self):
        catalog,requirements=catalog_and_requirements()
        remote=next(i for i in requirements['items'] if i['role']=='remote_io')
        remote['constraints']['protocols']['value']=[]
        supply=next(p for p in catalog['products'] if p['roles']==['power_supply'])
        supply['source']={'url':True,'revision':True}
        result=recommend_system([],catalog,requirements)
        self.assertIn('remote_io',{r['role'] for r in result['unresolved']})
        self.assertFalse(next(p for p in result['proposals'] if p['role']=='power_supply')['candidates'])

    def test_enclosure_derived_bounds_block_rotated_parts_and_ancestors(self):
        for index in (0,1):
            catalog,requirements=catalog_and_requirements()
            item=next(i for i in requirements['items'] if i['role']=='enclosure')
            for key in ('width','height','depth'):item['constraints'].pop(key)
            requirements['policies']={'enclosure':{'source':SOURCE,'clearance':{'value':10,'unit':'mm'},'depth_clearance':{'value':10,'unit':'mm'}}}
            records=[{'id':'r','kind':'CI_DINRail','properties':{'position':[0,0,0]},'parent_id':None},
                     {'id':'d','kind':'CI_Device','parent_id':'r','properties':{'source':SOURCE,'layout_plane':'XZ','layout':{'x':0,'y':0,'width':20,'height':30},'depth':10}}]
            records[index]['properties']['rotation']=[0,0,1,0]
            result=recommend_system(records,catalog,requirements)
            self.assertFalse(any(p['role']=='enclosure' and p['candidates'] for p in result['proposals']))
            self.assertTrue(any(issue['role']=='enclosure' and 'projected bounds' in issue['reason'] for issue in result['unresolved']))

    def test_enclosure_invalid_quaternion_does_not_produce_dimensions(self):
        for rotation in ([False,0,0,1],[0,0,float('inf'),1]):
            catalog,requirements=catalog_and_requirements()
            requirements['policies']={'enclosure':{'source':SOURCE,'clearance':{'value':10,'unit':'mm'},'depth_clearance':{'value':10,'unit':'mm'}}}
            records=[{'id':'d','kind':'CI_Device','properties':{'source':SOURCE,'rotation':rotation,'layout':{'x':0,'y':0,'width':20,'height':30},'depth':10}}]
            result=recommend_system(records,catalog,requirements)
            self.assertIn('enclosure',{i['role'] for i in result['unresolved']})
            self.assertFalse(any(p['role']=='enclosure' and p['candidates'] for p in result['proposals']))
