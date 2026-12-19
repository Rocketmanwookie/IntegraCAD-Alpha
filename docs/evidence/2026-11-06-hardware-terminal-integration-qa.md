# Hardware browser and terminal integration QA — 2026-11-06

Independent source review at HEAD `eb12ce32fbbb2fb1ffd011b3461ac6425b9f0d1a` plus the current uncommitted integration changes. This is a bounded development acceptance check, not a complete engineering or release signoff.

## Independently rerun checks

`python3 -m unittest discover -s tests -p <pattern> -v` passed for `test_packaging.py` (3), `test_cad_contract.py` (10), `test_exports.py` (12), and `test_hardware_browser.py` (4): **29 tests passed**. The backend builder separately reports the full 164-test suite passed; that full count was not independently rerun in this pass.

The bulk terminal command validates the entire JSON packet with `require_direction=True` before starting its import transaction. A missing source direction produces a manual-mapping instruction instead of silently persisting a default direction as manufacturer metadata. Complete vectors are normalized and retain explicit `mapping=metadata` and `direction_basis=metadata_supplied` provenance. The generic CPU category now requires both Siemens manufacturer identity and a recognized S7-1200 family before creating the specialized Siemens kind. Hardware schedules include catalog-selected generic device instances while excluding ordinary field devices and library prototypes in the focused fixture.

## Retained native evidence reviewed

Backend engineering executed the guarded repository macro `tests/freecad/integracad_hardware_terminal.FCMacro` in isolated FreeCAD 1.1.4. I inspected the resulting `/tmp/integracad_hardware_terminal_lead.json` and corresponding retained macro: **22 Boolean checks true, seven native forms, ok=true**. This includes the bulk mixed-packet rejection and supplied-direction provenance, generic CPU identity, metadata pin position, pin-name-only manual attribution, picked coordinates, remap identity/wiring, duplicate rejection, undo/redo, reopen, and three cleanup checks. It was not rerun here because the assigned procedure explicitly avoids duplicating the backend native run.

The macro requires the isolated-process flag, refuses pre-existing open documents, restores patched hooks and the catalog preference, closes only documents it created/opened, and writes its report atomically. The fixture catalog and box STEP are explicitly synthetic; the geometry check does not establish Siemens vendor geometry or electro-enhanced export semantics.

## Toolbar and package qualification

Source order is verified: `commands.C.WORKFLOW` (the module constant `commands.WORKFLOW`) is Project → Import → Terminal → Signal → Circuit → Hardware → Panel → Wiring → Safety → Documents, and `Workbench.Initialize` passes that ordered list to `appendToolbar`. The native macro currently checks the list constant; it does **not** separately inspect runtime QAction order. Do not label this as a captured runtime-toolbar assertion.

The source package clean-tree guard remains compatible and its three isolated regressions pass. Current uncommitted/untracked integration files prevent a fresh source Addon archive by design: commit the intended integration first, then build and verify a new archive and its BUILD_INFO commit. An older archive does not deliver these new files. Python sdist/wheel remains an unsupported developer artifact, not the complete FreeCAD Addon delivery.

## Remaining scope

No independently confirmed new release-blocking regression was found in these focused changes. Keep broader R43/R44 invalid-owner, cancel/empty-category, complete inventory and movement cases open until demonstrated. Real manufacturer terminal semantics remain unverified; the committed import-format report still has IGES 0 objects/0 volume and ok=false. Source-backed engineering rule content, complete accessory catalogs, machine/safety validation, and final fabrication review are not established by these test counts. Existing documentation that still cites 14 native checks/five forms or a pending pin-name fix should be reconciled with the latest bounded evidence rather than treated as the latest state.
