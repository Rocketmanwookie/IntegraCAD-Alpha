# Remaining IntegraCAD Alpha items

> **Dated snapshot, not current status.** This file records the inventory generated 2026-11-07 and is kept for provenance. Its gate tables and counts are not updated. Current project status is in [`../STATUS.md`](../STATUS.md); current tasks are in [GitHub Issues](https://github.com/Rocketmanwookie/IntegraCAD-Alpha/issues).

## Corrected user workflow

1. Project Intake / Project Information Discovery
2. Signal/I/O definition — requirements determine the hardware needed
3. Hardware selection
4. Terminal Definition per selected hardware
5. CAD Import, with the selected hardware datasheets/CAD files
6. Panel Layout, after the actual contents are known
7. Wiring and route/length estimates
8. Circuit definition and ladder diagrams
9. Safety definition/review (can proceed in parallel with appropriate hardware/circuit work; complete before final safety sheets)
10. Drawings/Export Project

This sequence supersedes the previous proposed sequence. The current working-tree GUI toolbar order and documentation still need to be aligned to this latest user direction.

## Remaining work (Reconciled 2026-11-23 against `main` and GitHub Issues `#1`–`#9`)

| ID | Priority | Status | Item | Closure / Tracking |
|---|---|---|---|---|
| R-01 | high | **Resolved (Gate 1)** | **Align UI, toolbar and walkthroughs to governing workflow** | Verified `30/30` live commands and exact Workflow/Designer `QToolBar` order in FreeCAD 1.1.4 (`docs/evidence/integracad_icons.json`). |
| R-02 | high | **Partial — Real EPLAN Verified (Gate 2)** | **Obtain and verify real electro-enhanced CAD and datasheets** | Real Siemens `6ES7212-1AG50-0XB0` EPLAN `connectionpoints.xml`/`part.xml` extraction verified (`23` terminals, `docs/evidence/integracad_persistence_e2e.json`). Remaining `.stp`-only vendor models still need manual/EPLAN mapping per BOM. |
| R-03 | high | **Resolved (Gate 2)** | **Resolve IGES native import failure** | Routed `.iges`/`.igs` through `Part.insert` with header guard; STEP/IGES/IGS/FCStd + corrupt/empty rollback verified `ok=true` (`docs/evidence/integracad_import_formats.json`). |
| R-04 | high | **Open (`#6` + human catalog)** | **Expand and verify the project hardware catalog** | `docs/ControlPanelStandard.md` defines all 13 subsystems and industry-leader categories; implementation tracked in `#6`, real vendor catalog population remains human-reviewed. |
| R-05 | high | **Open (`#3`, `#4` + human rules)** | **Supply reviewed engineering rule data, UL 508A Listing Gate, and Standards Profile Guardrails** | Guardrails & gaps documented in `docs/STANDARDS_GUARDRAILS_AND_GAPS.md`; software gates tracked in `#3` and `#4`; missing primary normative texts (UL 508A Ed. 3, NFPA 79:2024, NFPA 496) remain human verification gates. |
| R-06 | medium | **Resolved (Gate 3)** | **Persist calculation evidence and stale-result state** | Versioned `CI_Calculation`, stale detection, SCCR preconditions, and `calculations.csv`/`engineering_review.json` export verified (`11aa7b7`, `docs/evidence/integracad_persistence_e2e.json`). |
| R-07 | high | **Open (`#5`, `#6`, `#9` + human acceptance)** | **Complete Controlled Loads / Configurator and real-machine acceptance cases** | Software slices tracked in `#5`, `#6`, `#9`; full real-machine acceptance and safety review remain human-signed gates. |
| R-08 | high | **Open (`#7`, `#8` + human fab review)** | **Close Acceptance Documentation Package & TechDraw overflow acceptance** | Software slices tracked in `#7` and `#8`; real-machine fabrication dimensions remain human engineering review. |
| R-09 | high | **Resolved (`#1` closed, `main` pushed)** | **Reconcile evidence/docs, fix packager, commit and push** | Duplicate `BUILD_INFO.json` ZIP bug fixed (`#1`, `f36ffe5`); `main` synced to `origin/main`; clean release ZIP build occurs after remaining gates close. |
| R-10 | medium | **Open (human compat)** | **Verify supported FreeCAD/add-on compatibility and package assets** | FreeCAD 1.1.4 verified for core gates; older versions and clean Addon Manager install walkthrough remain open before release. |

## Current evidence snapshot

- Latest verified unit suite on `main` (`f36ffe5`): **224 tests passed** (`-W error::ResourceWarning`).
- Live FreeCAD 1.1.4 verified evidence: `integracad_icons.json` (`30/30`), `integracad_import_formats.json` (`ok=true`), `integracad_persistence_e2e.json` (`14/14`, real Siemens `6ES7212-1AG50-0XB0`).
- Active software tickets live on GitHub (`Rocketmanwookie/IntegraCAD-Alpha`, `#2`–`#9`); human engineering/release gates remain openly tracked.
