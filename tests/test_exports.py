import csv
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET
from integracad.exports import draft_drawing_types, export_csv, export_svg, export_package


def rec(identity,kind,**props):
    return {'id':identity,'kind':kind,'label':identity,'properties':props,'parent_id':None}


class ExportTests(unittest.TestCase):
    def test_draft_drawing_stage_has_panel_ladder_and_power_views(self):
        self.assertEqual(draft_drawing_types(), ('panel', 'ladder', 'single_line', 'safety'))

    def records(self):
        return [rec('p','panel',width_mm=600,height_mm=400),rec('a','device',manufacturer='Example',part_number='ACTUAL-1',layout={'x':10,'y':10,'width':100,'height':80},projections=[{'view':'side','x':0,'y':0,'width':50,'height':80}]),rec('b','terminal'),rec('w','wire',from_id='a',to_id='b',circuit_id='c',connection_type='power')]

    def test_hardware_schedule_reconciles_catalog_instances_with_physical_bom(self):
        from integracad.exports import schedule_rows
        records=[rec('cpu','CI_Device',device_role='cpu',article_number='CPU-X',catalog_item={'id':'CPU-X'},source={'document':'Fixture'}),
                 rec('module','CI_Device',device_role='module',article_number='DI-X'),
                 rec('catalog_hmi','CI_Device',device_role='hmi',catalog_file='/catalog.json',article_number='HMI-X'),
                 rec('field','CI_Device',device_role='proximity_sensor',article_number='FIELD-X'),
                 rec('prototype','CI_LibraryPart',device_role='cpu',catalog_item={'id':'CPU-X'})]
        hardware=schedule_rows(records,'hardware')
        self.assertEqual({r['id'] for r in hardware},{'cpu','module','catalog_hmi'})
        self.assertTrue({r['id'] for r in hardware}<={r['id'] for r in schedule_rows(records,'bom')})
        self.assertEqual(hardware[0]['source'],{'document':'Fixture'})
        self.assertEqual(hardware[0]['article_number'],'CPU-X')

    def test_project_infeed_fields_are_exported(self):
        with tempfile.TemporaryDirectory() as d:
            path=export_csv([rec('p','CI_Project',voltage_v=480,phases=3)],Path(d)/'infeed.csv','infeed')
            with path.open(newline='') as f:
                row=next(csv.DictReader(f))
            self.assertEqual(row['voltage_v'],'480')

    def test_csv_roundtrip_preserves_sources_and_formula_text_is_safe(self):
        records=[rec('s','signal',signal_class='DI',source={'document':'vendor manual','locator':'p4'})]
        records[0]['label']='=HYPERLINK("danger")'
        with tempfile.TemporaryDirectory() as d:
            p=export_csv(records,Path(d)/'signal.csv')
            with p.open(newline='') as f:
                row=next(csv.DictReader(f))
            self.assertTrue(row['label'].startswith("'="))
            self.assertEqual(json.loads(row['source'])['locator'],'p4')

    def test_panel_svg_uses_real_rectangles_and_embeds_schedules(self):
        records=self.records()
        records[1]['label']='<script>& terminal'
        with tempfile.TemporaryDirectory() as d:
            p=export_svg(records,Path(d)/'drawing.svg')
            root=ET.parse(p).getroot()
            self.assertTrue(root.tag.endswith('svg'))
            content=p.read_text()
            self.assertIn('Bill of materials',content)
            self.assertIn('Wire schedule',content)
            self.assertIn('ACTUAL-1',content)
            self.assertIn('Supplied side view',content)
            self.assertNotIn('<script>',content)
            self.assertIn('missing profile',content)

    def test_ladder_rungs_keep_contacts_and_coil_types(self):
        records=[rec('l','ladder',rungs=[{'contacts':[{'label':'Start','type':'NO'},{'label':'Stop','type':'NC'}],'coil':{'label':'Run','type':'SET'}}])]
        with tempfile.TemporaryDirectory() as d:
            p=export_svg(records,Path(d)/'ladder.svg','ladder')
            content=p.read_text()
            ET.parse(p)
            for name in ('Start','Stop','Run'):
                self.assertIn(name,content)
            self.assertNotIn('No user-authored ladder rungs',content)

    def test_missing_ladder_never_fabricates_logic(self):
        with tempfile.TemporaryDirectory() as d:
            p=export_svg([rec('s','signal',signal_class='DI')],Path(d)/'ladder.svg','ladder')
            self.assertIn('No user-authored ladder rungs',p.read_text())

    def test_single_line_only_draws_explicit_power_connections(self):
        records=self.records()
        with tempfile.TemporaryDirectory() as d:
            p=export_svg(records,Path(d)/'one.svg','single_line')
            self.assertIn('Power connection graph',p.read_text())
            records[-1]['properties']['connection_type']='signal'
            export_svg(records,p,'single_line')
            self.assertIn('No complete power connections',p.read_text())

    def test_package_contains_snapshot_records_and_unresolved_review(self):
        with tempfile.TemporaryDirectory() as d:
            result=export_package(self.records(),d)
            self.assertEqual(len(result['paths']),18)
            self.assertTrue((Path(d)/'calculations.csv').is_file())
            report=json.loads((Path(d)/'engineering_review.json').read_text())
            self.assertEqual(report['record_ids'],['p','a','b','w'])
            self.assertEqual(report['wire_review']['status'],'blocked_missing_input')
            for p in Path(d).glob('*.svg'):
                ET.parse(p)


