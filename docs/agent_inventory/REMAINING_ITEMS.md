# Remaining IntegraCAD Alpha items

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

## Remaining work

| ID | Priority | Item | Closure evidence |
|---|---|---|---|
| R-01 | high | **Align UI, toolbar and all walkthroughs to the owner’s latest workflow** — Current user sequence: Project Intake/Project Information Discovery → Signal/I/O → Hardware → Terminal Definition per hardware → CAD Import/datasheets → Panel Layout → Wiring → Circuit/ladder → Safety → Drawings/Export Project. Existing development toolbar/docs may still reflect the prior sequence. | The actual visible workflow toolbar, command dependencies, onboarding guide and acceptance matrix all match this order; safety may run in parallel where appropriate; final drawings follow the completed design. |
| R-02 | high | **Obtain and verify real electro-enhanced CAD and datasheets** — Get the actual selected hardware product line, CAD exports and datasheets. Inspect terminal identifiers, positions, directions, unit frames, article identity, source and license. User offered to download from 3Dfindit if the team cannot access it. | A real vendor file is imported and its electrical terminal semantics are demonstrated end-to-end; no red-marker screenshot or synthetic box is treated as vendor metadata. |
| R-03 | high | **Resolve IGES native import failure** — The retained synthetic IGES fixture imported zero objects and zero volume, while STEP/FCStd fixtures imported geometry. Identify whether fixture generation, importer choice or rollback caused the failure. | Valid IGES sample creates expected geometry; invalid-file rollback leaves the project unchanged; record FreeCAD/importer version. |
| R-04 | high | **Expand and verify the project hardware catalog** — Current seed has one Siemens S7-1200 G2 CPU and four local signal-module types. Add only source-backed compatible products and categories for the actual project line, including relevant PSU/field power, communication/remote I/O, HMI, terminals, safety and mounting accessories. | Product identifiers, ratings, family compatibility, sources/dates/locators and actual CAD/datasheets are recorded; classic/G2 families are never mixed without evidence. |
| R-05 | high | **Supply reviewed engineering rule data and project inputs** — Standards edition labels do not contain NFPA 79/optional UL 508A application rules. Need actual machine/project facts, cited rule tables, manufacturer conditions and qualified controls-engineer/user dispositions for wire, load, branch, conductor, SCCR and thermal work. | Each populated engineering table/calculation points to a source edition and locator, captures assumptions/limits, and has review disposition; no safety/code claim inferred from tests. |
| R-06 | medium | **Persist calculation evidence and stale-result state** — Store calculation inputs, catalog/rule snapshot, result, source and reviewer disposition; detect stale calculations after input changes; include results in reports and bundles. SCCR records need voltage/rating-condition preconditions. | Save/reopen preserves calculations; changed input marks prior result stale; exports reconcile with displayed results. |
| R-07 | high | **Complete real-machine acceptance cases** — Run the conveyor baseline plus analog/networked I/O, all required load/sensor families, servo with/without braking, heater, pump/hydraulics, field wiring, safety gate/curtain/E-stop and distributed devices. | Signals, terminals, selected hardware, wires, circuits, ladder, safety graph and bills reconcile through save/reopen and independent QA/controls review. |
| R-08 | high | **Close fabrication drawing and report acceptance** — Check actual model dimensions, rail-relative placement, title/revision, BOM and schedules, drawing completeness/overflow, reference dimensions and machine-specific safety sheets. | Real manufacturer geometry and project data appear correctly on printable drawings; tables do not clip; revisions, dimensions and source records reconcile. |
| R-09 | high | **Reconcile evidence/docs, commit and rebuild the Addon archive** — The latest worktree is uncommitted at a development checkpoint; current checked-in status/evidence files lag the 164-test/22-native-check report. The old archive omits the latest changes. The current sandbox write root points to the legacy ControlForgeCAD checkout, which has unrelated user changes and must remain untouched. | Authorized write access to the IntegraCAD Alpha workspace; update agent/status/acceptance docs and report copies; commit and push reviewed changes; clean-tree packager creates a new archive tied to the commit; install/launch walkthrough succeeds. |
| R-10 | medium | **Verify supported FreeCAD/add-on compatibility and package assets** — FreeCAD 1.1.4 has the current evidence; older versions and actual Addon Manager installation still require independent checks. | Record tested FreeCAD and Cables/Fasteners/BOM versions; new Addon archive includes all icons/docs/commands; verify clean installation and uninstall/upgrade path. |

## Current evidence snapshot

- Latest software-team report: 164 tests passed with ResourceWarnings treated as errors.
- Latest isolated FreeCAD 1.1.4 macro: 22 checks passed across seven Qt forms; synthetic assets only.
- Independent focused review: 29 tests passed.
- The working tree has uncommitted integration changes. The last commit/archive does not contain them.
- The legacy checkout remains separate. This inventory is now copied into the IntegraCAD Alpha project.
