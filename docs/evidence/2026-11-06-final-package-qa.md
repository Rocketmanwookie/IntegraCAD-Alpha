# Independent package QA — 2026-11-06

Disposition: **changes required for full product acceptance; foundations and specific fixes verified.** Reviewed checkpoint `18e6ff6` plus concurrent working-tree changes. This is a point-in-time review, not a complete release assertion.

## Executed checks

- `python3 -W error::ResourceWarning -m unittest discover -s tests -q`: **93 tests passed in 4.214 seconds** after the shared physical-BOM classification landed.
- Focused BOM reconciliation: **1 test passed**. It compares physical instance IDs/quantities between drawing schedule rows and native BOM candidate selection.
- Reproduced the former stale portable-response defect independently: a locally rejected original request now raises `ValueError` when a delayed approved response is accepted, leaving **zero** domain objects.
- Reviewed portable tests for matching project identity, original-request digest linkage, malformed/nonfinite/oversize packets, explicit local confirmation, amended revisions, replay, and CAD undo survival. Packets use integrity digests, not digital signatures.
- `python3 -m pip wheel --no-deps --no-build-isolation --wheel-dir /tmp/ia-qa-wheel .` succeeded before the latest shared `parts.py` change. Wheel size 64848 bytes, SHA-256 `cac0f67bda3c7c7158f28b704c82e78381eb60a43e9e99bf71a2ceede7d7f022`. Contains portable exchange, optional HTML, FreeCAD collaboration client and icon. Root `InitGui.py` and `package.xml` are absent: this wheel is not a standalone FreeCAD Addon archive; source-checkout installation remains the documented path. Final packaging must be rebuilt after final changes.
- The optional intake JavaScript passed `node --check -` in the preceding verification. No browser was connected, so interactive browser behavior is unverified.

## Verified fixes and static flow review

1. **Portable stale review:** resolved in the checked source and temporary-database reproduction. `accept_response` now checks originating/current review state. The original submission is resolved or explicitly superseded, and the exchange journal survives CAD undo to prevent repeated application.
2. **BOM classification mismatch:** the original drawing blacklist incorrectly counted library prototypes and logical circuit/safety/form records. Both code paths now use `integracad.parts.bom_candidates`; focused and full suite pass. Actual generated native spreadsheet versus printed sheet remains coordinator GUI evidence.
3. **Portable UI contract:** `collaboration.py` uses public `list_requests`, typed form defaults, request import/export, local review/amendment, response preview and separate confirmation. Only approved accepted responses with object records are bound into CAD. A blank project can join the owner-supplied project UUID explicitly. Email draft generation creates an EML attachment locally and does not send it. The wizard still requires actual GUI walkthrough evidence.
4. **Truthful model sources:** managed imported CAD assets and per-part source fields are distinct from generic envelope geometry, which is labeled as an envelope. Terminal JSON is an explicit interchange contract; there is no verified native vendor STEP electrical-metadata extraction. The example Siemens catalog contains a limited source-tagged CPU seed, not a complete verified panel catalog. The example terminal metadata is labeled illustrative.

## Remaining product gaps / risks for completion

| Severity / rows | Finding and required closure |
|---|---|
| P1 — R06/R09 | The required portable UI does not yet expose Save draft/reopen/edit-resubmit before export. The optional server supports drafts, but does not fulfill the portable path after the hosted requirement was removed. Complete or explicitly verify the intended local saved-form flow. |
| P1 — R10/R12/R39 | `commands.open_project` reconstructs records with `bind`, which does not reload `asset_path` geometry. Reopening the FCStd can retain shapes, but opening the database in a new document appears to yield empty/envelope library/device containers. Verify with a managed imported model and restore actual assets where this command promises project reconstruction. Global parts-library behavior is also not evident in the current project-local `store().list('CI_LibraryPart')` path. |
| P1 — R19/R21/R22 | The bundled example catalog has one CPU seed. Constrained CPU/module selection is implemented and tested against supplied catalogs, but a current reviewed complete catalog and automated PSU/remote-I/O/HMI/thin-client/communications/accessory selection are not established by that seed. |
| P1 — R25/R26 | Source-governed sizing/protection/thermal/SCCR arithmetic exists, but choosing NFPA79/optional UL508A edition metadata does not populate authoritative project rules. Required wire colors/sizes and safety review must be demonstrated using actual reviewed source rules and machine inputs. No code/safety certification is established. |
| P1 — R34/R35/R38 | TechDraw source inspection shows real leaf-shape projections and embedded schedules. Explicit fabrication dimension objects, full safety drawing coverage and all acceptance scenarios still require evidence. The current projection source collector appears to include library prototypes as well as placed instances; filter/verify so prototypes do not contaminate physical assembly views. |
| P2 — R11 | A verified downloaded electro-enhanced Siemens asset with actual terminal metadata remains absent. The manual mapping/JSON contract must not be described as native extraction until a real export is inspected. |
| P2 — R40/R42 | Complete new-user install/workflow instructions, actual dependency/version evidence, user safety review, and the full 42-row matrix remain delivery gates. Earlier runtime compatibility is unverified; tests on the installed runtime do not establish FreeCAD0.21/1.0 support. |

These are not permission to cut the user's full feature scope. They describe work/evidence still needed. The coordinator is running a separate actual-FreeCAD/TechDraw macro; incorporate those results after inspection rather than inferring them here.
