# Control Panel Standard (`ControlPanelStandard.md`)

**Authority & Acceptance Boundary:** This document is IntegraCAD Alpha's canonical **Control Panel Standard** defining every component subsystem, required parts-database field, recognized non-PLC industry-leader manufacturer category, and good panel-building practice rule aligned with **NFPA 79:2024** (baseline) and **UL 508A Edition 3, Rev. 2025-06-26** (optional profile), while keeping **IEC 60204-1 / IEC naming** explicitly isolated. All outputs built against this standard constitute an **Acceptance Documentation Package** handed to a qualified engineer for review—software output never self-certifies UL listing, code compliance, or achieved machine-safety performance.

---

## 1. Universal Parts-Database Contract

Every catalog part and placed physical component must carry baseline provenance, electrical, thermal, and compliance fields in addition to role-specific facts:

- **Identity, Provenance & Geometry:** `article_number`, `manufacturer`, `family_generation` (e.g., `S7-1200 G2` vs `S7-1200 Classic`), `roles`, `review_status` (`needs_review | engineer_approved | blocked`), structured `source` (`url`/`document`, `revision`/`locator`, `checked_date`), physical dimensions (`width_mm`, `height_mm`, `depth_mm`, `weight_kg`), `mounting_type` (`DIN_35x7.5 | DIN_35x15 | backplate_screw | enclosure_cutout | enclosure_wall | busbar_mount | chassis`), `clearances_mm` (`top`, `bottom`, `left`, `right`, `front`), `geometry_basis` (`electro_enhanced_cad | vendor_step_manual_terminals | dimensional_envelope`), and thermal specs (`heat_loss_w`, `ambient_min_c`, `ambient_max_c`, `derating_curve_source`).
- **Electrical & SCCR Ratings:** `rated_voltage` (`straight` vs `slash`, e.g., 480 V vs 480Y/277 V), `rated_current_a`, `frequency_hz`, `interrupting_rating_ka` (for OCPDs), `sccr_ka`, `sccr_rated_voltage_v`, `sccr_basis` (`marked | table_sb4_1_default | tested_combination | excluded_control_class2`), `sccr_source`, and `required_upstream_ocpd`.
- **Mandatory UL 508A Listing Gate Fields (required on EVERY part when UL 508A is enabled):**
  - `ul_status`: `UL_Listed | UL_Recognized | Unlisted | Unverified`
  - `ul_ccn`: UL Category Control Number (e.g., `DIVQ`, `WJAZ`, `JDDZ`, `NLDX`, `NMFT`, `NKCR`, `XCFR2`, `QQFU2`, `QVNU2`, `NRAQ`, `VZCA`, `NITW`)
  - `ul_file_number`: e.g., `E123456`
  - `ul_standard`: e.g., `UL 489`, `UL 508`, `UL 1077`, `UL 1059`, `UL 61800-5-1`, `UL 61010-2-201`, `UL 248`
  - `ul_conditions_of_acceptability`, `coa_reviewed`, `coa_reviewer_disposition` (mandatory whenever `ul_status == UL_Recognized`)
- **Hazardous Location & Safety Fields (when applicable):**
  - `hazloc_rating`: `ordinary | Class_Div | Zone | associated_apparatus_IS`, plus `hazloc_classes`, `hazloc_groups`, `t_code`, and Intrinsic Safety `entity_parameters` (`Uo/Io/Po/Co/Lo` or `Ui/Ii/Pi/Ci/Li`).
  - `safety_rated` (`false` by default), `safety_standards`, `max_iso13849_category`, `max_pl`, `sil_capability`, `b10d_or_pfhd_source`.

---

## 2. Complete Control Panel Subsystems & Required Parts (13 Subsystems)

Existing roles in `integracad/panel_configurator.py` are marked **`[EXISTING]`**; additional roles required for a complete industrial control panel are marked **`[NEW ROLE]`**.

