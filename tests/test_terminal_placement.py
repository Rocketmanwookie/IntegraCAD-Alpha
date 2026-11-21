import tempfile,unittest
from pathlib import Path
from integracad.project import ProjectStore
from freecad.IntegraCADAlpha.terminal_placement import pin_options,apply_mapping

class TerminalPlacementTests(unittest.TestCase):
    def test_metadata_and_existing_mapping_do_not_duplicate_pins(self):
        device={'id':'d','properties':{'terminals':[{'pin':'1','position':[1,2,3]},{'pin':'2','position':[4,5,6]}]}}
        mapped={'id':'stable','kind':'CI_Terminal','label':'1','parent_id':'d','properties':{'pin':'1','position':[9,8,7]}}
        options=pin_options(device,[mapped])
        self.assertEqual(len(options),2)
        self.assertEqual(options[0]['existing_id'],'stable')
        self.assertEqual(options[0]['properties']['position'],[9,8,7])
        self.assertEqual(options[1]['properties']['position'],[4.,5.,6.])
    def test_no_model_metadata_does_not_infer_pins_from_io_capacity(self):
        self.assertEqual(pin_options({'id':'d','properties':{'article_number':'CPU','capacities':{'DI':14}}},[]),[])
        self.assertFalse(pin_options({'id':'d','properties':{'terminals':[{'pin':'24V'}]}},[])[0]['has_position'])
    def test_remapping_preserves_identity_and_connections_and_rejects_duplicates(self):
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                device=project.create('CI_Device','Device',{})
                a=apply_mapping(project,device['id'],{'pin':'1','position':[1,2,3]})
                b=apply_mapping(project,device['id'],{'pin':'2','position':[4,5,6]})
                link=project.connect(a['id'],b['id'],{})
                moved=apply_mapping(project,device['id'],{'pin':'1','position':[7,8,9]},a['id'])
                self.assertEqual(moved['id'],a['id'])
                self.assertEqual(project.connections()[0]['id'],link['id'])
                with self.assertRaises(ValueError):apply_mapping(project,device['id'],{'pin':'2','position':[0,0,0]},a['id'])
                self.assertEqual(project.get(a['id'])['properties']['position'],[7.,8.,9.])
    def test_changing_only_pin_identifier_drops_metadata_attribution(self):
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                device=project.create('CI_Device','Device',{})
                mapped=apply_mapping(project,device['id'],{'pin':'X1:1','position':[1,2,3],'direction':[0,0,1],'mapping':'metadata'})
                renamed=apply_mapping(project,device['id'],{'pin':'X1:2','position':[1,2,3],'direction':[0,0,1],'mapping':'metadata'},mapped['id'])
                self.assertEqual(renamed['id'],mapped['id'])
                self.assertEqual(renamed['properties']['mapping'],'manual')

    def test_conflicting_source_metadata_pins_are_rejected(self):
        for conflicting in ({'pin':'1','position':[9,8,7],'direction':[0,0,1]},
                            {'pin':'1','position':[1,2,3],'direction':[1,0,0]}):
            device={'id':'d','properties':{'terminals':[{'pin':'1','position':[1,2,3],'direction':[0,0,1]},conflicting]}}
            with self.assertRaisesRegex(ValueError,'Conflicting terminal metadata'):
                pin_options(device,[])
        identical={'id':'d','properties':{'terminals':[{'pin':'1','position':[1,2,3],'direction':[0,0,1]},{'pin':'1','position':[1,2,3],'direction':[0,0,2]}]}}
        self.assertEqual(len(pin_options(identical,[])),1)

    def test_conflicting_raw_metadata_is_rejected_even_when_existing_mapping_wins(self):
        device={'id':'d','properties':{'terminals':[{'pin':'1','position':[1,2,3]},{'pin':'1','position':[4,5,6]}]}}
        mapped={'id':'t','kind':'CI_Terminal','label':'1','parent_id':'d','properties':{'pin':'1','position':[0,0,0]}}
        with self.assertRaisesRegex(ValueError,'Conflicting terminal metadata'):
            pin_options(device,[mapped])

    def test_position_only_metadata_preserves_unknown_direction(self):
        device={'id':'d','properties':{'terminals':[{'pin':'1','position':[1,2,3]}]}}
        props=pin_options(device,[])[0]['properties']
        self.assertIsNone(props['direction'])
        self.assertEqual(props['direction_basis'],'unknown')
        self.assertTrue(props['direction_requires_confirmation'])
        self.assertFalse(props['direction_confirmed'])

    def test_unknown_metadata_direction_requires_explicit_manual_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                device=project.create('CI_Device','Device',{})
                props=pin_options(dict(device,properties={'terminals':[{'pin':'1','position':[1,2,3]}]}),[])[0]['properties']
                props['mapping']='metadata'
                with self.assertRaisesRegex(ValueError,'explicitly confirm'):
                    apply_mapping(project,device['id'],props)
                props['direction']=[1,0,0]
                with self.assertRaisesRegex(ValueError,'explicitly confirm'):
                    apply_mapping(project,device['id'],props)
                props['direction_confirmed']=True
                saved=apply_mapping(project,device['id'],props)
                self.assertEqual(saved['properties']['direction'],[1.,0.,0.])
                self.assertEqual(saved['properties']['mapping'],'manual')
                self.assertEqual(saved['properties']['direction_basis'],'manual_confirmed')
                self.assertTrue(saved['properties']['metadata_direction_missing'])
                self.assertFalse(saved['properties']['direction_requires_confirmation'])

    def test_metadata_api_cannot_persist_display_default_as_source_direction(self):
        with tempfile.TemporaryDirectory() as directory:
            with ProjectStore(Path(directory)/'p.sqlite') as project:
                device=project.create('CI_Device','Device',{})
                with self.assertRaisesRegex(ValueError,'confirmed direction'):
                    apply_mapping(project,device['id'],{'pin':'1','position':[1,2,3],'mapping':'metadata'})
                self.assertEqual(project.list('CI_Terminal'),[])
