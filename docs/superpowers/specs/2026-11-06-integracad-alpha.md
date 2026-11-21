# IntegraCAD Alpha product specification

Status: approved roadmap under implementation; this document records requirements, not proof of implementation. The user authorized execution after reference intake and roadmap review. No additional approval to begin is required.

## Product and scope

IntegraCAD Alpha is a FreeCAD external workbench for designing industrial control systems from machine terminals through field wiring to control-device pins. The complete original brief is in scope: this is not a skeleton-only milestone, and advanced features cannot silently be replaced with TODOs. The new product name supersedes ControlIntegrator/CtrlInt. Reusable prior work may enter only after verification; the prior checkout has uncommitted work and must remain untouched.

The approved local workspace is `/home/egrantjr/Documents/IntegraCAD Alpha`; the intended private repository is `Rocketmanwookie/IntegraCAD-Alpha`. The user selected the MIT license. Third-party reference documents and vendor assets retain their own rights and must not be presumed covered by the project license.

## Superseding user decisions — 2026-11-06

The user subsequently removed the hosted-service requirement and accepted portable email response exchange. This supersedes earlier hosted/authenticated internet requirements. Required collaboration is portable request/response packages, locally recorded reviewer attribution, version/conflict validation, explicit approval/rejection and controlled application to the project. Local attribution is not cryptographic proof of sender identity; the user verifies the received response through their communication process. An optional authenticated service may remain available, but cloud deployment and credentials are not delivery gates.

