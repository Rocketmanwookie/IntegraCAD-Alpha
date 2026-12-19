"""Design records without CAD geometry must survive CAD synchronization."""
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest

from integracad.project import ProjectStore
from freecad.IntegraCADAlpha.lifecycle import _cad_snapshot, equivalent_snapshots
from freecad.IntegraCADAlpha.objects import validate_record_geometry

class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.store=ProjectStore(Path(self.temp.name)/'project.sqlite')
    def tearDown(self):
        self.store.close();self.temp.cleanup()
    def cad(self,record):
        return SimpleNamespace(IntegraID=record['id'],IntegraKind=record['kind'],IntegraProperties=json.dumps(record['properties']),Label=record['label'],InList=[])
    def test_unbound_signals_circuits_and_their_links_survive(self):
        part=self.store.create('CI_Device','Device',{})
        signal=self.store.create('CI_Signal','Signal',{'signal_type':'DI'})
        circuit=self.store.create('CI_Circuit','Motor',{'load_type':'motor'})
        self.store.connect(signal['id'],part['id'],{})
        self.store.connect(circuit['id'],part['id'],{})
        snapshot=_cad_snapshot(SimpleNamespace(Objects=[self.cad(part)]),self.store)
        self.assertEqual({r['id'] for r in snapshot['objects']},{part['id'],signal['id'],circuit['id']})
        self.assertEqual(len(snapshot['connections']),2)
    def test_explicit_parent_deletion_cascades_but_keeps_unrelated_domain_records(self):
        rail=self.store.create('CI_DINRail','Rail',{})
        device=self.store.create('CI_Device','PLC',{'mounting':'DIN'},rail['id'])
        pin=self.store.create('CI_Terminal','X1',{},device['id'])
        signal=self.store.create('CI_Signal','DI',{})
        self.store.connect(pin['id'],signal['id'],{})
        snapshot=_cad_snapshot(SimpleNamespace(Objects=[self.cad(r) for r in self.store.list()]),self.store,rail['id'])
        self.assertEqual([r['id'] for r in snapshot['objects']],[signal['id']])
        self.assertEqual(snapshot['connections'],[])
        self.store.replace_snapshot(snapshot)
    def test_geometry_contract_rejects_invalid_before_cad_mutation(self):
        for props in ({'width':-1,'height':3,'depth':4},{'position':[0,float('nan'),0]},{'rotation':[0,0,0,0]}):
            with self.assertRaises(ValueError): validate_record_geometry(props)
    def test_geometry_contract_accepts_terminal_and_positive_envelope(self):
        validate_record_geometry({'position':[1,2,3],'rotation':[0,0,0,1]})
        validate_record_geometry({'width':3,'height':4,'depth':5})

    def test_native_route_geometry_updates_wire_and_edge_without_identity_changes(self):
        a=self.store.create('CI_Terminal','A',{});b=self.store.create('CI_Terminal','B',{})
        wire=self.store.create('CI_Wire','W1',{'cables_object':'Route','length_m':99})
        edge=self.store.connect(a['id'],b['id'],{'wire_id':wire['id'],'length_m':99})
        points=[SimpleNamespace(x=0,y=0,z=0),SimpleNamespace(x=300,y=400,z=0)]
        class Placement:
            def multVec(self,p):return SimpleNamespace(x=p.x+10,y=p.y+20,z=p.z+30)
        route=SimpleNamespace(Points=points,getGlobalPlacement=lambda:Placement())
        doc=SimpleNamespace(Objects=[self.cad(wire)],getObject=lambda name:route if name=='Route' else None)
        snapshot=_cad_snapshot(doc,self.store)
        routed=next(r for r in snapshot['objects'] if r['id']==wire['id'])
        self.assertEqual(routed['properties']['route_points_mm'],[[10.,20.,30.],[310.,420.,30.]])
        self.assertAlmostEqual(routed['properties']['length_m'],0.5)
        self.assertEqual(snapshot['connections'][0]['id'],edge['id'])
        self.assertAlmostEqual(snapshot['connections'][0]['properties']['length_m'],0.5)

    def test_snapshot_equivalence_ignores_order_but_rejects_content_changes(self):
        import copy
        a=self.store.create('CI_Device','A',{});b=self.store.create('CI_Device','B',{})
        self.store.connect(a['id'],b['id'],{})
        baseline=self.store.snapshot();reordered=copy.deepcopy(baseline)
        reordered['objects'].reverse();reordered['connections'].reverse()
        self.assertTrue(equivalent_snapshots(baseline,reordered))
        reordered['objects'][0]['label']='Changed'
        self.assertFalse(equivalent_snapshots(baseline,reordered))
