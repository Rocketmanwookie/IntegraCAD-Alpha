# Requirements and acceptance evidence

Status at creation: **not yet executed** for every row. A row closes only when its evidence includes actual command/output or a manual GUI record, the relevant version, and reviewer disposition. This is the full product scope; incomplete rows are not silently deferred.

**Workflow sequencing update 2026-11-07:** Project Intake/Information Discovery → Signal/I-O → Hardware → Terminal Definition per selected hardware → CAD Import with matching datasheets → Panel Layout → Wiring and length estimates → Circuit/ladder → Safety → Drawings/Export Project. Safety review may overlap applicable design work but must be complete before final safety sheets; draft exports retain explicit unresolved states. Historical R01–R42 rows remain intact; R43/R44 add the requested interactive selector and terminal-placement acceptance.

**Scope update 2026-11-06:** Hosted internet authentication is superseded by user-approved portable email/file exchange. Optional service checks are secondary evidence, not deployment gates. NFPA 79:2024 baseline and optional UL 508A edition 3 / revision 2025-06-26 are coordinator-identified profiles; project applicability and source-backed rules still require review.

Evidence types: **D** domain automated test, **G** actual FreeCAD GUI, **S** optional service integration/security test, **P** portable exchange test, **E** engineering/source review, **A** asset/dependency inspection. Record automated and manual results separately.