### Subsystem 1: Enclosure & Mechanical
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Industrial Enclosure** | `enclosure` **`[EXISTING]`** — Structural & environmental protection (UL 508A / UL 50E / NFPA 79 Ch. 11). | `nema_ul_type` (`1, 12, 3R, 4, 4X`), `ip_rating`, `material`, `width_mm`, `height_mm`, `depth_mm`, `usable_depth_mm`, `lockable`, `conductive_w_per_k`. | Rittal, Hoffman (nVent), Saginaw Control & Engineering, Hammond, Fibox, Stahlin |
| **Subpanel / Backplate** | `backplate` **`[EXISTING]`** — Removable mounting plane supporting heavy loads and bonding continuity. | `width_mm`, `height_mm`, `thickness_mm`, `material`, `finish`, `compatible_enclosure_articles`. | Rittal, Hoffman (nVent), Saginaw, Hammond |
| **DIN Rails (35×7.5 & 35×15 mm)** | `din_rail` **`[EXISTING]`** — EN/IEC 60715 rail enforcing **DIN Rail Ownership** (`Panel → DIN rail → component`). Heavy loads require 35×15 mm or direct backplate bolts. | `profile` (`TS35x7.5, TS35x15`), `slotted`, `length_mm`, `material`, `ul_grounding_rated`. | Phoenix Contact, Weidmüller, WAGO, Panduit |
| **DIN Rail End Clamps & Standoff Brackets** | `din_accessory` **`[NEW ROLE]`** — Prevents lateral creep under vibration; angled/elevated standoffs improve wire access. | `accessory_type` (`end_clamp, angled_bracket, riser`), `compatible_rail_profiles`, `width_mm`. | Phoenix Contact, Weidmüller, WAGO, Panduit |
| **Gland Plates, Conduit Hubs & Cable Glands** | `cable_entry` **`[NEW ROLE]`** — Preserves enclosure UL/NEMA environmental seal at every wall penetration. | `entry_type`, `trade_size_or_cable_range_mm`, `nema_ul_type`, `ip_rating`, `cutout_dims_mm`. | Roxtec, icotek, Hubbell, Crouse-Hinds (Eaton), Thomas & Betts (ABB), Hoffman |
| **Mechanical Accessories & Fasteners** | `fastener` **`[EXISTING]`** + `enclosure_accessory` **`[NEW ROLE]`** — Plinths, lifting eyes, door stays, mounting feet, cage nuts, serrated star bonding washers. | `standard`, `diameter`, `length`, `material`, `serrated_bonding`, `load_rating_kg`. | Rittal, Hoffman, Southco, PennEngineering |

### Subsystem 2: Main Infeed & Disconnecting Means
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Main Supply Disconnecting Means** | `disconnect` **`[EXISTING]`** — Single-point isolation opening all ungrounded conductors simultaneously; LOTO padlockable OFF only (NFPA 79 §5.1, NEC 409/430.102). | `disconnect_type` (`UL98_fusible, UL489_mccb, UL489_mcs, UL98_nonfused`), `poles`, `rated_voltage_v`, `rated_current_a`, `hp_ratings`, `interrupting_rating_ka`, `sccr_ka`, `max_padlocks`. | Eaton, Schneider Electric (Square D), ABB, Siemens (Sentron/Sirius switchgear), Allen-Bradley, Socomec |
| **Rotary/Flange Handle, Shaft & Door Interlock** | `interlock` **`[EXISTING]`** — Prevents opening door while main disconnect is ON, with qualified-person defeat and padlocking OFF (NFPA 79 §5.1 / §6.2.2). | `compatible_articles`, `actuation_style`, `nema_ul_type`, `defeatable`, `padlock_count`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Socomec, Rittal |
| **Line-Side Barriers & Incoming Power Lugs** | `line_side_shroud` **`[NEW ROLE]`** — IP20 finger-safe guarding of live line-side terminals when main disconnect is OFF and door is open (NFPA 79 §6.2.2). | `compatible_disconnect_or_lug`, `ip_rating`, `wire_range_awg`, `torque_nm`, `cu_al_conductor_rating`. | Eaton, Schneider Electric, ABB, Ilsco, Marathon Special Products, ERICO (nVent) |
| **Excepted-Circuit Secondary Disconnect** | `excepted_disconnect` **`[NEW ROLE]`** — Isolates circuits remaining live when main disconnect is OFF (NFPA 79 §5.2); mandates orange wiring and warning placards. | `poles`, `rated_voltage_v`, `rated_current_a`, `lockable`, `orange_marking_required`. | Eaton, Schneider Electric, ABB, Socomec |

