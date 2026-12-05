# Configurator Workflow Implementation Plan

**Goal:** Connect hardware configuration to the full Configurator and prevent blocked placement.
**Architecture:** Reuse the existing pure Configurator; keep interaction and reversible placement in commands.py.
**Tech Stack:** Python standard library, FreeCAD/Qt.
**Spec:** ../specs/2026-12-05-configurator-workflow-design.md (approved by user instruction “make changes”).

## Task: Integrate and verify the workflow

- [x] Add workflow regression using real Configurator input: Category 3 blocker with a selected PLC must display full findings without placement.
- [x] Run that test red, then replace the lower-level call, check overall status, and read nested station selection/basis from one record snapshot.
- [x] Cover missing selection, proposal-only, dialog/rail cancellation, successful CPU/module placement and library matching through the callable workflow.
- [x] Update toolbar documentation and design status.
- [x] Run focused tests, full Python suite, and review the diff for metadata and transaction preservation.

Native FreeCAD checks remain separate from Python stand-in coverage. No new dependencies or engineering rules. Review generation handling, source metadata, nested result shape, cancel behavior, and DIN Rail Ownership.

## Verification result

Nine Configurator/workflow tests passed. Full suite: 252 tests, one failure and one skip. The TechDraw overflow failure also reproduces from an isolated archive of unchanged HEAD. SME/spec and standards reviews found no actionable issues. Native FreeCAD verification was not performed.

## User policy correction

Blocked proposals with a selected station may be placed. Warn that the configuration does not meet specifications and list findings before rail selection or mutation. Retain review state and unresolved status. Regression now verifies warning-before-placement and proposal-only behavior.
