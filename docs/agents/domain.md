# Domain docs

How the engineering skills use IntegraCAD Alpha's domain documentation when exploring the codebase.

## Read for the task

- Read the root `GLOSSARY.md` for IntegraCAD Alpha terms. If `GLOSSARY-MAP.md` is added later, follow it to the relevant context glossaries.
- Read relevant decisions in `docs/adr/` before changing the area they cover.
- Read `/home/egrantjr/.agents/GLOSSARY.md` for shared AI-assisted engineering vocabulary. Use the repository glossary for project-specific terms when wording differs.

If any of these files don't exist, **proceed silently**. Don't flag their absence or suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them when terms or decisions actually get resolved.

## Layout

IntegraCAD Alpha is single-context: keep the project glossary at the repository root (`GLOSSARY.md`) and architecture decision records in the root `docs/adr/` directory. There is no context map or context-scoped ADR tree.

```
/
├── GLOSSARY.md
├── docs/adr/
│   ├── 0001-acceptance-documentation-not-certification.md
│   └── ...
└── integracad/
```

If the project ever splits into several bounded contexts, add a root `GLOSSARY-MAP.md` pointing to one `GLOSSARY.md` per context, and keep context-specific ADRs in `<context>/docs/adr/` beside system-wide ones in the root `docs/adr/`.

## Use the glossary's vocabulary

When your output names a domain concept (an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If a proposal conflicts with an ADR, identify the ADR and surface the conflict instead of silently overriding it:

> _Contradicts ADR-0001 (acceptance documentation, not certification), but worth reopening because…_