### Subsystem 3: Power Distribution & Circuit Protection
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Power Distribution Blocks (PDBs) & Busbars** | `power_distribution_block` **`[NEW ROLE]`** — Splits main feeder cleanly without lug stacking; finger-safe IP20 and verified UL 1953 / UL 1059 SCCR to avoid a 10 kA Table SB4.1 bottleneck. | `poles`, `line_wire_range_awg`, `load_ports_wire_range_awg`, `rated_voltage_v`, `rated_current_a`, `sccr_ka`, `required_upstream_ocpd`, `ul_standard`, `finger_safe`. | Mersen, Marathon Special Products, Eaton Bussmann, Phoenix Contact, Rittal (RiLine), Wöhner |
| **Feeder & Branch Circuit Breakers (UL 489)** | `circuit_breaker` **`[EXISTING]`** — Primary overcurrent and short-circuit protection (`DIVQ`). Strictly separates fixed trip from sourced adjustable trip settings. | `poles`, `rated_voltage_v`, `rated_current_a`, `protection_type` (`fixed, adjustable`), `trip_settings_a`/`trip_range_a`, `trip_source`, `trip_curve`, `interrupting_rating_ka`, `current_limiting`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Phoenix Contact |
| **Feeder & Branch Fuses & Fuse Holders** | `fuse_assembly` **`[NEW ROLE]`** — Current-limiting UL 248 fuses (`JDDZ`: Class J, CC, RK1, RK5, T, L) + UL 4248 rejection blocks; key for UL 508A Supplement SB let-through coordination. | `fuse_class`, `poles`, `rated_voltage_v`, `rated_current_a`, `interrupting_rating_ka`, `current_limiting`, `let_through_table_source`, `blown_fuse_indication`. | Littelfuse, Mersen, Eaton Bussmann |
| **Supplementary Protectors (UL 1077)** | `supplementary_protector` **`[NEW ROLE]`** — Internal equipment protection (`QVNU2`) strictly **downstream** of a UL 489/248 BCPD; hard-blocked as branch OCPD under UL 508A. | `poles`, `rated_voltage_v`, `rated_current_a`, `trip_curve`, `interrupting_capacity_ka`, `requires_upstream_bcpd`. | Phoenix Contact, Weidmüller, Eaton, ABB, Allen-Bradley, Schneider Electric |
| **Phase / Voltage Monitoring Relays** | `power_monitor_relay` **`[NEW ROLE]`** — Detects phase loss, reversal, imbalance, and under/overvoltage (NFPA 79 §7.5 & §7.7). | `monitored_voltage_v`, `phases`, `functions`, `contact_rating`. | Schneider Electric, Eaton, ABB, Phoenix Contact, Carlo Gavazzi, Macromatic |
| **Current Transformers & Power Meters** | `power_meter` **`[NEW ROLE]`** — Feeder load monitoring and energy metering (explicit UL 508A Rev. 2025-06-26 instrument transformer coverage). | `ct_ratio`, `burden_va`, `rated_voltage_v`, `protocols`, `accuracy_class`. | Schneider Electric, ABB, Eaton, Phoenix Contact, Accuenergy |

