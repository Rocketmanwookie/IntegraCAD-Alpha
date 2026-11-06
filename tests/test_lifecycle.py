"""Design records without CAD geometry must survive CAD synchronization."""
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest

from integracad.project import ProjectStore
from freecad.IntegraCADAlpha.lifecycle import _cad_snapshot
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
