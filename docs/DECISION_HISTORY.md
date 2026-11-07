# IntegraCAD Alpha decision history

This history records the reasons for material decisions and the evidence state at the time of the pending integration commit. It does not certify electrical design or mark the full workbench complete. The project [status](STATUS.md) and [acceptance matrix](REQUIREMENTS_ACCEPTANCE.md) track current execution and open gates.

## Recorded by 2026-11-06 — Alpha project restart and scope

- **New project:** start IntegraCAD Alpha in its own workspace and private `Rocketmanwookie/IntegraCAD-Alpha` repository, retaining the older checkout and its uncommitted work separately. This gives the new implementation an independent source and review history while allowing verified, rights-compatible ideas to be reused.
- **License:** use MIT for original workbench code and artwork. Manufacturer CAD and supplied reference documents retain their separate terms and are not automatically redistributable.
- **Delivery scope:** keep the full original feature set and conveyor plus additional acceptance cases. A working toolbar or passing unit suite alone does not close the 44-row acceptance matrix.
- **Electrical basis:** target the United States with NFPA 79 as the baseline, optional UL 508A, and IEC naming conventions. Edition labels do not supply application rules, ratings, or safety approval. The controls engineer verifies populated wire tables, and the user reviews safety.

## Recorded by 2026-11-06 — collaboration and physical model

- **Portable review:** the user's later choice of portable email/file request and response superseded the earlier hosted authenticated workflow. The software records reviewer attribution and requires local acceptance; names and packet digests do not authenticate a person. The optional service remains secondary.
- **Terminals:** use electro-enhanced metadata when actually present; provide manual mapping otherwise. A visual terminal marker or bare STEP file does not prove that electrical pin semantics were exported. Missing source directions must not acquire manufacturer attribution by default.
- **DIN ownership:** a clipped component is a daughter of its specific DIN rail. Moves and remounts must preserve stable object IDs and electrical links.
- **Drawings:** include framed model geometry, schedules/BOM, printable ladder/I/O and safety/power documentation. Ladder sheets document user-authored logic rather than executable TIA code.
- **Icon design:** the owner requested a Digital Design role and artwork matching the current FreeCAD aesthetic. Original SVGs target 24 px and were checked at 16/24/32/48 px on light and dark backgrounds.

## 2026-11-06 — implementation checkpoints

- `18e6ff6` established the domain, FreeCAD workflow and review foundation.
- `0092efa` integrated portable review, native CAD validation, panel selection and the FreeCAD-style icon set.
- `eb12ce3` added engineering guards and portable form traceability. These commit summaries describe development checkpoints, not complete product acceptance.

## 2026-11-07 — owner-corrected workflow order

The owner specified this sequence, superseding the earlier process and toolbar order:

1. Project Intake / Project Information Discovery.
2. Signal/I/O — determine what must be controlled before selecting hardware.
3. Hardware selection.
4. Terminal Definition for each selected hardware item.
5. CAD Import and datasheet acquisition for the exact hardware.
6. Panel Layout after panel contents are known.
7. Wiring and route/length estimates after physical placement and datasheets are available.
8. Circuit definition and ladder diagrams.
9. Safety definition/review alongside applicable hardware and circuit work, completed before final safety sheets.
10. Drawings / Export Project.

**Reason:** required I/O drives hardware choice; exact hardware determines terminals and CAD; actual panel placement drives credible wire-length estimates; circuits and safety documentation then feed the final drawing package. The ten command IDs in the current working tree have been reordered to this sequence. Runtime FreeCAD `QAction` ordering and the end-to-end workflow still need their own recorded acceptance.

## 2026-11-07 — pending integration handoff

The working tree contains the sourced category/product hardware browser, Place Terminal command and icon, terminal-direction provenance guards, generic CPU identity handling, hardware-schedule reconciliation, agent inventory, and supporting documentation. These files are **not yet part of the `eb12ce3` commit**. The software lead reported 164 automated tests passing with resource warnings treated as errors; an isolated FreeCAD 1.1.4 macro reported 22 checks across seven native Qt forms on synthetic fixtures. The independent integration reviewer passed 29 focused tests and qualified the evidence. The user requested a commit after review; the pending commit/package must be tied to the final clean source snapshot.

## Open decision and acceptance records

- Obtain an actual electro-enhanced Siemens CAD export and datasheets for the selected products; inspect terminal IDs, positions and directions before claiming vendor metadata support.
- Resolve the native IGES fixture failure (the retained report records zero imported objects/volume).
- Complete source-backed product catalogs, applicable engineering rules, versioned calculation results, real-machine/safety review, drawing overflow and fabrication reconciliation.
- Preserve the distinction between standing roster roles and actual delegated runtime threads; the [agent inventory](agent_inventory/AGENTS_ON_FILE.json) records both as a dated snapshot.
