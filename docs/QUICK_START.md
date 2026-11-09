# IntegraCAD Alpha — working development build

This is an implementation checkpoint for FreeCAD 1.1.4, not full-product engineering acceptance. The source checkout is the workbench; a Python wheel alone does not include its root Addon entry files. For an operator walkthrough, use [I/O intake test drive](IO_INTAKE_TEST_DRIVE.md).

## Install and select the workbench

The local operator's **IntegraCADAlpha** Mod entry already links to this checkout. After the current checkpoint is ready, close **all** FreeCAD windows, run `python3 scripts/install_workbench.py` from this checkout if you want to verify the link (it should say `Already installed`), start FreeCAD 1.1.4, and select **IntegraCAD Alpha** in the workbench selector. A normal FreeCAD restart is needed to load changed Python modules; a computer reboot is not.

The old **ControlForgeCAD** Mod symlink has been removed as requested; its repository and files remain intact. The [test drive](IO_INTAKE_TEST_DRIVE.md#freecad-install-check-and-old-workbench-removal) shows how to verify the Alpha link, the old-entry removal and rollback.

Installed integrations exercised in real FreeCAD include Cables 0.4.1, Fasteners 0.5.67 and BillOfMaterials 1.3.3. Earlier FreeCAD versions have not received the same acceptance run.

## Work from a portable project folder

Follow the owner's design sequence. Safety work may proceed alongside other engineering after its required inputs exist; complete drawings follow the design.

1. **Project Intake / Project Information Discovery:** choose **Project Setup & Infeed** and a new SQLite filename in its own folder. In the dedicated form, enter known supply type, voltage, AC phases/frequency, available current and delta/wye arrangement; leave unknowns blank. The optional distance means *facility supply point to machine disconnect/control panel*, not motor/sensor cable length. The grounding checkbox records an assumption to verify, and this form does not ask for infeed conduit. Check expected equipment types as planning prompts, not product selections. Record NFPA 79 edition, optional UL 508A checkbox, IEC naming, source and review status. A `verified` status requires **Verified by**; it is not independent engineering approval. Save the FCStd in that folder.
2. **Signal / I/O:** choose **Signal / I/O Definition**. Search the expanded function profiles, describe the machine function and answer applicable questions. For each suggested piece, choose **Include**, **No controller I/O**, **Does not apply** or **Not decided**; these choices do not create PLC points. Defer manufacturer/model until the equipment list is complete. Add each actual physical channel or network data item on **Actual I/O & data**, then inspect **Review & save**. Unknowns can be saved as a draft. Optional voltage, current, conductor and matched-impedance fields record known electrical facts; conductor count does not create I/O points. Open **Signal / I/O Manager** to inspect one row per explicit channel or data item.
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

Run `python3 -W error::ResourceWarning -m unittest discover -s tests`. Native FreeCAD macros are in `tests/freecad/`; use isolated preferences and a test document. Evidence and open scope are in `docs/evidence/` and [requirements acceptance](REQUIREMENTS_ACCEPTANCE.md). Macros use synthetic geometry fixtures. The new guided I/O path has not yet received full native GUI acceptance.

The current Siemens G2 seed covers a CPU and basic DI, DO, AI and AO module types. It does not cover RTD, thermocouple, thermistor, network/remote I/O, motion or safety module selection. Compatibility, wiring, sizing, SCCR and safety decisions need exact source data and qualified review. Choosing a standard edition does not implement every requirement of that standard.
