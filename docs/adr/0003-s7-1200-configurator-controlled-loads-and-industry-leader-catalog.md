# Siemens S7-1200 Configurator, Controlled Loads, and industry-leader panel catalog

Status: accepted

IntegraCAD Alpha focuses its PLC **Configurator** on the **Siemens S7-1200** family (keeping Classic and G2 strictly separated) while sourcing all other standard control-panel hardware (enclosures, disconnects, breakers, contactors, VFDs, power supplies, relays, terminals, wire duct, safety devices, and pilot devices) from recognized industry leaders according to `docs/ControlPanelStandard.md`. Driven power branches are modeled canonically as **Controlled Loads** (motors, hydraulic motors, pumps, heat strips, VFD/controller-driven motors, and similar branches) whose branch-circuit protection and controller requirements are driven by **Motor Plate** (or load nameplate) data rather than guessed from I/O counts.

## Consequences

- Existing `Managed Loads` / `CI_ManagedLoad` code and UI surfaces should migrate cleanly (expand–contract) to the canonical **Controlled Load** vocabulary while preserving backward compatibility with saved SQLite project records.
- The Configurator must collect both **Actual I/O** and **Controlled Loads** (with **Motor Plate** facts) before proposing PLC + branch-protection + panel hardware.
