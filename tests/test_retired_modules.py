"""Retired modules must not return through a stale import or copy-paste."""
from pathlib import Path
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
# Built from parts so this guard does not name the module it forbids.
RETIRED = ['signal_intake' + '_dialog']
SOURCE_ROOTS = ('freecad', 'integracad', 'integracad_server', 'scripts', 'tests')
SOURCE_SUFFIXES = {'.py', '.FCMacro'}


def source_files():
    """Git-visible application, test and script sources; docs are historical."""
    raw = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT
    ).decode()
    for name in filter(None, raw.split('\0')):
        path = Path(name)
        if (path.parts[0] in SOURCE_ROOTS and path.suffix in SOURCE_SUFFIXES
                and (ROOT / path).is_file()):
            yield path


class RetiredModuleTests(unittest.TestCase):
    def test_no_source_imports_or_names_a_retired_module(self):
        offenders = [f'{path}: {name}' for path in source_files()
                     for name in RETIRED
                     if name in (ROOT / path).read_text(encoding='utf-8', errors='replace')]
        self.assertEqual(offenders, [], 'Retired modules are still referenced')

    def test_retired_module_files_are_gone(self):
        present = [str(path) for path in source_files() if path.stem in RETIRED]
        self.assertEqual(present, [], 'Retired module files are still present')


if __name__ == '__main__':
    unittest.main()
