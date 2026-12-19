# Focused source-package and import audit — 2026-11-06

Inspected clean branch `develop`, HEAD `0092efab64fe5d5770bce33b0a4252cbe05d587f`, then made the bounded packaging fix below. This report does not grant complete-product acceptance. No original checkout, live service, user project or external repository was modified.

## Package provenance: verified artifact and fixed workflow

Independently opened `IntegraCAD-Alpha-0092efa-development.zip` and compared **all 107 tracked source entries** against `git show 0092efa:<path>`. There were **zero mismatches**. Its BUILD_INFO commit matches that HEAD. ZIP SHA256: `7584863fb4932113dfa1b3f3726d389f3bf451f3f5d3f160e817d0c30e1538f5`.

Found and fixed a workflow bug: the packager wrote HEAD into BUILD_INFO but read arbitrary current working-tree bytes. Dirty/staged changes could therefore be mislabeled as committed source, and untracked modules silently omitted. `scripts/package_workbench.py` now refuses modified, staged or untracked nonignored content before creating an archive. Normal Git-ignored build artifacts remain excluded. The isolated regression creates a temporary Git fixture; two negative tests failed against the old script and pass after the fix.

Executed:

- `python3 -W error::ResourceWarning -m unittest discover -s tests -p test_packaging.py -v`: **3 tests passed in 0.309 seconds**.
- `python3 -W error::ResourceWarning -m unittest discover -s tests -q`: **137 tests passed in 4.517 seconds**.

The existing0092efa ZIP remains accurate for its recorded old commit. It cannot include this subsequent fix/tests/docs until they are committed and a newly named source archive is built. No existing deliverable was overwritten.

## Python source distribution: unsupported developer artifact

A local setuptools sdist build succeeds and includes the current domain/library/panel selection modules, but it omits root InitGui.py, package.xml, installation/packaging scripts, QUICK_START and the example catalog. It includes test_packaging.py, which references the omitted packaging script; the sdist's bundled tests are therefore not a self-contained test distribution. It must remain an explicitly unsupported developer artifact, not a FreeCAD Addon or complete source-delivery archive. The coordinator chose not to broaden packaging scope during this audit. The source Addon ZIP is the intended distributable.

Setuptools also reports a deprecation warning for the TOML table license form. The MIT license is present; migrating to SPDX string syntax requires coordinating the setuptools minimum and is a future maintenance task, not evidence of changed license rights.

## Native CAD format acceptance: IGES is still failing

Committed `docs/evidence/integracad_import_formats.json` reports:

| Fixture format | Objects | Volume | Result |
|---|---:|---:|---|
| STEP | 1 | 6000 | Fixture geometry imported |
| IGES | 0 | 0 | **Failed / unclosed** |
| FCStd | 1 | 6000 | Fixture geometry imported |

The report has `ok=false`. A file filter listing IGES or a library signature-validation test does not close native import acceptance. R10 remains partial until a valid native IGES sample creates expected geometry and failure handling is checked. These are synthetic fixture results, not manufacturer-model validation. The record does not yet isolate whether export fixture generation, importer choice or import behavior caused the zero-object result.

## Metadata and acceptance traceability

package.xml parses under the FreeCAD metadata namespace, declares0.1.0/IntegraCADWorkbench/develop, references an existing root icon, and includes dependency names. This audit checked those structural fields; it did not independently run Addon Manager installation or establish every supported FreeCAD version.

| Requirement | Existing evidence | Still needed |
|---|---|---|
| R10 STEP/IGES/FCStd | Native format report above; STEP/FCStd fixture success | Correct/verify IGES and retain failure rollback evidence |
| R11 electro-enhanced terminals | Manual mapping/explicit JSON metadata contracts and native fixture reports | Actual manufacturer's electro-enhanced export and retained terminal semantics |
| R12 project/global library | Global-library native22checks/14forms and unit regression evidence | Relevant real vendor asset plus whole-project acceptance |
| R19/R21/R22 hardware/system selection | Current G2 CPU+fourSM catalog; generic source-governed21-role panel selector | Full reviewed project inventory/policies; actual network/HMI/accessory scenarios |
| R34/R35 drawings | Native projections/reference dimensions and embedded fixture tables | Full real-machine fabrication/tolerance/revision reconciliation |
| R40 install/distribution | Working source Addon ZIP byte-for-byte against0092efa; QUICK_START exists | New checkpoint archive after this fix and install/walkthrough validation; unsupported sdist must not be offered as complete |
| R42 complete release | Full matrix and open-scope status retained | All original required feature evidence, engineering/user reviews and remaining findings |

The matrix is a requirement checklist; its existing owner/evidence-type column alone is not a per-row execution receipt. Preserve explicit results/artifact/runtime/reviewer links when closing each row. Current algorithms and metadata are not a substitute for reviewed normative wire/sizing/safety rule data.
