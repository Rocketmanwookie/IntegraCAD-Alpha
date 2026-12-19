# IntegraCAD Alpha

Industrial controls-engineering workbench for FreeCAD focused on Siemens S7-1200 systems, panel layout, and traceable engineering documentation packages.

## Language

### Core Product & Review Boundary

**Acceptance Documentation Package**:
The complete set of schedules, calculations, framed CAD drawings, single-line diagrams, ladder sheets, safety records, and BOMs produced by the workbench for a qualified engineer to review and accept. Passing through the workbench never constitutes engineering acceptance or code compliance.
_Avoid_: Certified design, approved package, stamped drawings, compliance report

**Control Panel Standard**:
The repository's canonical catalog of required panel subsystems, components, and good panel-building practices used to verify that a control panel design is complete and well-constructed.
_Avoid_: Panel checklist, parts list, BOM template

### Configuration & Electrical Demand

**Configurator**:
The guided Siemens S7-1200 selection workflow that queries the user for required Actual I/O and Controlled Loads to propose compatible PLC hardware, branch protection, and industry-leader panel components while keeping unresolved requirements explicit.
_Avoid_: Auto-selector, sizing wizard, hardware picker

**Actual I/O**:
The project's declared set of **I/O Points** that a PLC must sense or command, distinct from driven power-circuit branches modeled as **Controlled Loads**.
_Avoid_: Signal list, PLC tags, soft I/O, automatic equipment I/O

**I/O Point**:
A single controller-facing requirement represented as either a **Physical Channel** or a **Network Data Point**.
_Avoid_: Signal (when referring to both physical and network requirements)

**Physical Channel**:
An individual controller input or output (AI, AO, DI, DO, or Other) tied to a physical electrical connection at a local or remote I/O station and counted against compatible module capacity; network transport from a remote station does not make it a **Network Data Point**.
_Avoid_: PLC tag, soft I/O

**Network Data Point**:
An individual protocol value exchanged with a controller that does not represent a physical electrical I/O connection and does not consume physical channel capacity.
_Avoid_: Physical I/O, channel

**Controlled Load**:
A driven electrical circuit branch—such as a direct-on-line motor, VFD- or controller-driven motor, hydraulic motor, pump motor, or high-current heat strip—that carries standards-driven branch protection, disconnect, and control requirements separate from PLC logic I/O.
_Avoid_: Managed load, power channel, generic load, field device

**Motor Plate**:
The physical manufacturer nameplate or sticker data on a controlling motor (such as FLA, rated voltage, phase, frequency, HP/kW, service factor, design/code letter, and duty) that governs required branch-circuit protection, overload sizing, and drive or controller selection.
_Avoid_: Motor specs, datasheet guess, load estimate, nameplate estimate

**Sourced Hardware Catalog**:
A collection of manufacturer-cited hardware metadata records with explicit provenance and explicit unresolved blockers used by the **Configurator** and panel layout workflows, remaining distinct from an engineer-approved parts list or certified compliance inventory.
_Avoid_: Vendor inventory, approved parts list, certified catalog, default parts database

### Standards & Compliance Guardrails

**UL 508A Listing Gate**:
The hard validation rule for UL 508A projects requiring every part in the parts database and exported PDF documentation to carry a verified UL 508A Listed or Recognized status, flagging any unlisted component as an unresolved compliance blocker.
_Avoid_: UL checkbox, UL flag, UL compliance pass

**Standards Profile Guardrail**:
An explicit isolation boundary enforcing that rules, wire colors, ratings, and naming conventions from one controls standard (such as NFPA 79, UL 508A, IEC 60204-1, or NEC) are never silently mixed with or substituted for another.
_Avoid_: Standards preset, code template, auto-compliance mode

**Category 3 Safety Architecture**:
A machine-safety control architecture (per ISO 13849-1) designed so that a single fault does not lead to loss of the safety function and is detected whenever reasonably practicable, requiring documented dual-channel structure, monitoring, and qualified safety review.
_Avoid_: Redundant E-stop, Cat 3 checkbox, certified safety circuit

**Hazardous Location Classification**:
The formal NEC Class/Division or Zone designation of an environment containing flammable gases, vapors, dusts, or fibers—governing explosion-proof enclosures, purging/pressurization, intrinsic safety barriers, and conduit sealing.
_Avoid_: Harsh environment, explosion-proof flag, industrial rating

### Physical CAD & Traceability

**Siemens S7-1200 Station**:
A PLC assembly centered on a Siemens S7-1200 CPU and its compatible expansion modules, where Classic and G2 generations are strictly segregated unless manufacturer compatibility evidence is recorded.
_Avoid_: PLC rack, generic PLC, S7 bundle

**DIN Rail Ownership**:
The mandatory parent-child CAD relationship in which every DIN-mounted component is owned by its specific DIN rail so moves, remounts, undo/redo, and reopen preserve electrical identities and wiring links.
_Avoid_: Panel grouping, flat placement, coordinate snap

**Electro-Enhanced Terminal Metadata**:
Structured manufacturer terminal definitions (such as EPLAN XML/EDZ connection points with pin IDs, local coordinates, and wire directions) imported with provenance, distinct from manual terminal mapping or bare visual geometry.
_Avoid_: CAD auto-detection, red-marker terminals, inferred pins
