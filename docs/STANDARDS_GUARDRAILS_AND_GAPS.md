# Standards Guardrails, Controlled Load Model & Knowledge-Gap Register

**Vetted by:** Controls Engineering SME (with codebase & reference audit by Standards Research Agent)  
**Date:** 2026-11-23  
**Scope:** Architectural guardrails for IntegraCAD Alpha's four primary standards/hazard cases, canonical **Controlled Load** & **Motor Plate** data model, and explicit primary-standard knowledge gaps.

> **Acceptance Boundary:** All guardrails and checks described here produce structured evidence inside an **Acceptance Documentation Package** for a qualified engineer to review. Software output never self-certifies UL 508A listing, NFPA 79 compliance, NEC compliance, or achieved ISO 13849-1 Performance Level / Category.

---

## 1. The Four Vetted Standards & Hazard Cases

### Case 1: UL 508A (Edition 3, Revised June 26, 2025)
- **Current Codebase Gap:** Project intake stores a UL 508A toggle, but `integracad/parts.py`, `integracad/panel_configurator.py`, `integracad/engineering.py`, and `integracad/exports.py` do **not** enforce UL 508A listing metadata on every part or emit a UL 508A component audit table in exported PDFs.
- **Required Guardrails (`UL 508A Listing Gate`):**
  1. When `ul508a_enabled == True`, every physical part must record `ul_status` (`UL_Listed | UL_Recognized`), `ul_ccn`, `ul_file_number`, `ul_standard`, and structured `source`. Any `Unlisted`/`Unverified` part triggers `blocked_ul508a_defect`.
  2. Every `UL_Recognized` (backward-UR) component requires populated `ul_conditions_of_acceptability` and explicit reviewer sign-off (`coa_reviewed == True`).
  3. **UL 1077 Hard Block:** `UL 1077` (`QVNU2`) supplementary protectors are blocked from Feeder or Branch-Circuit OCPD (`BCOPD`) slots; permitted strictly downstream of a UL 489 (`DIVQ`) breaker or UL 248 (`JDDZ`) fuse.
  4. **Feeder vs. Branch SCCR (Supplement SB):** Classify every power edge into **Feeder** (line side of final BCOPD) vs **Branch** (load side of final BCOPD). Never silently apply feeder current-limiting fuse/transformer let-through uplift without a primary-sourced table, upstream topological proof, and CoA compatibility check. Panel SCCR = $\min(\text{effective feeder SCCRs}, \text{effective branch SCCRs}, \text{OCPD IR})$; block readiness if `panel_sccr_ka < available_fault_ka`.
  5. **One-Port SPDs & Class 2 Sources (Rev. 2025-06-26):** Require explicit `sccr_ka` on power-connected one-port SPDs (`VZCA`), and allow Class 2 control circuits only from verified Class 2 sources.
  6. **PDF Output Gate:** Embed a UL 508A Component & SCCR Audit Schedule in every exported PDF, stamping `BLOCKED — UNRESOLVED UL 508A DEFECTS` whenever defects remain.

### Case 2: NFPA 79:2024 & Cross-Standard Isolation Guardrails
- **Current Codebase Gap:** `integracad/infeed_proposal.py` and `integracad/engineering.py` leave NFPA 79 wire colors, voltage ceilings, E-stop categories, and cross-standard conflict checks unimplemented.
- **Required Guardrails (`Standards Profile Guardrail`):**
  1. Store a composite, non-conflated profile tuple on `CI_Project`: `(machinery_standard, panel_construction_standard, installation_code, device_naming_convention)`.
  2. **Zero Silent Fallback:** Every rule lookup requires an exact `(standard_id, edition, clause_locator)` match and raises `ProfileConflictError` on mismatch.
  3. **Neutral vs. DC Blue Collision Guard:** Under NFPA 79:2024 §13.2, **Blue** = ungrounded DC control and **White/Gray** = grounded AC neutral (whereas IEC 60204-1 uses Light Blue for AC neutral). Hard-block mixing IEC neutral/DC wire colors into NFPA 79 schedules.
  4. **AWG/SCCR vs. $\text{mm}^2/I_{cu}$ Isolation:** Never substitute IEC $I_{cu}/I_{cs}$ for UL 508A SCCR or mix $\text{mm}^2$ tables into US UL 508A schedules without verified dual-rated evidence.
  5. **Stricter-Wins Composition:** When NFPA 79:2024 and UL 508A are both active, NFPA 79 machinery mandates (mandatory main disconnect, mandatory E-stop Cat 0/Cat 1 with Cat 2 hard-blocked, §7.8.1 mandatory SPD when safety circuits exist, §10.2/10.3 operator colors, §4.10 cybersecurity notice, Ch. 16–18 nameplate/test sheets) are never relaxed by UL 508A panel-only exemptions.
  6. **IEC Naming Isolation:** IEC 81346 device tags (`-Q1`, `-K1`, `-F1`, `-M1`, `-S1`) govern tag formatting only and never activate IEC electrical sizing rules on US panels.

