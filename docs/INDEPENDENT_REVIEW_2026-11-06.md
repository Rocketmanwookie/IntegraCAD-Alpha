# Independent implementation review — 2026-11-06

Disposition: **changes required; complete-product acceptance is not established.** This is a review snapshot during concurrent implementation. The coordinator is correcting issues; findings require explicit regression evidence before closure. The reviewer modified documentation only.

## Evidence inspected

Read `integracad/project.py`, `engineering.py`, `exports.py`, FreeCAD `commands.py`, `objects.py`, `contract.py`, `collaboration.py`, hosted UI/service, and the domain/export/persistence tests against the 42-row acceptance matrix. Independently ran:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
Ran 40 tests in 2.932s
OK
```

This proves the then-current 40 domain/contract/service tests passed. It does not establish actual FreeCAD GUI behavior, real add-on integration, vendor data validity or complete feature scope. The coordinator is running a separate real-FreeCAD acceptance macro.

A fresh temporary SQLite reproduction using actual then-current GUI-shaped properties produced:

```text
one ProjectStore.connect() connection -> zero wire_schedule(store.list()) rows
CI_Signal with signal_type='DI' -> unknown or missing signal_class
CI_Panel with width/height -> Panel requires positive width_mm/height_mm
CI_Project infeed facts -> zero infeed schedule rows
```

The first issue is being addressed by a coordinator export bridge. Remaining outcomes need regression tests with real adapter/service-created records.

## Prioritized findings and next tasks

| Priority | Finding | Action / acceptance needed |
|---|---|---|
| P1 | Domain/UI/export records do not yet share one canonical schema. Signal `signal_type` vs `signal_class`; panel width/height vs width_mm/height_mm/layout; CI_Circuit voltage/input_kw vs load calculation's typed input fields; safety hazard/evidence/review vs function/source/reviewer/review_status. | Normalize at a tested boundary and make both native forms and hosted intake emit the canonical schema. Run UI-shaped record → engineering → report tests for every family. |
| P1 | Connection graph is stored separately from `list()` objects, but schedules/SLD consumed only objects. Endpoint names differ: source_id/target_id vs from_id/to_id. | Export one canonical snapshot with typed edges and all endpoints. Assert a normal wiring command results in wire/trace CSV and power-SLD connectivity. Coordinator bridge in progress, not independently reverified here. |
| P1 | Global `_store` and independently selected `ActiveDocument` can mix SQLite project A with FCStd document B. FCStd reopen alone does not reattach its store. | Persist project path/identity on the document; use per-document store association and guards. Test two open projects, active-document switching and FCStd reopen. |
| P1 | Defined ObjectProxy/ViewProvider are not attached in inspected `bind`; CAD property edits, deletes and undo do not round-trip to SQLite. Geometry envelopes are created once and not recomputed after dimensional changes. | Implement consistent transactional CAD/domain editing and persistence hooks. Test rail/component move/remount/delete/undo/reopen and dimensional update against both SQLite and native tree. |
| P1 | Full original engineering scope remains missing. Present code offers bounded I/O selection, connected-load arithmetic, rule lookup and safety metadata, not complete conductor/protection/motor/servo/enclosure/safety resolution. | Implement source-backed reviewed engineering workflows and all required selection inputs. Keep calculations explicitly unresolved where data is absent; do not label metadata summaries as completed circuit design. |
| P1 | External-workbench commands only activate matching workbenches in inspected code. | Actual Cables path and terminal/wire transfer; Fasteners creation/ownership; selected BOM aggregation/reconciliation. Capture real installed-version GUI evidence. |
| P1 | Required drawing behavior is incomplete. Panel SVG uses rectangles, safety output is a table, single-line is a generic explicit-edge graph; native CAD projections/TechDraw/fabrication dimensions are absent. Ladder accepts authored rungs but normal GUI provides no authoring path. | Build actual framed CAD views and sheet workflow, safety topology, printable authored ladder UI and distribution symbols/ratings references. Verify generated outputs against machine/panel graph. |
| P1 | Embedded table function claims wrapping but truncates cells with ellipses, losing IDs/part numbers and text. SVG expands into a long custom page instead of paginated printable sheets. | Wrap complete cell content and paginate to selected sheet size. Regression with long manufacturer numbers, full UUIDs, long descriptions and overflow rows; verify no hidden information loss. |
| P2 | Project/global library retrieval/placement is not implemented; library command shows a record list. Imported asset paths are absolute without a portable managed-copy/repair workflow. | Implement library asset storage, relative paths, instance placement and missing-file repair; test relocation and two instances with separate IDs. |
| P2 | Preferences do not feed configuration spare input in inspected hardware command; catalog asks user for arbitrary JSON rather than delivering verified usable catalog integration. | Pass effective project/preference spare explicitly; provide reviewed catalog data/import mapping with original source provenance and classic/G2 segregation. |
| P2 | Hosted intake uses same flat fields for all device/circuit classes and has no saved draft/edit/resubmit path. Approved import needs atomicity and project association. | Typed per-kind fields; durable drafts/revision behavior; authorized review and transactionally applied approved changes with idempotent reimport and conflict detection. Hosted security review is a separate workstream. |
| P2 | Infeed.csv filters only `infeed` while setup emits CI_Project; BOM exclusions do not consistently distinguish typed logical records from purchasable hardware. | Add explicit schedule mapping and purchasable-instance policy; assert signal/circuit/safety logical records do not inflate material quantities. |

## Scope assessment against the matrix

Foundations exist for persistence, stable identifiers, graph traversal, basic DIN-parent validation, terminal metadata input, I/O demand/CPU-module proposal, CSV/SVG output and authenticated versioned review. These are useful implemented surfaces, not closure of entire feature families.

R01–R03 and R27–R31 require real-FreeCAD results. R06/R07/R09 need complete guided/direct/approval workflows. R10–R12 need actual asset import/library evidence. R15–R17 require real add-on handoffs. R18–R26 need complete catalog/engineering semantics. R32–R39 need end-to-end document reconciliation, not only synthetic export fixtures. R40–R42 require verified instructions, operations/recovery/security evidence and independent release disposition. No matrix row is blanket-marked complete by this review.

## Recommended immediate execution order

1. Fix canonical record/edge contract and add adapter-shaped pipeline regression tests.
2. Complete per-document store identity and transactional rail/geometry lifecycle; run real FreeCAD macro.
3. Connect guided native/hosted forms to canonical engineering fields and approved import.
4. Implement actual dependency handoffs and portable library instances.
5. Complete source-reviewed engineering selection and CAD/drawing functions in the full matrix.
6. Re-run focused regressions and independent reviews, then update the evidence ledger honestly.