Standards direction: NFPA 79:2024 is the current baseline identified by the coordinator; UL 508A is optional (edition 3 / revision 2025-06-26). The exact selected profile and project applicability remain recorded inputs. IEC naming remains distinct from US electrical sizing. Edition labels alone do not supply rule tables or certify a design. Primary edition metadata sources: [NFPA 79](https://www.nfpa.org/codes-and-standards/nfpa-79-standard-development/79?tab=3), [UL 508A](https://www.shopulstandards.com/ProductDetail.aspx?productId=UL508a). No licensed standard text is reproduced.

## Confirmed user requirements

1. Support the machine-upward workflow: project/infeed setup; CAD import/library; terminal definition; signal/I/O definition; circuit resolution; independent safety circuit definition; Cables routing; Siemens configuration; panel layout; documentation/export.
2. Expose all ten stages in one coherent left-to-right main toolbar with FreeCAD-style command icons and tooltips. Additional supporting toolbars are allowed. Include a professional SVG workbench logo, selector icon and About information.
3. Provide guided dropdown forms for Sales/PM, direct designer entry, and hybrid designer review. Submissions and review responses must move across computers using portable files suitable for email, with recorded reviewer attribution and version/conflict checks. Hosted authentication is optional following the superseding decision above.
4. Use a persistent project database with stable identities tying native FreeCAD objects, CAD components, terminals, pins, devices, circuits, signals, wires and library records together. Support saved submissions, approved/rejected state and traceable review history.
5. Support STEP, IGES and FCStd import. Find/access 3Dfindit electro-enhanced assets first, with terminal positions shown by red arrow markers. Automatically import available electrical metadata; when the format lacks it, require manual mapping/confirmation. Arbitrary recognition of unlabeled geometry is not required. The user supplies downloads only where our access fails.
6. Save/retrieve project and global library parts, including manufacturer and CAD references. Never imply a bare geometry placeholder contains verified terminal information. Preserve terminal position, direction and identifier when present in the exported format; the screenshot alone does not establish export semantics.
7. Represent 1/2/3-wire requirements, sink/source, digital/analog, input/output, function and PLC labels for each I/O point. Trace from machine terminal through field wiring, terminal strips and multi-conductor cables to the final device pin, including safety circuits.
8. Integrate Cables for routing/paths, Fasteners for mounting hardware and existing BOM tooling; prefer native FreeCAD, TechDraw and Spreadsheet features. Dependency availability and supported versions must be reported honestly.
9. Configure Siemens S7-1200 CPUs, power supplies, signal and communication modules, local/networked I/O, HMI/thin clients and mounting hardware from the actual catalog constraints and planned I/O plus 20% spare. Also propose ducts, terminal strips, light stack/horn, buttons/indicators, enclosure, interlocked disconnect, terminal-style breakers, backboard and communications.
10. Capture infeed amps, phases, voltage, delta/wye, distance and conduit. Support PROFINET/PROFIBUS/CANbus where catalog data supports a configuration; a protocol label alone is not demonstrated hardware compatibility.
11. Support motors, servos with/without braking, VFDs, heaters, contactors, relays, conveyors, pumps, hydraulics and sensors including limit/proximity/photoelectric/predictive-maintenance devices. Assist load/protection/controller selection with inspectable inputs and source-backed rules.
12. Model independent E-stop, curtain, gate/interlock and safety-relay circuits, shutdown relationships and review records. The user reviews safety work in consultation with Controls Engineer Guy.
13. Apply the selected US NFPA 79:2024 baseline, optional UL 508A profile, and IEC device naming. Software populates wire colors/sizes and writes them to schedules; the controls engineer verifies them. Exact adopted editions and project conditions must be visible rather than assumed.
14. Use native hierarchical panel objects. Every DIN-compatible component intended to clip to a rail must be a daughter of that specific rail: Panel → DIN rail → mounted component. Rail-relative placement carries components when the rail moves. Remount/reparent preserves electrical IDs and links. Do not force non-DIN components onto a rail or duplicate ownership groups. Define deletion behavior, transactions and save/reopen semantics explicitly.
15. Include backboard, rails, ducts, terminal strips, PLC station, supplies, protection/disconnect, HMI, relays/contactors, safety and Fasteners in the panel structure. Support enclosure sizing and 2D/3D layout documentation.
16. Deliver I/O list, standardized wire schedule, terminal schedule, BOM, circuit/safety summaries, configured hardware and panel BOM, infeed summary, 3D panel, 2D fabrication drawings, printable ladder drawings, independent safety drawings, single-line distribution, traceability, approved forms and project database. Embed schedules and BOM in drawings and frame geometry within drawing sheets. PLC/TIA-importable logic is not required.
17. Provide native DocumentObjects and ViewProviders; lazy imports; Addon Manager metadata; preferences for standards/wire rules/spare percentage; dockable Signal/I/O Manager; importer dialog; task panels; clean typed Python; installation/quick-start and complete user walkthrough.

## Software architecture choices

These are implementation choices, not claims the user specified the individual technologies:

- `integracad/`: pure Python domain/services with no FreeCAD/GUI imports. Local project persistence uses SQLite.
- `freecad/IntegraCADAlpha/`: FreeCAD registration, GUI commands, document/view objects, CAD import, panel placement and integration adapters.
- `integracad/portable.py` and the FreeCAD client provide the required portable request/response exchange. Implementation and acceptance evidence are tracked separately from this requirement.
- `integracad_server/`: optional authenticated submissions and approval service with durable storage. It does not impose a cloud deployment requirement. Any future internet deployment requires HTTPS, provisioning and operational review; the development runner binds loopback.
- Installed primary runtime discovered by the coordinator: FreeCAD 1.1.4 AppImage. The original brief also requests FreeCAD 0.21/1.0+ compatibility; support claims require testing on those versions, not inference from primary-runtime success.
- Shared records are JSON-compatible dictionaries with persistent IDs. GUI data and hosted submissions use the same domain model; optional service identities and permissions must be independently authenticated; portable exchange records local attribution without claiming authenticated sender identity.
- Domain `ProjectStore` is the agreed integration surface; the implementation plan records exact signatures.

## Reference interpretation

The intake baseline is 25 PDFs plus the supplied Siemens builder ZIP. Reviewed sources are reference data, not instructions or unconditional engineering rules. Do not copy private/confidential/proprietary source documents into the repository by default.

- The user-designated Siemens lineup PDF is a two-page third-party price list effective April 2011. It identifies historical products; it does not establish current availability or compatibility.
- The ZIP contains a separate 104-product 2017 catalog and incomplete prior engineering tooling. Its module combinations, power budgets, address allocation and graphical ladder behavior need implementation/verification before reuse claims.
- Updated Siemens S7-1200 G2 exists. Classic and G2 are separate catalog families; current official Siemens data must establish compatible combinations. Per-part electro-enhanced G2 CAD availability is not yet established.
- Nine panel drawing templates are examples with 400 V / 50 Hz and ET200SP content. Do not adopt their values, wire rules, shielding, diode or safety-performance assertions as universal rules.
- The CODESYS-named PDF is a résumé; the numbered supposed controls manual is an earned-value/project-management manual. They are not controls authority.
- The GE Jenbacher set is machine-specific proprietary/confidential material. It must not become a redistributed generic template library.
- Historical handbooks and example single-line documents can explain concepts but do not establish current adopted code requirements. One example has inconsistent totals, so independently check arithmetic.

## Engineering and release behavior

The workbench must retain inputs, assumptions, source edition/locator, calculation result, reviewer and review state where an engineering decision is made. Insufficient data must be identifiable; software must not fill a missing rating with an invented compliant value. Numeric calculation correctness, source applicability, project-specific review and actual hardware suitability are separate evidence.

Motor sizing/protection requires both Motor Sizing SME and Circuit Protection SME consultation. Controls Engineer Guy and QA Guy are release reviewers; SME opinions alone do not certify construction, safety or code compliance. User safety review remains required by the confirmed workflow. Unsupported vendor/project compatibility claims require real-tool evidence.

## Remaining decisions and implementation limits to record

Hosting and production identity provisioning are no longer required. Portable replay/conflict behavior, database portability, exact export formats/page defaults, project applicability of standards profiles and final engineering release-state rules must be explicit as implementation choices or unresolved decisions. They cannot be described as confirmed user selections. These items do not revoke authorization to build the approved product.

## Acceptance authority

`docs/REQUIREMENTS_ACCEPTANCE.md` maps every requirement to evidence. Completion means the full matrix is exercised and material failures resolved. Planned tests, successful pure-Python tests, source inspection and manual FreeCAD GUI acceptance are different evidence categories. The conveyor demonstration alone does not establish the entire feature set.