### Subsystem 4: Motor & Controlled-Load Branches
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Manual / Self-Protected Combination Starters** | `motor_starter` **`[NEW ROLE]`** — UL 508 / UL 60947-4-1 Type E/F self-protected controllers or MPCBs combining disconnect, short-circuit, and overload protection. | `starter_type` (`Type_E, Type_F, MPCB_manual, DOL_combo`), `hp_kw_ratings`, `trip_range_a`, `sccr_ka`, `tested_combinations`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Siemens (Sirius) |
| **Motor & Load Contactors (IEC / NEMA)** | `contactor` **`[EXISTING]`** — Electromechanical switching for DOL/reversing motors (AC-3), heaters (AC-1), and VFD isolation; requires coil suppression and mirror NC aux when monitored. | `utilization_categories`, `poles`, `coil_voltage`, `coil_type`, `coil_inrush_va_w`, `coil_hold_va_w`, `contact_current_a`, `hp_ratings`, `sccr_ka`, `required_upstream_ocpd`, `mirror_nc_aux`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Siemens (Sirius) |
| **Overload Relays (Thermal / Electronic)** | `overload_relay` **`[NEW ROLE]`** — Running-overload & phase-loss protection sized from **Motor Plate** FLA (NEC 430.32 / NFPA 79 §7.3). | `relay_type`, `trip_class` (`10, 20, 30`), `fla_range_a`, `phase_loss_sensitive`, `reset_mode`, `compatible_contactors`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Siemens (Sirius) |
| **Variable Frequency Drives (VFDs) & Soft Starters** | `vfd` / `soft_starter` **`[NEW ROLE]`** — Speed/torque control and soft acceleration (`NMFT` / UL 61800-5-1); sized on rated current, overload duty, STO rating, and cooling clearances. | `input_voltage_v`, `input_phases`, `rated_output_current_a`, `heavy_duty_hp_kw`, `normal_duty_hp_kw`, `sto_certified_pl_sil`, `protocols`, `integrated_brake_chopper`, `required_upstream_ocpd`, `sccr_ka`, `heat_loss_w`, `top_bottom_clearance_mm`. | Yaskawa, ABB, Danfoss, Schneider Electric, Eaton, Allen-Bradley, Siemens (SINAMICS) |
| **Servo Drives & Motion Amplifiers** | `servo_drive` **`[NEW ROLE]`** — Closed-loop motion axes (NFPA 79:2024 Ch. 19); tracks STO/SBC, holding-brake driver, and feedback interfaces. | `input_voltage_v`, `continuous_current_a`, `peak_current_a`, `feedback_interfaces`, `brake_output_rating_a`, `sto_sbc_rating`, `protocols`, `heat_loss_w`, `sccr_ka`. | Yaskawa, Allen-Bradley (Kinetix), Bosch Rexroth, Beckhoff, Delta, Siemens (SINAMICS S) |
| **Reactors, EMC Filters & Braking Resistors** | `drive_accessory` **`[NEW ROLE]`** — Harmonic mitigation, dV/dt motor protection, EMC compliance, and safe regen energy dissipation (thermal cutout interlock required on resistors). | `accessory_type`, `inductance_mh_or_ohms`, `continuous_power_w`, `peak_energy_j`, `thermal_switch_nc`, `heat_loss_w`. | MTE, TCI, Schaffner, Block, Ohmite, Vishay, Bonitron |
| **Solid-State Relays (SSRs) / SCR Controllers** | `ssr` **`[NEW ROLE]`** — Rapid switching for resistive heat strips; requires heatsink thermal sizing, high-speed $I^2t$ semiconductor fuses, and independent mechanical high-limit contactor. | `load_type`, `rated_voltage_v`, `rated_current_a`, `control_input_v`, `zero_cross`, `i2t_rating`, `recommended_semiconductor_fuse`. | Carlo Gavazzi, Crydom (Sensata), Watlow, Eurotherm, Celduc |
| **Interface / Interposing Control Relays** | `relay` **`[EXISTING]`** — Isolates PLC outputs from inductive/AC/high-inrush field coils (solenoids, valves, contactors). | `coil_voltage`, `coil_current_ma`, `contact_arrangement`, `contact_voltage`, `contact_current`, `inductive_dc13_rating`, `integrated_flyback_diode`, `socket_article`. | Finder, Phoenix Contact, Weidmüller, Omron, IDEC, Allen-Bradley |

### Subsystem 5: Control Power & 24 VDC Distribution
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Control Power Transformer (CPT)** | `control_transformer` **`[NEW ROLE]`** — Isolates 120 VAC / 24 VAC control power with grounded secondary (NFPA 79 §8.3) and VA inrush capacity. | `primary_voltages_v`, `secondary_voltages_v`, `va_rating`, `inrush_va_at_5pct_drop`, `primary_secondary_fuse_clips`, `electrostatic_shield`. | Hammond Power Solutions (HPS), Micron, Acme Electric, Eaton, Schneider Electric |
| **24 VDC Switched-Mode Power Supplies** | `power_supply` **`[EXISTING]`** — Regulated PELV/SELV 24 VDC rail for PLC, sensors, HMIs, and actuators (UL 508A Rev. 2025-06-26 Class 2 options). | `input_voltage`, `output_voltage`, `rated_current_a`, `boost_current_a`, `nec_class2_limited`, `efficiency_pct`, `derating_above_c`, `dc_ok_contact`. | Puls, Phoenix Contact (QUINT/TRIO), Mean Well, Weidmüller, Siemens (SITOP) |
| **24 VDC Electronic Circuit Protectors** | `dc_circuit_protector` **`[NEW ROLE]`** — Selective per-branch electronic current limiting so field wiring faults do not brown out the PLC CPU. | `channels`, `rated_voltage_dc`, `channel_trip_current_a`, `nec_class2_per_channel`, `status_signal_output`. | Phoenix Contact (CBMC/PTCB), Murrelektronik (MICO), WAGO, Puls (PISA), Weidmüller |
| **DC UPS / Buffer / Redundancy Modules** | `dc_ups` **`[NEW ROLE]`** — Sag ride-through, orderly PLC/HMI shutdown, or N+1 redundant PSU diode OR-ing. | `ups_type`, `rated_voltage_dc`, `rated_current_a`, `energy_wh_or_kj`, `battery_chemistry`, `venting_required`. | Phoenix Contact, Puls, Siemens (SITOP UPS), SolaHD, Weidmüller |
| **GFCI Maintenance Receptacle & Panel Light** | `panel_utility` **`[NEW ROLE]`** — Safe internal lighting and laptop convenience outlet isolated from PLC control rail. | `utility_type`, `voltage_v`, `current_a`, `gfci_class_a`. | Hoffman, Rittal, Grace Technologies, Hubbell, Leviton |

