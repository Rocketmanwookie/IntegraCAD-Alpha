"""Source archives must never label uncommitted bytes with a committed SHA."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

SCRIPT=Path(__file__).resolve().parents[1]/'scripts/package_workbench.py'
# Git hooks export GIT_DIR / GIT_INDEX_FILE / GIT_WORK_TREE; inherited, they point the fixture
# repos at the outer repository. Strip them so each fixture is isolated.
CLEAN_ENV={k:v for k,v in __import__('os').environ.items() if not k.startswith('GIT_')}

class SourcePackageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)
        self.repo=self.base/'repo';self.repo.mkdir()
        self.run_git('init','-q')
        for name in ['package.xml','LICENSE','freecad/IntegraCADAlpha/__init__.py','freecad/IntegraCADAlpha/init_gui.py','integracad/project.py']:
            path=self.repo/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text('committed source\n')
        script=self.repo/'scripts/package_workbench.py';script.parent.mkdir();shutil.copy2(SCRIPT,script)
        self.run_git('add','.')
        self.run_git('-c','user.name=Package Test','-c','user.email=package-test@example.invalid','commit','-qm','Fixture')
        self.archive=self.base/'workbench.zip'
    def tearDown(self):self.temp.cleanup()
    def run_git(self,*args):
        return subprocess.check_output(['git','-C',str(self.repo),*args],text=True,env=CLEAN_ENV)
    def package(self):
        return subprocess.run([sys.executable,str(self.repo/'scripts/package_workbench.py'),str(self.archive)],capture_output=True,text=True,env=CLEAN_ENV)
    def test_clean_archive_matches_its_recorded_commit(self):
        result=self.package();self.assertEqual(result.returncode,0,result.stderr)
        with ZipFile(self.archive) as archive:
            names=archive.namelist()
            self.assertEqual(len(names),len(set(names)),'Archive must not contain duplicate entries')
            info=json.loads(archive.read('IntegraCADAlpha/BUILD_INFO.json'))
            self.assertEqual(info['commit'],self.run_git('rev-parse','HEAD').strip())
            self.assertEqual(archive.read('IntegraCADAlpha/integracad/project.py'),b'committed source\n')
    def test_tracked_build_info_does_not_create_duplicate_zip_entry(self):
        (self.repo/'BUILD_INFO.json').write_text(json.dumps({'commit':'0000000stale'})+'\n')
        self.run_git('add','BUILD_INFO.json')
        self.run_git('-c','user.name=Package Test','-c','user.email=package-test@example.invalid','commit','-qm','Track stale BUILD_INFO')
        result=self.package();self.assertEqual(result.returncode,0,result.stderr)
        with ZipFile(self.archive) as archive:
            names=archive.namelist()
            self.assertEqual(names.count('IntegraCADAlpha/BUILD_INFO.json'),1)
            self.assertEqual(len(names),len(set(names)))
            info=json.loads(archive.read('IntegraCADAlpha/BUILD_INFO.json'))
            self.assertEqual(info['commit'],self.run_git('rev-parse','HEAD').strip())
    def test_modified_or_staged_source_refuses_misleading_archive(self):
        path=self.repo/'integracad/project.py';path.write_text('uncommitted changes\n')
        for staged in [False,True]:
            if staged:self.run_git('add','integracad/project.py')
            result=self.package()
            self.assertNotEqual(result.returncode,0,'Uncommitted bytes were mislabeled with HEAD')
            self.assertFalse(self.archive.exists())
    def test_untracked_source_cannot_be_silently_omitted(self):
        (self.repo/'integracad/new_feature.py').write_text('required new module\n')
        result=self.package()
        self.assertNotEqual(result.returncode,0,'Untracked source silently disappeared from delivery')
        self.assertFalse(self.archive.exists())

    def test_pyproject_package_discovery_covers_package_data_targets(self):
        try:
            import tomllib
        except ImportError:
            self.skipTest('tomllib requires Python 3.11+')
        pyproject=Path(__file__).resolve().parents[1]/'pyproject.toml'
        config=tomllib.loads(pyproject.read_text(encoding='utf-8'))
        includes=config['tool']['setuptools']['packages']['find']['include']
        for package in config['tool']['setuptools']['package-data']:
            self.assertTrue(any(package==pattern.rstrip('.*') or package.startswith(pattern.rstrip('.*')+'.') for pattern in includes),
                            f'{package} is listed in package-data but excluded from packages.find.include')

    def test_excludes_agent_and_github_metadata_from_archive(self):
        for rel in ('.agents/skills/tdd/SKILL.md', '.github/workflows/ci.yml'):
            path = self.repo / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('metadata\n', encoding='utf-8')
        self.run_git('add', '.agents', '.github')
        self.run_git('-c', 'user.name=Package Test', '-c', 'user.email=package-test@example.invalid', 'commit', '-qm', 'Add metadata')
        result = self.package()
        self.assertEqual(result.returncode, 0, result.stderr)
        with ZipFile(self.archive) as archive:
            names = archive.namelist()
            self.assertFalse(any(name.startswith('IntegraCADAlpha/.agents/') for name in names))
            self.assertFalse(any(name.startswith('IntegraCADAlpha/.github/') for name in names))
            self.assertIn('IntegraCADAlpha/integracad/project.py', names)

if __name__=='__main__':unittest.main()
