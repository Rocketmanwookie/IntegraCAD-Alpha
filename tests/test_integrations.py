import unittest
from freecad.IntegraCADAlpha.integrations import route_points,route_length_mm,bom_candidates

class IntegrationContractTests(unittest.TestCase):
    def test_routing_preserves_waypoints_and_measures_polyline(self):
        points=route_points([0,0,0],[3,4,12],[[3,4,0]])
        self.assertEqual(points,[[0.,0.,0.],[3.,4.,0.],[3.,4.,12.]])
        self.assertEqual(route_length_mm(points),17.)
    def test_routing_rejects_bad_and_identical_endpoints(self):
        with self.assertRaises(ValueError):route_points([0,0,0],[0,0,0])
        with self.assertRaises(ValueError):route_points([0,0,0],[float('inf'),0,0])
    def test_bom_excludes_logical_objects_and_library_prototypes(self):
        records=[{'id':str(i),'kind':kind,'properties':{}} for i,kind in enumerate(['CI_Device','CI_LibraryPart','CI_Terminal','CI_Circuit','CI_Signal','CI_Fastener','CI_SafetyCircuit'])]
        self.assertEqual([r['kind'] for r in bom_candidates(records)],['CI_Device','CI_Fastener'])
