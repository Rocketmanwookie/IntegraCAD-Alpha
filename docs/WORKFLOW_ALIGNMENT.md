# Workflow alignment

`workflow.toml` is the governing stage model for IntegraCAD Alpha. The workbench uses these stages in this order:

1. Project Intake
2. I/O Definition
3. Managed Loads
4. PLC Configuration
5. Power Analysis
6. Enclosure Layout
7. Drawing Generation
8. Machine Placement
9. Wire Schedule
10. Bill of Materials

The workflow is a planning and navigation model. A stage can display draft output while required information remains unresolved. In particular, drawings generated before machine placement and wire scheduling must identify their estimated or missing wire facts.

The following user-directed rules apply to every stage:

- Actual I/O is the single place to create and review controller channels. Function/device prompts do not create channels.
- Managed loads cover motor and other driven load circuits separately from controller I/O.
- Hardware selection must meet explicit I/O demand plus 20 percent spare capacity for AI, AO, DI, and DO.
- IEC device naming is used throughout.
- Power, conductor, protection, safety, hazardous-location, and enclosure results require their stated inputs, source-backed rules, and engineer review. The workflow's placeholder factors do not by themselves prove code compliance or construction suitability.
- Rail-mounted parts are children of their specific DIN rail in the project tree.

Current implementation work must close each stage's stated inputs and outputs before claiming that stage complete. `docs/REQUIREMENTS_ACCEPTANCE.md` records the implementation evidence and remaining acceptance work.
