# IntegraCAD Alpha Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Deliver the complete approved FreeCAD controls-design workbench and portable submission/review workflow, with evidence for every original feature.

**Architecture:** Pure Python domain/services use local SQLite; a lazy FreeCAD adapter binds stable records to native document objects. Portable request/response packages provide required cross-computer review. A separate authenticated service is optional; cloud deployment is not required. Engineering calculations, reference applicability, review status and GUI verification remain separately inspectable.

**Tech Stack:** Python 3, SQLite, installed FreeCAD 1.1.4 AppImage, PySide/Qt, native FreeCAD/TechDraw/Spreadsheet, Cables/Fasteners/BOM adapters, portable email exchange; optional standalone service.

**Spec:** `docs/superpowers/specs/2026-11-06-integracad-alpha.md`

## Global Constraints

- The complete original brief is in scope: this is not a skeleton-only milestone, and advanced features cannot silently be replaced with TODOs.
- The new product name supersedes ControlIntegrator/CtrlInt.
- The approved local workspace is `/home/egrantjr/Documents/IntegraCAD Alpha`; the intended private repository is `Rocketmanwookie/IntegraCAD-Alpha`.
- The user selected the MIT license.
- The prior checkout has uncommitted work and must remain untouched.
- Automatically import available electrical metadata; when the format lacks it, require manual mapping/confirmation.
- Every DIN-compatible component intended to clip to a rail must be a daughter of that specific rail: Panel → DIN rail → mounted component.
- Superseding user decision: cross-computer portable email/file review with recorded attribution and stale/replay checks; hosted authentication is optional.
- Software populates wire colors/sizes and writes them to schedules; the controls engineer verifies them.
- Completion means the full matrix is exercised and material failures resolved.

## Review Focus

1. Reopen/undo/reparent with external electrical links must retain identity and correct native ownership (Tasks 1/4).
2. Missing or malformed electro metadata must produce manual mapping, never invented terminal coordinates (Task 3).
3. Cross-user authorization and stale review submissions must not alter an unauthorized or newer project revision (Task 5).
4. Unavailable catalog ratings or incompatible CPU families must produce explicit unresolved results, never false compatibility (Task 6).
5. Drawings with more rows than a sheet fits must preserve all schedules/BOM content and reconcile with revised project data (Task 8).

## File ownership and interfaces

| Surface | Paths | Owner |
|---|---|---|
| Domain/persistence | `integracad/project.py`, `integracad/__init__.py`, `tests/test_project.py` | Python/Backend/Schema roles through assigned domain builder |
| Engineering/reports | `integracad/engineering.py`, `integracad/exports.py`, `tests/test_engineering.py`, `tests/test_exports.py` | Controls implementation builder with SMEs |
| FreeCAD | `package.xml`, `freecad/IntegraCADAlpha/`, `tests/test_cad_contract.py` | Namespaced package / FreeCAD / GUI / panel roles |
| Hosted service/client | `integracad_server/`, `freecad/IntegraCADAlpha/collaboration.py`, `tests/test_server.py` | Root / Web Interface role |
| Documentation | `docs/`, `README.md` | PM/documentation agent |
| Integrated acceptance | `examples/`, `scripts/`, integration test files | Coordinator assigns explicitly |

Do not edit another owner's surface without coordinating. Concurrent edits share a filesystem. Interface changes are announced before consumers change.

### Shared record API (agreed)

`ProjectStore(path)` in `integracad.project` provides:

- `create(kind, label, properties, parent_id=None) -> dict`
- `update(id, properties) -> dict`
- `get(id) -> dict`
- `list(kind=None) -> list[dict]`
- `delete(id)` cascades through descendant records; deletion/link cleanup is part of acceptance.
- `trace(start_id) -> list[dict]` is directed reachability including the start record.
- `connect(source_id, target_id, properties) -> dict`
- `reparent(id, parent_id) -> dict` returns the updated record.
- `connections()`, `set_metadata`, `get_metadata`, `revisions`, `relative_asset(path)`, `transaction` and `close` are backend extensions; use the implemented module signatures when consuming them.
- Local `submit(payload, submitter)`, `submission(id)`, `submissions(status=None)` and `approve(id, reviewer, note="")` / `reject(id, reviewer, note="")` provide attributed review records. Approval does not automatically materialize project objects; hosted authentication remains separate from these local attribution APIs.

Records consumed by the adapter carry `id`, `kind`, `label`, `properties` and `parent_id`. Preserve JSON-compatible values. CI_* kind identifiers in initial plumbing are temporary; migrate and test their final IA_* normalization rather than silently retaining a product-renaming exception.

### Engineering/report APIs (agreed)

`integracad.engineering`: `signal_requirements(records, spare=.2)`, `configure_hardware(records, catalog, spare=.2)`, `wire_schedule(records, rules=None)`, `load_totals(records)`, `safety_summary(records)`, `layout_fit(records, panel_size=None)`.

`integracad.exports`: `export_csv(records, path, kind='signals', rules=None)`, `export_svg(records, path, drawing='panel', title='IntegraCAD Alpha', rules=None)`, `export_package(records, directory, rules=None)`.

