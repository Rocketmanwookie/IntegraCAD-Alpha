# IntegraCAD Alpha toolbar and workflow guide

This guide describes the registered commands in the current development checkpoint. The workflow toolbar follows the governing stages and includes practical supporting actions; the Designer toolbar contains supporting tools. The same commands are available from the **IntegraCAD Alpha** menu. It does not claim complete product or engineering acceptance. The dedicated **Place Terminal** action is available on the Designer toolbar and is explained in detail below. Hardware category/product browsing and terminal-placement fixture paths have native FreeCAD 1.1.4 evidence; this is not complete real-machine acceptance.

Select **IntegraCAD Alpha** in FreeCAD's workbench selector. Start with **Project Setup & Infeed** or **Open project**. Most buttons remain disabled until the active document belongs to an IntegraCAD project. Keep the SQLite database, managed assets and saved FCStd together in a project folder. Use **Forms and approvals → Export portable project bundle** when transferring the whole project.

Use the governing [`workflow.toml`](../workflow.toml) order: **Project Intake → I/O Definition → Managed Loads → PLC Configuration → Power Analysis → Enclosure Layout → Drawing Generation → Machine Placement → Wire Schedule → BOM**. Terminal definition and CAD import support their relevant hardware, enclosure, and placement stages. Safety work may overlap applicable design work, but final safety sheets need reviewed data. Draft drawings created before final routing must show unresolved or estimated wire facts.

Hardware selection can begin before physical placement. Create the panel/backplate and a specific DIN rail before placing a rail-mounted candidate. A device belongs beneath that particular rail; an electrical terminal mapping belongs beneath the component whose pin it identifies. You may export drafts earlier, clearly carrying unresolved/review states. Generate the final package immediately after layout, wiring and safety dependencies are ready, rather than treating drawings as a disconnected later activity.

## Workflow toolbar

### 1. Project Setup & Infeed

![Project sheet and infeed bolt](../freecad/IntegraCADAlpha/resources/icons/project.svg)

**Command:** `IA_Project`. Creates a new SQLite project and a linked FreeCAD document. Choose a new database filename in its own project folder. The dedicated **Project intake and infeed** form records the project name and known supply type, nominal voltage, upstream breaker rating, expected running/load current, available fault current, AC phases/frequency, load duty and delta/wye arrangement. Voltage and breaker rating use dropdowns with Unknown and Custom choices. These three current-related facts have different meanings; a breaker rating does not supply the load current or available fault current. AC-only fields are disabled for DC. Leave missing measurements unknown.

**Breaker to machine disconnect/control panel: one-way length (ft)** is an optional estimate for the upstream infeed route. It does not describe motor/sensor cable length. Older project `distance_m` values are displayed as feet and preserved through conversion on edit. This form has no infeed-conduit question. **Assume existing equipment grounding is adequate for intake** is an assumption to verify later, not an electrical inspection or approval.

Equipment checkboxes are grouped into **Controls and operator devices**, **Motors and drives**, and **Machine and process equipment**; each selected type has a planning quantity, not an automatic BOM line. Remote I/O is not a planning equipment checkbox. Communication protocol requirements are selected separately (PROFINET, PROFIBUS DP, CAN bus, Modbus TCP/RTU, EtherNet/IP, IO-Link, OPC UA or Other). Other protocol details are retained as a separate compatibility requirement. These choices do not select a manufacturer model or prove PLC compatibility. The Category 3, hazardous/explosion-proof and harsh-environment checkboxes record design requests; they do not choose or validate an enclosure, conduit, device or safety architecture. The form also records the adopted NFPA 79 and optional UL 508A edition/revision via dropdown or custom entry, fixed IEC naming, minimum I/O spare fraction, requirement source, review status and **Verified by**. A `verified` state requires a name, which is attribution rather than engineering approval.

The conductor status updates as intake facts change. It shows an unresolved reason until the designer supplies confirmed load facts and a [sourced infeed rule file](INFEED_SIZING_RULE.md); a candidate always needs engineering review. **Output:** a project/infeed record associated with the document. To resume an existing database, use **Open project** instead.

### 2. Signal / I/O Definition

![Square-wave I/O signal](../freecad/IntegraCADAlpha/resources/icons/signal.svg)

