# Project status

QA snapshot: **2026-11-06**, `develop` checkpoint **0092efa** plus ongoing working-tree changes. **Implementation and full-scope acceptance remain in progress.** This is not a production-ready or complete-release assertion.

## Confirmed scope and decisions

- The complete original IntegraCAD Alpha feature set remains required; no skeleton/deferred-feature substitution.
- Local workspace: `/home/egrantjr/Documents/IntegraCAD Alpha`; private GitHub target: `Rocketmanwookie/IntegraCAD-Alpha`. MIT project license selected. The original checkout remains separate and untouched.
- Portable email/file request-response exchange with local reviewer attribution **supersedes the earlier hosted/authenticated internet requirement**. Optional service code is secondary; live hosting/public deployment is not a delivery gate. Local names and packet checksums do not authenticate email identity.
- Use electro-enhanced terminal metadata when available, with manual mapping otherwise. Arbitrary unlabeled-CAD recognition is not required. DIN-mounted devices are daughters of their particular rail and retain electrical identities through remount/move/undo/reopen.
- Deliver printable ladder/I/O documentation, framed native geometry and schedules/BOM embedded in drawings.
- NFPA 79:2024 baseline and optional UL 508A edition 3 / revision 2025-06-26 were identified from primary metadata. Edition labels alone do not establish applicable rule tables, ratings or manufacturer combinations. IEC naming remains a separate convention.

## Current evidence

**Independent PM rerun after the latest form/controls changes:**

```text
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -q
Ran 149 tests in 4.720s
OK
```

This count applies to the reviewed changing source tree, not an already packaged release. Earlier 112/134/137/142-test reports are historical snapshots. An intermediate red run observed tests before form projection landed; that specific failure is now resolved by this green rerun.

| Surface / requirement IDs | Evidence and bounds |
|---|---|
| Native commands/preferences/icons — R01–R03 | Copied FreeCAD 1.1.4 reports record native preferences registration/save/load, selected wire profile applied to database/CSV/drawings, and 24 distinct command icons rendered at 16/24/32/48 px with idempotent registration. [Icon design](ICON_DESIGN.md) records the native toolbar reference. |
| CAD/library/lifecycle — R05/R10–R12/R27–R29 | Latest panel-suggestion/library report has 26 true checks and 15 native forms; lifecycle report has 19 true checks. Fixture STEP/FCStd import, terminal mapping, managed global-library instances, rail placement, database-only reconstruction, two documents, rollback, move/delete/undo/reopen are reported. These native macros were run by coordinator/builders; this PM review inspected the reports rather than rerunning them. |
| Native format limitation — R10 | The format report remains **ok=false**: STEP/FCStd each imported one synthetic object with volume 6000; **IGES imported 0 objects / 0 volume**. IGES acceptance is partial until the fixture/export/import cause is isolated and expected geometry plus rollback behavior are demonstrated. |
| External addons and portable bundles — R15–R17/R39 | Copied reports cover actual Cables WireFlex routes and native edits/undo/reopen, Fasteners geometry/ownership, native BillOfMaterials, and relocated project bundles. Unit tests guard archive/path/hash safety and consistent shared physical BOM classification. This verifies the installed paths, not every addon version/hardware variant. |
| Portable forms and traceability — R06/R09/R33/R39 | Saved drafts, amended/rejected review, explicit response acceptance, stale/replay checks and EML drafts without sending are present. New deterministic `CI_FormSubmission` projections join original/amended payload, source/local reviewer attribution, audit, workflow state and target backlinks into CSV/review JSON/SVG/native schedule inputs without mutating domain/CAD records. Legacy missing dates are not invented. **Latest native form/TechDraw drawing smoke passed in FreeCAD 1.1.4, as reported by the coordinator.** Visual inspection found and corrected midword wrapping in the reviewer disclaimer; the updated fixture is legible. Full drawing overflow acceptance remains open. |
| Controls/catalog integrity — R18–R26/R30 | Source-governed calculations and 21-role panel/accessory selection exist with explicit unresolved data. Latest regressions reject mismatched fixed protective ratings, require sourced adjustable-trip settings, restrict thermal capacity derating to (0,1], and match expansion-current voltage rails. The example is only one G2 CPU 1214C plus four local SM types, with 5 V bus constraints; it is not a complete panel/network/HMI inventory. |
| Drawings/reports — R32–R38 | Earlier native TechDraw front/side/top projections, reference dimensions and embedded schedules were rendered and independently visually inspected on **synthetic test shapes**. Printable ladder and explicit power/safety graph exports exist. The latest form-trace native-table smoke also passed in FreeCAD 1.1.4; its reviewer-disclaimer midword wrapping remains an unresolved presentation issue. Neither fixture result establishes actual-machine fabrication or complete overflow acceptance. |
| Source distribution — R40/R42 | Independent byte comparison verified all 107 tracked entries of the 0092efa development Addon ZIP against that exact commit. The new packager guard rejects modified/staged/untracked source, with 3 isolated Git-fixture regressions. Subsequent uncommitted fixes are **not in that old archive**; a new clean commit/archive is required. Python sdist/wheel alone is not a complete supported workbench distribution. |

