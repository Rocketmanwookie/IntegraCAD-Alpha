# IntegraCAD Alpha

Traceable industrial controls-engineering domain (`integracad/`), FreeCAD 1.1.4 workbench (`freecad/IntegraCADAlpha/`), and optional collaboration service (`integracad_server/`).

## Commands & boundaries

- **Test suite**: `PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests`
- **Domain purity**: `integracad/` and `integracad_server/` are pure Python stdlib and must never import `FreeCAD`, `FreeCADGui`, or `PySide`.
- **Source-governed engineering**: never invent standards tables, conductor/protection ratings, vendor terminal coordinates, or compliance claims without explicit sourced evidence.
- **Addon packaging**: `python3 scripts/package_workbench.py <output.zip>` requires a clean git working tree with no symlinks or runtime `.sqlite`/`.fcstd`/`.pdf`/`.env` files tracked.

## Agent skills

### Issue tracker

Issues and specs are tracked in GitHub Issues via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default five-role vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Use the single-context `GLOSSARY.md` + `docs/adr/` layout. For shared engineering vocabulary, also consult `/home/egrantjr/.agents/GLOSSARY.md`; prefer the repo glossary for project terms. See `docs/agents/domain.md`.

## Verification

The plain unittest suite skips the Actual I/O dialog tests without PySide6; see `docs/QUICK_START.md` (Verification) for the FreeCAD runner and the file-guide hook.
