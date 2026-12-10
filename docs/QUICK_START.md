# IntegraCAD Alpha — working development build

This is an implementation checkpoint for FreeCAD 1.1.4, not full-product engineering acceptance. The source checkout is the workbench; its `package.xml` identifies the namespaced entry package at `freecad/IntegraCADAlpha/`. A Python wheel alone does not include those FreeCAD Addon assets. For an operator walkthrough, use [I/O intake test drive](IO_INTAKE_TEST_DRIVE.md).

## Install and select the workbench

The local operator's **IntegraCADAlpha** Mod entry already links to this checkout. After the current checkpoint is ready, close **all** FreeCAD windows, run `python3 scripts/install_workbench.py` from this checkout if you want to verify the link (it should say `Already installed`), start FreeCAD 1.1.4, and select **IntegraCAD Alpha** in the workbench selector. A normal FreeCAD restart is needed to load changed Python modules; a computer reboot is not.

The old **ControlForgeCAD** Mod symlink has been removed as requested; its repository and files remain intact. The [test drive](IO_INTAKE_TEST_DRIVE.md#freecad-install-check-and-old-workbench-removal) shows how to verify the Alpha link, the old-entry removal and rollback.

Installed integrations exercised in real FreeCAD include Cables 0.4.1, Fasteners 0.5.67 and BillOfMaterials 1.3.3. Earlier FreeCAD versions have not received the same acceptance run.

## Work from a portable project folder

Follow the owner's design sequence. Safety work may proceed alongside other engineering after its required inputs exist; complete drawings follow the design.

1. **Project Intake / Project Information Discovery:** choose **Project Setup & Infeed** and a new SQLite filename in its own folder. Select known supply type, nominal voltage and upstream breaker rating from dropdowns; Unknown and Custom are available. Record expected running/load current, available fault current, AC phases/frequency, load duty and delta/wye arrangement separately when known. The optional distance is the *one-way estimated route from the upstream breaker to the machine main disconnect/control panel*, in feet by default; it is not motor/sensor cable length. The grounding checkbox records an assumption to verify, and this form does not ask for infeed conduit. Select expected equipment categories under controls/operator, motors/drives and machine/process, with a planning quantity for each selected type; these are not automatic BOM lines. Communication protocols are separate planning requirements, including PROFINET, PROFIBUS DP and CAN bus; Other details remain an explicit compatibility requirement. Category 3, hazardous/explosion-proof and harsh-environment checks are design requests that require later qualified selection and review. Choose the adopted NFPA 79 edition and, if applicable, UL 508A edition/revision from dropdowns (or specify another adopted edition). IEC device naming is fixed. A `verified` status requires **Verified by**; it is attribution rather than independent engineering approval. The live conductor status proposes a size only when the load facts and a [sourced infeed rule file](INFEED_SIZING_RULE.md) are supplied. Save the FCStd in that folder.
2. **Signal / I/O:** choose **Signal / I/O Definition**. This opens **Actual I/O definition** directly. Add one real controller channel at a time, select its device type and choose **AI**, **AO**, **DI**, **DO**, or **Other**. Digital types show their compatible contact/PNP/NPN/relay/sourcing/sinking choices. Analog types show only their current/voltage range choices and conductor count. Motors and managed load circuits are entered later in **Managed Loads**. Confirm that all I/O has been entered, then save. Open **Signal / I/O Manager** to review one row per explicit channel or data item.
3. **Hardware:** choose **S7-1200 Hardware Configuration**, then **Configure from I/O** in the hardware browser. Inspect the proposal and unresolved requirements. The bundled Siemens G2 catalog is a small seed; a capacity proposal is not a final compatible hardware selection or procurement approval. Place a candidate only after review and after creating a DIN rail.
4. **Terminal Definition:** define known hardware pins and terminal identities. Use **Place Terminal** for manual mapping when metadata is absent; do not infer terminals from an I/O count.
5. **CAD Import plus datasheets:** use **CAD Import & Library** for STEP, IGES or FCStd with manufacturer, exact article/generation and source. Match selected hardware to its source. Imported assets are copied into the project. Structured electro-enhanced metadata can seed terminals when actually present; a STEP shape or a vendor-viewer red marker alone does not establish electrical semantics. Refine terminal positions after import.
6. **Panel Layout:** use **Control Panel Layout** for panel, backplate, DIN rails, ducts and components. DIN-mounted parts belong to the chosen rail in the tree. Generated envelopes are visibly distinct from manufacturer-accurate CAD.
7. **Wiring:** use **Field Wiring & Routing** to connect terminal IDs and, when available, route through Cables. Layout and sourced device details inform estimates of wire length. Review wire rules and results before fabrication use.
8. **Circuit / ladder:** use **Circuit Resolution** and **Author printable ladder** for circuit information and user-authored serial contact/coil rungs. The workbench does not invent machine sequencing.
9. **Safety:** use **Safety Circuit Definition** with project-specific engineering review. A saved safety record is not a safety-performance or compliance approval.
10. **Drawings / Export Project:** use **Documentation & Export** for schedules, review reports, framed SVG reports and TechDraw PDF/SVG sheets. Signal, hardware and BOM schedules are exported as CSV and also represented in drawing/report outputs. Reference dimensions are not a complete manufacturing tolerance scheme.

**Parts library** places independent instances. **Shared parts library** exchanges prototypes and terminal metadata through a selected folder; a prototype is not a physical BOM instance. **Mounting hardware** creates Fasteners objects, and **Bill of materials** opens the installed BOM workbench spreadsheet.

## Email requests and reviews — no server needed

Use **Forms and approvals** to create a guided request or save/reopen a draft. Export creates JSON and an unsent EML draft; the software sends no messages. Reviewers import a request, edit proposed fields, approve/reject and export an explicit response. Recipients inspect it and confirm local acceptance before approved objects enter the design. Wrong project IDs, stale/replayed requests, corrupt packets and invalid object data are rejected.

Participants need the same project UUID. Share a project bundle, or explicitly join that UUID from an empty project. Reviewer names are recorded attribution, not authenticated digital signatures. A packet checksum detects corruption only. Bundle import targets a new folder and does not overwrite an existing project.

## Verification and engineering limits

Run `python3 -W error::ResourceWarning -m unittest discover -s tests`. On a system Python without PySide6 this **skips the Actual I/O dialog tests** (and prints a NOTICE on stderr), so `OK (skipped=N)` does not cover the dialog. Run them inside FreeCAD's Python from the repository root: `QT_QPA_PLATFORM=offscreen freecadcmd -c "exec(open('scripts/run_qt_tests.py').read())"`. It exits non-zero on a failure or if a PySide6 test is still skipped; Qt is offscreen, so it is not a visible-window run.

The file guide under `docs/file-guide/` is generated: `python3 scripts/explain_repository.py` rewrites it and `--check` reports stale pages. To block commits while it is stale, enable the versioned hook once per clone with `git config core.hooksPath scripts/hooks` (undo with `git config --unset core.hooksPath`); it checks the working tree and `--no-verify` bypasses it.

Native FreeCAD macros are in `tests/freecad/`; use isolated preferences and a test document. Evidence and open scope are in `docs/evidence/` and [requirements acceptance](REQUIREMENTS_ACCEPTANCE.md). Macros use synthetic geometry fixtures. The new guided I/O path has not yet received full native GUI acceptance.

The current Siemens G2 seed covers a CPU and basic DI, DO, AI and AO module types. It does not cover RTD, thermocouple, thermistor, network/remote I/O, motion or safety module selection. Compatibility, wiring, sizing, SCCR and safety decisions need exact source data and qualified review. Choosing a standard edition does not implement every requirement of that standard.
