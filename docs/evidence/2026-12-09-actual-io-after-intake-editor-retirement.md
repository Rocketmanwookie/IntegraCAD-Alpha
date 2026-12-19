# Actual I/O verification after retiring the legacy intake editor

Run 2026-12-09 on `integration/actual-io-points` at `1185526` (issue #22, after
#20 removed `signal_intake_dialog.py`).

## Runtime

- FreeCAD 1.1.4 (R45040), system install at `/usr/bin/freecad`, x86_64 Linux.
  This is **not** the aarch64 AppImage named in the README as the primary
  validation runtime; that AppImage cannot run on this machine.
- Results 1 and 2 ran with `QT_QPA_PLATFORM=offscreen`; FreeCAD reported "No
  valid GL context" and "QOpenGLWidget is not supported" and showed no window.
  Result 3 ran in a visible FreeCAD window.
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

3. **Visible-window run of the real Actual I/O dialog** (added later the same
   day; files in `2026-12-09-actual-io-visible-window/`). The user's own running
   FreeCAD 1.1.4 R45040 window was used, with the dialog shown on screen; Qt was
   **not** offscreen. `run_in_freecad.py` was executed in that session through
   the FreeCAD MCP addon's local RPC server. It drives the dialog with widget
   calls (`QPushButton.click()`, `setText`, `setCurrentText`) on a timer, not
   with OS mouse events, and saves screenshots of the dialog widget. Results
   (`results.json`):

   | Scenario | Result |
   |---|---|
   | A. Create `Start`, DI, Dry contact, confirm scope, Save | saved; one point; scope confirmed |
   | B. Reopen, rename to `Start edited`, Save | saved; point id preserved; input record unmodified |
   | C. Reopen, edit, Cancel | returned nothing; input record unmodified |
   | D. Version-1 legacy record (function/device/provenance + one row with extra data), rename row, Save | saved; legacy function, provenance, review status and the row's extra data all retained |

   Screenshots: `A_create_2_filled.png`, `B_edit_2_renamed.png`,
   `C_cancel_2_edited.png`, `D_legacy_2_loaded.png`, `D_legacy_3_renamed.png`
   (the script names them with a `gui_` prefix). Two earlier runs of scenario D
   failed because my first test records were incomplete (the dialog correctly
   refused to save them); the passing run uses a valid row from scenario A
   wrapped in the version-1 format.

## Correction to the plain Python suite

`PYTHONPATH=. python -m unittest discover -s tests` reports "OK (skipped=14)".
Thirteen of those skips are the Actual I/O dialog tests and one is a project
intake test, all skipped because system Python has no PySide6. The plain suite
therefore does **not** exercise the dialog. Result 2 above is the evidence that
it still works after the retirement.

## Not run

- A walkthrough with real OS mouse clicks through the workbench toolbar (project
  creation, Signal / I/O Manager). The automation tool could not see the window
  and no mouse-input tool is installed, so the dialog was driven by widget calls
  as described in result 3.
- The same checks on the aarch64 AppImage runtime.
- Other native macros under `tests/freecad/`, which do not touch the retired
  module.
