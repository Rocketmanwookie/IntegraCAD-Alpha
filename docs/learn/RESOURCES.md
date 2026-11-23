# Industrial Controls Standards Resources

## Knowledge

- [NFPA 79:2024 — Electrical Standard for Industrial Machinery](https://www.nfpa.org/codes-and-standards/nfpa-79-standard-development/79?tab=3)
  Primary US industrial machinery electrical baseline. Use for: main disconnects, wire colors (Ch. 13), operator colors (Ch. 10), mandatory SPD on safety circuits (§7.8.1), stop categories, and Ch. 17/18 documentation/testing.
- [UL 508A (Edition 3, Rev. 2025-06-26) — Standard for Industrial Control Panels](https://www.shopulstandards.com/ProductDetail.aspx?productId=UL508a)
  Primary North American industrial control panel construction standard. Use for: UL Listed/Recognized component requirements, CoA review, UL 1077 vs UL 489/248 rules, Table 25.1 bending space, and Supplement SB SCCR calculations.
- [ISO 13849-1 — Safety of Machinery: Safety-Related Parts of Control Systems](https://www.iso.org/standard/73481.html)
  Primary functional safety architecture standard. Use for: Category 3 dual-channel redundancy, single-fault tolerance, EDM, MTTFd, DCavg, and Annex F Common Cause Failure (CCF) scoring.
- [NFPA 70 (NEC) Articles 409, 430, 500, 504, 505, 506 & NFPA 496](https://www.nfpa.org/codes-and-standards/nfpa-70-standard-development/70)
  Primary US electrical installation code for industrial control panels, motor circuits, hazardous locations (Class/Div & Zones), intrinsic safety (Art. 504), and purged/pressurized enclosures (NFPA 496).
- [Siemens SIMATIC S7-1200 G2 System Manual Collection (V20)](https://docs.tia.siemens.cloud/r/simatic_s7_1200_g2_manual_collection_enus_20)
  Primary manufacturer specifications for S7-1200 G2 CPUs, signal modules, 5 V backplane expansion budgets, and fail-safe vs. standard CPU boundaries.
- **Owner Local Reference Library:** `/run/media/egrantjr/My Passport/FileGarage/Libraries/Automation and Controls`
  Audited by the background Standards Research Agent. Key local PDFs present: `782858017-04-QCDD-Electrical-NFPA-70-National-Electrical-Code.pdf` (NFPA 70/NEC), `746412558-Electrical-Safety-NFPA-70E-2023-MINSUR.pdf` (NFPA 70E), `Siemens - S7-1200 Functional Safety Manual - V4.6 - A5E03470344-AC - 2022.pdf`, `PLCopen - Safety Software - Part 1..4`, `BS EN ISO 14119 - Interlocking Devices Associated with Guards - 2013.pdf`, `s71200_system_manual_en-US.pdf`, and electrical calculation guides.
- **Repo Canonical Specs:** `../../GLOSSARY.md`, `../ControlPanelStandard.md`, `../STANDARDS_GUARDRAILS_AND_GAPS.md`
  Project domain vocabulary, 13-subsystem panel standard, and SME-vetted guardrail contracts.

## Wisdom (Communities)

- [r/PLC](https://www.reddit.com/r/PLC/)
  Active practicing industrial controls engineers and UL 508A panel builders. Use for: real-world panel-shop inspection feedback, Siemens S7-1200 caveats, and field troubleshooting wisdom.
- [Control.com Automation & Controls Forum](https://control.com/forums/)
  Long-running peer community for machinery safety, hazardous areas, and motor control practice. Use for: architectural sanity checks and field failure lessons.

## Gaps

- Primary normative PDFs still **absent** from the external Reference Library: **UL 508A Ed. 3 Rev. 2025-06-26** (Table 25.1 wire bending space, Supplement SB4.1–SB4.4 SCCR/let-through tables, Section 66), **NFPA 79:2024** (§12.5–12.6 gauges/ampacity, §18 test pass thresholds), **NFPA 496** purge tables, **UL 698A / UL 1203 / UL 121201**, and **IEC 60204-1**. Do not encode numeric lookup tables for those clauses until primary text is verified.
