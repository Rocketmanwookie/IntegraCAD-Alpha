# Workbench guide and template review

User supplied the FreeCAD Workbench creation page, the old workbench starter kit,
a Google Lens PDF link, and native toolbar screenshots.

The live wiki endpoint denied automated access. The same page was read through
FreeCAD's official documentation source:
https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Workbench_creation.md

The linked starter kit explicitly marks itself deprecated and points to the
current cookiecutter template:
https://github.com/FreeCAD/freecad.workbench_starterkit
https://github.com/FreeCAD/Addon-Template/tree/cookie

Current primary guidance also reviewed:
https://freecad.github.io/Addon-Academy/Demos/Minimal-Workbench/
https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Package_Metadata.md

## Applied checks

- Namespaced package under freecad/ without a namespace-root __init__.py.
- Headless domain modules do not import FreeCADGui or Qt.
- GUI-only registration, deferred command imports, correct Python workbench class.
- Native command GetResources, IsActive and Activated interfaces.
- Command-specific absolute SVG paths and native FreeCAD icon-size preferences.
- Package manifest namespace, top-level icon, matching class/subdirectory and
  exact installed dependency names. Maintainer contact follows the existing Git
  author configuration; no contact was invented.
- Legacy root entry shim plus duplicate-registration guard for mixed discovery.
- Source Addon archive includes root entry files and manifest; wheel is not
  presented as a standalone Addon archive.

The current template is a reference, not a reason to regenerate this implemented
repository. No legacy template code or license was copied over the MIT project.

## PDF availability

The Google Lens banana URL did not return a readable PDF. Local searches found
related older setup/design guides, but their identity as the linked PDF is not
established. The exact linked PDF has not been claimed read. The implementation
comparison uses the official sources above until a readable PDF is available.

## Icon direction

The user's current FreeCAD toolbar screenshot is the visual reference: compact
shaded/beveled forms, strong outlines, native blue/red/yellow/teal vocabulary,
transparent backgrounds. Design primarily at 24px; inspect 16/24/32/48px and
light/dark toolbar backgrounds. Do not force a global toolbar size. See
ICON_DESIGN.md for the Digital Design agent's delivered assets and evidence.
