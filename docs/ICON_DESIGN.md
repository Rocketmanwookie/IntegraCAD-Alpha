# IntegraCAD Alpha icon family

## Digital Design agent

The owner requested a dedicated Digital Design agent to own toolbar artwork.
This role owns the SVG assets, visual consistency, small-size rendering checks,
and design handoff. GUI engineering owns command registration and sizing.

## Visual basis

The owner's current FreeCAD toolbar screenshot is the primary visual reference:
compact industrial forms, strong dark contours, blue/red/yellow/cyan accents,
subtle material shading, and transparent silhouettes on a dark toolbar. The set
uses original vector artwork; it does not copy FreeCAD's existing icon files.
All new artwork is covered by the project's MIT license.

- Primary target: **24 px**, with 16, 32 and 48 px scaling checks.
- SVG coordinate grid: 32 × 32. No bitmap images, scripts, fonts or external links.
- Contours: dark blue-black, approximately 1.6 design units.
- Functional colors: blue for hardware, green for placement/import, yellow for
  power/fastening, red for safety. Shape and tooltip identify the command; color
  alone never carries the meaning.
- Native forms use restrained two-stop gradients and light edge highlights.
- No solid square background or common brand tile surrounds every command.
- `integracad.svg` remains the existing workbench brand/fallback artwork.
- `preferences-integracadalpha.svg` is the extra workbench-preferences emblem.

The artwork scales through FreeCAD's existing toolbar-size preference. Command
code must not force a global icon size. Disabled, hover and active rendering
belong to FreeCAD/Qt; these SVGs represent the enabled state.

## Command handoff

| Command | SVG file | Recognition cue |
|---|---|---|
| IA_Project | project.svg | Project sheet with infeed lightning bolt |
| IA_Import | import.svg | Shaded CAD solid with incoming arrow |
| IA_Terminal | terminal.svg | Screw-terminal block |
| IA_PlaceTerminal | place_terminal.svg | Terminal block, target and diagonal placement arrow |
| IA_Signal | signal.svg | Square-wave I/O signal |
| IA_Circuit | circuit.svg | Wired load/contactor symbol |
| IA_Safety | safety.svg | Red shield and check |
| IA_Wiring | wiring.svg | Routed conductor and endpoints |
| IA_Hardware | hardware.svg | PLC housing with terminal rows |
| IA_Panel | panel.svg | Cabinet and internal mounting rows |
| IA_Documents | documents.svg | Drawing sheets with outgoing arrow |
| IA_Open | open.svg | Open project folder |
| IA_Manager | manager.svg | I/O table with selected cells |
| IA_Forms | forms.svg | Review clipboard and checks |
| IA_Library | library.svg | Project reference books |
| IA_Trace | trace.svg | Connection path and magnifier |
| IA_Remount | remount.svg | Device clipping onto rail |
| IA_TerminalMetadata | terminal_metadata.svg | Pin block with incoming document |
| IA_Fasteners | fasteners.svg | Hex-socket mounting screw |
| IA_BOM | bom.svg | Component cube and parts list |
| IA_Preferences | preferences.svg | Settings gear |
| IA_Ladder | ladder.svg | Contacts and coils between ladder rails |
| IA_Edit | edit.svg | Drafting pencil |
| IA_Calculations | calculations.svg | Engineering calculator |
| IA_GlobalLibrary | global_library.svg | Shared library and globe |

## Verification

The Digital Design agent rendered and visually inspected **25 original assets**
(24 command icons plus one preferences emblem) at 16/24/32/48 px on both light
and dark backgrounds: **200 size/theme renderings**. Every SVG parsed as XML,
uses the 32-unit viewBox, rendered a nonempty image, and contained no script,
embedded raster image, foreignObject or external dependency.

Contact sheets:

- [Dark toolbar](evidence/toolbar-icons-dark.png)
- [Light toolbar](evidence/toolbar-icons-light.png)

The primary workflow has distinct silhouettes at 24 px. At 16 px, screw detail,
PLC terminal divisions and calculator keys become secondary texture; the main
block/shield/route/cabinet/document silhouettes remain recognizable. Signal and
ladder strokes have dark under-contours to retain contrast on light toolbars.

The GUI engineer separately validates all 24 command resource paths and actual
FreeCAD rendering. XML/raster checks alone do not prove that the commands are
registered correctly in FreeCAD.

## Workbench creation references

The owner supplied FreeCAD's Workbench creation guide and starter kit. The old
starter-kit repository declares itself deprecated and points to the maintained
Addon-Template cookie branch. These are packaging references, not instructions
to replace the working IntegraCAD codebase or import another license's artwork.

- https://wiki.freecad.org/Workbench_creation
- https://github.com/FreeCAD/freecad.workbench_starterkit
- https://github.com/FreeCAD/Addon-Template/tree/cookie

The wiki returned an Anubis access denial in the initial browser retrieval.
The supplied Google Lens PDF URL was not accessible through that tool; no claim
is made that its contents were reviewed. The coordinator is checking available
primary-source mirrors and any locally provided PDF.

## Terminal placement addition

`IA_PlaceTerminal` uses `place_terminal.svg`. Its target and diagonal placement
arrow distinguish placing a terminal on a selected device from the existing
terminal-definition workflow. The hardware category/product chooser continues
to use `hardware.svg`, because it is the same hardware-selection action.

The additional SVG was checked as XML and rendered at 16/24/32/48 px on dark
and light backgrounds (eight additional size/theme renderings), then visually
inspected. See [terminal placement size checks](evidence/place-terminal-sizes.png).
There are now 26 original assets: 25 command icons and one preferences emblem.
The existing brand SVG remains separate. GUI engineering owns registration of
the new command and native Qt resource validation.
