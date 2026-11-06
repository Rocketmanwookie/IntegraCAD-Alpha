# Controls context register

Owner-supplied intake: 25 PDFs and one ZIP. Review was source classification plus
relevant sections, not an assertion that every page of the long books was read.
Original files remain in the owner's Reference Library / OrganizedFiles folders;
no source PDFs or manufacturer geometry are redistributed in this repository.

| Supplied filename | Classification and review boundary |
|---|---|
| 61131-1.pdf | IEC 61131-1:2003. General PLC concepts and system boundaries; front matter/scope reviewed. Not whole-machine safety or US panel sizing authority. |
| 1015962_IEC 61850 Technical Integration Evaluation.pdf | EPRI December 2008 interim report. Introductory/summary sections reviewed; historical power-system integration. |
| Bishop P. IEC 61850 Principles and Applications to Electric Power Sys. 2ed 2023.pdf | Bishop/Nair second edition 2023; front matter/chapter guide reviewed. Secondary power/substation reference. |
| CODESYS Building Automation_en.pdf | Filename mismatch: a personal document, excluded from technical rules and repository contents. |
| PLCopen_Logic_Motion_Safety_version_0.41.pdf | April 2008 working paper. Illustrative motion/safety narratives reviewed; not validated reusable safety circuits. |
| Tuning-nonlinear-state-space-models-using-unconstrained-m_2020_IFAC-PapersOn.pdf | IFAC 2020 model-identification research. Abstract/conclusion excerpts reviewed; background rather than panel sizing authority. |
| 000-Cover-sheet.pdf | Complete one-page example reviewed. Title-block/wire legend reference; example assumptions are not project defaults. |
| 003-Symbols-and-legend.pdf | Complete one-page example reviewed. Symbol/tag reference; selected naming profile still explicit. |
| 010-Power-distribution.pdf | Complete one-page example reviewed. 400 V/50 Hz example; fault level and cable choices unresolved. |
| 030-Control-supply-24-V-DC.pdf | Complete one-page example reviewed. Branch/UPS illustration; example fuse currents and autonomy are not computed defaults. |
| 050-PLC-digital-inputs.pdf | Complete one-page example reviewed. ET 200SP addressing example, not S7-1200 terminal data. |
| 055-PLC-digital-outputs.pdf | Complete one-page example reviewed. Device/relay output documentation; suppression must match actual drivers and loads. |
| 060-PLC-analogue-I-O.pdf | Complete one-page example reviewed. Analog/scaling/shield illustration; shield practice is installation-specific. |
| 070-Safety-circuit.pdf | Complete one-page example reviewed. Dual-channel/feedback illustration; text alone does not establish achieved performance. |
| 300-Panel-general-arrangement.pdf | Complete one-page example reviewed. Layout/style reference, not enclosure sizing evidence. |
| 248688439-Project-Control-System-Manual.pdf | Jefferson Lab 2007 earned-value/project-management manual. Front matter/contents reviewed; PM context, not PLC engineering rules. |
| 273324354-Guide-to-Industrial-Control-Panels.pdf | Siemens North American panel guide, November 2010. Preface/contents reviewed; historical code editions. |
| 348645557-Single-Line-Diagram.pdf | Six-page 2016 exercise reviewed. Worked arithmetic has inconsistencies; not a calculation truth fixture. |
| 355173407-Electrical-Schematics.pdf | 2007 sourcebook chapter; introductory excerpts reviewed. Conceptual schematic-reading reference. |
| 490683461-Introduction-to-Industrial-control-panels-for-USA-EU-pdf.pdf | Siemens 2013/2014 seminar; introductory/disclaimer material reviewed. US/IEC comparison with historical rules. |
| 511308608-Electrical-Wiring-Diagram-Books-PDF.pdf | Square D 1993 material; front matter and diagram excerpts reviewed. Conceptual circuits, not selected modern hardware; source remains local. |
| 692883492-All-panel-drawings.pdf | GE Jenbacher 2018 machine-specific set; title/legend excerpts reviewed. Restricted source; no diagrams/library assets copied. |
| 808554874-Simcona-Guide-to-Control-Panel-Engineering-V1.pdf | 2023 commercial guide; selected enclosure/layout/wiring excerpts reviewed. Checklist context, not a normative rule table. |
| 901827498-Motor-Control-Panel-Technical-Guide.pdf | Schneider 2012 technical guide; selected protection and SCCR excerpts reviewed. Historical manufacturer explanation; current combinations require separate evidence. |
| 61114729-Bang-Gia-Plc-Siemens-s7-1200.pdf | Both pages reviewed. Third-party 2011 price list; historical product seed, not current price/compatibility/terminal authority. |
| Siemens_S7-1200_PLCopen_XML_Builder_v0.2.0.zip | README, notices/license, catalog header, engineering logic and validation reports reviewed without executing archive code. Contains separate 104-product 2017 snapshot. Old validation claims were not accepted as current tests. |

## Current profile and product metadata checks

- NFPA's official page identifies NFPA 79:2024 as current:
  https://www.nfpa.org/codes-and-standards/nfpa-79-standard-development/79?tab=3
- UL's official catalog identifies UL 508A edition 3, revised June 26, 2025:
  https://www.shopulstandards.com/ProductDetail.aspx?productId=UL508a
- User selected the newest NFPA basis and made UL 508A optional. These metadata
  checks do not supply the standards' full normative rule content.
- Current Siemens G2 CPU/module fact sources, dates and locators are carried in
  `examples/siemens-g2-catalog.json`. Classic and G2 hardware remain distinct.
- A real electro-enhanced model export still needs inspection before claiming
  support for its original terminal metadata encoding.

## Review policy

Every electrical proposal must distinguish supplied facts, calculated results,
missing inputs and engineer-reviewed decisions. Motor/protection work receives
joint discipline review. Project safety review belongs to the owner with controls
engineering input. Examples, diagrams, labels and passing software tests do not
establish regulatory certification or an achieved safety performance level.
