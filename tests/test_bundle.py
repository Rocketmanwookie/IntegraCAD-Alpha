import json
import os
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile,ZipInfo

from integracad.project import ProjectStore
from integracad.portable import project_id
from integracad.bundle import export_bundle, import_bundle

class BundleTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)
        self.project=self.base/'source';self.project.mkdir()
        self.store=ProjectStore(self.project/'controls.sqlite');project_id(self.store)
        (self.project/'machine.FCStd').write_bytes(b'test CAD container, never executed')
        external=self.base/'part.step';external.write_bytes(b'test STEP geometry')
        self.asset=self.store.import_asset(external)
        self.part=self.store.create('CI_LibraryPart','Part',{'asset_path':self.asset})
        submission=self.store.submit({'kind':'CI_Device'},'sales');self.store.approve(submission['id'],'designer')
        self.store.set_exchange('history',{'receipt':'accepted'})
        self.archive=self.base/'project.zip'
    def tearDown(self):self.store.close();self.temp.cleanup()
    def test_complete_project_bundle_relocates_with_assets_and_history(self):
        export_bundle(self.store,self.archive,files=['machine.FCStd'])
        target=self.base/'imported';database=import_bundle(self.archive,target)
        self.assertEqual(database,target/'controls.sqlite')
        with ProjectStore(database) as restored:
            self.assertEqual(restored.get(self.part['id']),self.part)
            self.assertEqual(restored.get_exchange('history'),{'receipt':'accepted'})
            self.assertEqual(restored.submissions()[0]['status'],'approved')
            self.assertEqual(project_id(restored),project_id(self.store))
        self.assertEqual((target/self.asset).read_bytes(),b'test STEP geometry')
        self.assertEqual((target/'machine.FCStd').read_bytes(),(self.project/'machine.FCStd').read_bytes())
    def test_existing_destinations_and_external_or_symlink_assets_are_refused(self):
        export_bundle(self.store,self.archive)
        with self.assertRaises(ValueError):export_bundle(self.store,self.archive)
        with self.assertRaises(ValueError):export_bundle(self.store,self.base/'external.zip',files=['../part.step'])
        link=self.project/'link.step';link.symlink_to(self.base/'part.step')
        with self.assertRaises(ValueError):export_bundle(self.store,self.base/'link.zip',files=['link.step'])
        target=self.base/'existing';target.mkdir();(target/'keep').write_text('keep')
        with self.assertRaises(ValueError):import_bundle(self.archive,target)
        self.assertEqual((target/'keep').read_text(),'keep')
    def test_zip_traversal_symlinks_and_duplicate_names_are_rejected(self):
        for index,names in enumerate([['../escape'],['/absolute'],['nested\\escape'],['file','file']]):
            path=self.base/f'unsafe{index}.zip'
            with ZipFile(path,'w') as archive:
                for name in names:
                    if name in archive.namelist():
                        with self.assertWarnsRegex(UserWarning,'Duplicate name'):archive.writestr(name,b'no')
                    else:archive.writestr(name,b'no')
            with self.assertRaises(ValueError):import_bundle(path,self.base/f'unsafe-target{index}')
        path=self.base/'symlink.zip'
        with ZipFile(path,'w') as archive:
            info=ZipInfo('link');info.create_system=3;info.external_attr=(0o120777<<16)
            archive.writestr(info,b'/etc/passwd')
        with self.assertRaises(ValueError):import_bundle(path,self.base/'symlink-target')
    def test_corrupt_manifest_hash_does_not_leave_partial_destination(self):
        export_bundle(self.store,self.archive)
        corrupted=self.base/'corrupt.zip'
        with ZipFile(self.archive) as original,ZipFile(corrupted,'w') as bad:
            for item in original.infolist():
                data=original.read(item)
                if item.filename==self.asset:data=b'corrupted geometry'
                bad.writestr(item.filename,data)
        target=self.base/'should-not-exist'
        with self.assertRaises(ValueError):import_bundle(corrupted,target)
        self.assertFalse(target.exists())