### Case 3: Category 3 Safety Classification (ISO 13849-1)
- **Current Codebase Gap:** `project_intake_dialog.py` has a `safety_category_3_requested` checkbox and `engineering.py:safety_summary()` checks safety record kinds, but there is no topological dual-channel check, EDM mirror-contact check, CCF checklist, or hard block preventing standard non-fail-safe S7-1200 I/O from being used in a safety path.
- **Required Guardrails:**
  1. Require dual-channel redundancy (`Channel A` + `Channel B`) across Input → Logic → Output so a single fault cannot cause loss of the safety function.
  2. Require mechanically linked / force-guided NC mirror contacts wired into **EDM feedback** for electromechanical safety contactors, plus monitored manual reset (separate from machine Start).
  3. Attach an ISO 13849-1 **Annex F Common Cause Failure (CCF)** verification checklist (≥ 65 / 100 target) to every Cat 3 safety circuit.
  4. **Hard Block on Standard S7-1200 I/O:** Standard non-fail-safe CPUs (`6ES7214-1AH50-0XB0`) and standard SMs (`SM 1221`, `SM 1222`) have `safety_rated = False` and MUST be hard-blocked from `FDI`/`FDO` or any safety shutdown path. Valid Cat 3 logic solvers are strictly external safety relays/controllers OR certified **S7-1200 Fail-Safe F-CPUs** (e.g., `1214FC` + `SM 1226`, generation-locked).
  5. Lock `certified = False`, `achieved_pl = None`, `achieved_category = None` across all outputs; software records architectural traceability only.

### Case 4: Explosion-Proof & Hazardous Environment Builds
- **Current Codebase Gap:** `project_intake_dialog.py` has an `explosion_proof_requested` checkbox and `infeed_proposal.py` warns if classification text is blank, but there is no NEC Art. 500 vs 505/506 model, no purge/IS/NEMA 7-9 architecture enforcement, no IS entity-parameter check, and no block against ordinary-location parts.
- **Required Guardrails:**
  1. Strictly separate **NEC Art. 500 (Class/Division/Group/T-code)** from **NEC Art. 505/506 (Zone/Gas-Dust Group/T-code)** — never silently translate Div 1 ↔ Zone 1/Zone 0.
  2. Require an explicit protection strategy when classified:
     - **Strategy A — Explosion-Proof / Dust-Ignitionproof (NEMA 7/9, UL 1203):** Closed-box thermal budget (no open filter fans), UL 1203 operators, T-code surface-temp compliance, and NEC 501.15 conduit seal-offs.
     - **Strategy B — Purged & Pressurized (NFPA 496 Type X, Y, Z):** Type X (Div 1 → Unclassified) requires automatic main power cut-off on pressure loss; Type Y (Div 1 → Div 2) STILL blocks ordinary-location parts (requires Div 2 / UL 121201 nonincendive inside); Type Z (Div 2 → Unclassified) requires continuous pressure-loss alarm, pre-purge, and conduit pressure seals.
     - **Strategy C — Intrinsic Safety (NEC Art. 504 / UL 698A):** Enforce all five entity-parameter inequalities ($U_o \le U_i$, $I_o \le I_i$, $P_o \le P_i$, $C_o \ge C_i + C_{\text{cable}}$, $L_o \ge L_i + L_{\text{cable}}$), dedicated IS ground bar for Zener barriers, light-blue ducts/terminals, and physical partition / 50 mm spacing from non-IS circuits.
  3. **Hard Block Ordinary-Location Parts:** Any part with `hazloc_rating == "ordinary"` (including standard S7-1200 hardware) is blocked in a classified area unless placed inside a validated NFPA 496 Type X or Type Z pressurized enclosure with complete purge interlock/alarm and seal hardware.

---

## 2. Controlled Loads & Motor Plate Data Model

Driven power circuits use canonical term **Controlled Load** (migrating legacy `CI_ManagedLoad` via expand–contract) backed by a structured **Motor Plate** record (`motor_plate`) separating:
- **Source provenance** (`nameplate_photo | vendor_datasheet | engineer_estimate_unapproved`, manufacturer, model, document/locator)
- **Electrical ratings** (`supply_type`, `phases`, `rated_voltages_v`, `connected_voltage_v`, `frequency_hz`, `nameplate_fla_a`, `nec_table_flc_a` + `nec_flc_source`, `rated_shaft_power`, `service_factor`, `nema_code_letter`, `locked_rotor_amps_a`, `nema_design_letter`, `iec_duty_cycle`, `nominal_rpm`, `poles`, `efficiency_pct`, `power_factor`, `continuous_duty`) — strictly separating mechanical shaft power from electrical input watts, and keeping `nameplate_fla_a` (overload sizing) distinct from `nec_table_flc_a` (branch conductor & SCPD sizing).
- **Thermal/insulation** (`insulation_class`, `ambient_rating_c`, `altitude_rating_m`, `inverter_duty_rated`, `embedded_thermal_sensor` — preventing PTC thermistors from auto-mapping to RTD PLC cards).
- **Brake & feedback** (`has_holding_brake`, `brake_voltage_v`, `brake_current_a`, `brake_fail_safe`, `feedback_device` — feeding 24 VDC PSU or AC brake branch demand).
- **Mechanical/environment** (`enclosure_type`, `ip_nema_rating`, `hazloc_rated`, `hazloc_class_div_zone`, `t_code`).

