# Workflow hands-on test

Use a new disposable folder and SQLite database. This checks the current user flow; values are example inputs, not released engineering values.

1. Open **Project Setup & Infeed**. Save a new database. Select AC, 480 V, three phase and a breaker rating. Save.
2. Open **Signal / I/O Definition**. Add a pushbutton as a DI with Dry contact. Confirm the I/O scope and save. Add a pressure transmitter as an AI, select 4–20 mA and set its conductor count. Save.
3. Open **Managed Loads**. Add a motor load with VFD drive, manual 480 V, three phase and recorded FLA. Save.
4. Open **S7-1200 Hardware Configuration** and run the sourced catalog proposal if a catalog is available. Then open **Power Analysis** and confirm it reports recorded FLA versus the entered breaker without claiming a final breaker size.
5. Open **Control Panel Layout**. Choose **Create enclosure / panel**, then choose **Place DIN rail**. The rail must be a child of the panel or backplate in the tree. Place DIN hardware under that rail.
6. Open **Generate Draft Drawings** and choose an output folder. Confirm that SVG drafts appear and unresolved facts remain visible.
7. Open **Machine Placement**. Leave the machine drawing empty to exercise estimated lengths, or choose a drawing. Confirm its stated length basis.
8. Use **Field Wiring & Routing** to connect two mapped terminals. Open **Review Wire Schedule** and confirm unresolved wire-rule facts remain visible until you provide a sourced rule.
9. Define any required circuits and safety functions. Use **Documentation & Export** for the full package, then **Bill of materials** to create the physical-parts spreadsheet.

Report the first unexpected dialog, missing command, tree relationship, or generated-file problem. The FreeCAD version, operating system and screenshot of the dialog are enough to reproduce most UI issues.