All consume `list[dict]` records. Export functions consume file/folder paths; engineering results must be serializable for task-panel display. Detailed result shapes belong to each module's public contract and tests; add consumers only after those shapes are fixed by their owner.

### Task 1: Persistent electrical records and graph

**Files:** `integracad/project.py`, `tests/test_project.py`.
**Consumes:** Shared record API above.
**Produces:** Validated persistent identities, hierarchy and terminal-edge graph.

- [ ] Write `test_reopen_retains_ids`, `test_failed_reference_is_atomic`, `test_trace_cycle_terminates`, `test_reparent_preserves_connections`, `test_delete_with_links_has_defined_result` against temporary SQLite databases. Assert IDs and endpoint references are unchanged on reopen/reparent and no partial rows survive rejection.
- [ ] Run `python -m unittest discover -s tests -p 'test_project.py' -v`; record the expected initial failure before implementing missing behavior.
- [ ] Implement the agreed API with parameterized SQL, transaction boundaries, reference validation, cycle prevention and explicit delete semantics. Capture schema version/migration behavior.
- [ ] Rerun the focused tests, then review against R04/R05/R13/R14/R29/R39; commit only the task's owned files with evidence.

### Task 2: Workbench lifecycle and commands

**Files:** `InitGui.py`, `package.xml`, `freecad/IntegraCADAlpha/{__init__,init_gui,workbench,commands,objects}.py`, resources/icons, `tests/test_cad_contract.py`.
**Consumes:** `ProjectStore` API; records above.
**Produces:** Workbench and IA_Project/Import/Terminal/Signal/Circuit/Safety/Wiring/Hardware/Panel/Documents commands plus supporting manager/forms/library/trace/remount/preferences functions.

- [ ] Test command list uniqueness, ordered ten-stage registration and pure-domain import without FreeCAD modules.
- [ ] Run `python -m unittest discover -s tests -p 'test_cad_contract.py' -v` before/after implementation; record actual result.
- [ ] Implement lazy registration, selector SVG/About/preferences, no-document behavior, native persistent proxies and transaction boundaries.
- [ ] Run actual FreeCAD load/unload/reload and command activation; record runtime/Report View output for R01/R02/R03/R27. Compilation alone does not close GUI acceptance.

### Task 3: CAD library and terminal metadata

**Files:** `freecad/IntegraCADAlpha/contract.py`, importer/library code within the owned adapter; contract tests.
**Consumes:** `ProjectStore.create/get/list`; `terminal_records(data)` contract in `contract.py`.
**Produces:** Imported parts with source provenance, terminals and per-instance placement identities.

- [ ] Test duplicate/empty pin IDs, invalid units/nonfinite coordinates, zero direction vector, valid normalized direction and metadata absence/manual fallback.
- [ ] Implement imports of STEP/IGES/FCStd, library registration/retrieval and manual selection-based mapping; preserve source coordinates in the part frame.
- [ ] Inspect one legally accessible electro-enhanced sample's actual exported data. Record which semantics exist; do not claim native STEP electrical extraction from a sidecar-only implementation.
- [ ] Run contract tests and actual sample imports; verify R10/R11/R12 and rollback/repair behavior.

### Task 4: Physical panel and DIN rail behavior

**Files:** `freecad/IntegraCADAlpha/objects.py`, panel/remount commands and dedicated contract/integration tests.
**Consumes:** Native hierarchy and `ProjectStore.reparent`.
**Produces:** Rail-relative native placement with stable electrical identity and complete typed component families.

- [ ] Test DIN child requires rail parent; non-DIN devices retain appropriate mount; reparent does not duplicate ownership.
- [ ] Implement rails, backboard, ducts, strips, PLC and all specified panel component types; expose parameters and mounting selection.
- [ ] In FreeCAD move rail, remount component, undo, delete/undo and save/reopen. Compare CAD ownership, placement, record IDs and electrical links after every operation.
- [ ] Close R22/R28/R29/R30 only with those GUI results and sizing/clearance evidence.

### Task 5: Portable collaboration and optional authenticated service

**Files:** `integracad/portable.py`, FreeCAD collaboration client/UI, portable exchange tests. Optional secondary service: `integracad_server/`, `tests/test_service.py`.
**Consumes:** JSON-compatible records and explicit versioned review responses.
**Produces:** Portable requests/responses suitable for email, recorded reviewer attribution and controlled application of an approved revision.

- [ ] Test round-trip, malformed payload rejection, project/identity/version mismatches, duplicate replay, edit/approve/reject and reviewer attribution.
- [ ] Implement draft/export/import/review/respond/apply with visible conflicts and nonmutating cancellation. Email transport remains the user's existing workflow; do not send automatically.
- [ ] Exercise separate clients exchanging packages; preserve review history. Local attribution must not be labeled cryptographic authentication.
- [ ] Keep optional service functional where retained: accounts/sessions/tenant isolation, private drafts, edit/submit/reject/resubmit and optimistic versioning. No production deployment is required or claimed.
- [ ] Verify revised R06/R08/R09/R39/R41. Portable code existence alone does not establish complete GUI acceptance.

