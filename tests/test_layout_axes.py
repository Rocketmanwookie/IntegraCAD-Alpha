import unittest
from integracad.engineering import layout_fit

class FrontLayoutTests(unittest.TestCase):
    def test_front_plane_uses_height_z_not_depth_y_and_accepts_relative_negative(self):
        panel={'id':'p','kind':'CI_Panel','properties':{'width_mm':500,'height_mm':500},'parent_id':None}
        rail={'id':'r','kind':'CI_DINRail','properties':{'position':[100,200,50]},'parent_id':'p'}
        child={'id':'c','kind':'CI_Device','properties':{'layout_plane':'XZ','layout':{'x':-5,'y':5,'width':20,'height':30}},'parent_id':'r'}
        result=layout_fit([panel,rail,child])
        self.assertEqual(result['issues'],[])
        self.assertEqual((result['rectangles'][0]['x'],result['rectangles'][0]['y']),(95,55))

    def records(self):
        return [
            {'id':'p','kind':'CI_Panel','properties':{'width_mm':500,'height_mm':500},'parent_id':None},
            {'id':'r','kind':'CI_DINRail','properties':{'position':[100,0,50]},'parent_id':'p'},
            {'id':'c','kind':'CI_Device','properties':{'layout_plane':'XZ','layout':{'x':0,'y':0,'width':20,'height':30}},'parent_id':'r'}]

    def test_rotated_child_and_nonpanel_ancestor_require_actual_projected_bounds(self):
        for index in (1,2):
            with self.subTest(index=index):
                records=self.records();records[index]['properties']['rotation']=[0,0,1,0]
                result=layout_fit(records)
                self.assertEqual(result['status'],'blocked_missing_input')
                self.assertTrue(any('projected bounds' in issue for issue in result['issues']))
                self.assertEqual(result['rectangles'],[])

    def test_identity_quaternions_and_root_global_rotation_keep_local_fit(self):
        for sign in (1,-1):
            records=self.records()
            records[0]['properties']['rotation']=[0,0,1,0]
            records[1]['properties']['rotation']=[0,0,0,sign]
            records[2]['properties']['rotation']=[0,0,0,sign]
            self.assertEqual(layout_fit(records)['issues'],[])

    def test_boolean_nonfinite_zero_or_malformed_quaternion_is_blocked(self):
        for rotation in ([True,0,0,1],[0,float('nan'),0,1],[0,0,0,0],[0,0,1],[0,0,0,2]):
            with self.subTest(rotation=rotation):
                records=self.records();records[2]['properties']['rotation']=rotation
                self.assertEqual(layout_fit(records)['status'],'blocked_missing_input')