Seven canonical Controlled Load branch categories mapped by the **Configurator**:
1. `dol_motor` — Direct-On-Line motor (reversing/non-reversing; UL 489/248 or Type E/F + AC-3 contactor + overload + in-sight disconnect)
2. `vfd_motor` — VFD-driven motor (drive-specified upstream OCPD for SCCR, early-break local disconnect aux, multi-motor external OLs, optional line reactor / dV/dt filter / braking resistor w/ NC thermal cutout, PROFINET or analog/DI + optional dual-channel STO)
3. `servo_axis` — Servo motor w/ or w/o brake (drive-specified OCPD, STO/SBC, external brake relay/24 VDC load accounting, motion limits/feedback)
4. `hydraulic_power_unit` — Hydraulic motor / HPU (high-inertia start check, oil temp/level/filter/pressure I/O, unloading solenoid, stored accumulator energy bleed verification)
5. `pump_motor` — Process / fluid pump motor (dry-run/underload jam protection, seal-leak/pressure interlocks, washdown NEMA 4X disconnect)
6. `resistive_heater` — Heat strip / high-current resistive load (125% continuous sizing factor, AC-1 contactor or SSR/SCR + $I^2t$ semiconductor fuse + **mandatory independent mechanical high-limit overtemperature contactor**)
7. `solenoid_valve_contactor` — Solenoid/valve/contactor load (inrush vs holding VA/A, flyback diode / RC snubber requirement, mandatory interposing relay when coil exceeds S7-1200 DO current/voltage limits)

---

## 3. Primary-Standard Library Coverage & Remaining Knowledge Gaps

The background Standards Research Agent audited `/run/media/egrantjr/My Passport/FileGarage/Libraries/Automation and Controls` and confirmed the following split between **available local primary/manufacturer references** and **still-missing primary normative editions**:

### Available in Owner's External Automation & Controls Reference Library
- **NEC / Electrical Safety & Calculations:** `782858017-04-QCDD-Electrical-NFPA-70-National-Electrical-Code.pdf` (NFPA 70 / NEC Art. 409, 430, 500–506), `746412558-Electrical-Safety-NFPA-70E-2023-MINSUR.pdf` (NFPA 70E 2023), `655147124-Electrical-Installation-Calculations-Basic.pdf`, `692754632-2017-Calculations-for-the-Electrical-Exam-by-Tom-Henry.pdf`.
- **Functional Safety & Guard Interlocks (Case 3):** `Siemens - S7-1200 Functional Safety Manual - V4.6 - A5E03470344-AC - 2022.pdf`, `PLCopen - Safety Software - Part 1..4`, `BS EN ISO 14119 - Interlocking Devices Associated with Guards - 2013.pdf`, `plc_motion_safety_standards_table.pdf`.
- **Siemens S7-1200 & Machine Templates:** `s71200_system_manual_en-US.pdf`, `Siemens - Machine Template for Production Machines - V1.1.1.pdf`, `Siemens - SIMATIC PCS 7 - Catalog ST PCS 7 - July 2024.pdf`.

### Still Missing Primary Normative Texts (Verify Before Encoding Numeric Tables in `rules/*.json`)
1. **UL 508A (Ed. 3, Rev. 2025-06-26):** Direct primary UL 508A text is not in the library — still need exact Table 25.1 wire bending space, Tables SB4.1–SB4.4 SCCR defaults & fuse/transformer let-through limits, Section 66 control-circuit exceptions, Sections 31/32/42 feeder/branch sizing, Table 15.1 EGC, and 2025-06-26 ferrule/VSD/one-port SPD transition rules.
2. **NFPA 79:2024:** Direct NFPA 79:2024 text is not in the library — still need exact §12.5–12.6 min gauges/ampacity, §7.2–7.3 motor protection, §13.2 striping exceptions, and §18.2–18.7 test acceptance pass thresholds.
3. **IEC 60204-1 / IEC 61439-1:** $\text{mm}^2$ ampacity and $I_{cu}/I_{cs}$ coordination clauses when an IEC profile is selected.
4. **ISO 13849-1 / ISO 13849-2 primary tables:** Exact Annex K $PL$/$PFH_d$ lookup tables and ISO 13849-2 fault exclusion tables (dual-channel 1oo2, EDM, and Annex F 65-pt CCF guidance are covered via the Siemens S7-1200 Safety Manual & PLCopen Part 1).
5. **NFPA 496 & UL 698A / UL 1203 / UL 121201:** Exact purge volume-exchange/pressure-differential tables and UL 698A IS partition/spacing text (NEC Art. 500–506 & 501.15 are available via the local NFPA 70 PDF).
6. **Siemens S7-1200 G2 Primary Datasheets:** Remaining G2 CPUs (`1212C`, `1214FC`, `1215FC`), `SM 1226`, `CM`s, per-common/per-point DO current limits, ambient derating, PROFINET device limits, and real vendor EPLAN/CAx terminal metadata (local `s71200_system_manual_en-US.pdf` must be checked for Classic vs. G2 edition).