### Task 6: Engineering profiles, Siemens configuration and loads

**Files:** `integracad/engineering.py`, `tests/test_engineering.py`, catalog/reference fixtures with permitted provenance.
**Consumes:** Records and profile/catalog dictionaries via agreed functions.
**Produces:** Signal requirements, hardware proposals, wire schedule, load totals, safety summary and layout-fit results with reviewable assumptions.

- [ ] Test 20% spare per signal class including zero/boundaries, incompatible classic/G2 families, insufficient capacity/power, unsupported protocols and missing product ratings.
- [ ] Test all load classes, missing motor facts, mixed units, invalid/unknown rule profiles, reviewed wire rules and independently traceable safety shutdown paths.
- [ ] Implement actual constrained selection rather than SKU/category count matching alone; record unresolved inputs and source/review information.
- [ ] Run `python -m unittest discover -s tests -p 'test_engineering.py' -v`; obtain both motor/protection SME reviews and Controls Engineer Guy disposition for R18–R26/R30/R37.

### Task 7: Guided UI and external-workbench handoffs

**Files:** Adapter commands/dialog/task-panel code, dependency adapters under `freecad/IntegraCADAlpha/`.
**Consumes:** Shared domain/engineering/service APIs.
**Produces:** Friendly dropdown workflows, direct designer tools, I/O dock and actual Cables/Fasteners/BOM integration.

- [ ] Replace provisional JSON-only editors for the guided path with validated field/dropdown forms. Keep engineering-required facts explicit and cancellation nonmutating.
- [ ] Exercise guided submit/review, designer edit and manager selection synchronization in FreeCAD; verify approval semantics with service tests.
- [ ] Check installed versions/APIs and execute actual routing, hardware and BOM handoffs; show actionable unavailable-addon errors.
- [ ] Record R06/R07/R15/R16/R17/R31 GUI evidence. Opening another workbench alone is not proof of data handoff.

### Task 8: Drawings, schedules and documentation package

**Files:** `integracad/exports.py`, `tests/test_exports.py`, TechDraw integration in adapter.
**Consumes:** Agreed export APIs, authoritative records/rules and actual CAD views.
**Produces:** All schedules/summaries, embedded BOM/tables, framed geometry, fabrication, ladder, safety, single-line and traceability sheets.

- [ ] Test CSV quoting/Unicode/formula-sensitive text, missing references, zero/full/overflow table pages and revised quantities. Assert every expected source ID appears in the appropriate output without duplicate quantities.
- [ ] Implement output generation and real CAD projections/TechDraw integration. A generic rectangle labeled with a part name does not close fabricated-geometry/drawing acceptance.
- [ ] Run `python -m unittest discover -s tests -p 'test_exports.py' -v`; open/render every output family and compare against project graph and actual geometry.
- [ ] Verify R32–R39 with engineering and GUI review, including printable ladder rather than executable/TIA-importable program claims.

### Task 9: Full acceptance and independent reviews

**Files:** `examples/`, `scripts/`, integration tests and `docs/REQUIREMENTS_ACCEPTANCE.md` evidence records.
**Consumes:** All implemented surfaces.
**Produces:** Complete feature coverage and independently reviewed findings.

- [ ] Build the six acceptance projects in the matrix; use actual source/asset profiles with recorded applicability.
- [ ] Run focused domain/service suites plus the complete suite once integrated. Run manual FreeCAD walkthrough, native reopen/undo, cross-computer portable exchange separately; optional server tests do not substitute for the package workflow.
- [ ] QA Guy, FreeCAD Guy and Controls Engineer Guy independently inspect the relevant entire product surface. Resolve material findings, rerun affected checks and attach evidence.
- [ ] Normalize temporary CI_* schema kinds to IA_* with migration/reopen tests and update every consumer. Verify exposed product naming separately.
- [ ] Do not mark release complete while required matrix rows or engineering/user safety reviews remain unmet.

### Task 10: Documentation and handoff

**Files:** `README.md`, `docs/`, changelog and user manuals.
**Consumes:** Actual installed/implemented interfaces and verification evidence.
**Produces:** Accurate installation, service-operation, workflow and reference/provenance documentation.

- [ ] Document real install/test/run commands only after checking them against executable code.
- [ ] Write new-user GUI walkthrough, portable exchange/review and recovery procedure; optional service operation documented separately, standards/catalog source limitations and review responsibilities.
- [ ] Update status and matrix against recorded evidence; list remaining failures concretely without changing full product scope.
- [ ] Confirm MIT project license and third-party rights separation; complete repository handoff without claiming unsupported runtime compatibility or engineering certification.

## Self-review record

Coverage checked against all 17 specification requirement groups and 42 matrix rows. The plan separates pure-domain, service, GUI and engineering evidence; tests include the five review-focus conditions. Shared API names are agreed with the coordinator; engineering result shapes remain owned by the builder's public contract. No additional approval to start is requested because the user already approved this roadmap and execution method.
