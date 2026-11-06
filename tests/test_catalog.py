"""The shipped catalog must exercise real sourced expansion constraints."""
import copy
import json
from pathlib import Path
import unittest
from integracad.engineering import configure_hardware

class SiemensCatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog=json.loads((Path(__file__).resolve().parents[1]/'examples/siemens-g2-catalog.json').read_text())
        self.records=[{'id':key,'kind':'CI_Signal','label':key,'properties':{'signal_class':kind,'interface':interface,'quantity':quantity}}
                      for key,kind,interface,quantity in [('di','DI','PNP',14),('do','DO','PNP',10),('ai','AI','4-20mA',2),('ao','AO','0-10V',1)]]
    def test_sourced_expansion_satisfies_spare_channels_slot_and_bus_budget(self):
        result=configure_hardware(self.records,self.catalog,spare=.2)
        self.assertEqual(result['required'],{'DI:PNP':17,'DO:PNP':12,'AI:4-20mA':3,'AO:0-10V':2})
        selected=result['selected'];self.assertIsNotNone(selected)
        self.assertTrue(selected['modules'])
        by_id={p['id']:p for p in self.catalog['products']};cpu=by_id[selected['cpu']]
        self.assertLessEqual(len(selected['modules']),cpu['max_modules'])
        self.assertLessEqual(selected['power_ma'],cpu['expansion_power_ma']['value'])
        self.assertEqual(selected['power_rail_v'],5)
        self.assertEqual(cpu['expansion_power_rail_v'],{'value':5,'unit':'V'})
        self.assertTrue(all(by_id[mid]['power_rail_v']==selected['power_rail_v'] for mid in selected['modules']))
        for key,required in result['required'].items():self.assertGreaterEqual(selected['capacity'].get(key,0),required)
        self.assertEqual(set(selected['modules']),set(cpu['supported_modules']))
        self.assertTrue(all(source['url'].startswith('https://docs.tia.siemens.cloud/') for source in selected['sources']))
    def test_catalog_keeps_single_mode_channels_and_g2_identity_without_fake_terminals(self):
        by_id={p['id']:p for p in self.catalog['products']}
        self.assertEqual(len(by_id),5)
        for product in by_id.values():
            self.assertEqual(product['generation'],'S7-1200 G2')
            self.assertNotIn('terminals',product);self.assertNotIn('asset_path',product)
            self.assertEqual(product['geometry_basis'],'manufacturer dimensional envelope; not electro-enhanced CAD')
            self.assertEqual(product['height'],125);self.assertEqual(product['depth'],100)
            self.assertTrue(product['source']['locator'])
            if product['kind']=='module':self.assertEqual(len(product['capacities']),1)
        self.assertEqual(by_id['6ES7214-1AH50-0XB0']['width'],80)
    def test_unlisted_classic_module_cannot_satisfy_g2_demand(self):
        catalog=copy.deepcopy(self.catalog)
        catalog['products'].append({'id':'CLASSIC-UNSUPPORTED','kind':'module','generation':'S7-1200','capacities':{'DI:PNP':1000},'power_ma':1,'source':'fixture explicitly not compatible'})
        records=[{'id':'many','kind':'CI_Signal','properties':{'signal_class':'DI','interface':'PNP','quantity':200}}]
        result=configure_hardware(records,catalog)
        self.assertIsNone(result['selected'])
    def test_over_bus_budget_is_blocked(self):
        catalog=copy.deepcopy(self.catalog)
        for product in catalog['products']:
            if product['kind']=='module':product['power_ma']=1601
        self.assertIsNone(configure_hardware(self.records,catalog)['selected'])