**Command:** `IA_Signal`. Opens **Actual I/O definition** directly. Add one real controller channel or data item at a time. Select its device type, then select **AI**, **AO**, **DI**, **DO**, or **Other**. The form shows only the compatible circuit interface: dry-contact/PNP/NPN for DI; relay/sourcing/sinking for DO; and a current or voltage range plus conductor count for analog I/O. **Other** requires a description. Motors and their power circuits are intentionally absent; enter them during **Managed Loads**. Confirm I/O scope before saving.

**Output:** explicit rows used by the I/O manager, schedules and hardware-demand calculation. The I/O manager reopens the same direct-entry form. Legacy function/device intake facts are preserved when edited but are not shown as a separate page. Physical wire endpoints are defined in the Wire Schedule stage.

### 3. Managed Loads

![Circuit and load](../freecad/IntegraCADAlpha/resources/icons/circuit.svg)

**Command:** `IA_ManagedLoads`. Records a motor, heater, solenoid, valve or other driven load separately from Actual I/O. Select its drive method, duty and either a datasheet file or manual rated voltage, phase and FLA. An optional wire-length estimate is in feet. This creates a load record for later power analysis; it does not select a conductor, protection device or hardware article.

### 4. S7-1200 Hardware Configuration

![PLC housing and terminal rows](../freecad/IntegraCADAlpha/resources/icons/hardware.svg)

**Command:** `IA_Hardware`. Opens the native hardware browser. The current catalog file is shown at the top; use **Choose catalog…** to load another compatible sourced JSON catalog. The browser uses the remembered file or the bundled G2 example when available.

Choose a **Category**, then an **Individual item**. The item list cascades to the category. **Search** filters the loaded records by article, manufacturer, label or technical data. The read-only details panel shows the exact selected product data and source/circuit attributes, while the match count makes an empty result explicit.

- **Place selected item** places the item you selected, rather than automatically choosing a PLC. Confirm its label, mounting and position, then select its appropriate owner. Create the panel/backplate/DIN rail in step 6 before using physical placement. Exact manufacturer/article library matches supply actual imported geometry; otherwise only available source-provided dimensional envelopes may appear, with no invented terminal locations or manufacturer shapes.
- **Configure from I/O** runs the Siemens S7-1200 Configurator against the loaded catalog and project records, applying at least 20% spare. Review Actual I/O demand, Controlled Loads, separate 5 V/24 V power budgets, panel subsystem coverage, and standards findings together. A blocked overall proposal remains visible and may still be placed if a PLC candidate exists. When placement is chosen, a warning states that the configuration does not meet specifications and lists unresolved findings before rail selection. Keep the proposal or explicitly place the selected CPU/modules on a specified DIN rail; placement does not resolve the findings. Proposed I/O from Controlled Loads remains for review and is not created automatically.

**Current limits:** category → item browsing is implemented; the catalog data remains a bounded input, not an automatic complete Siemens library. The bundled `examples/siemens-g2-catalog.json` contains one G2 CPU 1214C and four local signal-module types. Its category list only reflects available records; a missing PSU, network/HMI/thin-client/accessory category is not evidence that the design needs none. Source-governed panel/accessory suggestions remain under **Engineering calculations → Panel system suggestions**, using explicit catalog/requirement JSON. Review compatibility, field-power budgets and actual manufacturer metadata before treating a candidate as a resolved design.

### 5. Power Analysis

![Engineering calculator](../freecad/IntegraCADAlpha/resources/icons/calculations.svg)

**Command:** `IA_PowerAnalysis`. Compares the recorded FLA of managed loads against the Project Intake upstream breaker when voltage, phase, electrical type, quantity and source agree. It reports the recorded utilization only. Demand factors, largest-motor treatment, protection sizing and any recommended breaker remain source-backed engineering decisions.

### 6. Terminal Definition

![Screw-terminal block](../freecad/IntegraCADAlpha/resources/icons/terminal.svg)

**Command:** `IA_Terminal`. Defines an electrical pin on an existing selected hardware record, library part, PLC station or terminal strip. Before CAD import, record known pin IDs from the selected hardware datasheet; refine position against imported model geometry in step 5. If a model is already available, select a point before invoking the command to seed its position. Choose the owning part, enter a unique pin identifier and confirm position, direction and role. Picked world coordinates are converted into the owning part's local frame; coordinate values are millimetres.

