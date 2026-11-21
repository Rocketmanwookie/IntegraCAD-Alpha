# PM roadmap and requirement evidence consolidation

Draft for coordinator consolidation while `docs/STATUS.md` has concurrent ownership. This note does not replace the status page or grant release acceptance. Reviewed `develop` checkpoint `0092efa` plus a changing working tree. The current test run caught intentional/in-progress form-trace tests before their implementation landed; do not substitute an earlier green count for the current source.

## Precise review evidence

- Independently ran `PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -v`: **127 discovered tests, one failure and one import error, 4.488 seconds** in that in-flight snapshot. `form_records` was not yet exported from `integracad.portable`, and the approved-form export regression found zero forms. The coordinator/backend owner is implementing this surface. A fresh complete run is required after it lands.
- Inspected current copied native JSON reports; did not independently rerun their FreeCAD macros in this PM review. Latest panel-suggestion/library/import report has **26 true checks, 15 native forms, ok=true**. Lifecycle has **19 true checks, ok=true**. Drawing report has **10 true checks, ok=true**. Icons report has **24 distinct icon paths**, rendering and idempotent registration true. Preferences report records native category, save/load, profile-to-database/CSV and drawing generation true.
- Source-package audit independently established that all **107 tracked entries** in the **0092efa** development ZIP match that commit. The newly added clean-source guard and subsequent changes are not inside that old archive. Rebuild only after recording the final clean commit; never relabel a prior archive as newer source.
- Native import report explicitly has **ok=false**: STEP and FCStd each produced one fixture object with volume6000; IGES produced zero objects/zero volume. Preserve this partial result rather than treating file extension support as success.

## Requirement-level status

“Demonstrated fixture path” below means bounded reported evidence, not complete row acceptance. Each row still needs its execution receipt with commit, runtime, artifact and reviewer where the complete requirement is broader.

| R IDs | Current evidence | Remaining gate |
|---|---|---|
| R01–R03 | Reported native commands/toolbars, 24 rendered icons, native preferences registration/save/load/profile integration | Final packaged install/walkthrough; runtime-specific claims |
| R05/R27–R29 | Reported 19-check native lifecycle: moves, undo/redo, two documents, rollback, deletion, reopening; database-only reconstruction report | Real project lifecycle and final committed receipt; whole-matrix coverage |
| R06/R07/R09/R39 | Typed native forms, portable saved drafts/request-response review, explicit local acceptance; stale/replay regressions | New form projection/export tests must turn green; approved forms and target backlinks must reconcile across database/CSV/drawing |
| R08 | Earlier hosted authentication superseded by the user in favor of portable local-attribution exchange | Do not reinstate hosting as a release gate; local reviewer names/checksums are not authentication |
| R10 | Native STEP/FCStd synthetic fixtures succeed; native IGES fixture fails | Isolate fixture/export/import cause; demonstrate valid IGES geometry and rollback behavior |
| R11 | Explicit metadata sidecar validation/manual mapping and native terminal fixture checks | Actual electro-enhanced manufacturer export, its encoding and retained pin positions/directions/IDs |
| R12 | Reported shared library publish/import, independent geometry/IDs, managed assets and reconstruction | Relevant real vendor asset and complete project relocation case |
| R15–R17 | Reported actual Cables WireFlex, Fasteners and native BillOfMaterials handoffs, edits/reopen/relocation | Final installed addon versions/receipts and all required machine cases |
| R18–R22 | Bounded sourced G2 CPU1214C plus four local SM types; governed21-role panel/accessory selector with unresolved facts explicit | Complete relevant sourced hardware inventory/compatibility, network/remote-I/O/HMI/thin-client/PSU/accessory demonstrations |
| R23–R26/R30 | Governed branch/conductor/SCCR/thermal/operating-case calculation APIs and regressions; native panel proposal commit/geometry fixture | Reviewed applicable rule data, actual machine inputs, manufacturer combinations and full engineering/user safety decisions |
| R32/R33/R39 | Shared physical BOM classification and schedule/export regressions; approved-form projection is being added | All required fields and form source/amendment/acceptance backlinks survive actual complete workflow |
| R34–R38 | Reported native TechDraw projections/reference dimensions and embedded schedules; printable authored ladder/safety/power paths | Synthetic geometry is not real fabrication acceptance. Verify actual-machine dimensions, symbols/topology, complete tables, revisions/overflow and user safety review |
| R40/R42 | Byte-matched older source archive and current clean-source packaging regression | Final green clean commit, rebuilt uniquely named Addon ZIP, install/manual walkthrough and all full-scope gates |

## Actionable roadmap

1. **Stabilize the current integration checkpoint.** Backend owner lands immutable form/review/acceptance projection and exports. Engineering owner finishes current catalog/capacity regressions. Rerun the complete suite with ResourceWarning as error. Record exact result; do not mix old counts with new bytes.
2. **Close the explicit native import failure.** Run valid IGES fixture import and determine whether fixture export or native importer is responsible; retain failure rollback checks. R10 remains partial until geometry exists.
3. **Validate real electro-enhanced assets.** Locate/access correct manufacturer variants, inspect their actual electrical metadata encoding and preserve what is present; use manual mapping for missing semantics. Keep synthetic fixture proof separate.
4. **Complete project engineering/catalog acceptance.** Expand verified catalog/compatibility data for the required panel, power, communications, remote I/O, HMI/thin clients, safety and accessories. Apply reviewed rule tables to actual load/safety cases; require explicit missing-input results rather than invented ratings.
5. **Reconcile real project outputs.** Exercise all full-scope acceptance cases, approved-form traceability, physical BOM, wire/terminal/I/O schedules, ladder, single-line, safety and framed fabrication drawings. Verify page overflow/revisions and actual dimensions; capture controls/QA/user safety dispositions.
6. **Publish a truthful development/release checkpoint.** Commit reviewed changes, build a new source Addon archive tied to the clean commit, verify installation and user walkthrough, and retain unsupported/untested compatibility limits. Full release completion requires all original required evidence, not only a larger passing test count.
