# FreeCAD 1.1.4 I/O intake test drive

This walkthrough uses the installed IntegraCAD Alpha workbench and a **new, disposable project folder**. It uses only built-in function profiles and the bundled limited Siemens G2 seed. No sample CAD or datasheet is supplied by these steps. Values below are illustrative inputs to exercise the UI, not verified design facts or an approved bill of materials.

## FreeCAD install check and old workbench removal

1. Finish or close any open FreeCAD documents, then close **every FreeCAD window**. From `/home/egrantjr/Documents/IntegraCAD Alpha`, run `python3 scripts/install_workbench.py`. On the current computer, the expected message is `Already installed: /home/egrantjr/.local/share/FreeCAD/Mod/IntegraCADAlpha`. The installer preserves an existing different target rather than replacing it.
2. Check the Alpha link and confirm the old Mod entry is absent:

   ```bash
   ls -ld /home/egrantjr/.local/share/FreeCAD/Mod/IntegraCADAlpha
   readlink -f /home/egrantjr/.local/share/FreeCAD/Mod/IntegraCADAlpha
   test ! -e /home/egrantjr/.local/share/FreeCAD/Mod/ControlForgeCAD && test ! -L /home/egrantjr/.local/share/FreeCAD/Mod/ControlForgeCAD
   ```

   The Alpha entry should resolve to `/home/egrantjr/Documents/IntegraCAD Alpha`. The final `test` command should exit successfully because the coordinator has already removed the **ControlForgeCAD Mod symlink**. Its repository remains untouched. If the old path is still present, inspect it; this test drive does not ask you to remove anything.
3. Start FreeCAD 1.1.4 and select **IntegraCAD Alpha** from the workbench selector. Verify its workflow toolbar begins **Project Setup & Infeed → Signal / I/O Definition → S7-1200 Hardware Configuration**. If the old selector entry persists, fully close and reopen FreeCAD. To roll back the old selector entry later, create the symlink again pointing to the previously inspected old repository path; do not guess that path.

## Create a disposable project

1. Click **Project Setup & Infeed**. In the **New project database** dialog, choose a *new* `.sqlite` path inside your disposable project folder. Do not select an existing database.
2. In **Project intake and infeed**, give the project a distinctive name. Try the nominal-voltage and upstream-breaker dropdowns; leave unknown ratings as Unknown. Enter a one-way breaker-to-panel length in **feet** and, if known, an expected running/load current separately from available fault current. Select an adopted NFPA 79 edition; enable UL 508A only if it applies, then select its edition/revision. Choose a few grouped equipment types and quantities, a communication protocol, and any applicable design-request flags. The conductor result should remain **Unresolved** without confirmed load facts and a sourced rule file; no AWG should be inferred merely from breaker size and length. Save the dialog and FreeCAD document (`.FCStd`) in the same folder.

## Enter three Actual I/O points

For each point, click **Signal / I/O Definition**. Click **Add channel**, select the device type and I/O type, then complete only the displayed fields. Use the current/voltage-range and conductor-count controls for analog I/O. Motors and their power circuits are not entered here. Check the I/O-scope confirmation before saving. Changing the selected row saves the edited row in the dialog.

| Intake | Function/device entry | Illustrative explicit channels to add | Expected review behavior |
|---|---|---|---|
| Conveyor | **Conveyor**, function `Test conveyor`, device/assembly `Conveyor drive`. Answer load, speed, jam, stop and holding questions only where facts are known. | `Start request` as DI/dry contact/local; `Run command` as DO/relay/local; optionally `Run feedback` as DI/local if the test machine actually provides it. | Counts reflect only added rows. Unanswered profile questions remain visible as missing information; saving a draft is allowed. |
| Temperature | **Temperature measurement**, function `Test temperature`, device `Temperature sensor`. Choose and record the actual technology/lead arrangement if known. | For an *illustrative transmitter* only, add `Temperature PV` as AI/current loop/local with `4-20 mA` electrical range. Do not label a bare RTD, thermocouple or thermistor as a generic 4-20 mA transmitter. | Sensor part/curve, lead arrangement, range and compatible module/source questions remain unresolved when left unknown. The seed cannot choose an RTD/TC/thermistor module. |
| Pressure | **Pressure transducer**, function `Test pressure`, device `Pressure transmitter`. Record process range, output and power arrangement if known. | For an *illustrative 4-20 mA transmitter*, add `Pressure PV` as AI/current loop/local and `4-20 mA` electrical range. | Pressure and electrical ranges are separate. Missing power, part, accuracy or source facts appear as draft issues. |

For each row, **Direction at controller**, **Transport**, **Channel class**, and **Electrical interface** describe different facts. A physical remote point requires a remote station ID; a network data item uses protocol/address/type and is not counted as a local module channel. **Conductors / leads** and **Conductor roles** describe wiring, not a number of PLC inputs. **Supply voltage (V)**, **Current / demand (A)** and **Matched impedance (ohms)** are optional when unknown; enter measured or sourced values only. The dialog rejects malformed numeric values rather than inventing them.

On **Review & save**, click **Check requirements**. Read the `State`, explicit channel counts, and missing/conflicting information. Check **I have accounted for every required physical I/O and network data item** only if that is true for the test case. **Save** stores the intake, including a `draft` with unresolved questions. The review state and scope check do not substitute for engineering approval.

## Inspect and propose hardware

1. Choose **Signal / I/O Manager** from the workbench support menu/toolbar. Expect one visible row per explicit physical channel or network data item, with function, device, PLC label, class, interface, transport and review state. Double-click a row to reopen its guided intake. The three *example* intakes above produce rows only for channels you actually added; suggested devices and conductor counts add none.
2. Click **S7-1200 Hardware Configuration**. In the hardware browser, inspect category and product/source details, then click **Configure from I/O**. Read the **Hardware proposal** result and any unresolved requirements. The included `examples/siemens-g2-catalog.json` is the limited seed behind this path: one G2 CPU and basic DI, DO, AI and AO signal-module types.
3. Leave **Keep proposal only** selected for this test unless you have checked compatibility and created a DIN rail. A candidate capacity result is not final hardware selection. If you do select **Place selected hardware candidate**, the dialog asks for a DIN rail; the resulting parts are marked `needs_review`, and absent exact library CAD means geometry-free records.
4. To test the GUI export, first use **Control Panel Layout** to create a panel and backplate with actual FreeCAD geometry. Then choose **Documentation & Export** and a new output folder. On a successful full export, inspect `signals.csv`, `hardware.csv` and `engineering_review.json` along with the generated drawing/report outputs. The command also creates native TechDraw sheets; an I/O-only project with no drawable geometry can fail during that stage. If it fails, report the error and inspect any files already written without treating the package as complete. The schedule should describe saved records; blank or unresolved engineering fields remain review items. Export is a snapshot for review, not fabrication approval.

## What this checkpoint does not prove

The bundled catalog does not select RTD, TC, thermistor, network, remote I/O, motion or safety modules. Temperature and pressure examples are drafts until exact sensor/interface, power, source and compatible module facts are verified. The 20% spare allowance is a proposal per compatible channel type, not evidence that every hardware family is available. Shared channel-mode restrictions and a full native GUI acceptance run remain open. No standards, SCCR, circuit-protection, motor-sizing or safety compliance claim follows from a successful walkthrough.
