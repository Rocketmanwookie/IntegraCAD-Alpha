# IntegraCAD Alpha decision history

This history records the reasons for material decisions and the evidence state at each development checkpoint. It does not certify electrical design or mark the full workbench complete. The project [status](STATUS.md) and [acceptance matrix](REQUIREMENTS_ACCEPTANCE.md) track current execution and open gates.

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
- `eb12ce3` added engineering guards and portable form traceability.
- `3a7afc6` added the hardware browser, terminal placement and agent inventory. These commit summaries describe development checkpoints, not complete product acceptance.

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

## 2026-11-07 — hardware integration checkpoint

The sourced category/product hardware browser, Place Terminal command and icon, terminal-direction provenance guards, generic CPU identity handling, hardware-schedule reconciliation, agent inventory and supporting documentation entered the `3a7afc6` development checkpoint. The software lead reported 164 automated tests passing with resource warnings treated as errors; an isolated FreeCAD 1.1.4 macro reported 22 checks across seven native Qt forms on synthetic fixtures. The independent integration reviewer passed 29 focused tests and qualified the evidence. A source package for later changes must be tied to its own clean commit and test snapshot.

## 2026-11-07 — guided Signal/I/O intake (current working tree)

**Owner decisions:** capture every I/O point needed to control the machine before choosing hardware. Include instrumentation and sensor cases such as three-wire thermistors, thermocouples and pressure measurements. Allocate at least 20% spare capacity by compatible I/O type; a higher project setting may increase the allowance. Provide a guided GUI for entering requirements and keep the agent role files as project context. These are scope and workflow requirements, not proof that a particular sensor is compatible with a particular PLC module.

**Specialist implementation recommendations:** organize entries as machine function → physical device or assembly → individually identified channel, so suggested equipment cannot silently create I/O counts. Save unknown facts as drafts and keep a candidate from becoming an approved engineering selection until required evidence is supplied. Distinguish local physical I/O, remote-station physical I/O and network data; a network telegram does not consume a local channel. Treat a thermistor's number of leads separately from its sensing technology and require a part/curve plus sourced connection path before asserting direct module compatibility. Count spare capacity separately for compatible channel/interface groups, rounding up.

**Observed state:** the uncommitted `integracad/intake.py` defines function profiles and validates explicit channels; `freecad/IntegraCADAlpha/signal_intake_dialog.py` provides a native guided editor; `commands.py` now creates and edits `CI_Signal` intake records; `engineering.py` distinguishes local, remote and network demand. Focused tests in `tests/test_intake.py` cover unknown drafts, a three-wire thermistor's missing compatibility evidence, pressure versus thermocouple channels, 20% spare boundaries, and remote/network separation. This history entry records inspected source and tests, not a FreeCAD runtime acceptance or complete hardware configuration. The working tree has not yet been committed at this checkpoint.

## 2026-11-21 to 2026-11-23 — Gates 1–3 closure, domain model & standards guardrails

- **Gates 1–3 landed on `main` (`e4acbbb`, `11aa7b7`, `f36ffe5`):** Verified `30/30` live FreeCAD 1.1.4 commands/toolbars, fixed IGES import via `Part.insert` with header guard and rollback (`ok=true`), implemented real Siemens EPLAN `connectionpoints.xml`/`part.xml` terminal extraction (`6ES7212-1AG50-0XB0`, 23 terminals), implemented versioned `CI_Calculation` persistence with stale detection and SCCR preconditions, fixed duplicate `BUILD_INFO.json` ZIP packaging (`#1`), and pushed `main` to `origin/main`.
- **Canonical domain vocabulary & ADRs (`51c9803`):** Established `GLOSSARY.md` (`Configurator`, `Controlled Load`, `Motor Plate`, `Acceptance Documentation Package`, `UL 508A Listing Gate`, `Standards Profile Guardrail`), ADRs `0001`–`0003`, the 13-subsystem `docs/ControlPanelStandard.md`, and SME-vetted `docs/STANDARDS_GUARDRAILS_AND_GAPS.md`. Interactive learning materials were exported to standalone workspace `/home/egrantjr/Work/IntegraCAD-Learn`.

## Open decision and acceptance records

- Expand real manufacturer CAD/EPLAN terminal mappings beyond `6ES7212-1AG50-0XB0` for project BOM parts.
- Obtain missing primary normative texts (UL 508A Ed. 3 Rev. 2025-06-26, NFPA 79:2024, NFPA 496, UL 698A/1203/121201, IEC 60204-1) before encoding numeric lookup tables.
- Complete implementation tickets `#3`–`#9` (UL 508A Listing Gate, Standards Profile Guardrails, Controlled Loads + Motor Plate, S7-1200 Configurator, Acceptance Documentation Package exports, TechDraw overflow, and integrated FreeCAD GUI acceptance) followed by human engineering/safety review and a clean release Addon ZIP.
- Preserve the distinction between standing roster roles and actual delegated runtime threads; the [agent inventory](agent_inventory/AGENTS_ON_FILE.json) records both as a dated snapshot.
