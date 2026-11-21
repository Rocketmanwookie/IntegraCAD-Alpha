# Current native / global-library / portable QA — 2026-11-06

This supersedes the fixed-path findings in the earlier package QA snapshot. Disposition: **specific repaired workflows verified; full product release acceptance remains open**. Inspected commit `18e6ff6` plus ongoing working-tree changes. No complete-scope signoff is implied.

## Independent execution and inspection

- Independently ran `python3 -W error::ResourceWarning -m unittest discover -s tests -q`: **112 tests passed in 4.538 seconds**. This includes the global library, portable package, BOM reconciliation and optional service surfaces in that source snapshot.
- Independently checked the former stale portable approval reproduction: a locally rejected original now refuses a delayed approved response and leaves zero domain objects.
- Independently read the coordinator's actual FreeCAD report JSON files copied alongside this report. Their tests were executed by the coordinator/builders, not independently rerun by this reviewer.
- Independently rendered `/tmp/integracad-test-othx8rps/drawings/panel-001.pdf` with Poppler and viewed the result: front, side and top projections, editable reference dimensions, frame/title block and embedded BOM/schedule headings are visible. Retained `native-techdraw-reference.png` is this rendered fixture. The geometry is **synthetic test shapes, not manufacturer-accurate PLC geometry**.
- The earlier wheel build succeeded, but additional source files changed afterward. Final wheel/archive packaging must be refreshed at the delivery checkpoint. A source checkout with root InitGui/package metadata is the workbench installation surface; the Python wheel alone is not a standalone Addon archive.

## Repaired paths with evidence

| Path | Actual evidence and limits |
|---|---|
| Global CAD library | `integracad_gui_global_library.json`: 22 true checks, 14 native Qt forms exercised, `ok=true`. Shared publish/import preserves actual STEP fixture geometry, independent IDs, project-managed assets, idempotence, terminal positions and rail daughter placement. Library module tests cover copied STEP/IGES/FCStd signatures, path/symlink/non-CAD rejection, missing/modified assets and relocation. Fixture format tests are not proof of arbitrary manufacturer-file compatibility. |
| Database-only reopening | `integracad_gui_database_reopen.json`: reconstructed geometry, IDs, terminal count/world positions and store association all true. Current Open Project calls the asset restoration helper, replacing the earlier empty-container reconstruction path. |
| CAD/database lifecycle | `integracad_lifecycle_extended.json`: 19 true lifecycle checks plus `ok=true`, including native move, undo/redo, two documents, unbound domain records, rollback, cross-document rejection, descendant delete/link cleanup/undo and reopen. |
| Actual external add-ons | `integracad_addons_portable.json`: Cables WireFlex with three points/two shape edges and 0.18m; native point/edge/placement/terminal-move updates, waypoint preservation, undo/redo and reopen booleans true. Actual Fasteners proxy has nonzero volume and identity/parent. Native BillOfMaterials spreadsheet and expected identity headers are reported. This validates those installed API paths, not every hardware standard or add-on release. |
| Portable project bundle | Same add-on report records reopened actual FCStd and preserved route after bundle relocation. Unit tests cover no overwrite, unsafe ZIP members/symlinks/duplicate entries/size/hash guards, assets, audits and exchange history. |
| Saved portable requests | Current collaboration UI exposes Save request draft and Edit saved draft/export, plus request/review/response and project-bundle export/import. Static review confirms typed form defaults, explicit local acceptance, public queue APIs and no email sending. Local names are attribution; SHA256 is integrity checking, not authentication. The old missing-draft UI finding is no longer accurate. |
| Physical BOM | Native and drawing rows share `integracad.parts.bom_candidates`, with regression comparison of physical IDs/quantities. Library prototypes and logical records are excluded. Actual fixture spreadsheet output is separately reported by the native add-on macro. |
| Native drawing content | Current source excludes prototype ancestry and infinite datum shapes, waits for projection edges, adds native reference dimensions and emits paginated embedded schedule text. The independently rendered fixture demonstrates projected geometry and reference dimensions. This is not full fabrication release of an actual machine. |

## Remaining scope and evidence gates

1. **Real electro-enhanced vendor assets:** no downloaded Siemens electro-enhanced asset/export with actual electrical terminal metadata has been verified. The JSON sidecar contract/manual mapping and synthetic STEP fixture must not be called native vendor metadata extraction.
2. **Complete hardware design:** the bundled G2 example now contains CPU1214C plus four source-tagged local SM types (DI16, DO16, AI8, AO8), with a bounded SM-only slot/5V expansion-current calculation. Four catalog regressions pass in the 112-test suite. It does not establish every PSU, remote I/O, communication interface, HMI/thin client, annunciation and mounting accessory requested in the full brief. Each selected article and combination still needs applicable source/compatibility data.
3. **Source-backed electrical rules:** NFPA79:2024 and optional UL508A edition metadata select a profile; they do not populate authoritative wire tables or prove source applicability. Source-governed conductor, load, protection, thermal and SCCR calculations need reviewed actual tables/manufacturer combinations and project conditions. Missing facts must remain unresolved, rather than becoming invented ratings.
4. **Safety and fabrication:** actual project hazard/safe-state/reset/braking/shutdown design, user/controls review, and complete fabrication dimensions/drawings remain machine-specific acceptance. The visible fixture reference dimensions and recorded safety graph do not certify an actual machine.
5. **Full acceptance coverage:** conveyor plus mixed analog/networked I/O, all load types, servo/braking, safety curtain, all drawing/report families, overflow/revision reconciliation and user review must be exercised against the full matrix. Current tests/native fixture reports close their specific cases, not every row.
6. **Handoff/compatibility:** final committed artifacts, refreshed packaging and verified new-user install/walkthrough are still required. FreeCAD 0.21/1.0 compatibility cannot be inferred from 1.1.4 acceptance. Hosted internet operation is superseded and is not a delivery gate.

## Evidence hashes

- `integracad_gui_global_library.json`: `61733fc51265d42caa93edacc0b7f979156545540ff7e1ec766abae09b77873c`
- `integracad_gui_database_reopen.json`: `faac41fdd97ae151cfcc5ccd89a0bab1bd988a72e66e4ed5a1693afa8379684c`
- `integracad_lifecycle_extended.json`: `b7df7314dc20294d4d3515fdcb54e4f2e52d89e633cd575590c1733dccdf4fc7`
- `integracad_addons_portable.json`: `540efebbd6142fcb19334f53b732d36a9cd763e28dbceb76c04dbc2ad1c88075`
- `integracad_drawings.json`: `22c26c05a964ee1f214a41beb1a2fb2e59f1f9a176191cf0c9f027de87f01c21`

## Limited current G2 catalog update

Inspected the landed catalog and independently reran the full suite: **112 tests passed in 4.538 seconds**. The example selects a CPU1214C plus four local signal-module types for a stated interface profile. It records official source locators, module-current limits and explicit exclusions. It contains manufacturer dimensional envelopes, not actual electro-enhanced CAD or terminal coordinates. No complete external24V supply/field-current budget, communications/remote-I/O/HMI/thin-client/safety/accessory configuration is implied.
