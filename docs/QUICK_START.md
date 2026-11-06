# IntegraCAD Alpha — working development build

This is an implementation checkpoint, not full-product engineering acceptance.
The source checkout is the FreeCAD workbench. The Python wheel alone does not
contain the root Addon entry files.

## Install and open

Run `python3 scripts/install_workbench.py` from the checkout, then select
**IntegraCAD Alpha** in FreeCAD after its next normal launch. The installer never
replaces an existing different workbench. The local operator's link is already
installed. Existing documents and the previous workbench remain untouched.

The tested runtime is FreeCAD 1.1.4. Installed integrations exercised in real
FreeCAD: Cables 0.4.1, Fasteners 0.5.67, BillOfMaterials 1.3.3. Earlier FreeCAD
versions have not received the same acceptance run.

## Work from a portable project folder

1. Choose **Project Setup & Infeed** and a new SQLite filename in its own folder.
   Set electrical inputs, NFPA 79:2024, optional UL 508A, and the source/review facts.
2. Use **Control Panel Layout** to create the panel, backplate, DIN rails and
   components. DIN-mounted devices belong to the chosen rail. Backplate and door
   devices use their appropriate mounting parents. Generated envelopes are
   marked as envelopes; they are not manufacturer-accurate CAD.
3. Use **CAD Import & Library** for STEP, IGES or FCStd. Supply manufacturer,
   exact article/generation, and provenance. Assets are copied into the project.
4. Import a terminal metadata JSON using the documented example contract, or
   select a terminal location on real geometry and use **Terminal Definition**.
   Picked world coordinates are converted into the selected part's local frame.
   An electro-enhanced export is only automatic if its metadata is actually
   available in a supported interchange structure; STEP alone is not proof.
5. Use **Parts library** to place independent instances. **Global parts library**
   publishes/retrieves prototypes and terminal metadata through a chosen shared
   folder. Shared prototypes are storage, not physical BOM instances.
6. Define signals and circuit/safety functions. **Signal / I/O Manager** supports
   double-click editing. Hardware configuration consumes the sourced catalog
   schema; source-backed engineering calculations are under Designer tools.
7. Use **Field Wiring & Routing** to create physical wires between terminal IDs,
   then route them through Cables with optional waypoints. Native route edits,
   endpoint movement, undo and reopening preserve the wire identity and length.
8. Use **Mounting hardware** for actual Fasteners objects and **Bill of materials**
   for the installed BOM workbench spreadsheet. **Author printable ladder** saves
   user-authored serial contact/coil rungs; it does not invent machine sequencing.
9. Save the FCStd in the project folder. **Documentation & Export** creates
   schedules, review reports, framed SVG reports and native TechDraw PDF/SVG
   sheets with real projections, editable reference dimensions and embedded tables.
   Reference dimensions are not a complete manufacturing tolerance scheme.

## Email requests and reviews — no server needed

Use **Forms and approvals**. Create a guided request or save/reopen a draft.
Export creates JSON and an unsent EML draft; the software sends no messages.
Reviewers import a request, edit the proposed fields, approve/reject and export
an explicit response. Recipients inspect it and confirm local acceptance before
approved objects enter the design. Wrong project IDs, stale/replayed requests,
corrupt packets and invalid object data are rejected.

All participants need the same project UUID. Share a project bundle, or explicitly
join that UUID from an empty project. Reviewer names are recorded attribution,
not authenticated digital signatures. A packet checksum detects corruption only.

The Forms menu also exports/imports complete project bundles. Referenced managed
CAD assets and the database, review journal and history are included. A saved
FCStd is included when it is within the project directory. Import always targets
a new folder; it never overwrites an existing project.

## Verification and engineering inputs

Run `python3 -W error::ResourceWarning -m unittest discover -s tests`.
Actual FreeCAD acceptance macros are in `tests/freecad/`; use isolated preferences
and a test document. Evidence and full open scope are in `docs/evidence/` and
`REQUIREMENTS_ACCEPTANCE.md`. Macros use clearly synthetic geometry fixtures.

Engineering algorithms require explicit load facts, compatible sourced catalogs
and reviewed rule profiles. They return unresolved inputs rather than inventing
ratings, colors, ampacities or safety performance. Selection of a standard's
edition is not an implementation of all its requirements. The current bundled
catalog is a limited Siemens G2 seed; HMI/network/accessory coverage and a real
electro-enhanced manufacturer sample remain separate acceptance work.