### Subsystem 6: PLC & I/O (Siemens S7-1200 Core — Classic & G2 Strictly Separated)
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Manufacturer |
|---|---|---|---|
| **PLC CPU (`S7-1200`)** | `plc_cpu` **`[NEW ROLE]`** — Core controller. **Classic and G2 are strictly isolated**; standard non-fail-safe CPUs (`safety_rated=False`) are hard-blocked from Category 3 safety shutdown paths. | `generation` (`S7-1200 G2 | S7-1200 Classic`), `safety_rated`, `capacities`, `max_modules`, `max_signal_boards`, `max_cms`, `expansion_power_ma`, `expansion_power_rail_v` (`5 V`), `supply_voltage_v`, `onboard_ports`, `supported_modules`. | **Siemens** (S7-1200 G2 e.g. `6ES7214-1AH50-0XB0` std, `6ES7214-1AF50-0XB0` fail-safe; Classic segregated) |
| **Local Signal Modules (SM) & Signal Boards (SB)** | `plc_module` **`[NEW ROLE]`** — Expands DI/DO/AI/AO/RTD/TC/HSC; tracks 5 V backplane draw separately from 24 V field load and per-common limits. | `generation`, `compatible_cpu_ids`, `module_type`, `capacities`, `power_ma`, `power_rail_v` (`5 V`), `field_24v_ma`, `per_channel_current_a`, `per_common_current_a`, `isolation_groups`. | **Siemens** (generation-locked S7-1200 SMs/SBs) |
| **Communication Modules (CM)** | `communications` **`[EXISTING]`** — Adds RS-232/485, PROFIBUS, or secondary Ethernet/IO-Link interfaces. | `generation`, `compatible_cpu_ids`, `protocols`, `power_voltage`, `expansion_power_ma`, `expansion_power_rail_v`, `rack_side`. | **Siemens** (generation-locked S7-1200 CMs) |
| **Distributed / Remote I/O & IO-Link Masters** | `remote_io` **`[EXISTING]`** — Remote subpanel or IP67 field I/O drops tracked under distinct `station_id`. | `protocols`, `channel_capacity`, `power_voltage`, `compatible_cpu_ids`, `generation`, `ip_rating`. | Siemens (ET 200SP / ET 200eco PN), Turck, Balluff, Murrelektronik, Phoenix Contact, WAGO |
| **Signal Conditioners, Isolators & Thermistor Relays** | `signal_conditioner` **`[NEW ROLE]`** — Galvanic analog isolation and non-RTD sensor conditioning (e.g., motor PTC thermistors). | `input_signal_type`, `output_signal_type`, `power_voltage`, `isolation_kv`, `response_time_ms`. | Phoenix Contact (MINI Analog), Weidmüller, Pepperl+Fuchs, PR Electronics, Moore Industries |