## Roadmap and remaining full-scope gates

1. **Finish this integration checkpoint.** The approved-form native drawing smoke has passed in FreeCAD 1.1.4. Word-aware disclaimer wrapping was corrected and visually rechecked on the fixture; complete overflow acceptance remains open. Record the exact committed source/runtime/evidence for each changed path. The 148-test result establishes software regressions, not complete GUI or engineering acceptance.
2. **Close native format and real-asset gaps.** Fix/verify the IGES fixture path. Locate/access an actual electro-enhanced Siemens export and inspect its terminal metadata encoding, positions/directions/IDs. Current CAD evidence is synthetic geometry and explicit sidecar/manual mapping, not verified manufacturer terminal extraction.
3. **Complete the engineering data and result lifecycle.** Expand reviewed hardware/compatibility data for PSU/field-current, network/remote I/O, HMI/thin clients, safety and panel accessories. Qualify applicable rule tables and actual machine inputs. Persist calculation inputs/rule snapshots/results/review state and detect stale results after input changes; currently the calculation dialog does not retain all branch/conductor/SCCR/thermal/operating-case evidence in the project/export. Retain voltage/condition preconditions for SCCR methods.
4. **Exercise every original feature against real project cases.** Run the conveyor plus mixed analog/networked I/O, every specified load/sensor class, servo/braking and safety curtain/interlock cases. Reconcile approved forms, signal endpoints, wire/terminal/I/O schedules, BOM, single-line, ladder, safety and fabrication sheets. Verify actual dimensions, revisions, overflow and complete data retention; obtain controls/QA dispositions and user safety review.
5. **Produce a reproducible handoff.** Commit reviewed changes, build a newly named Addon ZIP tied to the clean commit, verify installation and the [quick-start](QUICK_START.md)/manual walkthrough. Record actual FreeCAD/addon versions. Compatibility with older FreeCAD versions remains unverified. Close requirement execution receipts rather than marking the entire 42-row matrix complete from test counts alone.

## Review sources and historical limits

- [Controls review](CONTROLS_REVIEW_2026-11-06.md): corrected bounded integrity defects, actual source check and remaining project engineering/calculation-persistence/safety gates.
- [Source-package/import audit](evidence/2026-11-06-source-package-audit.md): archive hash/provenance, clean-source fix, unsupported sdist boundary and IGES failure.
- [Native/global/portable QA](evidence/2026-11-06-native-global-portable-qa.md): independently reviewed earlier fixture reports/rendering and its source snapshot.
- [PM roadmap consolidation](evidence/2026-11-06-pm-roadmap-consolidation.md): requirement mapping and recorded intermediate red snapshot; the missing-form implementation failure is superseded by the 148-test rerun above.
- [Acceptance matrix](REQUIREMENTS_ACCEPTANCE.md): full required scope; evidence type/owner is not itself an execution receipt. Earlier hosted sections are historical and superseded by the portable-exchange decision recorded here.

The reference intake baseline is 25 PDFs plus one Siemens ZIP. Historical, mislabeled and restricted sources were distinguished from current authority. A prior full-disk truncation of the optional service CLI was repaired and integrity checked; later source writes stage/replace where practical. Neither recovery nor passing tests certifies a machine design. Full release acceptance remains open.
