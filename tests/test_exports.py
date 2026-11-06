import csv
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET
from integracad.exports import export_csv, export_svg, export_package


def rec(identity,kind,**props):
    return {'id':identity,'kind':kind,'label':identity,'properties':props,'parent_id':None}


class ExportTests(unittest.TestCase):
    def records(self):
        return [rec('p','panel',width_mm=600,height_mm=400),rec('a','device',manufacturer='Example',part_number='ACTUAL-1',layout={'x':10,'y':10,'width':100,'height':80},projections=[{'view':'side','x':0,'y':0,'width':50,'height':80}]),rec('b','terminal'),rec('w','wire',from_id='a',to_id='b',circuit_id='c',connection_type='power')]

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
            self.assertEqual(len(result['paths']),17)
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
