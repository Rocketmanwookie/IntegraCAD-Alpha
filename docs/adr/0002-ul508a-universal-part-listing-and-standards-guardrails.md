# UL 508A universal part listing gate and standards profile guardrails

Status: accepted

When a project enables UL 508A, the parts database and every exported PDF/BOM must enforce a **UL 508A Listing Gate**: all parts must carry verified UL 508A Listed/Recognized metadata, and any part lacking that evidence must surface as an explicit blocker rather than silently passing. Simultaneously, **NFPA 79:2024** implementation rules and other controls standards (UL 508A, IEC 60204-1, NEC, ISO 13849-1 Category 3, and NEC hazardous-location rules) must sit behind explicit **Standards Profile Guardrails** so normative tables, wire conventions, or ordinary-location hardware never silently cross standard boundaries.

## Consequences

- Parts-database records and PDF schedules must carry explicit certification/listing fields (agency, listing type, UL file/category code, edition/source) plus hazardous-location suitability metadata.
- Standards research and guardrail definitions are vetted by the Controls Engineering SME across four tracked cases (UL 508A, NFPA 79 + cross-standard guardrails, Category 3 safety, and explosion-proof/hazardous environments) before normative rules are enabled in code.
