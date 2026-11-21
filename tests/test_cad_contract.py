import unittest
from freecad.IntegraCADAlpha.contract import terminal_records, validate_mount
from freecad.IntegraCADAlpha.commands import STEPS, panel_layout_options

class CADContractTests(unittest.TestCase):
    def test_workflow_exposes_bom_as_the_final_stage(self):
        self.assertEqual(STEPS[-1][0], 'BOM')

    def test_panel_layout_exposes_a_plain_din_rail_action(self):
        self.assertIn(('Place DIN rail', 'CI_DINRail'), panel_layout_options())

    def test_terminal_metadata_keeps_pin_and_coordinates(self):
        result = terminal_records({'terminals':[{'pin':'X1:1','position':[1,2,3],'direction':[0,0,1]}]})
        self.assertEqual(result[0]['pin'], 'X1:1')
        self.assertEqual(result[0]['position'], [1.,2.,3.])
    def test_bulk_metadata_requires_source_direction_before_any_import(self):
        # Removing the source-direction guard would silently persist +Z as metadata.
        for direction in ('absent',None):
            item={'pin':'X1:1','position':[1,2,3]}
            if direction!='absent':item['direction']=direction
            with self.assertRaisesRegex(ValueError,'Place Terminal'):
                terminal_records({'terminals':[item]},require_direction=True)
        data={'units':'mm','terminals':[{'pin':'X1:1','position':[1,2,3],'direction':[0,2,0]}]}
        imported=terminal_records(data,require_direction=True)
        self.assertEqual(imported[0]['position'],[1.,2.,3.])
        self.assertEqual(imported[0]['direction'],[0.,1.,0.])
        with self.assertRaises(ValueError):terminal_records(dict(data,units='inch'),require_direction=True)
        with self.assertRaises(ValueError):terminal_records(dict(data,terminals=data['terminals']*2),require_direction=True)
    def test_rejects_unknown_coordinate_units(self):
        with self.assertRaises(ValueError):
            terminal_records({'units':'inch','terminals':[{'pin':'1','position':[1,2,3]}]})
    def test_din_mount_requires_rail(self):
        with self.assertRaises(ValueError): validate_mount('DIN','CI_Panel')
        validate_mount('DIN','CI_DINRail')
    def test_rejects_duplicate_and_nonfinite_terminals(self):
        for terms in [[{'pin':'1','position':[1,2,3]}]*2,[{'pin':'1','position':[float('nan'),0,0]}]]:
            with self.assertRaises(ValueError): terminal_records({'terminals':terms})

class WorkflowPipelineTests(unittest.TestCase):
    def test_wire_creation_reaches_schedule_once_and_graph(self):
        import tempfile
        from pathlib import Path
        from integracad.project import ProjectStore
        from integracad.engineering import wire_schedule
        from freecad.IntegraCADAlpha.contract import create_wire, snapshot_records
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                a=project.create('CI_Terminal','X1:1',{})
                b=project.create('CI_Terminal','X2:1',{})
                wire=create_wire(project,a['id'],b['id'],{'label':'W1','connection_type':'power','wire_rule':{'profile':'US project','source':'reviewed project rule','size':18,'size_unit':'AWG','color':'blue'}})
                records=snapshot_records(project)
                report=wire_schedule(records)
                self.assertEqual(len(report['rows']),1)
                self.assertEqual(report['rows'][0]['id'],wire['id'])
                self.assertEqual(len([r for r in records if r['properties'].get('from_id')==a['id']]),1)
                self.assertEqual({r['id'] for r in project.trace(a['id'])},{a['id'],b['id']})
    def test_form_defaults_are_canonical(self):
        from freecad.IntegraCADAlpha.contract import form_defaults
        from integracad.engineering import signal_requirements,layout_fit,safety_summary
        signal={'id':'s','kind':'CI_Signal','properties':form_defaults('CI_Signal')}
        self.assertEqual(signal_requirements([signal])['required'],{})
        self.assertEqual(signal['properties']['intake']['schema_version'],2)
        self.assertEqual(signal['properties']['intake']['signals'],[])
        panel={'id':'p','kind':'CI_Panel','label':'Panel','properties':form_defaults('CI_Panel')}
        self.assertEqual(layout_fit([panel])['panel_size'],[800.,1200.])
        safety=form_defaults('CI_SafetyCircuit')
        safety.update(function='stop motion',safe_state='de-energized',reset_behavior='manual reset',reviewer='designer',source='source document')
        self.assertEqual(safety_summary([{'id':'safety','kind':'CI_SafetyCircuit','properties':safety}])['rows'][0]['missing'],[])
    def test_snapshot_normalizes_legacy_graph_without_double_edges(self):
        import tempfile
        from pathlib import Path
        from integracad.project import ProjectStore
        from freecad.IntegraCADAlpha.contract import snapshot_records
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                a=project.create('CI_Terminal','a',{});b=project.create('CI_Terminal','b',{})
                edge=project.connect(a['id'],b['id'],{'connection_type':'power'})
                records=snapshot_records(project)
                self.assertEqual(records[-1]['properties']['from_id'],a['id'])
                self.assertEqual(records[-1]['properties']['to_id'],b['id'])

class LibraryMatchTests(unittest.TestCase):
    def test_exact_manufacturer_prevents_wrong_geometry_for_same_article(self):
        from freecad.IntegraCADAlpha.commands import _library_match
        records=[{'id':'a','kind':'CI_LibraryPart','properties':{'article_number':'123','manufacturer':'Vendor A'}},{'id':'b','kind':'CI_LibraryPart','properties':{'article_number':'123','manufacturer':'Vendor B'}}]
        self.assertEqual(_library_match(records,'123','Vendor B')['id'],'b')
        self.assertIsNone(_library_match(records,'123','Vendor C'))
        self.assertIsNone(_library_match(records,'123'))
    def test_siemens_ag_label_is_same_known_manufacturer(self):
        from freecad.IntegraCADAlpha.commands import _library_match
        records=[{'id':'s','kind':'CI_LibraryPart','properties':{'article_number':'6ES7-TEST','manufacturer':'Siemens AG'}}]
        self.assertEqual(_library_match(records,'6ES7-TEST','SIEMENS')['id'],'s')