### Subsystem 7: Communications & HMI
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Industrial Ethernet Switches & Media Converters** | `network_switch` **`[NEW ROLE]`** — Connects PROFINET, HMI, drives, and OT networks; PROFINET RT/IRT requires managed Conformance Class B/C switches. | `port_count_copper`, `port_count_sfp`, `speed_mbps`, `managed`, `profinet_conformance_class`, `poe_budget_w`, `redundant_dc_input`. | Hirschmann (Belden), Moxa, Phoenix Contact, Cisco (IE), Red Lion, Siemens (SCALANCE) |
| **Protocol Gateways & Cybersecurity Routers** | `network_gateway` **`[NEW ROLE]`** — Fieldbus translation and firewall/VPN segmentation aligned with **NFPA 79:2024 §4.10 Cybersecurity**. | `protocols_side_a`, `protocols_side_b`, `firewall_vpn_capable`, `power_voltage`. | HMS Anybus, ProSoft, Moxa, Phoenix Contact (mGuard), Red Lion |
| **Operator HMIs & Thin Clients** | `hmi` / `thin_client` **`[EXISTING]`** — Operator visualization; requires cutout sizing, front bezel NEMA/UL rating, and door interior clearance. | `protocols`, `power_voltage`, `screen_size_in`, `cutout_width_mm`, `cutout_height_mm`, `front_nema_ul_type`, `prohibited_for_safety_reset`. | Siemens (WinCC Unified), Pro-face, Red Lion, Advantech, Hope Industrial, Maple Systems |

### Subsystem 8: Safety Circuits
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Safety Relays & Programmable Safety Controllers** | `safety_controller` **`[NEW ROLE]`** — Independent dual-channel safety logic with cross-fault detection, EDM monitoring, and manual reset (standalone safety controller or S7-1200 F-CPU + SM 1226). | `controller_type`, `max_category`, `max_pl`, `sil_cl`, `safe_inputs_count`, `safe_outputs_type`, `test_pulse_outputs`, `edm_input`, `monitored_reset_required`, `pfhd`, `mission_time_yr`. | Pilz (PNOZ), Banner (XS26), Sick (Flexi Soft), Phoenix Contact (PSR), Allen-Bradley (Guardmaster), Siemens (S7-1200 F-CPU / 3SK) |
| **Force-Guided Redundant Safety Contactors** | `safety_contactor` **`[NEW ROLE]`** — Series redundant power cutoff with mechanically linked / mirror NC contacts wired to EDM feedback. | `b10d_cycles`, `force_guided_mirror_nc`, `coil_voltage`, `ac3_current_a`, `sccr_ka`. | Eaton, Schneider Electric, ABB, Allen-Bradley, Pilz, Siemens (3RT2 safety) |
| **Safety Input & Perimeter Safeguarding Devices** | `safety_device` **`[EXISTING]`** — Direct-opening E-stops, guard interlocks, Type 4 light curtains, safety scanners, mats. | `function`, `safe_state`, `channel_type`, `direct_opening_action`, `type_iec61496`, `b10d_or_pfhd`, `response_time_ms`, `nema_ul_type`. | Banner, Sick, Pilz, Schmersal, Omron STI, Rockwell/Allen-Bradley, Euchner, IDEC |

### Subsystem 9: Pilot & Operator Devices
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Pushbuttons, Selectors & Key Switches** | `pushbutton` **`[EXISTING]`** — Operator inputs color-coded per **NFPA 79:2024 §10.2**. | `device_subtype`, `color`, `function`, `cutout_diameter_mm`, `contact_arrangement`, `contact_voltage`, `contact_current`, `illuminated`, `nema_ul_type`. | Eaton, Schneider Electric (Harmony), ABB, Allen-Bradley (800F/800T), IDEC, Sprecher+Schuh |
| **Pilot Lights & Panel Indicators** | `indicator` **`[EXISTING]`** — Door status indicators color-coded per **NFPA 79:2024 §10.3**. | `color`, `power_voltage`, `function`, `lamp_type`, `cutout_diameter_mm`, `nema_ul_type`. | Eaton, Schneider Electric, ABB, Allen-Bradley, IDEC, Banner |
| **Stack Lights & Audible Horns** | `stack_light` / `horn` **`[EXISTING]`** — Far-field visual/audible annunciation and purge/pre-start warnings. | `power_voltage`, `function`, `tiers_colors`, `db_at_1m`, `nema_ul_type`. | Patlite, Banner, Werma, Federal Signal, Edwards Signaling, Pfannenberg |
| **Through-Door Interface Ports** | `door_interface_port` **`[NEW ROLE]`** — External RJ45/USB/GFCI diagnostics without exposing live interior (NFPA 70E arc-flash safety). | `interfaces`, `nema_ul_type`, `cutout_dims_mm`, `circuit_breaker_protected`. | Grace Technologies (GracePort), Mencom, Murrelektronik (Modlink MSDD), Hoffman |

