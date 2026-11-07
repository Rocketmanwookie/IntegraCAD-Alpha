import unittest
from freecad.IntegraCADAlpha.hardware_browser import catalog_items,filter_items,categories

class HardwareCatalogTests(unittest.TestCase):
    def test_cascading_category_and_search_keep_original_item_data(self):
        source={'document':'Fixture catalog','revision':'test'}
        catalog={'products':[{'id':'CPU-1','kind':'cpu','manufacturer':'Fixture','label':'Controller','source':source},{'article_number':'DI-1','category':'Digital input','manufacturer':'Fixture','label':'16 input module','source':source}]}
        items=catalog_items(catalog)
        self.assertEqual(categories(items),['CPU','Digital input'])
        self.assertEqual([r['article_number'] for r in filter_items(items,'CPU','controller')],['CPU-1'])
        self.assertEqual(filter_items(items,'Digital input','CPU-1'),[])
        self.assertEqual(items[0]['product']['source'],source)
        self.assertNotIn('terminals',items[0]['product'])
    def test_same_article_different_items_are_not_silently_merged(self):
        items=catalog_items({'products':[{'id':'123','manufacturer':'A','kind':'module'},{'id':'123','manufacturer':'B','kind':'module'}]})
        self.assertEqual(len(items),2)
        self.assertNotEqual(items[0]['key'],items[1]['key'])
    def test_bad_catalog_structure_is_rejected(self):
        for catalog in ({'products':{}},[42]):
            with self.assertRaises(ValueError):catalog_items(catalog)

    def test_cpu_category_does_not_assert_siemens_family(self):
        from freecad.IntegraCADAlpha.commands import _catalog_kind
        for product in ({'kind':'cpu','manufacturer':'Fixture'},
                        {'kind':'cpu','manufacturer':'Other','family':'S7-1200'},
                        {'kind':'cpu','manufacturer':'Siemens','family':'S7-1500'},
                        {'kind':'cpu','manufacturer':'Siemens','label':'S7-1200 compatible'}):
            self.assertEqual(_catalog_kind(product),'CI_Device')
        self.assertEqual(_catalog_kind({'kind':'cpu','manufacturer':'Siemens AG','generation':'S7-1200 G2'}),'CI_SiemensS71200')
        self.assertEqual(_catalog_kind({'kind':'cpu','manufacturer':'Siemens','family':'S7-1200'}),'CI_SiemensS71200')
        self.assertEqual(_catalog_kind({'roles':['din_rail']}),'CI_DINRail')