**Output:** a terminal record beneath its owning component, ready to serve as a wiring endpoint. Duplicate pin IDs on the same part are rejected. Use **Terminal Definition** for the basic owner-and-pin mapping form. The available **Place Terminal** Designer button provides a selection-aware interaction: choose an existing or metadata-backed pin, remap it while preserving wiring, or enter manual/picked coordinates. Both act on electrical points belonging to an existing component. To add a purchased rail terminal-block article, first place its physical hardware/library instance, then map its pins; the command does not infer an article or manufacturer geometry from a pin label.

### 7. CAD Import & Library

![CAD solid and incoming arrow](../freecad/IntegraCADAlpha/resources/icons/import.svg)

**Command:** `IA_Import`. After selecting the exact hardware article, obtain its datasheet and choose the matching STEP, IGES or FCStd model. Supply manufacturer, article number/generation and source information. The source asset is managed inside the project and registered as a library prototype; verify its match to the previously selected hardware item. Use **Parts library** to place independent physical instances; a stored prototype is not itself an installed BOM item.

Prefer electro-enhanced manufacturer variants with terminal information. A visible red terminal marker in a catalog viewer does not guarantee that the exported file contains pin IDs or electrical metadata. Import supported metadata with **Import electrical terminal metadata**, or map pins manually with step 4. **Current limit:** native synthetic STEP/FCStd acceptance passed; the recorded IGES fixture imported no geometry and remains an open import issue. Do not treat an IGES file appearing in the file chooser as proof of a successful import.

### 8. Control Panel Layout

![Cabinet and mounting rows](../freecad/IntegraCADAlpha/resources/icons/panel.svg)

**Command:** `IA_Panel`. Creates a panel, backplate, DIN rail, wire duct, terminal strip, PLC station or typed device. Enter dimensions/placement and select the appropriate mounting owner. A DIN device must belong to its rail; a door/backplate device must use its actual mounting method.

**Output:** identity-bearing native objects in the panel structure. Place imported physical parts with the library tools where available. Generated envelope shapes are explicitly dimensional envelopes, not manufacturer-accurate models. **Remount on DIN rail** changes rail ownership; **Edit object** changes recorded fields. Validate clearances with **Engineering calculations → Panel fit**, while recognizing that a 2D fit check does not establish thermal/electrical suitability or complete enclosure sizing.

### 9. Generate Draft Drawings

![Drawing sheets](../freecad/IntegraCADAlpha/resources/icons/documents.svg)

**Command:** `IA_DrawingGeneration`. Select an output folder to generate panel, ladder, single-line and safety SVG drafts from the current project records. Drafts visibly retain missing input and review states. Generate final documentation after routing, safety review and BOM reconciliation are ready.

### 10. Machine Placement

![Cabinet and mounting rows](../freecad/IntegraCADAlpha/resources/icons/panel.svg)

**Command:** `IA_MachinePlacement`. Optionally records a machine DXF/DWG/STEP/PDF drawing and MCC or panel location. Without machine CAD, it records explicit default field-device and managed-load run estimates in feet plus routing slack. The resulting wire-length plan identifies itself as estimated and requires review.

### 11. Field Wiring & Routing

![Routed conductor and endpoints](../freecad/IntegraCADAlpha/resources/icons/wiring.svg)

**Command:** `IA_Wiring`. The action chooser provides three related operations:

1. **Connect terminal endpoints:** choose source and destination terminal records, then enter wire label, circuit ID, connection type (`signal`, `power` or `safety`) and the available length/rule/review information. This creates the persistent physical-wire identity and electrical graph link.
2. **Route physical wire with Cables:** choose an existing wire/cable and optional intermediate waypoints in world millimetres. The installed Cables integration creates editable routing geometry tied to that wire.
3. **Open Cables Workbench:** switches to the installed routing workbench for its native tools.

**Output:** electrical connectivity and, when routed, actual Cables geometry/length. Endpoint and route changes are separate from selecting a wire's color/size rule. The installed Cables workbench is required for physical routing; missing dependencies produce an installation message. A matching reviewed wire-rule profile can populate persistent wire properties during documentation export.