### Subsystem 10: Wiring, Terminals & Wire Management
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **DIN-Rail Terminal Blocks & Accessories** | `terminal_strip` **`[EXISTING]`** — Field-to-panel terminations, fuse/disconnect/sensor/thermocouple blocks (`XCFR2`) with end covers, jumpers, and partition plates. | `positions`, `terminal_type`, `termination_tech`, `wire_range_awg`, `rated_voltage`, `rated_current`, `sccr_ka`, `required_upstream_ocpd`, `color`, `pitch_mm`. | Phoenix Contact, Weidmüller, WAGO, Allen-Bradley, ABB (Entrelec) |
| **Slotted Wiring Duct / Trunking** | `wire_duct` **`[EXISTING]`** — Mechanical routing and physical segregation of power vs control/analog/safety/IS wiring. | `width_mm`, `height_mm`, `length_mm`, `material`, `slot_style`, `color`, `usable_cross_section_mm2`. | Panduit, Iboco, Weidmüller, Phoenix Contact, HellermannTyton |
| **Conductors, Field Cables, Ferrules & Lugs** | `conductor_material` **`[NEW ROLE]`** — MTW/THHN/AWM hookup wire, shielded VFD/analog cables, DIN 46228-4 ferrules, UL 486A-486B lugs. | `wire_type`, `gauge_awg_or_mm2`, `stranding_class`, `insulation_type`, `voltage_rating_v`, `temp_rating_c`, `ampacity_75c_90c_a`, `color`, `ul_style_or_standard`, `shielded`. | Southwire, Belden, LAPP, Igus, Panduit, Weidmüller, Phoenix Contact |
| **Shield Clamps & Door-Hinge Routing** | `cable_management` **`[NEW ROLE]`** — 360° EMC shield clamps, door-hinge spiral loom, tie mounts. | `accessory_type`, `cable_od_range_mm`, `mounting_type`. | icotek, Phoenix Contact, Weidmüller, Panduit, HellermannTyton |

### Subsystem 11: Thermal Management
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Filter Fans & Exhaust Grilles** | `thermal_cooling` **`[NEW ROLE]`** — Forced-air cooling for clean, non-hazardous environments where ambient < allowable internal temp. | `cooling_type`, `airflow_cfm_or_m3h`, `power_voltage`, `running_current_a`, `nema_ul_type`, `cutout_dims_mm`. | Pfannenberg, Rittal, Stego, Hoffman (nVent), ebm-papst |
| **Closed-Loop A/C & Heat Exchangers** | `thermal_ac_hx` **`[NEW ROLE]`** — Required when ambient >= internal limit or in sealed/washdown/dirty locations. | `unit_type`, `cooling_capacity_w_at_l35l35`, `power_voltage`, `inrush_current_a`, `fla_a`, `nema_ul_type`, `condensate_drain`. | Rittal (Blue e+), Pfannenberg, Hoffman (SpectraCool), Thermal Edge |
| **Heaters, Thermostats & Hygrostats** | `thermal_control` **`[NEW ROLE]`** — Anti-condensation heating and cooling/heating/alarm regulation. | `device_type`, `heating_watts`, `power_voltage`, `setpoint_range_c`, `contact_rating_a`. | Stego, Pfannenberg, Rittal, Hoffman (nVent) |

