"""Verify the GitHub Actions CI workflow covers required Python, docs, and FreeCAD Qt/QC gates."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / '.github' / 'workflows' / 'ci.yml'


class CiWorkflowTests(unittest.TestCase):
    def test_ci_workflow_exists_and_triggers_on_main_and_pull_request(self):
        self.assertTrue(WORKFLOW.is_file(), f'Missing CI workflow: {WORKFLOW}')
        text = WORKFLOW.read_text(encoding='utf-8')
        self.assertRegex(text, r'(?m)^\s*push:\s*$')
        self.assertRegex(text, r'branches:\s*\[[^\]]*\bmain\b')
        self.assertRegex(text, r'(?m)^\s*pull_request:\s*$')

    def test_unit_and_docs_job_covers_python_matrix_and_required_checks(self):
        text = WORKFLOW.read_text(encoding='utf-8')
        self.assertRegex(text, r'(?m)^\s*unit-and-docs:\s*$')
        self.assertRegex(text, r'python-version:\s*\[\s*["\']3\.10["\']\s*,\s*["\']3\.12["\']\s*\]')
        self.assertIn('PYTHONDONTWRITEBYTECODE', text)
        self.assertIn('-W error::ResourceWarning', text)
        self.assertIn('unittest discover -s tests', text)
        self.assertIn('scripts/explain_repository.py --check', text)
        self.assertIn('tests.test_retired_modules', text)

    def test_freecad_qt_qc_job_caches_appimage_and_runs_qt_tests_offscreen(self):
        text = WORKFLOW.read_text(encoding='utf-8')
        self.assertRegex(text, r'(?m)^\s*freecad-qt-qc:\s*$')
        self.assertIn('ubuntu-latest', text)
        self.assertIn('actions/cache@', text)
        self.assertIn('FreeCAD_1.1.4-Linux-x86_64-py311.AppImage', text)
        self.assertIn('xvfb-run', text)
        self.assertIn('QT_QPA_PLATFORM', text)
        self.assertIn('offscreen', text)
        self.assertIn('scripts/run_qt_tests.py', text)
        self.assertNotIn('--console -c', text)


if __name__ == '__main__':
    unittest.main()