### 12. Review Wire Schedule

![Routed conductor](../freecad/IntegraCADAlpha/resources/icons/wiring.svg)

**Command:** `IA_WireSchedule`. Reviews each stored wire’s endpoints, circuit, sourced color/size rule and status before BOM use. A schedule becomes BOM-ready only when it has rows and no unresolved rule or endpoint facts. Routing still requires physical review.

### 13. Circuit Resolution

![Wired load and contactor](../freecad/IntegraCADAlpha/resources/icons/circuit.svg)

**Command:** `IA_Circuit`. Once terminal wiring paths and estimated lengths are available, choose **Define circuit** to enter a motor, servo, heater, sensor, contactor, relay, conveyor, pump or hydraulic-related circuit and its available electrical facts. Choose **Run engineering calculations** to open the calculation menu described under Designer tools.

**Output:** a circuit/load record or an inspectable calculation result. Use **Author printable ladder** to document each circuit's user-defined contact/coil rungs. Enter electrical input power, supply type, phase/voltage and power-factor/source facts using the form's specified fields. Shaft power is not automatically electrical input power. Source-backed branch, conductor, operating-case, SCCR and thermal calculations require an explicit reviewed rule/configuration file; no universal protection size or wire color is inferred from a load name.

### 14. Safety Circuit Definition

![Red safety shield](../freecad/IntegraCADAlpha/resources/icons/safety.svg)

**Command:** `IA_Safety`. Work on this in parallel with hardware/layout/routing, or complete it after those steps; final safety sheets require this definition and review to be ready. Records a safety function, safe state, reset/restart behavior, independent shutdown intent, device relationships and source/reviewer information. Use step 7's **safety** connection type to make the actual shutdown topology explicit; a written description alone does not establish a connected circuit.

**Output:** traceable safety requirements and review information used in summaries and drawings. The user and controls engineer must review the machine's hazards, device choices, stop/reset behavior and supporting evidence. A selected review state or required PL/category does not demonstrate achieved safety performance or certify the machine.

### 15. Documentation & Export

![Drawing sheets and outgoing arrow](../freecad/IntegraCADAlpha/resources/icons/documents.svg)

**Command:** `IA_Documents`. Run this immediately after the required layout, wiring/routing and safety definition/review are ready for the intended issue. Earlier draft exports are allowed, but must retain unresolved/review status and are not the final package. Choose an output folder. The command applies a selected sourced wire-rule profile, collects project records and connection/form traceability, exports schedules/review data and generates framed SVG reports plus native TechDraw sheets where geometry is available.

**Outputs include:** signal/I/O, wire, terminal, physical BOM, circuit, hardware, safety, infeed, trace, load, form and all-record CSV schedules; engineering-review JSON; panel, ladder, single-line and safety SVG reports; native drawing exports with projected geometry, reference dimensions and embedded tables. The result dialog lists the actual generated paths.

Review unresolved inputs, source/review states, schedules and physical BOM quantities against the model. Native reference dimensions are editable drawing references, not a complete tolerance/manufacturing specification. Printable ladder uses user-authored rungs; it is not exported executable PLC/TIA logic. The latest form-trace drawing smoke passed on synthetic fixtures; complete real-machine fabrication, revisions and all overflow cases remain acceptance work. Save the FCStd in the project folder before exporting a portable bundle.

### 16. Bill of Materials

![Cube and list](../freecad/IntegraCADAlpha/resources/icons/bom.svg)

**Command:** `IA_BOM`. Creates the BillOfMaterials-workbench spreadsheet from the installed physical parts. Review source, article-number and quantity facts against the reviewed wire schedule and drawings before releasing a purchasing package. Logical signals and library prototypes are excluded.

## The fifteen Designer toolbar buttons

These support the main workflow rather than replacing its engineering steps. Their icons and exact menu labels distinguish the operations.