if __name__=='__main__':
    unittest.main()

class DrawingIntegrityTests(unittest.TestCase):
    def test_long_embedded_fields_are_wrapped_without_loss(self):
        identity='VERYLONGPARTNUMBER0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        r=rec('a','device',part_number=identity)
        with tempfile.TemporaryDirectory() as d:
            path=export_svg([r],Path(d)/'p.svg')
            tree=ET.parse(path)
            texts=[node.text or '' for node in tree.iter() if node.tag.endswith('text')]
            self.assertIn(identity,''.join(texts))
            self.assertNotIn('…',path.read_text())

    def test_safety_topology_is_drawn_only_from_explicit_edges(self):
        records=[rec('e','safety_device'),rec('r','safety_device'),rec('edge','connection',from_id='e',to_id='r',connection_type='safety')]
        with tempfile.TemporaryDirectory() as d:
            p=export_svg(records,Path(d)/'s.svg','safety')
            ET.parse(p)
            self.assertIn('Safety connection graph',p.read_text())
            self.assertIn('Safety requirements',p.read_text())


class FormTraceExportTests(unittest.TestCase):
    def test_approved_forms_and_target_backlinks_reach_csv_review_and_drawing_tables(self):
        from integracad.project import ProjectStore
        from integracad.portable import export_request,review_request,export_response,accept_response
        from freecad.IntegraCADAlpha.contract import snapshot_records
        from freecad.IntegraCADAlpha.drawings import _schedule_symbols
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory)
            with ProjectStore(base/'project.sqlite') as store:
                packet=export_request(store,{'kind':'CI_Signal','label':'Approved sensor','properties':{'signal_type':'DI'}},'sales',base/'request.json')
                review_request(store,packet['request_id'],'designer','approved')
                export_response(store,packet['request_id'],base/'response.json')
                target=accept_response(store,base/'response.json','local reviewer',confirm=True)
                records=snapshot_records(store)
                forms=[r for r in records if r['kind']=='CI_FormSubmission']
                self.assertEqual(len(forms),1)
                live=next(r for r in records if r['id']==target['id'])
                self.assertEqual(live['properties']['form_submission_ids'],[forms[0]['id']])
                self.assertNotIn('form_submission_ids',store.get(target['id'])['properties'])
                export_package(records,base/'out')
                with (base/'out/forms.csv').open(newline='') as stream:row=next(csv.DictReader(stream))
                self.assertEqual(row['request_id'],packet['request_id'])
                self.assertEqual(row['record_id'],target['id'])
                report=json.loads((base/'out/engineering_review.json').read_text())
                self.assertEqual(report['form_traceability']['rows'][0]['record_id'],target['id'])
                self.assertFalse(report['form_traceability']['authenticated_reviewers'])
                self.assertIn(packet['request_id'],''.join(line for chunk in _schedule_symbols(None,None,records,0) for line in chunk))
                self.assertIn('Form review traceability',(base/'out/panel.svg').read_text())


class NativeFormWrappingTests(unittest.TestCase):
    def test_native_form_scope_wraps_at_words_and_keeps_uuids_whole(self):
        from freecad.IntegraCADAlpha.drawings import _schedule_symbols
        request='c658d03b-d497-41ab-8cc9-75e62c17b421'
        target='e0fcfe6c-a4ec-4ca9-900f-4d7f36e75c5b'
        record=rec('form','CI_FormSubmission',request_id=request,workflow_status='accepted',
                   source_reviewer='Designer fixture',local_reviewer='Local reviewer fixture',record_id=target,
                   approval_scope='Form content review only; not engineering or safety verification. Reviewer names are attribution, not authenticated identities.')
        record['label']='Reviewed sensor'
        lines=[line for chunk in _schedule_symbols(None,None,[record],0) for line in chunk]
        self.assertTrue(any('authenticated' in line for line in lines))
        self.assertTrue(any(request in line for line in lines))
        self.assertTrue(any(target in line for line in lines))
