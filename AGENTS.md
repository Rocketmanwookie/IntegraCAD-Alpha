## Agent skills

### Issue tracker

Issues and specs are tracked in GitHub Issues via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the default five-role vocabulary (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Use the single-context `GLOSSARY.md` + `docs/adr/` layout. For shared engineering vocabulary, also consult `/home/egrantjr/.agents/GLOSSARY.md`; prefer the repo glossary for project terms. See `docs/agents/domain.md`.

## Verification

The plain unittest suite skips the Actual I/O dialog tests without PySide6; see `docs/QUICK_START.md` (Verification) for the FreeCAD runner and the file-guide hook.
