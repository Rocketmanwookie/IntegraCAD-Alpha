"""A shared library must move real assets without sharing live project IDs."""
import shutil
import tempfile
import unittest
from pathlib import Path
from integracad.project import ProjectStore
from integracad.library import publish_part, list_parts, import_part

class GlobalLibraryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        self.source=ProjectStore(self.root/'source'/'project.sqlite')
        self.target=ProjectStore(self.root/'target'/'project.sqlite')
        self.library=self.root/'shared'
        model=self.root/'CPU.step';model.write_text('ISO-10303-21;\nHEADER;\nENDSEC;\nDATA;\nENDSEC;\nEND-ISO-10303-21;\n')
        managed=self.source.import_asset(model)
        self.part=self.source.create('CI_LibraryPart','CPU',{'asset_path':managed,'manufacturer':'Siemens','article_number':'TEST-CPU','source':{'url':'https://example.invalid/fixture','revision':'test'},'width':80,'height':125,'depth':100})
        self.pin=self.source.create('CI_Terminal','X1:1',{'pin':'X1:1','position':[1,2,3],'direction':[0,0,1],'source':'fixture'},self.part['id'])
    def tearDown(self):
        self.source.close();self.target.close();self.temp.cleanup()
    def test_publish_import_preserve_sources_and_fresh_identities(self):
        published=publish_part(self.source,self.part['id'],self.library)
        self.assertNotEqual(published['id'],self.part['id'])
        self.assertEqual(len(list_parts(self.library)),1)
        copied=import_part(self.target,self.library,published['id'])
        self.assertNotIn(copied['id'],[published['id'],self.part['id']])
        self.assertEqual(copied['properties']['source'],self.part['properties']['source'])
        self.assertEqual(copied['properties']['manufacturer'],'Siemens')
        self.assertFalse(Path(copied['properties']['asset_path']).is_absolute())
        self.assertTrue((self.target.path.parent/copied['properties']['asset_path']).is_file())
        terminals=self.target.list('CI_Terminal')
        self.assertEqual(len(terminals),1);self.assertNotEqual(terminals[0]['id'],self.pin['id'])
        self.assertEqual(terminals[0]['parent_id'],copied['id'])
        self.assertEqual(terminals[0]['properties']['position'],[1.,2.,3.])
        self.assertEqual(terminals[0]['properties']['pin'],'X1:1')
        self.target.close();moved=self.root/'relocated';shutil.copytree(self.root/'target',moved)
        self.target=ProjectStore(moved/'project.sqlite')
        shutil.rmtree(self.library)
        self.assertTrue((moved/self.target.get(copied['id'])['properties']['asset_path']).is_file())
    def test_same_asset_article_manufacturer_deduplicates_both_directions(self):
        first=publish_part(self.source,self.part['id'],self.library)
        self.assertEqual(publish_part(self.source,self.part['id'],self.library)['id'],first['id'])
        copy=import_part(self.target,self.library,first['id'])
        self.assertEqual(import_part(self.target,self.library,first['id'])['id'],copy['id'])
        self.assertEqual(len(self.target.list('CI_LibraryPart')),1)
        self.assertEqual(len(self.target.list('CI_Terminal')),1)
        alternate=self.source.create('CI_LibraryPart','Variant',dict(self.part['properties'],article_number='OTHER'))
        self.assertNotEqual(publish_part(self.source,alternate['id'],self.library)['id'],first['id'])
    def test_invalid_asset_paths_and_symlink_sources_are_rejected(self):
        for path in ['../escape.step','/tmp/external.step','assets/missing.step']:
            self.source.update(self.part['id'],{'asset_path':path})
            with self.assertRaises(ValueError):publish_part(self.source,self.part['id'],self.library)
        original=Path(self.part['properties']['asset_path']);link=self.source.path.parent/'assets'/'link.step'
        link.symlink_to(self.source.path.parent/original)
        self.source.update(self.part['id'],{'asset_path':'assets/link.step'})
        with self.assertRaises(ValueError):publish_part(self.source,self.part['id'],self.library)
        self.assertFalse(self.library.exists())
    def test_rejects_non_cad_and_spoofed_extension_without_copy(self):
        for name,body in [('guide.pdf',b'%PDF-1.7'),('run.py',b'print(1)'),('spoof.step',b'\x7fELFbad'),('fake.FCStd',b'not a zip')]:
            path=self.source.path.parent/name;path.write_bytes(body)
            self.source.update(self.part['id'],{'asset_path':name})
            with self.assertRaises(ValueError):publish_part(self.source,self.part['id'],self.library)
        self.assertFalse(self.library.exists())
    def test_non_library_record_and_invalid_terminals_do_not_publish(self):
        record=self.source.create('CI_Device','Device',{})
        with self.assertRaises(ValueError):publish_part(self.source,record['id'],self.library)
        self.source.update(self.pin['id'],{'position':[1,2]})
        with self.assertRaises(ValueError):publish_part(self.source,self.part['id'],self.library)
        self.assertFalse(self.library.exists())
    def test_chosen_library_symlink_is_rejected(self):
        real=self.root/'real';real.mkdir();alias=self.root/'alias';alias.symlink_to(real,target_is_directory=True)
        with self.assertRaises(ValueError):publish_part(self.source,self.part['id'],alias)
        self.assertEqual(list(real.iterdir()),[])


    def test_missing_shared_library_is_not_created_and_missing_asset_import_fails(self):
        self.assertEqual(list_parts(self.library),[])
        self.assertFalse(self.library.exists())
        with self.assertRaises(ValueError):import_part(self.target,self.library,'missing')
        published=publish_part(self.source,self.part['id'],self.library)
        asset=self.library/published['properties']['asset_path'];asset.unlink()
        with self.assertRaises(ValueError):import_part(self.target,self.library,published['id'])
        self.assertEqual(self.target.list(),[])

    def test_repeated_import_refuses_modified_existing_asset(self):
        published=publish_part(self.source,self.part['id'],self.library)
        imported=import_part(self.target,self.library,published['id'])
        asset=self.target.path.parent/imported['properties']['asset_path']
        asset.write_text('ISO-10303-21;\nchanged content\nEND-ISO-10303-21;')
        with self.assertRaises(ValueError):import_part(self.target,self.library,published['id'])
        self.assertEqual(len(self.target.list('CI_LibraryPart')),1)

    def test_fcstd_and_iges_assets_preserve_supported_format(self):
        from zipfile import ZipFile
        fcstd=self.source.path.parent/'part.FCStd'
        with ZipFile(fcstd,'w') as archive:archive.writestr('Document.xml','<Document/>')
        iges=self.source.path.parent/'part.iges'
        iges.write_text('Fixture'.ljust(72)+'S      1\n')
        for asset in [fcstd,iges]:
            part=self.source.create('CI_LibraryPart',asset.name,dict(self.part['properties'],asset_path=asset.name,article_number=asset.name))
            shared=publish_part(self.source,part['id'],self.library)
            result=import_part(self.target,self.library,shared['id'])
            self.assertEqual(Path(result['properties']['asset_path']).suffix.lower(),asset.suffix.lower())

if __name__=='__main__':unittest.main()
