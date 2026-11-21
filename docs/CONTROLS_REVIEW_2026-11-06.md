# Controls engineering review — 2026-11-06

Disposition: the bounded calculation/data-integrity defects below are corrected
and regression-tested. Full engineering acceptance remains open. Passing tests
are software evidence, not project engineering approval or safety validation.

## Evidence inspected

Reviewed current domain engineering/export functions, the source-backed panel
configurator contract, the shipped five-product G2 catalog, native calculation
and result-dialog commands, preferences, requirements matrix and copied GUI,
preferences, drawing and lifecycle evidence. Existing native evidence uses
synthetic geometry and supplied terminal metadata; it does not establish a
manufacturer electro-enhanced terminal model or real-machine acceptance.

Reproduced each defect before editing with small non-normative fixture inputs.
After the bounded fixes, independently ran:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -p test_engineering.py -v
Ran 27 tests — OK
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -p test_catalog.py -v
Ran 4 tests — OK
PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -q
Ran 142 tests in 4.769s — OK
```

This snapshot reflects the shared working tree at review time. Native FreeCAD
acceptance was not rerun by the controls reviewer during this bounded change.

## Corrected findings

| Priority | Reproduced behavior | Correction and regression evidence |
|---|---|---|
| P1 | A calculated 25 A protective rating could select a fixed 100 A catalog device because its frame/rating exceeded the requested value. The result displayed 25 A beside that article despite no adjustable-trip evidence. | A fixed protective rating must equal the proposed rating. Adjustable protection requires `protection_type=adjustable`, a locatable `trip_source`, and either enumerated `trip_settings_a` or `trip_range_a` explicitly identified as continuous. The frame must still support the setting. Regression tests cover fixed mismatch, exact fixed match, sourced discrete/continuous adjustment, missing source and unsupported setting. |
| P2 | `capacity_derating=2` doubled calculated allowable panel heat. | Capacity derating is restricted to a fraction greater than zero and at most one. Enhancement requires a separately defined sourced model. Regression covers two, zero and unity without importing a code constant. |
| P2 | Expansion selection compared current on a module's explicitly declared 24 V rail with a CPU's 5 V budget. | Expansion now requires `expansion_power_rail_v` on the CPU and matching `power_rail_v` on each eligible module. Missing/mismatched evidence remains unresolved. Regression covers mismatched, missing and matching rails. Onboard-only channel proposals do not invent an expansion budget. |

These changes do not establish protective-device suitability, coordination,
interrupting capacity, conductor adequacy, machine safety or commissioning
approval. Exact catalog sets and all rule preconditions still need project review.

## Siemens G2 source check

The shipped example remains deliberately limited to one CPU 1214C and four local
SM types. The reviewer opened the primary Siemens V20 manual collection,
publication 12/2024, CPU 1214C General table on 2026-11-06. It identifies the
expansion allowance as 1600 mA at 5 V DC. That voltage is now an explicit catalog
field, preserving the existing source locator. It is distinct from 24 V sensor
or field-load supply capacity.

[Siemens CPU 1214C general specifications and features](https://docs.tia.siemens.cloud/r/simatic_s7_1200_g2_manual_collection_enus_20/technical-specifications/cpu-1214c/general-specifications-and-features?contentId=QQwhCsPNNHLgFJGmgvYSiA)

The G2 regression still satisfies the example's per-interface spare channel,
SM-only slot and matching expansion-bus current constraints. It does not close
external PSU, field output currents, per-common limits, communication topology,
firmware, remote I/O, HMI, safety selection or actual terminal/CAD evidence. No
classic/G2 compatibility or complete manufacturer catalog is inferred.

## Open actionable engineering gates

1. **P1 — R23/R25/R26: qualify the actual project rules and machine.** The
   NFPA 79:2024 baseline and optional UL 508A edition/revision labels identify
   documents; they do not supply applicable sizing tables or establish this
   project's jurisdiction, boundaries or manufacturer combinations. Load,
   branch, conductor, SCCR and thermal functions need reviewed facts and sourced
   rules. Close with a real project input package, applicable source/locator,
   joint motor/protection consultation where relevant, and recorded user/controls
   dispositions. Historical owner-supplied examples remain examples.
2. **P2 — R33/R39: persist calculation evidence into the project/export.**
   `commands.calculations()` currently displays results in `show_result()`.
   The result dialog has only Close; this path does not persist the chosen rule
   snapshot, calculation output or review disposition. `export_package()`
   recomputes load/wire/safety/layout summaries but does not include the displayed
   branch, operating-case, conductor, SCCR or thermal calculation results.
   Add versioned calculation records with input identity/revision, rule source,
   output and reviewer disposition, then export them. Verify save/reopen and
   that a changed input marks its old calculation stale.
3. **P2 — R26/R38: close the user safety review with a traceable machine case.**
   `safety_summary()` correctly refuses a certification claim even when a
   record says approved. That test validates the boundary, not a real safety
   design. Supply the machine risk/safety-function requirements, reviewed
   devices and shutdown paths, reset/restart behavior, relevant response-time
   evidence and the user's review record. Reconcile the safety sheet, graph and
   source revision. Do not infer an achieved PL/category from the illustrative
   dual-channel template.
4. **P2 — SCCR project evidence: retain rating conditions.** The supported
   minimum-rating graph is a narrow caller-approved method. The present graph
   fields record kA and source but do not enforce rated-voltage applicability or
   interrupting-rating conditions. Before engineering release, record the
   actual source voltage, component/combination voltage limits and all method
   preconditions. An approved-method flag must not substitute for that evidence.

## Accepted boundaries

No new normative electrical factor, wire color, conductor table or protection
multiplier was introduced by this review. IEC naming remains separate from US
panel/conductor sizing. Local reviewer attribution is not authenticated email
identity. The source register's restricted and mislabeled documents were not
copied or promoted to governing authority. Full-scope completion is not asserted.