| ID | Requirement | Required acceptance / negative case | Evidence / owner |
|---|---|---|---|
| R01 | Installable renamed workbench and metadata | Clean FreeCAD install loads IntegraCAD Alpha, registers commands once, unload/reload works; no ControlIntegrator/CtrlInt product branding remains | G; FreeCAD Guy |
| R02 | Ten-stage main toolbar | All ten specified workflow buttons visible in sequence and invoke functioning task UI; inactive/no-document state explains action required | G; GUI Expert |
| R03 | SVG logo, tooltips, About, preferences | Workbench selector/About display logo; readable command help; wire/standard/spare preferences persist | G; GUI Expert |
| R04 | Project and infeed | Create/save/reopen amps, voltage, phase, delta/wye, distance/conduit; reject invalid units/ranges without corrupting saved state | D/G; Python Guy, Backend Guy |
| R05 | Database identity and project persistence | Every entity/reference retains stable ID through reopen; dangling foreign keys rejected; failed transaction does not partly modify model | D/G; Schema Guy, Backend Guy |
| R06 | Guided sales/PM path | Complete dropdown workflow, save draft, reopen and submit; invalid required fields identified | D/G/S; GUI Expert |
| R07 | Direct designer path | Designer creates/edits all supported record families and manages library/database through bounded validated UI | G; GUI Expert |
| R08 | Portable cross-computer submission and response | Export request, review on another client and import response; record local reviewer attribution without claiming authenticated email identity; wrong project, stale version and duplicate response rejected | P/G; Backend Guy, Web Interface Guy |
| R09 | Approve/edit/reject and audit | Review edits are attributable; reject does not silently commit; approved revision reproducibly updates live project; stale approval/conflict detected | D/S/G; Backend Guy, Web Interface Guy |
| R10 | STEP/IGES/FCStd import | Import one verified sample of each; invalid file/import failure leaves project intact; imported originals retain source attribution | A/G; CAD Asset Importer |
| R11 | Electro-enhanced metadata and manual mapping | Verified sample preserves available terminal position/orientation/ID; red-marker screenshot alone never creates metadata claims; missing semantics invoke manual confirmation | A/D/G; CAD Asset Scout/Importer |
| R12 | Project/global parts library | Store model/manufacturer/pins; retrieve and place another instance; same part may have distinct device IDs; missing asset gives repair action | D/G; CAD Asset Importer |
| R13 | Full signal properties | Round-trip 1/2/3-wire, sink/source, digital/analog, input/output, function and PLC label; invalid combinations identified | D/G/E; Python Guy |
| R14 | Endpoint graph and trace | Trace machine terminal through wire, cable cores/strip to device pin; include safety; cycles terminate; missing/duplicate endpoint is reported | D/G/E; Python Guy |
| R15 | Cables integration | Actual installed Cables creates editable path/routed object linked to electrical record; unavailable/incompatible addon cannot be reported as successful routing | A/G; Integration Scout, FreeCAD Guy |
| R16 | Fasteners integration | Actual Fasteners-created hardware belongs to intended assembly, retains identity/quantity; missing dependency is explicit | A/G; Panel Builder |
| R17 | Existing BOM integration | Selected existing BOM tool consumes actual panel/field identities and quantities; output reconciles with source; unavailable tool is not silently simulated | A/G/E; Backend Guy |
| R18 | S7 I/O + 20% spare | Per-class counts and documented rounding verified, including zero and boundary counts; user-changed spare applied consistently | D/E; Siemens S7-1200 SME |
| R19 | Siemens hardware constraints | CPU/module/PSU selection respects family, compatibility, electrical type, capacity and power limits; unsatisfiable demand explained | D/E; Python Guy, Siemens SME |
| R20 | Catalog truthfulness/current models | Product identifiers and ratings have source dates/locators; classic and G2 never mixed as compatible without evidence; historical 2011/2017 inputs remain distinguishable | A/E; Vendor Catalog SME |
| R21 | Network/HMI/thin-client configuration | Local/networked I/O, communications, HMI/thin clients and mounting accessories have justified compatible selection; PROFINET/PROFIBUS/CANbus needs validated device support | D/G/E; Controls Engineer Guy |
| R22 | Post-PLC panel accessories | Propose ducts, strips, light stack/horn, buttons/indicators, enclosure, interlocked disconnect, terminal breakers, backboard and communication devices with quantities and selection inputs | D/G/E; Panel Builder |
| R23 | Motors/VFD/servo/braking | Inputs and outputs cover direct motor, VFD and servo with/without brake; protection, contactor/fuse/controller choices have traceable calculations; missing FLA/rating is not guessed | D/G/E; Motor Sizing + Circuit Protection SMEs |
| R24 | Other circuits and sensors | Functional dropdown/record workflows for heaters, relays, conveyors, pumps/hydraulics, limit/proximity/photoelectric/predictive sensors; output I/O/loads reconcile | D/G/E; Controls Engineer Guy |
| R25 | Wire rules and naming | Software fills color/size under selected standards profile; engineer review recorded; US rules and IEC naming kept distinct; rule conflict/unknown input surfaced | D/G/E; Conductor/NFPA/IEC SMEs |
| R26 | Safety circuit definition | E-stop, curtain, gate/interlock and relay circuits show independent shutdown path and dependencies; review state and user review captured; no unjustified PL/category claim | D/G/E; Controls Engineer Guy |
| R27 | Required native object families | Project, terminal, signal, wire/cable, strip, device, motor/circuit, safety circuit/device, panel, Siemens station, submission and library part are persistent native objects with usable ViewProviders | G; FreeCAD Guy |
| R28 | DIN ownership/relative placement | Panel → specific rail → clipped component; rail move carries children; remount/reparent preserves IDs/links; save/reopen and undo preserve relationships; non-DIN parts stay on correct mount | D/G; Panel Builder |
| R29 | Parent deletion/transactions | Confirm documented deletion behavior for rail/panel with children and external electrical links; undo restores consistent geometry and references; no duplicate ownership | D/G; Backend Guy, FreeCAD Guy |
| R30 | Complete enclosure/panel layout | Parameterize backboard, rails, ducts, strips, PLC, PSU, breakers/disconnect, HMI, relays/contactors, safety, annunciation and fasteners; enclosure sizing uses recorded inputs/clearances | D/G/E; Panel Builder |
| R31 | Dock/task/import UI | Dockable I/O manager synchronizes selection/edit; task panels validate and cancel cleanly; importer clearly explains formats and terminal requirements | G; GUI Expert |
| R32 | I/O/wire/terminal schedules | All project entries exported without omissions/duplicates; PLC labels, colors and sizes present; connection endpoints reconcile | D/G/E; Backend Guy |
| R33 | BOM/hardware/infeed/circuit summaries | Full panel BOM, configured hardware, infeed and circuit/safety summaries reconcile with project and existing BOM output | D/G/E; Backend Guy |
| R34 | Framed drawings + embedded tables | Drawing sheets frame actual geometry and contain embedded schedules/BOM; correct title/revision units; model edits update drawings; overflowing tables handled | G/E; FreeCAD Guy |
| R35 | 3D model and fabrication drawings | Open supplied result, measure key dimensions, verify rail/mount relationship and drawing projections/dimensions against model | G/E; Panel Builder |
| R36 | Printable ladder | Every relevant PLC I/O has correctly labeled ladder documentation on printable sheets; drawings are not claimed TIA-importable program logic | D/G/E; Controls Engineer Guy |
| R37 | Single-line power distribution | Infeed→branches→loads identifiable with wire/protection references and checked arithmetic; missing/unreviewed rating visible | D/G/E; Controls Engineer Guy |
| R38 | Independent safety drawings | Safety devices/shutdown paths/references match graph and review state; project reviewer can trace from sheet to source record | G/E; Controls Engineer Guy |
| R39 | Traceability/forms/database deliverables | Full terminal-to-pin report and approved form revision/audit delivered with project data; relocated project retains usable references | D/G/S; Backend Guy |
| R40 | Documentation and compatibility | New-user install/quick-start and end-to-end walkthrough work on tested runtime; older versions claimed only with evidence; dependencies and portable exchange documented; optional hosted setup not required | G/S; README Guy, Manual Guy |
| R41 | Security and recovery | Parameterized data access; no repository secrets; corrupt/untrusted input, connection loss, duplicate submit and backup/restore tests; production password/session defaults not insecure | D/S/E; QA Guy |
| R42 | Complete delivery and license | MIT project license present; third-party rights retained; every required feature row has evidence or remains openly incomplete; independent release findings addressed | E; Tony CAD, QA Guy |
| R43 | Dynamic hardware category → product selector (extends R19/R20/R31) | **Mostly verified native fixture path; independent focused/unit review and broader limitations remain open.** Choose a category and verify that the product list cascades to that category; filter/search updates only matching products; selected item's manufacturer/article, source and attributes remain visible and correspond to the actual selected record. Category/filter changes invalidate stale selections; empty/unsupported categories and cancellation do not place a wrong/default product. Selected placement uses the correct typed group and selected owning rail/backplate/panel, preserves source/product identity, and distinguishes missing geometry from a verified asset. Test the actual dialog and selected-record handoff, not only a pure filter. | D/G/A; GUI Expert, Siemens/Vendor Catalog SMEs, Panel Builder |
| R44 | Dedicated Place Terminal selected-component mapping (extends R11/R27/R31) | **Bounded native fixture paths verified; broader invalid-owner, cancellation, real-model and manufacturer-metadata cases remain open.** Verify a separately registered Place Terminal command/icon/label. Resolve the intended component from CAD selection or explicitly select its owner; use available electrical metadata or manual position/direction entry otherwise. Convert picked world coordinates to component-local coordinates, preserve metadata identifiers/directions, reject duplicate new pins on one component and reject ambiguous/invalid owners or nonfinite coordinates. Explicit remapping of an existing pin preserves its record ID and electrical links rather than duplicating it. Verify stable owner/identity/position through component/rail moves, undo/redo and save/reopen. No arbitrary unlabeled geometry recognition or fabricated vendor pin metadata is implied. | D/G/A; GUI Expert, FreeCAD Guy, CAD Asset Importer |