| Icon / command | Menu label | How to use it and what it produces |
|---|---|---|
| ![Open folder](../freecad/IntegraCADAlpha/resources/icons/open.svg) `IA_Open` | **Open project** | Select an existing SQLite database. Opens a linked document and rebuilds project objects/managed asset geometry. Use it to resume the database, including a restored portable bundle. |
| ![I/O table](../freecad/IntegraCADAlpha/resources/icons/manager.svg) `IA_Manager` | **Signal / I/O Manager** | Opens the docked label/PLC-label/type/function table. Double-click a signal row to edit and save its properties; this is not a spreadsheet of arbitrary directly writable cells. |
| ![Review clipboard](../freecad/IntegraCADAlpha/resources/icons/forms.svg) `IA_Forms` | **Forms and approvals** | Create/save/edit a request draft, export JSON plus an unsent EML, import/review/amend a request, export a response and explicitly inspect/accept it locally. Also shows/joins project identity and exports/imports complete project bundles. Participants need the same project UUID. No email is sent. Names are attribution, not authenticated signatures; form-content approval is not engineering/safety approval. |
| ![Project books](../freecad/IntegraCADAlpha/resources/icons/library.svg) `IA_Library` | **Parts library** | Choose a prototype already in this project, then enter instance label, mounting and position and choose its owner. Places an independent device instance with its own IDs and copied terminal mappings; the prototype remains library storage. |
| ![Path magnifier](../freecad/IntegraCADAlpha/resources/icons/trace.svg) `IA_Trace` | **Trace connections** | Choose a starting record to display directed reachable electrical objects, including the starting endpoint. Use it to check the stored graph; a successful trace alone does not verify a physical cable route or safe circuit. |
| ![Device clipping to rail](../freecad/IntegraCADAlpha/resources/icons/remount.svg) `IA_Remount` | **Remount on DIN rail** | Choose an existing device/strip/PLC station and its destination rail. Updates rail ownership while preserving electrical IDs/links. Check the intended rail-relative placement afterward. |
| ![Pin block and document](../freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg) `IA_TerminalMetadata` | **Import electrical terminal metadata** | Choose an owning part and the supported JSON interchange file. It requires millimetre part-frame positions and unique nonempty pin IDs; directions are validated. This imports available structured terminal data, not arbitrary semantics from any STEP file. |
| ![Terminal target and arrow](../freecad/IntegraCADAlpha/resources/icons/place_terminal.svg) `IA_PlaceTerminal` | **Place Terminal** | Select a project component or its geometry, then map a metadata pin, remap an existing pin or enter manual/picked coordinates. Existing mappings preserve their IDs and wiring; duplicate new pin IDs on the same component are rejected. See the detailed section below. |
| ![Socket screw](../freecad/IntegraCADAlpha/resources/icons/fasteners.svg) `IA_Fasteners` | **Mounting hardware** | Choose a mounting container and enter standard, diameter, length and position. Creates actual installed Fasteners-workbench hardware with project identity/ownership. The selected fastening standard must suit the design. |
| ![Cube and list](../freecad/IntegraCADAlpha/resources/icons/bom.svg) `IA_BOM` | **Bill of materials** | Creates the installed BillOfMaterials-workbench spreadsheet from the current physical instance set. Logical signals/library prototypes are excluded by the shared classification. Reconcile quantities, article numbers and sources; the sheet does not fill missing procurement facts. |
| ![Settings gear](../freecad/IntegraCADAlpha/resources/icons/preferences.svg) `IA_Preferences` | **Preferences** | Sets default spare-I/O percentage, NFPA edition, optional UL profile, IEC naming and sourced per-circuit wire-rule JSON path. Also appears in FreeCAD's native preferences category. Edition selection does not supply normative tables or certify applicability. |
| ![Contacts and coils](../freecad/IntegraCADAlpha/resources/icons/ladder.svg) `IA_Ladder` | **Author printable ladder** | Add/remove rungs, enter comma-separated series contact labels, choose NO/NC contact type and COIL/SET/RESET output, and add comments. Saves user-authored printable rungs for export. The current table is a bounded series-rung authoring tool, not a complete PLC programming environment or automatic sequencing generator. |
| ![Drafting pencil](../freecad/IntegraCADAlpha/resources/icons/edit.svg) `IA_Edit` | **Edit object** | Choose a record, edit its label/properties in the native form and save it through the project transaction. Use the dedicated remount command for rail ownership changes. Review downstream calculations/documents after engineering inputs change. |
| ![Engineering calculator](../freecad/IntegraCADAlpha/resources/icons/calculations.svg) `IA_Calculations` | **Engineering calculations** | Choose load totals, operating cases, branch selection, conductor sizing, SCCR evidence, thermal budget, safety summary, panel fit or panel system suggestions. Source-governed operations request a compatible rule/configuration JSON. Results explain blocked facts/proposals; a result dialog is not project-specific signoff. Complete versioned persistence of every calculation/rule/result remains an open delivery gate. |
| ![Shared library and globe](../freecad/IntegraCADAlpha/resources/icons/global_library.svg) `IA_GlobalLibrary` | **Shared parts library** | Select a shared-library folder, then publish a project prototype or import a shared part. Imported geometry and terminals become project-managed library storage with independent IDs. Use **Parts library** afterward to place physical instances. This is folder-based sharing, not a hosted asset service. |

