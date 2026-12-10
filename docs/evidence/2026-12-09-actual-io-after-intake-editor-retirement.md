# Actual I/O verification after retiring the legacy intake editor

Run 2026-12-09 on `integration/actual-io-points` at `1185526` (issue #22, after
#20 removed `signal_intake_dialog.py`).

## Runtime

- FreeCAD 1.1.4 (R45040), system install at `/usr/bin/freecad`, x86_64 Linux.
  This is **not** the aarch64 AppImage named in the README as the primary
  validation runtime; that AppImage cannot run on this machine.
- Qt ran with `QT_QPA_PLATFORM=offscreen`; FreeCAD reported "No valid GL
  context" and "QOpenGLWidget is not supported". No visible window was shown
  and no one clicked through the dialogs.
- PySide6 6.12.1, available inside FreeCAD's Python but not in the system
  Python used by the plain `unittest` suite.

## Results

1. **Guided-intake edge-case macro**
   (`tests/freecad/integracad_gui_intake_edge_cases.FCMacro`, run with
   `INTEGRACAD_QA_ISOLATED=1 INTEGRACAD_QA_CLOSE=1`): 11 of 11 checks true. The
   report is identical to the committed
   `integracad_gui_intake_edge_cases.json`, so that file was left unchanged.
   This macro covers project intake and Controlled Loads, not the Actual I/O
   dialog.
2. **Actual I/O dialog tests inside FreeCAD's Python** (`tests.test_actual_io_workflow`,
   `tests.test_project_intake`, `tests.test_signal_intake_gui`): 26 run, 0
   failures, 0 errors, 0 skipped. These include create (new channel with
   default device), edit, cancel leaving the stored payload untouched,
   legacy intake retaining function and unknown-channel data, and separate
   Network Data Point counting.

## Correction to the plain Python suite

`PYTHONPATH=. python -m unittest discover -s tests` reports "OK (skipped=14)".
Thirteen of those skips are the Actual I/O dialog tests and one is a project
intake test, all skipped because system Python has no PySide6. The plain suite
therefore does **not** exercise the dialog. Result 2 above is the evidence that
it still works after the retirement.

## Not run

- Interactive, visible-window create/edit/cancel/legacy-project walkthrough.
- The same checks on the aarch64 AppImage runtime.
- Other native macros under `tests/freecad/`, which do not touch the retired
  module.
