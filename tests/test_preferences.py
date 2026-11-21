import json,tempfile,unittest
from pathlib import Path
from freecad.IntegraCADAlpha.preferences import read_wire_profile

class PreferenceProfileTests(unittest.TestCase):
    def test_reads_sourced_circuit_rules_without_inventing_defaults(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'rules.json'
            rule={'profile':'Reviewed project rules','source':'Project rule sheet','color':'blue','size':18,'size_unit':'AWG'}
            path.write_text(json.dumps({'circuits':{'control':rule}}))
            self.assertEqual(read_wire_profile(path),{'circuits':{'control':rule}})
    def test_rejects_missing_source_and_nonfinite_rule_values(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'rules.json'
            for content in ['{"circuits":{"control":{"profile":"US","color":"blue","size":18,"size_unit":"AWG"}}}', '{"circuits":{"control":{"profile":"US","source":"sheet","color":"blue","size":NaN,"size_unit":"AWG"}}}']:
                path.write_text(content)
                with self.assertRaises(ValueError):read_wire_profile(path)
    def test_selected_rules_populate_real_wire_records_and_schedule(self):
        from integracad.project import ProjectStore
        from integracad.engineering import wire_schedule
        from freecad.IntegraCADAlpha.preferences import populate_wire_profile
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'project.sqlite') as project:
                a=project.create('CI_Terminal','A',{});b=project.create('CI_Terminal','B',{})
                wire=project.create('CI_Wire','W1',{'from_id':a['id'],'to_id':b['id'],'circuit_id':'control','wire_rule':{'profile':'old','color':'red','size':12,'size_unit':'AWG','source':'old'}})
                rule={'profile':'Reviewed project profile','source':'Project rule sheet','color':'blue','size':18,'size_unit':'AWG'}
                changed=populate_wire_profile(project,{'circuits':{'control':rule}})
                self.assertEqual(changed[0]['id'],wire['id'])
                self.assertEqual(wire_schedule(project.list())['rows'][0]['color'],'blue')
                self.assertEqual(project.get(wire['id'])['properties']['review_status'],'needs_review')
                self.assertEqual(populate_wire_profile(project,{'circuits':{'control':rule}}),[])
