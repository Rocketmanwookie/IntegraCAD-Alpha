"""Tests for Siemens EPLAN XML/EDZ parsing, hash-bound terminal sidecars, pitch arrays, and GlobalLibrary terminal updates."""
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

from integracad.project import ProjectStore
from integracad.library import publish_part, import_part
from integracad.terminals import (
    export_terminal_sidecar,
    validate_terminal_sidecar,
    parse_eplan_partxml,
    parse_eplan_edz,
    load_terminal_metadata_file,
    generate_pitch_array_terminals,
    terminal_map_digest,
    file_sha256,
)

SAMPLE_CP_XML = '''<?xml version="1.0" encoding="utf-8"?>
<partsmanagement count="1" length-unit="mm" weight-unit="kg" type="EPLAN.PartsManagement">
  <terminal P_PART_TERMINAL_NAME="SIE.6ES7212-1xx50-0XB0" P_PART_TERMINAL_LASTCHANGE="Z003 / 13.08.2025">
    <terminalPosition devicetag="X10" name="1" xpos="43.85" ypos="121.02" zpos="53.5" xdir="0" ydir="0" zdir="1" mincrosssection="0.2" maxcrosssection="1.5" mincrosssectionawg="24" maxcrosssectionawg="16" strippinglength="10" maxwirecount="1"/>
    <terminalPosition devicetag="X80" name="1" xpos="14.2" ypos="20.02" zpos="53.5" xdir="0" ydir="0" zdir="1" mincrosssection="0.2" maxcrosssection="1.5" mincrosssectionawg="24" maxcrosssectionawg="16" strippinglength="10" maxwirecount="1"/>
  </terminal>
</partsmanagement>
'''

SAMPLE_PART_XML = '''<?xml version="1.0" encoding="utf-8"?>
<partsmanagement count="1" length-unit="mm" type="EPLAN.PartsManagement">
  <part P_ARTICLE_MANUFACTURER="Siemens" P_ARTICLE_ORDERNR="6ES7212-1AG50-0XB0" P_ARTICLE_TYPENR="CPU 1212C G2">
    <variant>
      <functiontemplate terminalNr="X10" connectionDesignation="1" connectiondescription="DI a.0" safetyrelevant="0"/>
      <functiontemplate terminalNr="X80" connectionDesignation="1" connectiondescription="L+" safetyrelevant="0"/>
    </variant>
  </part>
</partsmanagement>
'''


class TerminalPersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = ProjectStore(self.root / 'src' / 'project.sqlite')
        self.target = ProjectStore(self.root / 'dst' / 'project.sqlite')
        self.library = self.root / 'shared'
        self.cad = self.root / 'cpu.step'
        self.cad.write_text('ISO-10303-21;\nHEADER;\nENDSEC;\nDATA;\nENDSEC;\nEND-ISO-10303-21;\n')
        managed = self.source.import_asset(self.cad)
        self.part = self.source.create('CI_LibraryPart', 'CPU 1212C', {
            'asset_path': managed,
            'asset_sha256': file_sha256(self.cad),
            'manufacturer': 'Siemens',
            'article_number': '6ES7212-1AG50-0XB0',
        })

    def tearDown(self):
        self.source.close()
        self.target.close()
        self.temp.cleanup()

    def test_parse_eplan_partxml_and_edz_extracts_pins_positions_roles_and_awg(self):
        pkg = self.root / 'eplan_pkg'
        pkg.mkdir()
        cp_file = pkg / 'SIE.6ES7212-1xx50-0XB0.connectionpoints.xml'
        pt_file = pkg / 'SIE.6ES7212-1AG50-0XB0.part.xml'
        cp_file.write_text(SAMPLE_CP_XML, encoding='utf-8')
        pt_file.write_text(SAMPLE_PART_XML, encoding='utf-8')

        parsed = parse_eplan_partxml(cp_file)
        self.assertEqual(parsed['manufacturer'], 'Siemens')
        self.assertEqual(parsed['article_number'], '6ES7212-1AG50-0XB0')
        self.assertEqual(parsed['units'], 'mm')
        self.assertEqual(len(parsed['terminals']), 2)
        by_pin = {t['pin']: t for t in parsed['terminals']}
        self.assertEqual(by_pin['X10:1']['position'], [43.85, 121.02, 53.5])
        self.assertEqual(by_pin['X10:1']['direction'], [0.0, 0.0, 1.0])
        self.assertEqual(by_pin['X10:1']['role'], 'DI a.0')
        self.assertEqual(by_pin['X10:1']['conductor_range']['min_awg'], '24')
        self.assertEqual(by_pin['X80:1']['role'], 'L+')

        # Same payload via zipped .edz archive
        edz = self.root / '6ES7212.edz'
        with ZipFile(edz, 'w') as zf:
            zf.writestr('items/partxml/SIE.6ES7212-1xx50-0XB0.connectionpoints.xml', SAMPLE_CP_XML)
            zf.writestr('items/partxml/SIE.6ES7212-1AG50-0XB0.part.xml', SAMPLE_PART_XML)
        from_edz = load_terminal_metadata_file(edz)
        self.assertEqual(from_edz['terminal_map_sha256'], parsed['terminal_map_sha256'])
        self.assertEqual(len(parse_eplan_edz(edz)['terminals']), 2)

    def test_sidecar_export_roundtrip_and_hash_binding_guard(self):
        self.source.create('CI_Terminal', 'X10:1', {
            'pin': 'X10:1', 'position': [10.0, 20.0, 30.0], 'direction': [0.0, 0.0, 1.0],
            'role': 'DI 0.0', 'mapping': 'manual', 'direction_basis': 'manual_entered', 'review_status': 'needs_review',
        }, self.part['id'])
        out = self.root / 'cpu.terminals.json'
        sidecar = export_terminal_sidecar(self.source, self.part['id'], out)
        self.assertTrue(out.is_file())
        self.assertEqual(sidecar['asset_sha256'], file_sha256(self.cad))
        self.assertEqual(len(sidecar['terminals']), 1)

        # Matching hash succeeds
        loaded = load_terminal_metadata_file(out)
        ok = validate_terminal_sidecar(loaded, expected_asset_sha256=file_sha256(self.cad))
        self.assertFalse(ok['hash_mismatched'])
        self.assertEqual(ok['terminals'][0]['pin'], 'X10:1')

        # Mismatched hash refused by default
        with self.assertRaisesRegex(ValueError, 'asset_sha256'):
            validate_terminal_sidecar(loaded, expected_asset_sha256='0' * 64)

        # Explicit override flags hash_mismatched and forces needs_review
        overridden = validate_terminal_sidecar(loaded, expected_asset_sha256='0' * 64, allow_hash_mismatch=True)
        self.assertTrue(overridden['hash_mismatched'])
        self.assertEqual(overridden['terminals'][0]['review_status'], 'needs_review')

    def test_global_library_explicit_terminal_update_propagates_manual_pins(self):
        self.source.create('CI_Terminal', 'X1:1', {
            'pin': 'X1:1', 'position': [1, 2, 3], 'direction': [0, 0, 1], 'mapping': 'manual',
        }, self.part['id'])
        first = publish_part(self.source, self.part['id'], self.library)
        self.assertEqual(first['properties']['terminal_map_version'], 1)

        # Add second manual pin and republish with update_terminals=True
        self.source.create('CI_Terminal', 'X1:2', {
            'pin': 'X1:2', 'position': [6, 2, 3], 'direction': [0, 0, 1], 'mapping': 'manual',
        }, self.part['id'])
        unchanged = publish_part(self.source, self.part['id'], self.library, update_terminals=False)
        self.assertEqual(unchanged['properties']['terminal_map_version'], 1)

        updated = publish_part(self.source, self.part['id'], self.library, update_terminals=True)
        self.assertEqual(updated['id'], first['id'])
        self.assertEqual(updated['properties']['terminal_map_version'], 2)

        # Import into target project -> gets both pins; re-import update works too
        imported = import_part(self.target, self.library, updated['id'])
        pins = sorted(t['properties']['pin'] for t in self.target.list('CI_Terminal') if t['parent_id'] == imported['id'])
        self.assertEqual(pins, ['X1:1', 'X1:2'])

        # Edit pin coordinate in source, republish, and update target in-place preserving terminal IDs
        term2 = next(t for t in self.source.list('CI_Terminal') if t['properties']['pin'] == 'X1:2')
        self.source.update(term2['id'], {'position': [6.5, 2.0, 3.0]})
        updated2 = publish_part(self.source, self.part['id'], self.library, update_terminals=True)
        old_target_ids = {t['properties']['pin']: t['id'] for t in self.target.list('CI_Terminal')}
        import_part(self.target, self.library, updated2['id'], update_terminals=True)
        new_target_terms = {t['properties']['pin']: t for t in self.target.list('CI_Terminal')}
        self.assertEqual(new_target_terms['X1:2']['id'], old_target_ids['X1:2'])
        self.assertEqual(new_target_terms['X1:2']['properties']['position'], [6.5, 2.0, 3.0])

    def test_pitch_array_generator_interpolates_linearly_and_rejects_duplicates(self):
        pins = generate_pitch_array_terminals(
            ['X1:1', 'X1:2', 'X1:3', 'X1:4'],
            [0.0, 10.0, 50.0],
            [15.0, 10.0, 50.0],
            [0.0, 0.0, 2.0],
            role='DI',
            terminal_class='signal',
            common_group='1M',
        )
        self.assertEqual([p['position'][0] for p in pins], [0.0, 5.0, 10.0, 15.0])
        self.assertEqual(pins[0]['direction'], [0.0, 0.0, 1.0])
        self.assertEqual(pins[0]['common_group'], '1M')
        self.assertEqual(len(terminal_map_digest(pins)), 64)
        with self.assertRaisesRegex(ValueError, 'unique'):
            generate_pitch_array_terminals(['X1:1', 'X1:1'], [0, 0, 0], [5, 0, 0], [0, 0, 1])


if __name__ == '__main__':
    unittest.main()
