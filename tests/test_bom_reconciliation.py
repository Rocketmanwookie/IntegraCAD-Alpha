import unittest
from integracad.exports import schedule_rows
from freecad.IntegraCADAlpha.integrations import bom_candidates

class BOMReconciliationTests(unittest.TestCase):
    def test_drawing_and_native_bom_contain_identical_physical_instances(self):
        kinds=['CI_Device','CI_LibraryPart','CI_Terminal','CI_Circuit','CI_Signal','CI_Fastener','CI_SafetyCircuit','CI_FormSubmission','CI_Wire','CI_Cable']
        records=[{'id':str(i),'kind':k,'label':k,'parent_id':None,'properties':{'quantity':2}} for i,k in enumerate(kinds)]
        native=[r['id'] for r in bom_candidates(records)]
        exported=schedule_rows(records,'bom')
        self.assertEqual([r['id'] for r in exported],native)
        self.assertEqual([r['kind'] for r in exported],['CI_Device','CI_Fastener','CI_Wire','CI_Cable'])
        self.assertTrue(all(r['quantity']==2 for r in exported))