## Place Terminal: available dedicated mapping command

![Terminal placement icon](../freecad/IntegraCADAlpha/resources/icons/place_terminal.svg)

**Label:** **Place Terminal**. **Command:** `IA_PlaceTerminal`. This is a dedicated Designer/support button, not an eleventh workflow stage. Its target/diagonal-arrow artwork distinguishes it from **Terminal Definition**.

1. Select the intended project device, PLC, library part or terminal strip, or a geometry child belonging to it. The command resolves a single selected owner; when no single owner is resolved, choose the component explicitly.
2. Choose an existing **mapped** pin, a pin from the component's available electrical metadata, or **Manual coordinates / picked point**. Pin options are not inferred from I/O channel counts or arbitrary unlabeled geometry.
3. Confirm pin ID, position, direction, role and label in the native form. Coordinates are **millimetres in the owning component's local frame**. A picked world point on that component is converted through the owner's placement, so moving the component later carries the mapping with it.
4. Save the mapping. A new pin creates a terminal beneath the component. Choosing an existing mapped pin updates that record while preserving its identity and wiring. Creating another pin with a duplicate ID on that same component is rejected; intentionally remap the existing pin instead.

**Interaction caveat:** editing a metadata pin identifier changes the mapping to manual while retaining the terminal ID and wiring. The native fixture covers this path; wider invalid-owner and actual manufacturer-data cases remain open.

**Coordinate provenance:** available structured metadata seeds coordinates and any supplied direction. Bulk import rejects missing directions before saving; Place Terminal requires explicit manual direction confirmation when the source omits it. Missing coordinates use manual entry or the picked point. If metadata coordinates/direction are edited, the mapping is marked manual; they are not presented as untouched manufacturer data. Invalid metadata produces a warning and retains the manual path. Merely seeing red markers in a vendor viewer does not establish that terminal semantics survived the downloaded format.

This command defines/maps an electrical connection point on an existing component; it does not automatically create a purchased rail terminal block from nothing. Use hardware/library placement for physical articles and their actual mounting relationship.

The copied [native hardware/terminal report](evidence/integracad_hardware_terminal.json) records **22 true checks and seven actual Qt forms** in FreeCAD 1.1.4: category cascade/search/source visibility, actual fixture library geometry, dedicated command/icon, metadata/manual coordinates, duplicate rejection, identity/wiring-preserving remap, undo/redo and reopen. These synthetic fixture checks do not close every invalid-owner/coordinate case, all catalog categories or real manufacturer electrical metadata acceptance. The retained isolated macro `tests/freecad/integracad_hardware_terminal.FCMacro` produced this report; it also checked cleanup of temporary hooks, preferences and documents.

## Review and output boundaries

The tested installed runtime is FreeCAD 1.1.4, with actual integration evidence for Cables 0.4.1, Fasteners 0.5.67 and BillOfMaterials 1.3.3. Other versions require verification. Current native tests use synthetic fixtures; an actual manufacturer electro-enhanced export and complete real-machine engineering acceptance remain open.

Read [Project status](STATUS.md) for the latest evidence and open gates, [Quick start](QUICK_START.md) for installation and portable review exchange, and [Requirements and acceptance](REQUIREMENTS_ACCEPTANCE.md) for the full required feature set. A generated drawing, a reviewer name, a proposed article or a passed software test is not a claim of machine safety, code compliance or construction release.