### Subsystem 12: Grounding, Bonding & Surge Protection
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Main Equipment Ground (PE) Busbar & Lugs** | `ground_bar` **`[NEW ROLE]`** — Central copper PE collection bonded to enclosure per NEC Table 250.122 / UL 508A Sec. 15. | `material`, `ampacity_fault_rating`, `positions`, `main_lug_wire_range_awg`, `branch_wire_ranges_awg`. | ERICO (nVent), Panduit, Ilsco, Hoffman, Rittal |
| **DIN-Rail PE Ground Terminal Blocks** | `ground_terminal` **`[NEW ROLE]`** — Green/yellow rail-clamping PE terminals (`XCFR2`) observing bare-metal bonding rules. | `wire_range_awg`, `sccr_short_time_rating`, `color`, `compatible_rail_material`. | Phoenix Contact, Weidmüller, WAGO |
| **Bonding Straps & Door/Subpanel Jumpers** | `bonding_jumper` **`[NEW ROLE]`** — Flexible copper straps bonding hinged doors, gland plates, and subpanels (NFPA 79 §8.2 & §18.2). | `equivalent_awg`, `length_mm`, `lug_hole_mm`, `conductor_form`. | ERICO (nVent), Panduit, Rittal, Hoffman |
| **Surge Protective Devices (AC & DC/Signal)** | `spd` **`[NEW ROLE]`** — **Mandatory under NFPA 79:2024 §7.8.1 whenever safety circuits exist**; one-port power SPDs require explicit `sccr_ka` (UL 508A Rev. 2025-06-26). | `spd_type`, `system_configuration`, `nominal_voltage_v`, `mcov_v`, `vpr_v`, `in_ka`, `sccr_ka`, `ul_ccn` (`VZCA`), `remote_alarm_contact`. | Phoenix Contact, CITEL, Mersen, Eaton, Raycap, Dehn |

### Subsystem 13: Labeling & Documentation
| Part Family | Role & Practice Justification | Key Role-Specific Fields | Industry-Leader Manufacturers |
|---|---|---|---|
| **Panel Nameplate & Safety/Arc-Flash Placards** | `nameplate` **`[NEW ROLE]`** — NEC 409.110 / NFPA 79 §6.6 & §16.2–16.4 / UL 508A mandatory ratings, SCCR, arc-flash, and orange excepted-circuit placards. | `label_type`, `material`, `ul_969_recognized`, `adhesive_or_rivet`. | Brady, Panduit, Phoenix Contact, Seton |
| **Device Tags, Terminal & Wire Markers** | `wire_device_marker` **`[NEW ROLE]`** — Permanent labels matching schematic tags; device tags mount on backplate/rail—never solely on removable duct covers. | `marker_type`, `wire_od_range_mm`, `terminal_pitch_mm`, `ul_969_or_mil_std`. | Brady, Phoenix Contact (THERMOMARK), Weidmüller (MultiCard), Panduit, Partex |
| **Print Pocket & Acceptance Documentation Kit** | `documentation_kit` **`[NEW ROLE]`** — Door pocket holding physical **Acceptance Documentation Package** (NFPA 79 Ch. 17 diagrams/schedules & Ch. 18 test logs). | `pocket_size`, `material`, `mounting_type`. | Hoffman, Rittal, Panduit |

---

## 3. Mandatory Panel-Building Engineering Practice Rules

1. **Clearances & Live-Part Guarding:** Enforce vendor airflow clearances (typically 50–100 mm clear above/below VFDs, PSUs, transformers), door-swing/HMI interior depth, UL 508A Table 25.1 wire bending space (verify exact values in primary text), NEC 110.26 external working space, and IP20 dead-front/line-side guarding.
2. **Wiring Segregation:** Separate high-voltage AC power and shielded VFD motor leads from 24 VDC control, analog (`4–20 mA`, `0–10 V`, RTD/TC), communications, and safety ducts (cross at 90° only). Terminate VFD shields 360° via EMC clamps. Separate Intrinsically Safe (IS) wiring in light-blue ducts with physical partitions or minimum spacing per NEC 504.30 / UL 698A.
3. **Wire Duct Fill & Bend Radius:** Design wire ducts at **≤ 40%–50% cross-sectional fill** for airflow and serviceability. Respect cable minimum bend radii (≥ 4× OD unshielded; ≥ 6–10× OD shielded) and route door-hinge harnesses in flexible MTW with abrasion loom and strain relief on both sides.
4. **DIN Rail Anchoring & Ground Continuity:** Clamp every DIN rail at both ends with end stops; bolt heavy VFDs/transformers/large PSUs directly to backplate or TS35×15 mm rail. Remove paint under DIN rail ground bosses (or use serrated star washers to bare steel); never rely on unverified aluminum rail as sole EGC path—bond directly to the main copper PE busbar and verify continuity per NFPA 79 §18.2.
5. **Spare Capacity & Growth Margins:** Reserve **≥ 20% spare PLC I/O** per compatible physical channel type and station (rounded up), **20%–25% contiguous spare DIN rail / backplate area**, **≥ 20% spare field terminal positions**, and **≥ 20%–30% 24 VDC PSU & CPT headroom**.