## Acceptance projects

1. **Conveyor baseline:** motor/VFD, two 3-wire proximity sensors, start/stop, E-stop, guard interlock, S7-1200, 24 VDC I/O, single panel. End-to-end intake→signals/I-O→hardware→per-hardware terminals→matching CAD/datasheets→panel→wiring→circuit/ladder→safety→drawings and save/reopen.
2. **Mixed signals and distributed control:** analog input/output, digital sink/source variants, cable cores/terminal strips, networked I/O, supported network interfaces, HMI/thin client, power budgeting and spare-capacity boundary cases.
3. **Loads and safety:** servo with and without braking, heater, pump/hydraulic actuator, predictive/photoelectric/limit sensors, curtain and independently traced shutdown. Include insufficient-data and incompatible-hardware results.
4. **Collaboration:** portable requests/responses between separate clients, draft/reject/approve/revise, wrong project and stale/replay rejection, local reviewer attribution and backup/restore. Optional account/tenant security remains independently tested.
5. **CAD lifecycle:** three import formats, electro metadata/manual fallback, global library reuse, DIN rail move/remount/delete/undo, model reopen and portable project repair.
6. **Documentation reconciliation:** all required sheet/report families with embedded schedules/BOM, model revisions and table overflow; verify source-to-output consistency.

## Evidence record format

For each R-ID record: tested commit; test name/command; runtime/addon versions; result; path to captured evidence; reviewer; engineering source/edition/locator if applicable; unresolved findings. Engineering approval and user safety review are separate fields from automated PASS.


## Optional service evidence — 2026-11-06

Web Interface Guy exercised real SQLite accounts/sessions, independent account/IP throttles, concurrent failure counts, organization boundaries, private drafts, author/designer edit constraints, submit/reject/resubmit, locked approved records, concurrent version conflicts, audit history, trusted proxy addresses and SQLite backup. The approved-import fields are preserved. This is optional-service automated evidence; it does not close R08 portable exchange or establish public deployment/browser acceptance. Test commands and exact totals are in STATUS.md.


## Hardware browser / Place Terminal native evidence — 2026-11-06

[Copied FreeCAD hardware/terminal report](evidence/integracad_hardware_terminal.json), executed by GUI engineering in FreeCAD 1.1.4 and inspected by PM: **22 checks true, seven actual Qt forms, ok=true**. R43 evidence covers category cascade, search filtering, CPU/item selection, visible catalog source and actual library-geometry placement. R44 evidence covers command/icon registration, metadata/manual picked-point mapping, identity/wiring-preserving remap, duplicate rejection, undo/redo and reopen.

This verifies those bounded fixture paths. It does not establish every category's inventory/compatibility, every empty/cancel/invalid-owner case, all movement combinations or a real manufacturer's exported electrical semantics. Preserve the remaining R43/R44 criteria and broader engineering/release gates. Coordinator reports **164 automated tests passed in 4.586 seconds** after these changes with ResourceWarning as error; that count is not a substitute for native or engineering evidence.

Independent QA reviewed the report's 22 native checks / seven forms and reran 29 focused tests. R43 remains subject to independent focused/unit review and its catalog/edge-case limits. R44 remains open for broader acceptance: the native fixture covers changed pin IDs and bulk rejection of missing source directions; a pure regression covers manual confirmation of unknown direction. Real vendor semantics and invalid-owner/cancel cases remain unverified.
