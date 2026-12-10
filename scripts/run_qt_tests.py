"""Run the PySide6-dependent tests inside FreeCAD's Python, where PySide6 exists.

The plain suite skips these tests on a system Python without PySide6. Run from
the repository root:

    QT_QPA_PLATFORM=offscreen freecadcmd -c "exec(open('scripts/run_qt_tests.py').read())"

Exits non-zero on any failure, or if a PySide6 test is still skipped (which
would mean this run proved nothing). Qt runs offscreen, so this is not a
visible-window acceptance run.
"""
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(os.getcwd())
if not (ROOT / 'tests').is_dir() or not (ROOT / 'freecad/IntegraCADAlpha').is_dir():
    sys.exit('Run from the IntegraCAD-Alpha repository root.')
sys.path.insert(0, str(ROOT))
import freecad  # FreeCAD's own package; extend it so freecad.IntegraCADAlpha resolves.
if str(ROOT / 'freecad') not in freecad.__path__:
    freecad.__path__.append(str(ROOT / 'freecad'))

modules = sorted(path.stem for path in (ROOT / 'tests').glob('test_*.py')
                 if 'PySide6' in path.read_text(encoding='utf-8'))
suite = unittest.defaultTestLoader.loadTestsFromNames([f'tests.{name}' for name in modules])
result = unittest.TextTestRunner(verbosity=1, stream=sys.stdout).run(suite)
qt_skips = [str(test) for test, reason in result.skipped if 'PySide6' in reason]
print(f'Qt test modules: {", ".join(modules)}')
print(f'RESULT run={result.testsRun} failures={len(result.failures)} '
      f'errors={len(result.errors)} skipped={len(result.skipped)}')
if qt_skips:
    print('FAIL: PySide6 tests were still skipped:', *qt_skips, sep='\n  ')
sys.stdout.flush()
sys.exit(0 if result.wasSuccessful() and not qt_skips else 1)
