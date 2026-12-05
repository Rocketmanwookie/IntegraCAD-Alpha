# Connect the hardware workflow to the Configurator

Status: approved by the user instruction “make changes”; implemented with Python workflow regression coverage. Native FreeCAD acceptance remains pending.

## Intent

The hardware browser's Configure from I/O action currently invokes
`engineering.configure_hardware`, bypassing the broader Configurator. Route that
workflow through `configurator.run_s7_1200_configurator` so designers see Actual
I/O, Controlled Loads, separate power budgets, panel subsystem coverage, and
standards findings together before deciding whether to place PLC hardware.

## Approaches

Recommended: reuse the existing Configurator interface directly. Its implementation
already coordinates the in-process calculations and guardrails; the FreeCAD
caller supplies records and catalog data, displays the result, and handles placement.

Alternatives: duplicating orchestration in the GUI would reduce locality; a new
pass-through module would add interface cost without hiding additional complexity.
The recommendation was approved by the user instruction “make changes”.

## Proposed behavior

- Keep the current hardware-browser entry point and manual catalog browsing.
- Pass one snapshot of project records and the loaded catalog to the Configurator.
  Preserve project spare settings and the Configurator's minimum 20% spare rule.
- Display the complete Configurator result, including unresolved findings and
  project design constraints, before offering any placement action.
- If the overall result is blocked, or no PLC station is selected, return after
  displaying the result. Do not request a rail or mutate CAD/database state.
  This conservative placement policy was included in the approved design.
- Otherwise offer proposal-only or explicit placement. Read selected CPU/modules
  and selection basis from the nested `plc_station` result.
- Preserve sourced library matching, exact available geometry, geometry-free
  fallback records, DIN Rail Ownership, station identities, review state, and the
  existing reversible CAD/database transaction.
- Keep proposed I/O from Controlled Loads visible for review; do not create Actual
  I/O records automatically. Missing panel roles remain findings with the status
  semantics currently defined by the Configurator.

## Module interface and seam

The Configurator remains an in-process module accepting records, a catalog, and
configuration, and returning a proposal. It owns calculation and guardrail
orchestration. No new adapter is justified for these pure computations.

The FreeCAD caller owns user interaction and CAD mutation. It must check the
overall proposal status before using `plc_station.selected`; a selected station
alone does not mean the full proposal is ready for placement.

Do not infer a generation restriction from the bundled catalog. Retain the
Configurator's generation segregation behavior and expose any discovered gaps
as separate work rather than silently expanding this integration change.

## Scope and limits

This change connects existing behavior. It does not expand manufacturer data,
invent ratings, change engineering rules, place branch-protection or panel
accessory proposals automatically, or redesign calculation persistence. Passing
software checks continues to mean a proposal for qualified engineer review.

## Verification

Test through the callable workflow using controlled user-interaction and FreeCAD
stand-ins: the full proposal reaches the display; a blocked proposal with a
selected station cannot reach placement; cancellation causes no mutation; an
unblocked selected station preserves CPU/module identities and review metadata.
Exercise a real Configurator blocker through this workflow so tests detect a
future return to the lower-level selector.

Run relevant Configurator and hardware tests, then the documented Python suite.
Update the toolbar workflow documentation. Native FreeCAD acceptance must check
the result display, cancel, blocked placement, and successful transaction behavior;
report explicitly if that runtime verification cannot be performed.
