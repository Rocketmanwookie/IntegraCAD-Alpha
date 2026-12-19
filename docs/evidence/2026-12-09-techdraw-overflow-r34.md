# TechDraw multi-page overflow acceptance (issue #8 / R34)

Run 2026-12-09 on FreeCAD 1.1.4 (R45040), the system build on x86_64 Linux, not
the aarch64 AppImage named in the README. Qt ran offscreen
(`INTEGRACAD_QA_ISOLATED=1 INTEGRACAD_QA_CLOSE=1 QT_QPA_PLATFORM=offscreen`).

## Result

`tests/freecad/integracad_techdraw_overflow.FCMacro`: **all 13 recorded checks
true** (`integracad_techdraw_overflow.json`). The fixture has 55+ BOM, I/O and
UL 508A rows with long manufacturer article numbers, plus 12 wires and 8 form
submissions carrying 40 full UUIDs. It produced **16 sheets** (219 schedule
lines), all labelled `Sheet N of 16`, 16 SVGs that parse and 16 non-empty PDFs.

## Independent checks (not part of the macro)

Run on the exported PDFs with `pdftotext` and `pdftoppm`:

- 16 PDFs, one A3 page each; `Sheet 1 of 16` through `Sheet 16 of 16` all present.
- 40 distinct full UUIDs printed, every one intact on one line (none split).
- Wires `W001` to `W012` and `Form 01` to `Form 08` all present; the 25 device
  rows `DEV-001` to `DEV-025` and the signal rows are present.
- Visual inspection of sheets 1, 10 and 16 (`2026-12-09-techdraw-overflow/`):
  the schedule sits in its own band between the geometry frames and the title
  block; no text is clipped or overlaps a frame or the title block; long
  tokens fit within the page width and UUIDs wrap onto their own lines.

## Unit coverage added

`test_full_uuids_in_wire_and_form_columns_are_printed_intact_across_sheets`
builds 20 wires and 15 form submissions with full UUIDs and asserts every UUID
survives pagination intact. A mutation check (a narrower wrapper that splits
36-character tokens) makes it fail, so it is not vacuous. The older
`test_55_rows_..._and_uuids_...` test never asserted a UUID, because the ids it
builds are not printed in any schedule column.

## Limits

- Only sheets 1, 10 and 16 were inspected by eye; the rest were checked by
  extracted text.
- Wire rows in this fixture print `label | status`, not endpoints, because the
  fixture's endpoints are not project records; the 40 UUIDs checked are the ones
  the schedule does print.
- Row text is small at A3 (vector PDF text, legible when zoomed).
- The macro wrote its report but FreeCAD did not exit within 280 seconds under
  offscreen Qt; the process was left to the timeout. Not investigated.
- Not run: the aarch64 AppImage, or a visible-window run. Real-machine
  dimensional tolerance sign-off (R35) is out of scope.
