# Agent roster and delegation

Source: the prior project's canonical 27-role charter and roster, read during planning. Roles retain their specialties; prior project names, smallest-MVP language and historical catalog counts are not new Alpha requirements. The approved complete Alpha scope governs. All report to Tony CAD.

At most four agents run concurrently: Tony CAD plus three specialists. Assignment of a role does not mean a separate agent is currently running. Specialists may execute in successive waves; independent review must remain separate from implementation of the reviewed surface.

| Role ID | Role / Alpha responsibility | Planned wave |
|---|---|---|
| tony_cad | Project manager; scope, architecture contracts, integration and evidence-backed completion | All |
| integration_scout | Verify SDK/addon versions, installation and license provenance | Foundation/integration |
| cad_asset_scout | Locate accessible terminal-visible vendor assets; coordinate access failures with user | Assets |
| python_guy | Pure Python domain logic, identity, graph validation and engineering services | Domain |
| gui_expert | PySide dialogs, task panels, ViewProviders, forms and I/O manager | FreeCAD/UI |
| backend_guy | Transactions, command plumbing, serialization, persistence and export adapters | Domain/integration |
| schema_guy | Data contracts, schema/migrations, structured-format validation | Foundation/domain |
| web_interface_guy | ACTIVE: portable submission/review UI and optional authenticated service; hosted deployment no longer required | Service |
| cad_asset_importer | Normalize STEP/IGES/FCStd and electro metadata; manual mapping fallback | Assets |
| panel_builder | Native panel/rail/DIN-daughter placement, ducts/strips and typed components | Physical model |
| qa_guy | Independent correctness, security, persistence and documentation review | Review |
| freecad_guy | Native lifecycle, commands, GUI, transactions and FCStd acceptance | FreeCAD/review |
| controls_engineer_guy | Joint requirements, engineering graph, wire-table verification, catalog and output truthfulness | All engineering/review |
| docu_nerd | Architecture/spec/plan and public API documentation fidelity | All/docs |
| historian | Changelog and why-decisions history | All/docs |
| readme_guy | Installation, repository discovery and quick-start | Docs/handoff |
| manual_guy | End-user tutorials and actual GUI acceptance evidence | UI/review/docs |
| iec_electrical_standards_sme | IEC naming/symbols and applicable IEC source interpretation | Engineering consultation |
| nfpa_jic_standards_sme | NFPA 79/JIC and US profile interpretation; distinguish IEC conventions | Engineering consultation |
| siemens_s7_1200_sme | Classic/G2 family boundaries, actual catalog compatibility and sizing constraints | Catalog/configuration |
| freecad_api_sme | FeaturePython, Addon Manager and Cables API consultation | Foundation/integration |
| standards_adapter_sme | Official structured-format contract review where used | Serialization |
| competitor_format_adapter_sme | Proprietary compatibility review; real-tool evidence before any claim | Bounded consultation |
| conductor_sizing_code_sme | Conductor/load/ambient/voltage-drop/fault inputs and source-backed sizing | Engineering consultation |
| circuit_protection_sme | Breaker/fuse/overload/coordination/SCCR; joint motor review | Engineering consultation |
| motor_sizing_sme | Motor/VFD/servo branch and overload sizing; joint protection review | Engineering consultation |
| vendor_catalog_sme | Exact variant, current source, CAD/electro assets and permitted access | Catalog/assets |

## Coordination rules

- Consult Vendor Catalog SME before acquiring a new vendor variant. Preserve credentials outside source control; use permitted access; check redistribution rights.
- Asset expectation is electro-enhanced terminal geometry/metadata where available, not arbitrary recognition. Never silently claim missing semantics were imported.
- Every DIN-compatible clipped component is owned by its specific DIN rail; electrical identities survive reparenting.
- Motor and protection sizing requires both corresponding SMEs. Record source title/date/locator, conclusion, uncertainty and reviewer disposition.
- Controls Engineer Guy verifies software-populated wire schedules; the user reviews safety in consultation with that role.
- QA Guy and Controls Engineer Guy are release-review roles. SME consultation does not itself approve construction, safety or compliance.
- Preserve the older checkout with its uncommitted work. Only verified reusable components may be copied into Alpha with provenance.
- Hosted service availability, dependency integration and manual FreeCAD acceptance are demonstrated separately from pure-Python tests.
- Completion requires all original feature families, not only the conveyor baseline or working toolbar.

## Owner-requested extension — Digital Design

The owner added **Digital Design** during implementation. This is an additional
role beyond the inherited 27-role roster. It owns original toolbar/preference SVG
artwork, current FreeCAD aesthetic matching, 24px-primary multi-size review and
asset provenance. GUI Expert owns bindings; QA owns native/resource verification.
Persistent definition: [Digital Design role](agents/digital_design/ROLE.md).
Delivered design and mapping: [Icon design](ICON_DESIGN.md).
