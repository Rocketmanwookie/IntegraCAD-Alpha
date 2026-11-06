"""Persistence contract tests exercise SQLite across independent instances."""
import tempfile
import unittest
from pathlib import Path

from integracad.project import ProjectStore

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / 'project.sqlite'
        self.store = ProjectStore(self.path)
    def tearDown(self):
        self.store.close()
        self.tmp.cleanup()
    def test_reopen_preserves_hierarchy_properties_and_identity(self):
        parent = self.store.create('CI_Panel', 'Panel', {'voltage':480})
        rail = self.store.create('CI_DINRail', 'R1', {}, parent['id'])
        plc = self.store.create('CI_Device', 'PLC', {'mounting':'DIN'}, rail['id'])
        self.store.update(plc['id'], {'article':'123'})
        other = ProjectStore(self.path)
        self.assertEqual(other.get(plc['id'])['parent_id'], rail['id'])
        self.assertEqual(other.get(plc['id'])['properties'], {'mounting':'DIN','article':'123'})
        other.close()
    def test_din_parent_constraints_and_cycles_are_transactional(self):
        panel = self.store.create('CI_Panel','Panel',{})
        rail = self.store.create('CI_DINRail','Rail',{},panel['id'])
        device = self.store.create('CI_Device','D',{'mounting':'DIN'},rail['id'])
        with self.assertRaises(ValueError): self.store.reparent(device['id'],panel['id'])
        with self.assertRaises(ValueError): self.store.reparent(panel['id'],rail['id'])
        with self.assertRaises(KeyError): self.store.create('CI_Device','X',{},'missing')
        self.assertEqual(self.store.get(device['id'])['parent_id'],rail['id'])
        self.assertEqual(len(self.store.list()),3)
    def test_connections_trace_cycle_and_cascade(self):
        a,b,c = [self.store.create('CI_Terminal',str(i),{}) for i in range(3)]
        self.store.connect(a['id'],b['id'],{'color':'blue'})
        self.store.connect(b['id'],c['id'],{})
        self.store.connect(c['id'],a['id'],{})
        self.assertEqual({r['id'] for r in self.store.trace(a['id'])},{a['id'],b['id'],c['id']})
        self.store.delete(b['id'])
        self.assertEqual(len(self.store.connections()),1)
        with self.assertRaises(KeyError): self.store.connect(a['id'],'missing',{})
    def test_reparent_keeps_links_and_deletion_cascades(self):
        rails = [self.store.create('CI_DINRail',str(i),{}) for i in range(2)]
        dev = self.store.create('CI_Device','D',{'mounting':'DIN'},rails[0]['id'])
        term = self.store.create('CI_Terminal','X1',{},dev['id'])
        outside = self.store.create('CI_Terminal','Y',{})
        self.store.connect(term['id'],outside['id'],{})
        self.store.reparent(dev['id'],rails[1]['id'])
        self.assertEqual(self.store.get(dev['id'])['id'],dev['id'])
        self.assertEqual(len(self.store.connections()),1)
        self.store.delete(rails[1]['id'])
        self.assertEqual(self.store.connections(),[])
        with self.assertRaises(KeyError): self.store.get(term['id'])
    def test_transaction_rolls_back_and_metadata_roundtrips(self):
        with self.assertRaises(RuntimeError):
            with self.store.transaction():
                self.store.create('CI_Project','Aborted',{})
                raise RuntimeError('abort')
        self.assertEqual(self.store.list(),[])
        self.store.set_metadata('basis',{'edition':'pending'})
        self.assertEqual(self.store.get_metadata('basis'),{'edition':'pending'})
    def test_paths_reject_traversal_and_absolute_store_relative_asset(self):
        path = Path(self.tmp.name)/'assets'/'model.step'
        self.assertEqual(self.store.relative_asset(path),'assets/model.step')
        with self.assertRaises(ValueError): self.store.relative_asset('../private.pdf')
        with self.assertRaises(ValueError): self.store.relative_asset('/etc/passwd')
    def test_submission_review_idempotence_and_audit(self):
        sub = self.store.submit({'label':'sensor','kind':'CI_Device','properties':{}}, 'sales@example.test')
        self.assertEqual(sub['status'],'submitted')
        approved = self.store.approve(sub['id'],'designer@example.test')
        self.assertEqual(approved['status'],'approved')
        self.assertEqual(self.store.approve(sub['id'],'designer@example.test'),approved)
        with self.assertRaises(ValueError): self.store.reject(sub['id'],'designer@example.test')
        self.assertEqual(len(self.store.revisions()),2)
        self.assertEqual(self.store.submissions()[0]['reviewer'],'designer@example.test')
    def test_invalid_updates_do_not_invalidate_din_hierarchy(self):
        panel = self.store.create('CI_Panel','Panel',{})
        device = self.store.create('CI_Device','Device',{},panel['id'])
        with self.assertRaises(ValueError): self.store.update(device['id'],{'mounting':'DIN'})
        self.assertEqual(self.store.get(device['id'])['properties'],{})

    def test_snapshot_restore_preserves_ids_review_history_and_metadata(self):
        rails=[self.store.create('CI_DINRail',str(i),{}) for i in range(2)]
        dev=self.store.create('CI_Device','PLC',{'mounting':'DIN'},rails[0]['id'])
        terminal=self.store.create('CI_Terminal','X1',{},dev['id'])
        link=self.store.connect(terminal['id'],dev['id'],{'wire':'W1'})
        self.store.set_metadata('drawing_revision','A')
        sub=self.store.submit({'kind':'CI_Device'},'sales')
        self.store.approve(sub['id'],'designer')
        before=self.store.snapshot()
        self.store.reparent(dev['id'],rails[1]['id'])
        after=self.store.snapshot()
        self.store.delete(rails[1]['id'])
        self.store.replace_snapshot(before)
        self.assertEqual(self.store.get(dev['id'])['parent_id'],rails[0]['id'])
        self.assertEqual(self.store.connections()[0]['id'],link['id'])
        self.assertEqual(self.store.get_metadata('drawing_revision'),'A')
        self.store.replace_snapshot(after)
        self.assertEqual(self.store.get(dev['id'])['parent_id'],rails[1]['id'])
        self.assertEqual(self.store.submission(sub['id'])['status'],'approved')
        self.assertGreater(len(self.store.revisions()),len(before['objects']))

    def test_invalid_snapshot_is_atomic_for_cycles_references_din_and_duplicate_ids(self):
        import copy
        panel=self.store.create('CI_Panel','P',{})
        dev=self.store.create('CI_Device','D',{},panel['id'])
        baseline=self.store.snapshot()
        broken=[]
        value=copy.deepcopy(baseline);value['objects'][0]['parent_id']=dev['id'];broken.append(value)
        value=copy.deepcopy(baseline);value['objects'][1]['parent_id']='missing';broken.append(value)
        value=copy.deepcopy(baseline);value['objects'][1]['properties']['mounting']='DIN';broken.append(value)
        value=copy.deepcopy(baseline);value['objects'].append(value['objects'][0]);broken.append(value)
        value=copy.deepcopy(baseline);value['connections']=[{'id':'link','source_id':panel['id'],'target_id':'missing','properties':{}}];broken.append(value)
        for value in broken:
            with self.assertRaises((ValueError,KeyError)):self.store.replace_snapshot(value)
            self.assertEqual(self.store.snapshot(),baseline)

    def test_import_asset_deduplicates_and_survives_project_relocation(self):
        import shutil
        outside=Path(self.tmp.name)/'source'
        outside.mkdir()
        source=outside/'motor.step';source.write_bytes(b'ISO-10303-21;test geometry')
        project=Path(self.tmp.name)/'portable'
        with ProjectStore(project/'project.sqlite') as project_store:
            relative=project_store.import_asset(source)
            other=outside/'renamed.step';other.write_bytes(source.read_bytes())
            self.assertEqual(project_store.import_asset(other),relative)
            project_store.create('CI_LibraryPart','Motor',{'asset_path':relative})
        self.assertEqual(len(list((project/'assets').iterdir())),1)
        moved=Path(self.tmp.name)/'moved'
        shutil.move(project,moved)
        with ProjectStore(moved/'project.sqlite') as reopened:
            asset=reopened.list()[0]['properties']['asset_path']
            self.assertEqual((reopened.path.parent/asset).read_bytes(),source.read_bytes())

    def test_import_asset_rejects_symlinks_and_directories(self):
        outside=Path(self.tmp.name)/'source'
        outside.mkdir()
        source=outside/'motor.step';source.write_bytes(b'geometry')
        link=outside/'link.step';link.symlink_to(source)
        directory_link=Path(self.tmp.name)/'linked';directory_link.symlink_to(outside,target_is_directory=True)
        for path in (outside,link,directory_link/'motor.step'):
            with self.assertRaises(ValueError):self.store.import_asset(path)

    def test_online_backup_preserves_objects_history_reviews_and_exchange_journal(self):
        record=self.store.create('CI_Device','PLC',{})
        sub=self.store.submit({'kind':'CI_Device'},'sales');self.store.approve(sub['id'],'designer')
        self.store.set_exchange('receipt',{'packet':'accepted'})
        target=Path(self.tmp.name)/'backup.sqlite'
        self.store.backup(target)
        with ProjectStore(target) as restored:
            self.assertEqual(restored.get(record['id']),record)
            self.assertEqual(restored.revisions(),self.store.revisions())
            self.assertEqual(restored.submission(sub['id'])['status'],'approved')
            self.assertEqual(restored.get_exchange('receipt'),{'packet':'accepted'})
        with self.assertRaises(ValueError):self.store.backup(target)
        with self.assertRaises(ValueError):self.store.backup(self.path)
        with self.store.transaction():
            with self.assertRaises(ValueError):self.store.backup(Path(self.tmp.name)/'unsafe.sqlite')

if __name__ == '__main__': unittest.main()
