# Every-file guide to IntegraCAD Alpha

This snapshot covers **369 project files**, **356 text files**, and **35,837 physical text lines**. Every listed file has a companion page with its purpose, direct connections, source hash, and line walkthrough (or binary-image details).

[Interactive file mind map](MINDMAP.html) · [How to read and refresh this guide](README.md) · [Unnecessary-file and location audit](../FILE_CLEANUP_AUDIT.md)

## How the application fits together

FreeCAD discovers `package.xml` and the namespaced `init_gui.py`. The workbench registers toolbars whose commands open dialogs and call domain services. `ProjectStore` owns SQLite identities, ownership and electrical connections. The lifecycle adapter synchronizes those records with native CAD objects. Engineering services read record snapshots and explicit catalogs/rules; export and TechDraw adapters turn those results into review documents. The optional WSGI service has its own accounts/submissions store and browser UI. Tests exercise domain and adapter behavior; native `.FCMacro` files exercise installed FreeCAD.

```mermaid
flowchart TD
  Metadata[package.xml and init_gui.py] --> Workbench[Workbench toolbars]
  Workbench --> Commands[commands.py and dialogs]
  Commands --> Domain[intake / Configurator / engineering]
  Commands --> Store[ProjectStore / SQLite]
  Commands --> CAD[lifecycle / objects / integrations]
  CAD <--> Store
  Domain --> Reports[exports / TechDraw]
  Store --> Reports
  Browser[Optional browser UI] --> Service[Optional WSGI service]
  Service --> Accounts[Service accounts and submissions SQLite]
```

## Suggested reading order

1. `README.md` and `GLOSSARY.md`: purpose and domain vocabulary.
2. `integracad/project.py`: persistent records and stable identities.
3. `integracad/intake.py`, `controlled_loads.py`, `configurator.py`, and `engineering.py`: data and decisions.
4. `freecad/IntegraCADAlpha/workbench.py`, `commands.py`, and the dialogs: user actions.
5. `lifecycle.py`, `objects.py`, and `integrations.py`: native CAD and persistence.
6. `exports.py`, `drawings.py`, and relevant tests: outputs and demonstrated behavior.

## What a connection means

Connections below are statically found Python imports and exact file/module references with source line evidence, plus the inspected toolbar icon-name rule. They include optional and test imports. They are not a runtime call graph. Dynamic command names, shared database record kinds, paths assembled from fragments, FreeCAD callbacks, external callers and external documentation can connect files without an edge here. A file with no incoming edge is a review candidate, never automatic evidence that it can be removed.

## .agents (78 files)

### .agents/skills/ask-matt/PHASE-BOUNDARIES.md

[Source](../../.agents/skills/ask-matt/PHASE-BOUNDARIES.md) · [Explanation and every line](files/.agents/skills/ask-matt/PHASE-BOUNDARIES.md.md)

Project document: Phase boundaries. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/ask-matt/SKILL.md](files/.agents/skills/ask-matt/SKILL.md.md)

### .agents/skills/ask-matt/SKILL.md

[Source](../../.agents/skills/ask-matt/SKILL.md) · [Explanation and every line](files/.agents/skills/ask-matt/SKILL.md.md)

Project document: Ask Matt. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/ask-matt/PHASE-BOUNDARIES.md](files/.agents/skills/ask-matt/PHASE-BOUNDARIES.md.md), [AGENTS.md](files/AGENTS.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/ask-matt/agents/openai.yaml

[Source](../../.agents/skills/ask-matt/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/ask-matt/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/code-review/SKILL.md

[Source](../../.agents/skills/code-review/SKILL.md) · [Explanation and every line](files/.agents/skills/code-review/SKILL.md.md)

Project document: Process. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/code-review/agents/openai.yaml

[Source](../../.agents/skills/code-review/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/code-review/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/codebase-design/DEEPENING.md

[Source](../../.agents/skills/codebase-design/DEEPENING.md) · [Explanation and every line](files/.agents/skills/codebase-design/DEEPENING.md.md)

Project document: Deepening. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/codebase-design/SKILL.md](files/.agents/skills/codebase-design/SKILL.md.md)

**Referenced by:** [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](files/.agents/skills/codebase-design/DESIGN-IT-TWICE.md.md), [.agents/skills/codebase-design/SKILL.md](files/.agents/skills/codebase-design/SKILL.md.md)

### .agents/skills/codebase-design/DESIGN-IT-TWICE.md

[Source](../../.agents/skills/codebase-design/DESIGN-IT-TWICE.md) · [Explanation and every line](files/.agents/skills/codebase-design/DESIGN-IT-TWICE.md.md)

Project document: Design It Twice. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/codebase-design/DEEPENING.md](files/.agents/skills/codebase-design/DEEPENING.md.md), [.agents/skills/codebase-design/SKILL.md](files/.agents/skills/codebase-design/SKILL.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [.agents/skills/codebase-design/SKILL.md](files/.agents/skills/codebase-design/SKILL.md.md)

### .agents/skills/codebase-design/SKILL.md

[Source](../../.agents/skills/codebase-design/SKILL.md) · [Explanation and every line](files/.agents/skills/codebase-design/SKILL.md.md)

Project document: Codebase Design. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/codebase-design/DEEPENING.md](files/.agents/skills/codebase-design/DEEPENING.md.md), [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](files/.agents/skills/codebase-design/DESIGN-IT-TWICE.md.md)

**Referenced by:** [.agents/skills/codebase-design/DEEPENING.md](files/.agents/skills/codebase-design/DEEPENING.md.md), [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](files/.agents/skills/codebase-design/DESIGN-IT-TWICE.md.md)

### .agents/skills/codebase-design/agents/openai.yaml

[Source](../../.agents/skills/codebase-design/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/codebase-design/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/diagnosing-bugs/SKILL.md

[Source](../../.agents/skills/diagnosing-bugs/SKILL.md) · [Explanation and every line](files/.agents/skills/diagnosing-bugs/SKILL.md.md)

Project document: Diagnosing Bugs. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh](files/.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/diagnosing-bugs/agents/openai.yaml

[Source](../../.agents/skills/diagnosing-bugs/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/diagnosing-bugs/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh

[Source](../../.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh) · [Explanation and every line](files/.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/diagnosing-bugs/SKILL.md](files/.agents/skills/diagnosing-bugs/SKILL.md.md)

### .agents/skills/domain-modeling/ADR-FORMAT.md

[Source](../../.agents/skills/domain-modeling/ADR-FORMAT.md) · [Explanation and every line](files/.agents/skills/domain-modeling/ADR-FORMAT.md.md)

Project document: ADR Format. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/domain-modeling/SKILL.md](files/.agents/skills/domain-modeling/SKILL.md.md)

### .agents/skills/domain-modeling/GLOSSARY-FORMAT.md

[Source](../../.agents/skills/domain-modeling/GLOSSARY-FORMAT.md) · [Explanation and every line](files/.agents/skills/domain-modeling/GLOSSARY-FORMAT.md.md)

Project document: GLOSSARY.md Format. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [.agents/skills/domain-modeling/SKILL.md](files/.agents/skills/domain-modeling/SKILL.md.md)

### .agents/skills/domain-modeling/SKILL.md

[Source](../../.agents/skills/domain-modeling/SKILL.md) · [Explanation and every line](files/.agents/skills/domain-modeling/SKILL.md.md)

Project document: Domain Modeling. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/domain-modeling/ADR-FORMAT.md](files/.agents/skills/domain-modeling/ADR-FORMAT.md.md), [.agents/skills/domain-modeling/GLOSSARY-FORMAT.md](files/.agents/skills/domain-modeling/GLOSSARY-FORMAT.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/domain-modeling/agents/openai.yaml

[Source](../../.agents/skills/domain-modeling/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/domain-modeling/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grill-me/SKILL.md

[Source](../../.agents/skills/grill-me/SKILL.md) · [Explanation and every line](files/.agents/skills/grill-me/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grill-me/agents/openai.yaml

[Source](../../.agents/skills/grill-me/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/grill-me/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grill-with-docs/SKILL.md

[Source](../../.agents/skills/grill-with-docs/SKILL.md) · [Explanation and every line](files/.agents/skills/grill-with-docs/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grill-with-docs/agents/openai.yaml

[Source](../../.agents/skills/grill-with-docs/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/grill-with-docs/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grilling/SKILL.md

[Source](../../.agents/skills/grilling/SKILL.md) · [Explanation and every line](files/.agents/skills/grilling/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/grilling/agents/openai.yaml

[Source](../../.agents/skills/grilling/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/grilling/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/handoff/SKILL.md

[Source](../../.agents/skills/handoff/SKILL.md) · [Explanation and every line](files/.agents/skills/handoff/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/handoff/agents/openai.yaml

[Source](../../.agents/skills/handoff/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/handoff/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/implement/SKILL.md

[Source](../../.agents/skills/implement/SKILL.md) · [Explanation and every line](files/.agents/skills/implement/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/implement/agents/openai.yaml

[Source](../../.agents/skills/implement/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/implement/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/implement-spec/SKILL.md

[Source](../../.agents/skills/implement-spec/SKILL.md) · [Explanation and every line](files/.agents/skills/implement-spec/SKILL.md.md)

Project document: Steps. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/implement-spec/agents/openai.yaml

[Source](../../.agents/skills/implement-spec/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/implement-spec/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/improve-codebase-architecture/HTML-REPORT.md

[Source](../../.agents/skills/improve-codebase-architecture/HTML-REPORT.md) · [Explanation and every line](files/.agents/skills/improve-codebase-architecture/HTML-REPORT.md.md)

Project document: HTML Report Format. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/improve-codebase-architecture/SKILL.md](files/.agents/skills/improve-codebase-architecture/SKILL.md.md)

### .agents/skills/improve-codebase-architecture/SKILL.md

[Source](../../.agents/skills/improve-codebase-architecture/SKILL.md) · [Explanation and every line](files/.agents/skills/improve-codebase-architecture/SKILL.md.md)

Project document: Improve Codebase Architecture. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/improve-codebase-architecture/HTML-REPORT.md](files/.agents/skills/improve-codebase-architecture/HTML-REPORT.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/improve-codebase-architecture/agents/openai.yaml

[Source](../../.agents/skills/improve-codebase-architecture/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/improve-codebase-architecture/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/pr/CREDITS.md

[Source](../../.agents/skills/pr/CREDITS.md) · [Explanation and every line](files/.agents/skills/pr/CREDITS.md.md)

Project document: Credits. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/pr/SKILL.md

[Source](../../.agents/skills/pr/SKILL.md) · [Explanation and every line](files/.agents/skills/pr/SKILL.md.md)

Project document: Summary. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/pr/agents/openai.yaml

[Source](../../.agents/skills/pr/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/pr/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/prototype/LOGIC.md

[Source](../../.agents/skills/prototype/LOGIC.md) · [Explanation and every line](files/.agents/skills/prototype/LOGIC.md.md)

Project document: Logic Prototype. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/prototype/SKILL.md](files/.agents/skills/prototype/SKILL.md.md), [.agents/skills/prototype/UI.md](files/.agents/skills/prototype/UI.md.md)

**Referenced by:** [.agents/skills/prototype/SKILL.md](files/.agents/skills/prototype/SKILL.md.md), [.agents/skills/prototype/UI.md](files/.agents/skills/prototype/UI.md.md)

### .agents/skills/prototype/SKILL.md

[Source](../../.agents/skills/prototype/SKILL.md) · [Explanation and every line](files/.agents/skills/prototype/SKILL.md.md)

Project document: Prototype. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/prototype/LOGIC.md](files/.agents/skills/prototype/LOGIC.md.md), [.agents/skills/prototype/UI.md](files/.agents/skills/prototype/UI.md.md)

**Referenced by:** [.agents/skills/prototype/LOGIC.md](files/.agents/skills/prototype/LOGIC.md.md), [.agents/skills/prototype/UI.md](files/.agents/skills/prototype/UI.md.md)

### .agents/skills/prototype/UI.md

[Source](../../.agents/skills/prototype/UI.md) · [Explanation and every line](files/.agents/skills/prototype/UI.md.md)

Project document: UI Prototype. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/prototype/LOGIC.md](files/.agents/skills/prototype/LOGIC.md.md), [.agents/skills/prototype/SKILL.md](files/.agents/skills/prototype/SKILL.md.md)

**Referenced by:** [.agents/skills/prototype/LOGIC.md](files/.agents/skills/prototype/LOGIC.md.md), [.agents/skills/prototype/SKILL.md](files/.agents/skills/prototype/SKILL.md.md)

### .agents/skills/prototype/agents/openai.yaml

[Source](../../.agents/skills/prototype/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/prototype/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/research/SKILL.md

[Source](../../.agents/skills/research/SKILL.md) · [Explanation and every line](files/.agents/skills/research/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/research/agents/openai.yaml

[Source](../../.agents/skills/research/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/research/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/retro/SKILL.md

[Source](../../.agents/skills/retro/SKILL.md) · [Explanation and every line](files/.agents/skills/retro/SKILL.md.md)

Project document: Steps. The companion lists its sections and direct file references.

**Connects to:** [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/retro/agents/openai.yaml

[Source](../../.agents/skills/retro/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/retro/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/setup-matt-pocock-skills/SKILL.md

[Source](../../.agents/skills/setup-matt-pocock-skills/SKILL.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md)

Project document: Setup Matt Pocock's Skills. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/setup-matt-pocock-skills/domain.md](files/.agents/skills/setup-matt-pocock-skills/domain.md.md), [.agents/skills/setup-matt-pocock-skills/issue-tracker-github.md](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-github.md.md), [.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md.md), [.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md.md), [.agents/skills/setup-matt-pocock-skills/triage-labels.md](files/.agents/skills/setup-matt-pocock-skills/triage-labels.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md), [GLOSSARY.md](files/GLOSSARY.md.md), [docs/agents/domain.md](files/docs/agents/domain.md.md), [docs/agents/issue-tracker.md](files/docs/agents/issue-tracker.md.md), [docs/agents/triage-labels.md](files/docs/agents/triage-labels.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/setup-matt-pocock-skills/agents/openai.yaml

[Source](../../.agents/skills/setup-matt-pocock-skills/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/setup-matt-pocock-skills/domain.md

[Source](../../.agents/skills/setup-matt-pocock-skills/domain.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/domain.md.md)

Project document: Domain Docs. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md)

### .agents/skills/setup-matt-pocock-skills/issue-tracker-github.md

[Source](../../.agents/skills/setup-matt-pocock-skills/issue-tracker-github.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-github.md.md)

Project document: Issue tracker: GitHub. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md)

### .agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md

[Source](../../.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md.md)

Project document: Issue tracker: GitLab. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md)

### .agents/skills/setup-matt-pocock-skills/issue-tracker-local.md

[Source](../../.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md.md)

Project document: Issue tracker: Local Markdown. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/setup-matt-pocock-skills/triage-labels.md](files/.agents/skills/setup-matt-pocock-skills/triage-labels.md.md)

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md)

### .agents/skills/setup-matt-pocock-skills/triage-labels.md

[Source](../../.agents/skills/setup-matt-pocock-skills/triage-labels.md) · [Explanation and every line](files/.agents/skills/setup-matt-pocock-skills/triage-labels.md.md)

Project document: Triage Labels. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md](files/.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md.md)

### .agents/skills/tdd/SKILL.md

[Source](../../.agents/skills/tdd/SKILL.md) · [Explanation and every line](files/.agents/skills/tdd/SKILL.md.md)

Project document: Test-Driven Development. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/tdd/mocking.md](files/.agents/skills/tdd/mocking.md.md), [.agents/skills/tdd/tests.md](files/.agents/skills/tdd/tests.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [tests/test_packaging.py](files/tests/test_packaging.py.md)

### .agents/skills/tdd/agents/openai.yaml

[Source](../../.agents/skills/tdd/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/tdd/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/tdd/mocking.md

[Source](../../.agents/skills/tdd/mocking.md) · [Explanation and every line](files/.agents/skills/tdd/mocking.md.md)

Project document: When to Mock. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/tdd/SKILL.md](files/.agents/skills/tdd/SKILL.md.md)

### .agents/skills/tdd/tests.md

[Source](../../.agents/skills/tdd/tests.md) · [Explanation and every line](files/.agents/skills/tdd/tests.md.md)

Project document: Good and Bad Tests. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/tdd/SKILL.md](files/.agents/skills/tdd/SKILL.md.md)

### .agents/skills/teach/LEARNING-RECORD-FORMAT.md

[Source](../../.agents/skills/teach/LEARNING-RECORD-FORMAT.md) · [Explanation and every line](files/.agents/skills/teach/LEARNING-RECORD-FORMAT.md.md)

Project document: Learning Record Format. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/teach/SKILL.md](files/.agents/skills/teach/SKILL.md.md)

### .agents/skills/teach/MISSION-FORMAT.md

[Source](../../.agents/skills/teach/MISSION-FORMAT.md) · [Explanation and every line](files/.agents/skills/teach/MISSION-FORMAT.md.md)

Project document: MISSION.md Format. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/teach/SKILL.md](files/.agents/skills/teach/SKILL.md.md)

### .agents/skills/teach/RESOURCES-FORMAT.md

[Source](../../.agents/skills/teach/RESOURCES-FORMAT.md) · [Explanation and every line](files/.agents/skills/teach/RESOURCES-FORMAT.md.md)

Project document: RESOURCES.md Format. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/teach/SKILL.md](files/.agents/skills/teach/SKILL.md.md)

**Referenced by:** [.agents/skills/teach/SKILL.md](files/.agents/skills/teach/SKILL.md.md)

### .agents/skills/teach/SKILL.md

[Source](../../.agents/skills/teach/SKILL.md) · [Explanation and every line](files/.agents/skills/teach/SKILL.md.md)

Project document: Teaching Workspace. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/teach/LEARNING-RECORD-FORMAT.md](files/.agents/skills/teach/LEARNING-RECORD-FORMAT.md.md), [.agents/skills/teach/MISSION-FORMAT.md](files/.agents/skills/teach/MISSION-FORMAT.md.md), [.agents/skills/teach/RESOURCES-FORMAT.md](files/.agents/skills/teach/RESOURCES-FORMAT.md.md)

**Referenced by:** [.agents/skills/teach/RESOURCES-FORMAT.md](files/.agents/skills/teach/RESOURCES-FORMAT.md.md)

### .agents/skills/teach/agents/openai.yaml

[Source](../../.agents/skills/teach/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/teach/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-questionnaire/SKILL.md

[Source](../../.agents/skills/to-questionnaire/SKILL.md) · [Explanation and every line](files/.agents/skills/to-questionnaire/SKILL.md.md)

Project document: Document structure. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-questionnaire/agents/openai.yaml

[Source](../../.agents/skills/to-questionnaire/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/to-questionnaire/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-spec/SKILL.md

[Source](../../.agents/skills/to-spec/SKILL.md) · [Explanation and every line](files/.agents/skills/to-spec/SKILL.md.md)

Project document: Process. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-spec/agents/openai.yaml

[Source](../../.agents/skills/to-spec/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/to-spec/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-tickets/SKILL.md

[Source](../../.agents/skills/to-tickets/SKILL.md) · [Explanation and every line](files/.agents/skills/to-tickets/SKILL.md.md)

Project document: To Tickets. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/to-tickets/agents/openai.yaml

[Source](../../.agents/skills/to-tickets/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/to-tickets/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/triage/AGENT-BRIEF.md

[Source](../../.agents/skills/triage/AGENT-BRIEF.md) · [Explanation and every line](files/.agents/skills/triage/AGENT-BRIEF.md.md)

Project document: Writing Agent Briefs. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/triage/SKILL.md](files/.agents/skills/triage/SKILL.md.md)

**Referenced by:** [.agents/skills/triage/SKILL.md](files/.agents/skills/triage/SKILL.md.md)

### .agents/skills/triage/OUT-OF-SCOPE.md

[Source](../../.agents/skills/triage/OUT-OF-SCOPE.md) · [Explanation and every line](files/.agents/skills/triage/OUT-OF-SCOPE.md.md)

Project document: Out-of-Scope Knowledge Base. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/triage/SKILL.md](files/.agents/skills/triage/SKILL.md.md)

### .agents/skills/triage/SKILL.md

[Source](../../.agents/skills/triage/SKILL.md) · [Explanation and every line](files/.agents/skills/triage/SKILL.md.md)

Project document: Triage. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/triage/AGENT-BRIEF.md](files/.agents/skills/triage/AGENT-BRIEF.md.md), [.agents/skills/triage/OUT-OF-SCOPE.md](files/.agents/skills/triage/OUT-OF-SCOPE.md.md), [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [.agents/skills/triage/AGENT-BRIEF.md](files/.agents/skills/triage/AGENT-BRIEF.md.md)

### .agents/skills/triage/agents/openai.yaml

[Source](../../.agents/skills/triage/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/triage/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wait-what/SKILL.md

[Source](../../.agents/skills/wait-what/SKILL.md) · [Explanation and every line](files/.agents/skills/wait-what/SKILL.md.md)

Project document: SKILL. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wait-what/agents/openai.yaml

[Source](../../.agents/skills/wait-what/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/wait-what/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wayfinder/SKILL.md

[Source](../../.agents/skills/wayfinder/SKILL.md) · [Explanation and every line](files/.agents/skills/wayfinder/SKILL.md.md)

Project document: Plan, don't do. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wayfinder/agents/openai.yaml

[Source](../../.agents/skills/wayfinder/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/wayfinder/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wizard/SKILL.md

[Source](../../.agents/skills/wizard/SKILL.md) · [Explanation and every line](files/.agents/skills/wizard/SKILL.md.md)

Project document: Wizard. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/wizard/template.sh](files/.agents/skills/wizard/template.sh.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wizard/agents/openai.yaml

[Source](../../.agents/skills/wizard/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/wizard/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .agents/skills/wizard/template.sh

[Source](../../.agents/skills/wizard/template.sh) · [Explanation and every line](files/.agents/skills/wizard/template.sh.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/wizard/SKILL.md](files/.agents/skills/wizard/SKILL.md.md)

### .agents/skills/writing-for-agents/SKILL-MECHANICS.md

[Source](../../.agents/skills/writing-for-agents/SKILL-MECHANICS.md) · [Explanation and every line](files/.agents/skills/writing-for-agents/SKILL-MECHANICS.md.md)

Project document: Skill mechanics. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/writing-for-agents/SKILL.md](files/.agents/skills/writing-for-agents/SKILL.md.md)

**Referenced by:** [.agents/skills/writing-for-agents/SKILL.md](files/.agents/skills/writing-for-agents/SKILL.md.md)

### .agents/skills/writing-for-agents/SKILL.md

[Source](../../.agents/skills/writing-for-agents/SKILL.md) · [Explanation and every line](files/.agents/skills/writing-for-agents/SKILL.md.md)

Project document: Context pointers. The companion lists its sections and direct file references.

**Connects to:** [.agents/skills/writing-for-agents/SKILL-MECHANICS.md](files/.agents/skills/writing-for-agents/SKILL-MECHANICS.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md)

**Referenced by:** [.agents/skills/writing-for-agents/SKILL-MECHANICS.md](files/.agents/skills/writing-for-agents/SKILL-MECHANICS.md.md)

### .agents/skills/writing-for-agents/agents/openai.yaml

[Source](../../.agents/skills/writing-for-agents/agents/openai.yaml) · [Explanation and every line](files/.agents/skills/writing-for-agents/agents/openai.yaml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

## .github (1 files)

### .github/workflows/ci.yml

[Source](../../.github/workflows/ci.yml) · [Explanation and every line](files/.github/workflows/ci.yml.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

**Referenced by:** [tests/test_packaging.py](files/tests/test_packaging.py.md)

## Repository root (10 files)

### .gitattributes

[Source](../../.gitattributes) · [Explanation and every line](files/.gitattributes.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### .gitignore

[Source](../../.gitignore) · [Explanation and every line](files/.gitignore.md)

Tells Git which local caches, databases, CAD documents, credentials, and build outputs to leave out of source control.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### AGENTS.md

[Source](../../AGENTS.md) · [Explanation and every line](files/AGENTS.md.md)

Routes coding assistants to the project issue-tracker, triage-label, and domain-document rules.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/agents/domain.md](files/docs/agents/domain.md.md), [docs/agents/issue-tracker.md](files/docs/agents/issue-tracker.md.md), [docs/agents/triage-labels.md](files/docs/agents/triage-labels.md.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

**Referenced by:** [.agents/skills/ask-matt/SKILL.md](files/.agents/skills/ask-matt/SKILL.md.md), [.agents/skills/retro/SKILL.md](files/.agents/skills/retro/SKILL.md.md), [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [.agents/skills/writing-for-agents/SKILL.md](files/.agents/skills/writing-for-agents/SKILL.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [logs/2026-11-23.md](files/logs/2026-11-23.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### CLAUDE.md

[Source](../../CLAUDE.md) · [Explanation and every line](files/CLAUDE.md.md)

Project document: IntegraCAD Alpha. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/agents/domain.md](files/docs/agents/domain.md.md), [docs/agents/issue-tracker.md](files/docs/agents/issue-tracker.md.md), [docs/agents/triage-labels.md](files/docs/agents/triage-labels.md.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

**Referenced by:** [.agents/skills/retro/SKILL.md](files/.agents/skills/retro/SKILL.md.md), [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [.agents/skills/writing-for-agents/SKILL.md](files/.agents/skills/writing-for-agents/SKILL.md.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

### GLOSSARY.md

[Source](../../GLOSSARY.md) · [Explanation and every line](files/GLOSSARY.md.md)

Defines the project vocabulary, including Actual I/O, Physical Channels, Network Data Points, and Controlled Loads.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/ask-matt/SKILL.md](files/.agents/skills/ask-matt/SKILL.md.md), [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](files/.agents/skills/codebase-design/DESIGN-IT-TWICE.md.md), [.agents/skills/diagnosing-bugs/SKILL.md](files/.agents/skills/diagnosing-bugs/SKILL.md.md), [.agents/skills/domain-modeling/GLOSSARY-FORMAT.md](files/.agents/skills/domain-modeling/GLOSSARY-FORMAT.md.md), [.agents/skills/domain-modeling/SKILL.md](files/.agents/skills/domain-modeling/SKILL.md.md), [.agents/skills/improve-codebase-architecture/SKILL.md](files/.agents/skills/improve-codebase-architecture/SKILL.md.md), [.agents/skills/pr/SKILL.md](files/.agents/skills/pr/SKILL.md.md), [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [.agents/skills/setup-matt-pocock-skills/domain.md](files/.agents/skills/setup-matt-pocock-skills/domain.md.md), [.agents/skills/tdd/SKILL.md](files/.agents/skills/tdd/SKILL.md.md), [.agents/skills/triage/SKILL.md](files/.agents/skills/triage/SKILL.md.md), [.agents/skills/wait-what/SKILL.md](files/.agents/skills/wait-what/SKILL.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md), [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agents/domain.md](files/docs/agents/domain.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### LICENSE

[Source](../../LICENSE) · [Explanation and every line](files/LICENSE.md)

Records the MIT permissions and conditions for this project; external manufacturer assets retain their own terms.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [package.xml](files/package.xml.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md)

### README.md

[Source](../../README.md) · [Explanation and every line](files/README.md.md)

Introduces the workbench, its development status, review boundary, and starting documents.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [docs/superpowers/specs/2026-11-06-integracad-alpha.md](files/docs/superpowers/specs/2026-11-06-integracad-alpha.md.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### package.xml

[Source](../../package.xml) · [Explanation and every line](files/package.xml.md)

Tells FreeCAD Addon Manager the package identity, workbench class, namespaced source directory, icons, and add-on dependencies.

**Connects to:** [LICENSE](files/LICENSE.md), [freecad/IntegraCADAlpha/resources/icons/integracad.svg](files/freecad/IntegraCADAlpha/resources/icons/integracad.svg.md)

**Referenced by:** [docs/BACKLOG.md](files/docs/BACKLOG.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/evidence/2026-11-06-final-package-qa.md](files/docs/evidence/2026-11-06-final-package-qa.md.md), [docs/evidence/2026-11-06-source-package-audit.md](files/docs/evidence/2026-11-06-source-package-audit.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

### pyproject.toml

[Source](../../pyproject.toml) · [Explanation and every line](files/pyproject.toml.md)

Configures Python packaging, Python-version requirements, package discovery, and included HTML/SVG resources.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [integracad/__init__.py](files/integracad/__init__.py.md), [integracad_server/__init__.py](files/integracad_server/__init__.py.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

### workflow.toml

[Source](../../workflow.toml) · [Explanation and every line](files/workflow.toml.md)

Describes the intended ten-stage workflow, inputs, outputs, forms, and tree layout. It is a declarative design document; no TOML reader is assumed to execute these stages.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [docs/WORKFLOW_ALIGNMENT.md](files/docs/WORKFLOW_ALIGNMENT.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

## catalogs (13 files)

### catalogs/controlled_loads_protection_32.json

[Source](../../catalogs/controlled_loads_protection_32.json) · [Explanation and every line](files/catalogs/controlled_loads_protection_32.json.md)

Structured project data for controlled loads protection 32; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/din_rail_accessory.json

[Source](../../catalogs/din_rail_accessory.json) · [Explanation and every line](files/catalogs/din_rail_accessory.json.md)

Structured project data for din rail accessory; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/distribution_relay_protection_32.json

[Source](../../catalogs/distribution_relay_protection_32.json) · [Explanation and every line](files/catalogs/distribution_relay_protection_32.json.md)

Structured project data for distribution relay protection 32; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/enclosure_mounting.json

[Source](../../catalogs/enclosure_mounting.json) · [Explanation and every line](files/catalogs/enclosure_mounting.json.md)

Structured project data for enclosure mounting; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/hmi_network.json

[Source](../../catalogs/hmi_network.json) · [Explanation and every line](files/catalogs/hmi_network.json.md)

Structured project data for hmi network; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/index.json

[Source](../../catalogs/index.json) · [Explanation and every line](files/catalogs/index.json.md)

Declares the modular Sourced Hardware Catalog manifest, subsystem slice order, and explicit open_catalog_gaps for unpopulated Control Panel Standard roles.

**Connects to:** [catalogs/controlled_loads_protection_32.json](files/catalogs/controlled_loads_protection_32.json.md), [catalogs/din_rail_accessory.json](files/catalogs/din_rail_accessory.json.md), [catalogs/distribution_relay_protection_32.json](files/catalogs/distribution_relay_protection_32.json.md), [catalogs/enclosure_mounting.json](files/catalogs/enclosure_mounting.json.md), [catalogs/hmi_network.json](files/catalogs/hmi_network.json.md), [catalogs/io_fuse_gap_roles_32.json](files/catalogs/io_fuse_gap_roles_32.json.md), [catalogs/pilot_stack_safety_3sk.json](files/catalogs/pilot_stack_safety_3sk.json.md), [catalogs/power_control.json](files/catalogs/power_control.json.md), [catalogs/power_supply.json](files/catalogs/power_supply.json.md), [catalogs/s7_1200_g2.json](files/catalogs/s7_1200_g2.json.md), [catalogs/safety_ground_issue33.json](files/catalogs/safety_ground_issue33.json.md), [catalogs/terminal_grounding_spd.json](files/catalogs/terminal_grounding_spd.json.md)

**Referenced by:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### catalogs/io_fuse_gap_roles_32.json

[Source](../../catalogs/io_fuse_gap_roles_32.json) · [Explanation and every line](files/catalogs/io_fuse_gap_roles_32.json.md)

Structured project data for io fuse gap roles 32; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/pilot_stack_safety_3sk.json

[Source](../../catalogs/pilot_stack_safety_3sk.json) · [Explanation and every line](files/catalogs/pilot_stack_safety_3sk.json.md)

Structured project data for pilot stack safety 3sk; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/power_control.json

[Source](../../catalogs/power_control.json) · [Explanation and every line](files/catalogs/power_control.json.md)

Structured project data for power control; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/power_supply.json

[Source](../../catalogs/power_supply.json) · [Explanation and every line](files/catalogs/power_supply.json.md)

Structured project data for power supply; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/s7_1200_g2.json

[Source](../../catalogs/s7_1200_g2.json) · [Explanation and every line](files/catalogs/s7_1200_g2.json.md)

Stores verified Siemens S7-1200 G2 CPU and local signal-module metadata with structured provenance and explicit unresolved UL/HazLoc review status.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### catalogs/safety_ground_issue33.json

[Source](../../catalogs/safety_ground_issue33.json) · [Explanation and every line](files/catalogs/safety_ground_issue33.json.md)

Structured project data for safety ground issue33; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

### catalogs/terminal_grounding_spd.json

[Source](../../catalogs/terminal_grounding_spd.json) · [Explanation and every line](files/catalogs/terminal_grounding_spd.json.md)

Structured project data for terminal grounding spd; keys and values are explained in the line walkthrough.

**Connects to:** No direct scanned reference found.

**Referenced by:** [catalogs/index.json](files/catalogs/index.json.md)

## docs (126 files)

### docs/AGENT_ROSTER.md

[Source](../AGENT_ROSTER.md) · [Explanation and every line](files/docs/AGENT_ROSTER.md.md)

Project document: Agent roster and delegation. The companion lists its sections and direct file references.

**Connects to:** [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md), [docs/agents/digital_design/ROLE.md](files/docs/agents/digital_design/ROLE.md.md)

**Referenced by:** [README.md](files/README.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md), [docs/agent_inventory/agents/roles/backend_guy.md](files/docs/agent_inventory/agents/roles/backend_guy.md.md), [docs/agent_inventory/agents/roles/cad_asset_importer.md](files/docs/agent_inventory/agents/roles/cad_asset_importer.md.md), [docs/agent_inventory/agents/roles/cad_asset_scout.md](files/docs/agent_inventory/agents/roles/cad_asset_scout.md.md), [docs/agent_inventory/agents/roles/circuit_protection_sme.md](files/docs/agent_inventory/agents/roles/circuit_protection_sme.md.md), [docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md](files/docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md.md), [docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md](files/docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md.md), [docs/agent_inventory/agents/roles/controls_engineer_guy.md](files/docs/agent_inventory/agents/roles/controls_engineer_guy.md.md), [docs/agent_inventory/agents/roles/digital_design.md](files/docs/agent_inventory/agents/roles/digital_design.md.md), [docs/agent_inventory/agents/roles/docu_nerd.md](files/docs/agent_inventory/agents/roles/docu_nerd.md.md), [docs/agent_inventory/agents/roles/freecad_api_sme.md](files/docs/agent_inventory/agents/roles/freecad_api_sme.md.md), [docs/agent_inventory/agents/roles/freecad_guy.md](files/docs/agent_inventory/agents/roles/freecad_guy.md.md), [docs/agent_inventory/agents/roles/gui_expert.md](files/docs/agent_inventory/agents/roles/gui_expert.md.md), [docs/agent_inventory/agents/roles/historian.md](files/docs/agent_inventory/agents/roles/historian.md.md), [docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md](files/docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md.md), [docs/agent_inventory/agents/roles/integration_scout.md](files/docs/agent_inventory/agents/roles/integration_scout.md.md), [docs/agent_inventory/agents/roles/manual_guy.md](files/docs/agent_inventory/agents/roles/manual_guy.md.md), [docs/agent_inventory/agents/roles/motor_sizing_sme.md](files/docs/agent_inventory/agents/roles/motor_sizing_sme.md.md), [docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md](files/docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md.md), [docs/agent_inventory/agents/roles/panel_builder.md](files/docs/agent_inventory/agents/roles/panel_builder.md.md), [docs/agent_inventory/agents/roles/python_guy.md](files/docs/agent_inventory/agents/roles/python_guy.md.md), [docs/agent_inventory/agents/roles/qa_guy.md](files/docs/agent_inventory/agents/roles/qa_guy.md.md), [docs/agent_inventory/agents/roles/readme_guy.md](files/docs/agent_inventory/agents/roles/readme_guy.md.md), [docs/agent_inventory/agents/roles/schema_guy.md](files/docs/agent_inventory/agents/roles/schema_guy.md.md), [docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md](files/docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md.md), [docs/agent_inventory/agents/roles/standards_adapter_sme.md](files/docs/agent_inventory/agents/roles/standards_adapter_sme.md.md), [docs/agent_inventory/agents/roles/tony_cad.md](files/docs/agent_inventory/agents/roles/tony_cad.md.md), [docs/agent_inventory/agents/roles/vendor_catalog_sme.md](files/docs/agent_inventory/agents/roles/vendor_catalog_sme.md.md), [docs/agent_inventory/agents/roles/web_interface_guy.md](files/docs/agent_inventory/agents/roles/web_interface_guy.md.md)

### docs/BACKLOG.md

[Source](../BACKLOG.md) · [Explanation and every line](files/docs/BACKLOG.md.md)

Records the owner’s broader priorities and deferred projects; it is planning context rather than executable IntegraCAD behavior.

**Connects to:** [package.xml](files/package.xml.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### docs/CONTROLS_REVIEW_2026-11-06.md

[Source](../CONTROLS_REVIEW_2026-11-06.md) · [Explanation and every line](files/docs/CONTROLS_REVIEW_2026-11-06.md.md)

Project document: Controls engineering review — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md)

### docs/ControlPanelStandard.md

[Source](../ControlPanelStandard.md) · [Explanation and every line](files/docs/ControlPanelStandard.md.md)

Project document: Control Panel Standard (`ControlPanelStandard.md`). The companion lists its sections and direct file references.

**Connects to:** [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md](files/docs/adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

### docs/DECISION_HISTORY.md

[Source](../DECISION_HISTORY.md) · [Explanation and every line](files/docs/DECISION_HISTORY.md.md)

Project document: IntegraCAD Alpha decision history. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md), [docs/ControlPanelStandard.md](files/docs/ControlPanelStandard.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md), [integracad/intake.py](files/integracad/intake.py.md), [tests/test_intake.py](files/tests/test_intake.py.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md)

### docs/FILE_CLEANUP_AUDIT.md

[Source](../FILE_CLEANUP_AUDIT.md) · [Explanation and every line](files/docs/FILE_CLEANUP_AUDIT.md.md)

Records evidence-backed cleanup candidates, retained historical material, and checks required before any deletion.

**Connects to:** [.gitignore](files/.gitignore.md), [LICENSE](files/LICENSE.md), [docs/BACKLOG.md](files/docs/BACKLOG.md.md), [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md), [freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg](files/freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg.md), [integracad_server/index.html](files/integracad_server/index.html.md), [logs/2026-11-23.md](files/logs/2026-11-23.md.md), [package.xml](files/package.xml.md), [pyproject.toml](files/pyproject.toml.md), [scripts/templates/file_mindmap.html](files/scripts/templates/file_mindmap.html.md), [tests/freecad/integracad_drawings_debug.FCMacro](files/tests/freecad/integracad_drawings_debug.FCMacro.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md), [tests/test_signal_intake_gui.py](files/tests/test_signal_intake_gui.py.md), [workflow.toml](files/workflow.toml.md)

**Referenced by:** [README.md](files/README.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### docs/ICON_DESIGN.md

[Source](../ICON_DESIGN.md) · [Explanation and every line](files/docs/ICON_DESIGN.md.md)

Project document: IntegraCAD Alpha icon family. The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/place-terminal-sizes.png](files/docs/evidence/place-terminal-sizes.png.md), [docs/evidence/toolbar-icons-dark.png](files/docs/evidence/toolbar-icons-dark.png.md), [docs/evidence/toolbar-icons-light.png](files/docs/evidence/toolbar-icons-light.png.md)

**Referenced by:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/WORKBENCH_GUIDE_REVIEW.md](files/docs/WORKBENCH_GUIDE_REVIEW.md.md)

### docs/INDEPENDENT_REVIEW_2026-11-06.md

[Source](../INDEPENDENT_REVIEW_2026-11-06.md) · [Explanation and every line](files/docs/INDEPENDENT_REVIEW_2026-11-06.md.md)

Project document: Independent implementation review — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/INFEED_SIZING_RULE.md

[Source](../INFEED_SIZING_RULE.md) · [Explanation and every line](files/docs/INFEED_SIZING_RULE.md.md)

Project document: Sourced infeed conductor proposal. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### docs/IO_INTAKE_TEST_DRIVE.md

[Source](../IO_INTAKE_TEST_DRIVE.md) · [Explanation and every line](files/docs/IO_INTAKE_TEST_DRIVE.md.md)

Project document: FreeCAD 1.1.4 I/O intake test drive. The companion lists its sections and direct file references.

**Connects to:** [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [scripts/install_workbench.py](files/scripts/install_workbench.py.md)

**Referenced by:** [docs/QUICK_START.md](files/docs/QUICK_START.md.md)

### docs/QUICK_START.md

[Source](../QUICK_START.md) · [Explanation and every line](files/docs/QUICK_START.md.md)

Project document: IntegraCAD Alpha — working development build. The companion lists its sections and direct file references.

**Connects to:** [docs/INFEED_SIZING_RULE.md](files/docs/INFEED_SIZING_RULE.md.md), [docs/IO_INTAKE_TEST_DRIVE.md](files/docs/IO_INTAKE_TEST_DRIVE.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [package.xml](files/package.xml.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/install_workbench.py](files/scripts/install_workbench.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md)

**Referenced by:** [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md)

### docs/REFERENCE_REGISTER.md

[Source](../REFERENCE_REGISTER.md) · [Explanation and every line](files/docs/REFERENCE_REGISTER.md.md)

Project document: Controls context register. The companion lists its sections and direct file references.

**Connects to:** [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/REQUIREMENTS_ACCEPTANCE.md

[Source](../REQUIREMENTS_ACCEPTANCE.md) · [Explanation and every line](files/docs/REQUIREMENTS_ACCEPTANCE.md.md)

Project document: Requirements and acceptance evidence. The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/integracad_hardware_terminal.json](files/docs/evidence/integracad_hardware_terminal.json.md)

**Referenced by:** [README.md](files/README.md.md), [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [docs/WORKFLOW_ALIGNMENT.md](files/docs/WORKFLOW_ALIGNMENT.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [docs/superpowers/specs/2026-11-06-integracad-alpha.md](files/docs/superpowers/specs/2026-11-06-integracad-alpha.md.md)

### docs/RESTART_HANDOFF.md

[Source](../RESTART_HANDOFF.md) · [Explanation and every line](files/docs/RESTART_HANDOFF.md.md)

Project document: Restart handoff — 2026-12-10. The companion lists its sections and direct file references.

**Connects to:** [AGENTS.md](files/AGENTS.md.md), [GLOSSARY.md](files/GLOSSARY.md.md), [docs/BACKLOG.md](files/docs/BACKLOG.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md), [logs/2026-11-23.md](files/logs/2026-11-23.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/templates/file_mindmap.html](files/scripts/templates/file_mindmap.html.md), [tests/test_repository_guide.py](files/tests/test_repository_guide.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/STANDARDS_GUARDRAILS_AND_GAPS.md

[Source](../STANDARDS_GUARDRAILS_AND_GAPS.md) · [Explanation and every line](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md)

Project document: Standards Guardrails, Controlled Load Model & Knowledge-Gap Register. The companion lists its sections and direct file references.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/infeed_proposal.py](files/integracad/infeed_proposal.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/parts.py](files/integracad/parts.py.md)

**Referenced by:** [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

### docs/STATUS.md

[Source](../STATUS.md) · [Explanation and every line](files/docs/STATUS.md.md)

Project document: Project status. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md), [docs/CONTROLS_REVIEW_2026-11-06.md](files/docs/CONTROLS_REVIEW_2026-11-06.md.md), [docs/ControlPanelStandard.md](files/docs/ControlPanelStandard.md.md), [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md), [docs/evidence/2026-11-06-pm-roadmap-consolidation.md](files/docs/evidence/2026-11-06-pm-roadmap-consolidation.md.md), [docs/evidence/2026-11-06-source-package-audit.md](files/docs/evidence/2026-11-06-source-package-audit.md.md), [docs/evidence/integracad_hardware_terminal.json](files/docs/evidence/integracad_hardware_terminal.json.md), [docs/evidence/integracad_icons.json](files/docs/evidence/integracad_icons.json.md), [docs/evidence/integracad_import_formats.json](files/docs/evidence/integracad_import_formats.json.md), [docs/evidence/integracad_persistence_e2e.json](files/docs/evidence/integracad_persistence_e2e.json.md), [integracad/terminals.py](files/integracad/terminals.py.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_import_formats.FCMacro](files/tests/freecad/integracad_import_formats.FCMacro.md)

**Referenced by:** [README.md](files/README.md.md), [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md), [docs/evidence/2026-11-06-pm-roadmap-consolidation.md](files/docs/evidence/2026-11-06-pm-roadmap-consolidation.md.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

### docs/TOOLBAR_WORKFLOW.md

[Source](../TOOLBAR_WORKFLOW.md) · [Explanation and every line](files/docs/TOOLBAR_WORKFLOW.md.md)

Project document: IntegraCAD Alpha toolbar and workflow guide. The companion lists its sections and direct file references.

**Connects to:** [docs/INFEED_SIZING_RULE.md](files/docs/INFEED_SIZING_RULE.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/evidence/integracad_hardware_terminal.json](files/docs/evidence/integracad_hardware_terminal.json.md), [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [freecad/IntegraCADAlpha/resources/icons/bom.svg](files/freecad/IntegraCADAlpha/resources/icons/bom.svg.md), [freecad/IntegraCADAlpha/resources/icons/calculations.svg](files/freecad/IntegraCADAlpha/resources/icons/calculations.svg.md), [freecad/IntegraCADAlpha/resources/icons/circuit.svg](files/freecad/IntegraCADAlpha/resources/icons/circuit.svg.md), [freecad/IntegraCADAlpha/resources/icons/documents.svg](files/freecad/IntegraCADAlpha/resources/icons/documents.svg.md), [freecad/IntegraCADAlpha/resources/icons/edit.svg](files/freecad/IntegraCADAlpha/resources/icons/edit.svg.md), [freecad/IntegraCADAlpha/resources/icons/fasteners.svg](files/freecad/IntegraCADAlpha/resources/icons/fasteners.svg.md), [freecad/IntegraCADAlpha/resources/icons/forms.svg](files/freecad/IntegraCADAlpha/resources/icons/forms.svg.md), [freecad/IntegraCADAlpha/resources/icons/global_library.svg](files/freecad/IntegraCADAlpha/resources/icons/global_library.svg.md), [freecad/IntegraCADAlpha/resources/icons/hardware.svg](files/freecad/IntegraCADAlpha/resources/icons/hardware.svg.md), [freecad/IntegraCADAlpha/resources/icons/import.svg](files/freecad/IntegraCADAlpha/resources/icons/import.svg.md), [freecad/IntegraCADAlpha/resources/icons/ladder.svg](files/freecad/IntegraCADAlpha/resources/icons/ladder.svg.md), [freecad/IntegraCADAlpha/resources/icons/library.svg](files/freecad/IntegraCADAlpha/resources/icons/library.svg.md), [freecad/IntegraCADAlpha/resources/icons/manager.svg](files/freecad/IntegraCADAlpha/resources/icons/manager.svg.md), [freecad/IntegraCADAlpha/resources/icons/open.svg](files/freecad/IntegraCADAlpha/resources/icons/open.svg.md), [freecad/IntegraCADAlpha/resources/icons/panel.svg](files/freecad/IntegraCADAlpha/resources/icons/panel.svg.md), [freecad/IntegraCADAlpha/resources/icons/place_terminal.svg](files/freecad/IntegraCADAlpha/resources/icons/place_terminal.svg.md), [freecad/IntegraCADAlpha/resources/icons/preferences.svg](files/freecad/IntegraCADAlpha/resources/icons/preferences.svg.md), [freecad/IntegraCADAlpha/resources/icons/project.svg](files/freecad/IntegraCADAlpha/resources/icons/project.svg.md), [freecad/IntegraCADAlpha/resources/icons/remount.svg](files/freecad/IntegraCADAlpha/resources/icons/remount.svg.md), [freecad/IntegraCADAlpha/resources/icons/safety.svg](files/freecad/IntegraCADAlpha/resources/icons/safety.svg.md), [freecad/IntegraCADAlpha/resources/icons/signal.svg](files/freecad/IntegraCADAlpha/resources/icons/signal.svg.md), [freecad/IntegraCADAlpha/resources/icons/terminal.svg](files/freecad/IntegraCADAlpha/resources/icons/terminal.svg.md), [freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg](files/freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg.md), [freecad/IntegraCADAlpha/resources/icons/trace.svg](files/freecad/IntegraCADAlpha/resources/icons/trace.svg.md), [freecad/IntegraCADAlpha/resources/icons/wiring.svg](files/freecad/IntegraCADAlpha/resources/icons/wiring.svg.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [workflow.toml](files/workflow.toml.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/WORKBENCH_GUIDE_REVIEW.md

[Source](../WORKBENCH_GUIDE_REVIEW.md) · [Explanation and every line](files/docs/WORKBENCH_GUIDE_REVIEW.md.md)

Project document: Workbench guide and template review. The companion lists its sections and direct file references.

**Connects to:** [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/WORKFLOW_ALIGNMENT.md

[Source](../WORKFLOW_ALIGNMENT.md) · [Explanation and every line](files/docs/WORKFLOW_ALIGNMENT.md.md)

Project document: Workflow alignment. The companion lists its sections and direct file references.

**Connects to:** [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [workflow.toml](files/workflow.toml.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/WORKFLOW_HANDS_ON_TEST.md

[Source](../WORKFLOW_HANDS_ON_TEST.md) · [Explanation and every line](files/docs/WORKFLOW_HANDS_ON_TEST.md.md)

Project document: Workflow hands-on test. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/adr/0000-template.md

[Source](../adr/0000-template.md) · [Explanation and every line](files/docs/adr/0000-template.md.md)

Architecture decision record: ADR-NNNN: <Short Decision Title>. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/adr/0001-acceptance-documentation-not-certification.md

[Source](../adr/0001-acceptance-documentation-not-certification.md) · [Explanation and every line](files/docs/adr/0001-acceptance-documentation-not-certification.md.md)

Architecture decision record: Acceptance documentation, not software certification. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/adr/0002-ul508a-universal-part-listing-and-standards-guardrails.md

[Source](../adr/0002-ul508a-universal-part-listing-and-standards-guardrails.md) · [Explanation and every line](files/docs/adr/0002-ul508a-universal-part-listing-and-standards-guardrails.md.md)

Architecture decision record: UL 508A universal part listing gate and standards profile guardrails. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md

[Source](../adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md) · [Explanation and every line](files/docs/adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md.md)

Architecture decision record: Siemens S7-1200 Configurator, Controlled Loads, and industry-leader panel catalog. The companion lists its sections and direct file references.

**Connects to:** [docs/ControlPanelStandard.md](files/docs/ControlPanelStandard.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/agent_inventory/AGENTS_ON_FILE.json

[Source](../agent_inventory/AGENTS_ON_FILE.json) · [Explanation and every line](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

Structured project data for AGENTS ON FILE; keys and values are explained in the line walkthrough.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md)

**Referenced by:** [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [docs/agent_inventory/AGENT_DATA_SCHEMA.md](files/docs/agent_inventory/AGENT_DATA_SCHEMA.md.md), [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md), [docs/agent_inventory/README.md](files/docs/agent_inventory/README.md.md), [docs/agent_inventory/agents/roles/backend_guy.md](files/docs/agent_inventory/agents/roles/backend_guy.md.md), [docs/agent_inventory/agents/roles/cad_asset_importer.md](files/docs/agent_inventory/agents/roles/cad_asset_importer.md.md), [docs/agent_inventory/agents/roles/cad_asset_scout.md](files/docs/agent_inventory/agents/roles/cad_asset_scout.md.md), [docs/agent_inventory/agents/roles/circuit_protection_sme.md](files/docs/agent_inventory/agents/roles/circuit_protection_sme.md.md), [docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md](files/docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md.md), [docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md](files/docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md.md), [docs/agent_inventory/agents/roles/controls_engineer_guy.md](files/docs/agent_inventory/agents/roles/controls_engineer_guy.md.md), [docs/agent_inventory/agents/roles/digital_design.md](files/docs/agent_inventory/agents/roles/digital_design.md.md), [docs/agent_inventory/agents/roles/docu_nerd.md](files/docs/agent_inventory/agents/roles/docu_nerd.md.md), [docs/agent_inventory/agents/roles/freecad_api_sme.md](files/docs/agent_inventory/agents/roles/freecad_api_sme.md.md), [docs/agent_inventory/agents/roles/freecad_guy.md](files/docs/agent_inventory/agents/roles/freecad_guy.md.md), [docs/agent_inventory/agents/roles/gui_expert.md](files/docs/agent_inventory/agents/roles/gui_expert.md.md), [docs/agent_inventory/agents/roles/historian.md](files/docs/agent_inventory/agents/roles/historian.md.md), [docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md](files/docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md.md), [docs/agent_inventory/agents/roles/integration_scout.md](files/docs/agent_inventory/agents/roles/integration_scout.md.md), [docs/agent_inventory/agents/roles/manual_guy.md](files/docs/agent_inventory/agents/roles/manual_guy.md.md), [docs/agent_inventory/agents/roles/motor_sizing_sme.md](files/docs/agent_inventory/agents/roles/motor_sizing_sme.md.md), [docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md](files/docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md.md), [docs/agent_inventory/agents/roles/panel_builder.md](files/docs/agent_inventory/agents/roles/panel_builder.md.md), [docs/agent_inventory/agents/roles/python_guy.md](files/docs/agent_inventory/agents/roles/python_guy.md.md), [docs/agent_inventory/agents/roles/qa_guy.md](files/docs/agent_inventory/agents/roles/qa_guy.md.md), [docs/agent_inventory/agents/roles/readme_guy.md](files/docs/agent_inventory/agents/roles/readme_guy.md.md), [docs/agent_inventory/agents/roles/schema_guy.md](files/docs/agent_inventory/agents/roles/schema_guy.md.md), [docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md](files/docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md.md), [docs/agent_inventory/agents/roles/standards_adapter_sme.md](files/docs/agent_inventory/agents/roles/standards_adapter_sme.md.md), [docs/agent_inventory/agents/roles/tony_cad.md](files/docs/agent_inventory/agents/roles/tony_cad.md.md), [docs/agent_inventory/agents/roles/vendor_catalog_sme.md](files/docs/agent_inventory/agents/roles/vendor_catalog_sme.md.md), [docs/agent_inventory/agents/roles/web_interface_guy.md](files/docs/agent_inventory/agents/roles/web_interface_guy.md.md)

### docs/agent_inventory/AGENTS_ON_FILE.schema.json

[Source](../agent_inventory/AGENTS_ON_FILE.schema.json) · [Explanation and every line](files/docs/agent_inventory/AGENTS_ON_FILE.schema.json.md)

JSON Schema describing the permitted structure and required fields of the agent inventory.

**Connects to:** [integracad/__init__.py](files/integracad/__init__.py.md)

**Referenced by:** [docs/agent_inventory/README.md](files/docs/agent_inventory/README.md.md)

### docs/agent_inventory/AGENT_DATA_SCHEMA.md

[Source](../agent_inventory/AGENT_DATA_SCHEMA.md) · [Explanation and every line](files/docs/agent_inventory/AGENT_DATA_SCHEMA.md.md)

Project document: Agent inventory data schema. The companion lists its sections and direct file references.

**Connects to:** [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/README.md](files/docs/agent_inventory/README.md.md)

### docs/agent_inventory/AGENT_PROFILES_INDEX.md

[Source](../agent_inventory/AGENT_PROFILES_INDEX.md) · [Explanation and every line](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

Project document: Agent profile index. The companion lists its sections and direct file references.

**Connects to:** [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md), [docs/agent_inventory/agents/roles/backend_guy.md](files/docs/agent_inventory/agents/roles/backend_guy.md.md), [docs/agent_inventory/agents/roles/cad_asset_importer.md](files/docs/agent_inventory/agents/roles/cad_asset_importer.md.md), [docs/agent_inventory/agents/roles/cad_asset_scout.md](files/docs/agent_inventory/agents/roles/cad_asset_scout.md.md), [docs/agent_inventory/agents/roles/circuit_protection_sme.md](files/docs/agent_inventory/agents/roles/circuit_protection_sme.md.md), [docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md](files/docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md.md), [docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md](files/docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md.md), [docs/agent_inventory/agents/roles/controls_engineer_guy.md](files/docs/agent_inventory/agents/roles/controls_engineer_guy.md.md), [docs/agent_inventory/agents/roles/digital_design.md](files/docs/agent_inventory/agents/roles/digital_design.md.md), [docs/agent_inventory/agents/roles/docu_nerd.md](files/docs/agent_inventory/agents/roles/docu_nerd.md.md), [docs/agent_inventory/agents/roles/freecad_api_sme.md](files/docs/agent_inventory/agents/roles/freecad_api_sme.md.md), [docs/agent_inventory/agents/roles/freecad_guy.md](files/docs/agent_inventory/agents/roles/freecad_guy.md.md), [docs/agent_inventory/agents/roles/gui_expert.md](files/docs/agent_inventory/agents/roles/gui_expert.md.md), [docs/agent_inventory/agents/roles/historian.md](files/docs/agent_inventory/agents/roles/historian.md.md), [docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md](files/docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md.md), [docs/agent_inventory/agents/roles/integration_scout.md](files/docs/agent_inventory/agents/roles/integration_scout.md.md), [docs/agent_inventory/agents/roles/manual_guy.md](files/docs/agent_inventory/agents/roles/manual_guy.md.md), [docs/agent_inventory/agents/roles/motor_sizing_sme.md](files/docs/agent_inventory/agents/roles/motor_sizing_sme.md.md), [docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md](files/docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md.md), [docs/agent_inventory/agents/roles/panel_builder.md](files/docs/agent_inventory/agents/roles/panel_builder.md.md), [docs/agent_inventory/agents/roles/python_guy.md](files/docs/agent_inventory/agents/roles/python_guy.md.md), [docs/agent_inventory/agents/roles/qa_guy.md](files/docs/agent_inventory/agents/roles/qa_guy.md.md), [docs/agent_inventory/agents/roles/readme_guy.md](files/docs/agent_inventory/agents/roles/readme_guy.md.md), [docs/agent_inventory/agents/roles/schema_guy.md](files/docs/agent_inventory/agents/roles/schema_guy.md.md), [docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md](files/docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md.md), [docs/agent_inventory/agents/roles/standards_adapter_sme.md](files/docs/agent_inventory/agents/roles/standards_adapter_sme.md.md), [docs/agent_inventory/agents/roles/tony_cad.md](files/docs/agent_inventory/agents/roles/tony_cad.md.md), [docs/agent_inventory/agents/roles/vendor_catalog_sme.md](files/docs/agent_inventory/agents/roles/vendor_catalog_sme.md.md), [docs/agent_inventory/agents/roles/web_interface_guy.md](files/docs/agent_inventory/agents/roles/web_interface_guy.md.md), [docs/agent_inventory/agents/runtime/backend_builder.md](files/docs/agent_inventory/agents/runtime/backend_builder.md.md), [docs/agent_inventory/agents/runtime/circuit_protection_sme.md](files/docs/agent_inventory/agents/runtime/circuit_protection_sme.md.md), [docs/agent_inventory/agents/runtime/controls_engineer.md](files/docs/agent_inventory/agents/runtime/controls_engineer.md.md), [docs/agent_inventory/agents/runtime/controls_intake_review.md](files/docs/agent_inventory/agents/runtime/controls_intake_review.md.md), [docs/agent_inventory/agents/runtime/digital_design.md](files/docs/agent_inventory/agents/runtime/digital_design.md.md), [docs/agent_inventory/agents/runtime/documentation.md](files/docs/agent_inventory/agents/runtime/documentation.md.md), [docs/agent_inventory/agents/runtime/gui_builder.md](files/docs/agent_inventory/agents/runtime/gui_builder.md.md), [docs/agent_inventory/agents/runtime/gui_expert.md](files/docs/agent_inventory/agents/runtime/gui_expert.md.md), [docs/agent_inventory/agents/runtime/gui_intake_review.md](files/docs/agent_inventory/agents/runtime/gui_intake_review.md.md), [docs/agent_inventory/agents/runtime/historian.md](files/docs/agent_inventory/agents/runtime/historian.md.md), [docs/agent_inventory/agents/runtime/iec_sme.md](files/docs/agent_inventory/agents/runtime/iec_sme.md.md), [docs/agent_inventory/agents/runtime/intake_qa.md](files/docs/agent_inventory/agents/runtime/intake_qa.md.md), [docs/agent_inventory/agents/runtime/intake_revision_qa.md](files/docs/agent_inventory/agents/runtime/intake_revision_qa.md.md), [docs/agent_inventory/agents/runtime/integration_scout.md](files/docs/agent_inventory/agents/runtime/integration_scout.md.md), [docs/agent_inventory/agents/runtime/motor_sizing_sme.md](files/docs/agent_inventory/agents/runtime/motor_sizing_sme.md.md), [docs/agent_inventory/agents/runtime/nfpa_sme.md](files/docs/agent_inventory/agents/runtime/nfpa_sme.md.md), [docs/agent_inventory/agents/runtime/project_form.md](files/docs/agent_inventory/agents/runtime/project_form.md.md), [docs/agent_inventory/agents/runtime/project_manager.md](files/docs/agent_inventory/agents/runtime/project_manager.md.md), [docs/agent_inventory/agents/runtime/root.md](files/docs/agent_inventory/agents/runtime/root.md.md), [docs/agent_inventory/agents/runtime/siemens_sme.md](files/docs/agent_inventory/agents/runtime/siemens_sme.md.md), [docs/agent_inventory/agents/runtime/signal_form.md](files/docs/agent_inventory/agents/runtime/signal_form.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/agent_inventory/README.md

[Source](../agent_inventory/README.md) · [Explanation and every line](files/docs/agent_inventory/README.md.md)

Project document: IntegraCAD Alpha agent inventory and remaining work. The companion lists its sections and direct file references.

**Connects to:** [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md), [docs/agent_inventory/AGENTS_ON_FILE.schema.json](files/docs/agent_inventory/AGENTS_ON_FILE.schema.json.md), [docs/agent_inventory/AGENT_DATA_SCHEMA.md](files/docs/agent_inventory/AGENT_DATA_SCHEMA.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/agent_inventory/REMAINING_ITEMS.md

[Source](../agent_inventory/REMAINING_ITEMS.md) · [Explanation and every line](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

Project document: Remaining IntegraCAD Alpha items. The companion lists its sections and direct file references.

**Connects to:** [docs/ControlPanelStandard.md](files/docs/ControlPanelStandard.md.md), [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/evidence/integracad_icons.json](files/docs/evidence/integracad_icons.json.md), [docs/evidence/integracad_import_formats.json](files/docs/evidence/integracad_import_formats.json.md), [docs/evidence/integracad_persistence_e2e.json](files/docs/evidence/integracad_persistence_e2e.json.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [docs/agent_inventory/README.md](files/docs/agent_inventory/README.md.md)

### docs/agent_inventory/agents/roles/backend_guy.md

[Source](../agent_inventory/agents/roles/backend_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/backend_guy.md.md)

Standing responsibility profile for backend guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/cad_asset_importer.md

[Source](../agent_inventory/agents/roles/cad_asset_importer.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/cad_asset_importer.md.md)

Standing responsibility profile for cad asset importer; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/cad_asset_scout.md

[Source](../agent_inventory/agents/roles/cad_asset_scout.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/cad_asset_scout.md.md)

Standing responsibility profile for cad asset scout; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/circuit_protection_sme.md

[Source](../agent_inventory/agents/roles/circuit_protection_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/circuit_protection_sme.md.md)

Standing responsibility profile for circuit protection sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md

[Source](../agent_inventory/agents/roles/competitor_format_adapter_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md.md)

Standing responsibility profile for competitor format adapter sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md

[Source](../agent_inventory/agents/roles/conductor_sizing_code_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md.md)

Standing responsibility profile for conductor sizing code sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/controls_engineer_guy.md

[Source](../agent_inventory/agents/roles/controls_engineer_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/controls_engineer_guy.md.md)

Standing responsibility profile for controls engineer guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/digital_design.md

[Source](../agent_inventory/agents/roles/digital_design.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/digital_design.md.md)

Standing responsibility profile for digital design; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/docu_nerd.md

[Source](../agent_inventory/agents/roles/docu_nerd.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/docu_nerd.md.md)

Standing responsibility profile for docu nerd; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/freecad_api_sme.md

[Source](../agent_inventory/agents/roles/freecad_api_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/freecad_api_sme.md.md)

Standing responsibility profile for freecad api sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/freecad_guy.md

[Source](../agent_inventory/agents/roles/freecad_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/freecad_guy.md.md)

Standing responsibility profile for freecad guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/gui_expert.md

[Source](../agent_inventory/agents/roles/gui_expert.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/gui_expert.md.md)

Standing responsibility profile for gui expert; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/historian.md

[Source](../agent_inventory/agents/roles/historian.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/historian.md.md)

Standing responsibility profile for historian; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md

[Source](../agent_inventory/agents/roles/iec_electrical_standards_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md.md)

Standing responsibility profile for iec electrical standards sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/integration_scout.md

[Source](../agent_inventory/agents/roles/integration_scout.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/integration_scout.md.md)

Standing responsibility profile for integration scout; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/manual_guy.md

[Source](../agent_inventory/agents/roles/manual_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/manual_guy.md.md)

Standing responsibility profile for manual guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/motor_sizing_sme.md

[Source](../agent_inventory/agents/roles/motor_sizing_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/motor_sizing_sme.md.md)

Standing responsibility profile for motor sizing sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md

[Source](../agent_inventory/agents/roles/nfpa_jic_standards_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md.md)

Standing responsibility profile for nfpa jic standards sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/panel_builder.md

[Source](../agent_inventory/agents/roles/panel_builder.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/panel_builder.md.md)

Standing responsibility profile for panel builder; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/python_guy.md

[Source](../agent_inventory/agents/roles/python_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/python_guy.md.md)

Standing responsibility profile for python guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/qa_guy.md

[Source](../agent_inventory/agents/roles/qa_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/qa_guy.md.md)

Standing responsibility profile for qa guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/readme_guy.md

[Source](../agent_inventory/agents/roles/readme_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/readme_guy.md.md)

Standing responsibility profile for readme guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/schema_guy.md

[Source](../agent_inventory/agents/roles/schema_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/schema_guy.md.md)

Standing responsibility profile for schema guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md

[Source](../agent_inventory/agents/roles/siemens_s7_1200_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md.md)

Standing responsibility profile for siemens s7 1200 sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/standards_adapter_sme.md

[Source](../agent_inventory/agents/roles/standards_adapter_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/standards_adapter_sme.md.md)

Standing responsibility profile for standards adapter sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/tony_cad.md

[Source](../agent_inventory/agents/roles/tony_cad.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/tony_cad.md.md)

Standing responsibility profile for tony cad; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/vendor_catalog_sme.md

[Source](../agent_inventory/agents/roles/vendor_catalog_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/vendor_catalog_sme.md.md)

Standing responsibility profile for vendor catalog sme; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/roles/web_interface_guy.md

[Source](../agent_inventory/agents/roles/web_interface_guy.md) · [Explanation and every line](files/docs/agent_inventory/agents/roles/web_interface_guy.md.md)

Standing responsibility profile for web interface guy; documents a role, not proof of an active agent.

**Connects to:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md), [docs/agent_inventory/AGENTS_ON_FILE.json](files/docs/agent_inventory/AGENTS_ON_FILE.json.md)

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/backend_builder.md

[Source](../agent_inventory/agents/runtime/backend_builder.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/backend_builder.md.md)

Historical collaboration-thread profile for backend builder; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/circuit_protection_sme.md

[Source](../agent_inventory/agents/runtime/circuit_protection_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/circuit_protection_sme.md.md)

Historical collaboration-thread profile for circuit protection sme; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/controls_engineer.md

[Source](../agent_inventory/agents/runtime/controls_engineer.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/controls_engineer.md.md)

Historical collaboration-thread profile for controls engineer; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/controls_intake_review.md

[Source](../agent_inventory/agents/runtime/controls_intake_review.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/controls_intake_review.md.md)

Historical collaboration-thread profile for controls intake review; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/digital_design.md

[Source](../agent_inventory/agents/runtime/digital_design.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/digital_design.md.md)

Historical collaboration-thread profile for digital design; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/documentation.md

[Source](../agent_inventory/agents/runtime/documentation.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/documentation.md.md)

Historical collaboration-thread profile for documentation; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/gui_builder.md

[Source](../agent_inventory/agents/runtime/gui_builder.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/gui_builder.md.md)

Historical collaboration-thread profile for gui builder; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/gui_expert.md

[Source](../agent_inventory/agents/runtime/gui_expert.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/gui_expert.md.md)

Historical collaboration-thread profile for gui expert; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/gui_intake_review.md

[Source](../agent_inventory/agents/runtime/gui_intake_review.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/gui_intake_review.md.md)

Historical collaboration-thread profile for gui intake review; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/historian.md

[Source](../agent_inventory/agents/runtime/historian.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/historian.md.md)

Historical collaboration-thread profile for historian; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/iec_sme.md

[Source](../agent_inventory/agents/runtime/iec_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/iec_sme.md.md)

Historical collaboration-thread profile for iec sme; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/infeed_docs.md

[Source](../agent_inventory/agents/runtime/infeed_docs.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/infeed_docs.md.md)

Historical collaboration-thread profile for infeed docs; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/agent_inventory/agents/runtime/intake_qa.md

[Source](../agent_inventory/agents/runtime/intake_qa.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/intake_qa.md.md)

Historical collaboration-thread profile for intake qa; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/intake_revision_qa.md

[Source](../agent_inventory/agents/runtime/intake_revision_qa.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/intake_revision_qa.md.md)

Historical collaboration-thread profile for intake revision qa; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/integration_scout.md

[Source](../agent_inventory/agents/runtime/integration_scout.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/integration_scout.md.md)

Historical collaboration-thread profile for integration scout; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/motor_sizing_sme.md

[Source](../agent_inventory/agents/runtime/motor_sizing_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/motor_sizing_sme.md.md)

Historical collaboration-thread profile for motor sizing sme; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/nfpa_sme.md

[Source](../agent_inventory/agents/runtime/nfpa_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/nfpa_sme.md.md)

Historical collaboration-thread profile for nfpa sme; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/project_form.md

[Source](../agent_inventory/agents/runtime/project_form.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/project_form.md.md)

Historical collaboration-thread profile for project form; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/project_manager.md

[Source](../agent_inventory/agents/runtime/project_manager.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/project_manager.md.md)

Historical collaboration-thread profile for project manager; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/root.md

[Source](../agent_inventory/agents/runtime/root.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/root.md.md)

Historical collaboration-thread profile for root; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/siemens_sme.md

[Source](../agent_inventory/agents/runtime/siemens_sme.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/siemens_sme.md.md)

Historical collaboration-thread profile for siemens sme; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agent_inventory/agents/runtime/signal_form.md

[Source](../agent_inventory/agents/runtime/signal_form.md) · [Explanation and every line](files/docs/agent_inventory/agents/runtime/signal_form.md.md)

Historical collaboration-thread profile for signal form; records a dated report, not current running-agent state.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/agent_inventory/AGENT_PROFILES_INDEX.md](files/docs/agent_inventory/AGENT_PROFILES_INDEX.md.md)

### docs/agents/digital_design/ROLE.md

[Source](../agents/digital_design/ROLE.md) · [Explanation and every line](files/docs/agents/digital_design/ROLE.md.md)

Agent workflow instructions: Digital Design agent. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/AGENT_ROSTER.md](files/docs/AGENT_ROSTER.md.md)

### docs/agents/domain.md

[Source](../agents/domain.md) · [Explanation and every line](files/docs/agents/domain.md.md)

Agent workflow instructions: Domain docs. The companion lists its sections and direct file references.

**Connects to:** [GLOSSARY.md](files/GLOSSARY.md.md)

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md)

### docs/agents/issue-tracker.md

[Source](../agents/issue-tracker.md) · [Explanation and every line](files/docs/agents/issue-tracker.md.md)

Agent workflow instructions: Issue tracker: GitHub. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md), [docs/plans/README.md](files/docs/plans/README.md.md)

### docs/agents/triage-labels.md

[Source](../agents/triage-labels.md) · [Explanation and every line](files/docs/agents/triage-labels.md.md)

Agent workflow instructions: Triage labels. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [.agents/skills/setup-matt-pocock-skills/SKILL.md](files/.agents/skills/setup-matt-pocock-skills/SKILL.md.md), [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md)

### docs/datasheets/README.md

[Source](../datasheets/README.md) · [Explanation and every line](files/docs/datasheets/README.md.md)

Project document: Cited datasheets. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-11-06-final-package-qa.md

[Source](../evidence/2026-11-06-final-package-qa.md) · [Explanation and every line](files/docs/evidence/2026-11-06-final-package-qa.md.md)

Historical activity or verification record: Independent package QA — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** [package.xml](files/package.xml.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-11-06-hardware-terminal-integration-qa.md

[Source](../evidence/2026-11-06-hardware-terminal-integration-qa.md) · [Explanation and every line](files/docs/evidence/2026-11-06-hardware-terminal-integration-qa.md.md)

Historical activity or verification record: Hardware browser and terminal integration QA — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-11-06-native-global-portable-qa.md

[Source](../evidence/2026-11-06-native-global-portable-qa.md) · [Explanation and every line](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

Historical activity or verification record: Current native / global-library / portable QA — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/integracad_addons_portable.json](files/docs/evidence/integracad_addons_portable.json.md), [docs/evidence/integracad_drawings.json](files/docs/evidence/integracad_drawings.json.md), [docs/evidence/integracad_gui_database_reopen.json](files/docs/evidence/integracad_gui_database_reopen.json.md), [docs/evidence/integracad_gui_global_library.json](files/docs/evidence/integracad_gui_global_library.json.md), [docs/evidence/integracad_lifecycle_extended.json](files/docs/evidence/integracad_lifecycle_extended.json.md), [docs/evidence/native-techdraw-reference.png](files/docs/evidence/native-techdraw-reference.png.md)

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md)

### docs/evidence/2026-11-06-pm-roadmap-consolidation.md

[Source](../evidence/2026-11-06-pm-roadmap-consolidation.md) · [Explanation and every line](files/docs/evidence/2026-11-06-pm-roadmap-consolidation.md.md)

Historical activity or verification record: PM roadmap and requirement evidence consolidation. The companion lists its sections and direct file references.

**Connects to:** [docs/STATUS.md](files/docs/STATUS.md.md), [integracad/portable.py](files/integracad/portable.py.md)

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md)

### docs/evidence/2026-11-06-source-package-audit.md

[Source](../evidence/2026-11-06-source-package-audit.md) · [Explanation and every line](files/docs/evidence/2026-11-06-source-package-audit.md.md)

Historical activity or verification record: Focused source-package and import audit — 2026-11-06. The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/integracad_import_formats.json](files/docs/evidence/integracad_import_formats.json.md), [package.xml](files/package.xml.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md)

### docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md

[Source](../evidence/2026-12-09-actual-io-after-intake-editor-retirement.md) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md)

Historical activity or verification record: Actual I/O verification after retiring the legacy intake editor. The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/integracad_gui_intake_edge_cases.json](files/docs/evidence/integracad_gui_intake_edge_cases.json.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_project_intake.py](files/tests/test_project_intake.py.md), [tests/test_signal_intake_gui.py](files/tests/test_signal_intake_gui.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/A_create_2_filled.png

[Source](../evidence/2026-12-09-actual-io-visible-window/A_create_2_filled.png) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/A_create_2_filled.png.md)

Saved visual evidence: A_create_2_filled. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/B_edit_2_renamed.png

[Source](../evidence/2026-12-09-actual-io-visible-window/B_edit_2_renamed.png) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/B_edit_2_renamed.png.md)

Saved visual evidence: B_edit_2_renamed. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/C_cancel_2_edited.png

[Source](../evidence/2026-12-09-actual-io-visible-window/C_cancel_2_edited.png) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/C_cancel_2_edited.png.md)

Saved visual evidence: C_cancel_2_edited. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/D_legacy_2_loaded.png

[Source](../evidence/2026-12-09-actual-io-visible-window/D_legacy_2_loaded.png) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/D_legacy_2_loaded.png.md)

Saved visual evidence: D_legacy_2_loaded. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/D_legacy_3_renamed.png

[Source](../evidence/2026-12-09-actual-io-visible-window/D_legacy_3_renamed.png) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/D_legacy_3_renamed.png.md)

Saved visual evidence: D_legacy_3_renamed. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-actual-io-visible-window/results.json

[Source](../evidence/2026-12-09-actual-io-visible-window/results.json) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/results.json.md)

Saved machine-readable acceptance evidence for results. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py](files/docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py.md)

### docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py

[Source](../evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py) · [Explanation and every line](files/docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py.md)

Python definitions and executable statements described in the symbol list and line walkthrough below.

**Connects to:** [docs/evidence/2026-12-09-actual-io-visible-window/results.json](files/docs/evidence/2026-12-09-actual-io-visible-window/results.json.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-techdraw-overflow/sheet-01-of-16.png

[Source](../evidence/2026-12-09-techdraw-overflow/sheet-01-of-16.png) · [Explanation and every line](files/docs/evidence/2026-12-09-techdraw-overflow/sheet-01-of-16.png.md)

Saved visual evidence: sheet 01 of 16. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-techdraw-overflow/sheet-10-of-16.png

[Source](../evidence/2026-12-09-techdraw-overflow/sheet-10-of-16.png) · [Explanation and every line](files/docs/evidence/2026-12-09-techdraw-overflow/sheet-10-of-16.png.md)

Saved visual evidence: sheet 10 of 16. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-techdraw-overflow/sheet-16-of-16.png

[Source](../evidence/2026-12-09-techdraw-overflow/sheet-16-of-16.png) · [Explanation and every line](files/docs/evidence/2026-12-09-techdraw-overflow/sheet-16-of-16.png.md)

Saved visual evidence: sheet 16 of 16. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/2026-12-09-techdraw-overflow-r34.md

[Source](../evidence/2026-12-09-techdraw-overflow-r34.md) · [Explanation and every line](files/docs/evidence/2026-12-09-techdraw-overflow-r34.md.md)

Historical activity or verification record: TechDraw multi-page overflow acceptance (issue #8 / R34). The companion lists its sections and direct file references.

**Connects to:** [docs/evidence/integracad_techdraw_overflow.json](files/docs/evidence/integracad_techdraw_overflow.json.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/integracad_acceptance.json

[Source](../evidence/integracad_acceptance.json) · [Explanation and every line](files/docs/evidence/integracad_acceptance.json.md)

Saved machine-readable acceptance evidence for acceptance. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/integracad_addons_portable.json

[Source](../evidence/integracad_addons_portable.json) · [Explanation and every line](files/docs/evidence/integracad_addons_portable.json.md)

Saved machine-readable acceptance evidence for addons portable. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/integracad_drawings.json

[Source](../evidence/integracad_drawings.json) · [Explanation and every line](files/docs/evidence/integracad_drawings.json.md)

Saved machine-readable acceptance evidence for drawings. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/integracad_gui_database_reopen.json

[Source](../evidence/integracad_gui_database_reopen.json) · [Explanation and every line](files/docs/evidence/integracad_gui_database_reopen.json.md)

Saved machine-readable acceptance evidence for gui database reopen. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/integracad_gui_global_library.json

[Source](../evidence/integracad_gui_global_library.json) · [Explanation and every line](files/docs/evidence/integracad_gui_global_library.json.md)

Saved machine-readable acceptance evidence for gui global library. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/integracad_gui_intake_edge_cases.json

[Source](../evidence/integracad_gui_intake_edge_cases.json) · [Explanation and every line](files/docs/evidence/integracad_gui_intake_edge_cases.json.md)

Saved machine-readable acceptance evidence for gui intake edge cases. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md)

### docs/evidence/integracad_gui_panel_suggestions.json

[Source](../evidence/integracad_gui_panel_suggestions.json) · [Explanation and every line](files/docs/evidence/integracad_gui_panel_suggestions.json.md)

Saved machine-readable acceptance evidence for gui panel suggestions. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/integracad_hardware_terminal.json

[Source](../evidence/integracad_hardware_terminal.json) · [Explanation and every line](files/docs/evidence/integracad_hardware_terminal.json.md)

Saved machine-readable acceptance evidence for hardware terminal. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### docs/evidence/integracad_icons.json

[Source](../evidence/integracad_icons.json) · [Explanation and every line](files/docs/evidence/integracad_icons.json.md)

Saved machine-readable acceptance evidence for icons. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

### docs/evidence/integracad_import_formats.json

[Source](../evidence/integracad_import_formats.json) · [Explanation and every line](files/docs/evidence/integracad_import_formats.json.md)

Saved machine-readable acceptance evidence for import formats. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md), [docs/evidence/2026-11-06-source-package-audit.md](files/docs/evidence/2026-11-06-source-package-audit.md.md)

### docs/evidence/integracad_lifecycle_extended.json

[Source](../evidence/integracad_lifecycle_extended.json) · [Explanation and every line](files/docs/evidence/integracad_lifecycle_extended.json.md)

Saved machine-readable acceptance evidence for lifecycle extended. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/integracad_persistence_e2e.json

[Source](../evidence/integracad_persistence_e2e.json) · [Explanation and every line](files/docs/evidence/integracad_persistence_e2e.json.md)

Saved machine-readable acceptance evidence for persistence e2e. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md), [docs/agent_inventory/REMAINING_ITEMS.md](files/docs/agent_inventory/REMAINING_ITEMS.md.md)

### docs/evidence/integracad_preferences_native.json

[Source](../evidence/integracad_preferences_native.json) · [Explanation and every line](files/docs/evidence/integracad_preferences_native.json.md)

Saved machine-readable acceptance evidence for preferences native. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/evidence/integracad_techdraw_overflow.json

[Source](../evidence/integracad_techdraw_overflow.json) · [Explanation and every line](files/docs/evidence/integracad_techdraw_overflow.json.md)

Saved machine-readable acceptance evidence for techdraw overflow. Recorded results apply to their captured run, not automatically to this checkout.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-12-09-techdraw-overflow-r34.md](files/docs/evidence/2026-12-09-techdraw-overflow-r34.md.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md)

### docs/evidence/native-techdraw-reference.png

[Source](../evidence/native-techdraw-reference.png) · [Explanation and every line](files/docs/evidence/native-techdraw-reference.png.md)

Saved visual evidence: native techdraw reference. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-11-06-native-global-portable-qa.md](files/docs/evidence/2026-11-06-native-global-portable-qa.md.md)

### docs/evidence/place-terminal-sizes.png

[Source](../evidence/place-terminal-sizes.png) · [Explanation and every line](files/docs/evidence/place-terminal-sizes.png.md)

Saved visual evidence: place terminal sizes. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md)

### docs/evidence/toolbar-icons-dark.png

[Source](../evidence/toolbar-icons-dark.png) · [Explanation and every line](files/docs/evidence/toolbar-icons-dark.png.md)

Saved visual evidence: toolbar icons dark. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md)

### docs/evidence/toolbar-icons-light.png

[Source](../evidence/toolbar-icons-light.png) · [Explanation and every line](files/docs/evidence/toolbar-icons-light.png.md)

Saved visual evidence: toolbar icons light. It documents a captured rendering, rather than a live test result.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/ICON_DESIGN.md](files/docs/ICON_DESIGN.md.md)

### docs/plans/README.md

[Source](../plans/README.md) · [Explanation and every line](files/docs/plans/README.md.md)

Implementation plan: Plans & Design Specs. The companion lists its sections and direct file references.

**Connects to:** [docs/agents/issue-tracker.md](files/docs/agents/issue-tracker.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/reports/manufacturer-sources.pdf

[Source](../reports/manufacturer-sources.pdf) · [Explanation and every line](files/docs/reports/manufacturer-sources.pdf.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** [scripts/build_sources_report.py](files/scripts/build_sources_report.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

### docs/superpowers/plans/2026-11-06-integracad-alpha.md

[Source](../superpowers/plans/2026-11-06-integracad-alpha.md) · [Explanation and every line](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

Implementation plan: IntegraCAD Alpha Implementation Plan. The companion lists its sections and direct file references.

**Connects to:** [README.md](files/README.md.md), [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [docs/superpowers/specs/2026-11-06-integracad-alpha.md](files/docs/superpowers/specs/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/__init__.py](files/integracad/__init__.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md), [package.xml](files/package.xml.md), [tests/test_cad_contract.py](files/tests/test_cad_contract.py.md), [tests/test_engineering.py](files/tests/test_engineering.py.md), [tests/test_exports.py](files/tests/test_exports.py.md), [tests/test_project.py](files/tests/test_project.py.md), [tests/test_service.py](files/tests/test_service.py.md)

**Referenced by:** [README.md](files/README.md.md)

### docs/superpowers/plans/2026-12-05-configurator-workflow.md

[Source](../superpowers/plans/2026-12-05-configurator-workflow.md) · [Explanation and every line](files/docs/superpowers/plans/2026-12-05-configurator-workflow.md.md)

Implementation plan: Configurator Workflow Implementation Plan. The companion lists its sections and direct file references.

**Connects to:** [docs/superpowers/specs/2026-12-05-configurator-workflow-design.md](files/docs/superpowers/specs/2026-12-05-configurator-workflow-design.md.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### docs/superpowers/specs/2026-11-06-integracad-alpha.md

[Source](../superpowers/specs/2026-11-06-integracad-alpha.md) · [Explanation and every line](files/docs/superpowers/specs/2026-11-06-integracad-alpha.md.md)

Product/design specification: IntegraCAD Alpha product specification. The companion lists its sections and direct file references.

**Connects to:** [docs/REQUIREMENTS_ACCEPTANCE.md](files/docs/REQUIREMENTS_ACCEPTANCE.md.md), [integracad/portable.py](files/integracad/portable.py.md)

**Referenced by:** [README.md](files/README.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### docs/superpowers/specs/2026-12-05-configurator-workflow-design.md

[Source](../superpowers/specs/2026-12-05-configurator-workflow-design.md) · [Explanation and every line](files/docs/superpowers/specs/2026-12-05-configurator-workflow-design.md.md)

Product/design specification: Connect the hardware workflow to the Configurator. The companion lists its sections and direct file references.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/superpowers/plans/2026-12-05-configurator-workflow.md](files/docs/superpowers/plans/2026-12-05-configurator-workflow.md.md)

## examples (2 files)

### examples/siemens-g2-catalog.json

[Source](../../examples/siemens-g2-catalog.json) · [Explanation and every line](files/examples/siemens-g2-catalog.json.md)

Supplies example Siemens G2 CPU/module catalog data and compatibility/source metadata used by catalog and Configurator checks.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/IO_INTAKE_TEST_DRIVE.md](files/docs/IO_INTAKE_TEST_DRIVE.md.md), [docs/REFERENCE_REGISTER.md](files/docs/REFERENCE_REGISTER.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_catalog.py](files/tests/test_catalog.py.md), [tests/test_configurator_workflow.py](files/tests/test_configurator_workflow.py.md)

### examples/terminal-metadata.json

[Source](../../examples/terminal-metadata.json) · [Explanation and every line](files/examples/terminal-metadata.json.md)

Shows the terminal metadata interchange shape, including explicit pin positions, directions, and provenance.

**Connects to:** No direct scanned reference found.

**Referenced by:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

## freecad (44 files)

### freecad/IntegraCADAlpha/__init__.py

[Source](../../freecad/IntegraCADAlpha/__init__.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/__init__.py.md)

IntegraCAD Alpha FreeCAD adapter. This is a package entry point, not a standalone application.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py](files/docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [pyproject.toml](files/pyproject.toml.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md), [tests/freecad/integracad_gui_global_library.FCMacro](files/tests/freecad/integracad_gui_global_library.FCMacro.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_configurator_workflow.py](files/tests/test_configurator_workflow.py.md), [tests/test_gui_edge_cases.py](files/tests/test_gui_edge_cases.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md), [tests/test_project_intake.py](files/tests/test_project_intake.py.md)

### freecad/IntegraCADAlpha/actual_io_dialog.py

[Source](../../freecad/IntegraCADAlpha/actual_io_dialog.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md)

Provides the current Actual I/O editor and an editable draft model, including Physical Channel and Network Data Point field changes.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/intake.py](files/integracad/intake.py.md)

**Referenced by:** [docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py](files/docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md)

### freecad/IntegraCADAlpha/collaboration.py

[Source](../../freecad/IntegraCADAlpha/collaboration.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/collaboration.py.md)

Provides native portable request/review dialogs and prepares local email attachment drafts.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/__init__.py](files/integracad/__init__.py.md), [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/portable.py](files/integracad/portable.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### freecad/IntegraCADAlpha/commands.py

[Source](../../freecad/IntegraCADAlpha/commands.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/commands.py.md)

Implements toolbar/menu actions and connects native dialogs, ProjectStore transactions, CAD placement, engineering calculations, and exports.

**Connects to:** [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/machine_placement_dialog.py](files/freecad/IntegraCADAlpha/machine_placement_dialog.py.md), [freecad/IntegraCADAlpha/managed_load_dialog.py](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/preferences.py](files/freecad/IntegraCADAlpha/preferences.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [freecad/IntegraCADAlpha/resources/icons/calculations.svg](files/freecad/IntegraCADAlpha/resources/icons/calculations.svg.md), [freecad/IntegraCADAlpha/resources/icons/circuit.svg](files/freecad/IntegraCADAlpha/resources/icons/circuit.svg.md), [freecad/IntegraCADAlpha/resources/icons/documents.svg](files/freecad/IntegraCADAlpha/resources/icons/documents.svg.md), [freecad/IntegraCADAlpha/resources/icons/edit.svg](files/freecad/IntegraCADAlpha/resources/icons/edit.svg.md), [freecad/IntegraCADAlpha/resources/icons/fasteners.svg](files/freecad/IntegraCADAlpha/resources/icons/fasteners.svg.md), [freecad/IntegraCADAlpha/resources/icons/forms.svg](files/freecad/IntegraCADAlpha/resources/icons/forms.svg.md), [freecad/IntegraCADAlpha/resources/icons/global_library.svg](files/freecad/IntegraCADAlpha/resources/icons/global_library.svg.md), [freecad/IntegraCADAlpha/resources/icons/integracad.svg](files/freecad/IntegraCADAlpha/resources/icons/integracad.svg.md), [freecad/IntegraCADAlpha/resources/icons/ladder.svg](files/freecad/IntegraCADAlpha/resources/icons/ladder.svg.md), [freecad/IntegraCADAlpha/resources/icons/library.svg](files/freecad/IntegraCADAlpha/resources/icons/library.svg.md), [freecad/IntegraCADAlpha/resources/icons/manager.svg](files/freecad/IntegraCADAlpha/resources/icons/manager.svg.md), [freecad/IntegraCADAlpha/resources/icons/open.svg](files/freecad/IntegraCADAlpha/resources/icons/open.svg.md), [freecad/IntegraCADAlpha/resources/icons/panel.svg](files/freecad/IntegraCADAlpha/resources/icons/panel.svg.md), [freecad/IntegraCADAlpha/resources/icons/place_terminal.svg](files/freecad/IntegraCADAlpha/resources/icons/place_terminal.svg.md), [freecad/IntegraCADAlpha/resources/icons/preferences.svg](files/freecad/IntegraCADAlpha/resources/icons/preferences.svg.md), [freecad/IntegraCADAlpha/resources/icons/project.svg](files/freecad/IntegraCADAlpha/resources/icons/project.svg.md), [freecad/IntegraCADAlpha/resources/icons/remount.svg](files/freecad/IntegraCADAlpha/resources/icons/remount.svg.md), [freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg](files/freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg.md), [freecad/IntegraCADAlpha/resources/icons/trace.svg](files/freecad/IntegraCADAlpha/resources/icons/trace.svg.md), [freecad/IntegraCADAlpha/resources/icons/wiring.svg](files/freecad/IntegraCADAlpha/resources/icons/wiring.svg.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [integracad/__init__.py](files/integracad/__init__.py.md), [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/infeed_proposal.py](files/integracad/infeed_proposal.py.md), [integracad/library.py](files/integracad/library.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/project.py](files/integracad/project.py.md), [integracad/terminals.py](files/integracad/terminals.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [freecad/IntegraCADAlpha/machine_placement_dialog.py](files/freecad/IntegraCADAlpha/machine_placement_dialog.py.md), [freecad/IntegraCADAlpha/managed_load_dialog.py](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md), [freecad/IntegraCADAlpha/preferences.py](files/freecad/IntegraCADAlpha/preferences.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_global_library.FCMacro](files/tests/freecad/integracad_gui_global_library.FCMacro.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_icons.FCMacro](files/tests/freecad/integracad_icons.FCMacro.md), [tests/freecad/integracad_import_formats.FCMacro](files/tests/freecad/integracad_import_formats.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_cad_contract.py](files/tests/test_cad_contract.py.md), [tests/test_configurator_workflow.py](files/tests/test_configurator_workflow.py.md), [tests/test_gui_edge_cases.py](files/tests/test_gui_edge_cases.py.md), [tests/test_hardware_browser.py](files/tests/test_hardware_browser.py.md), [tests/test_intake.py](files/tests/test_intake.py.md), [tests/test_lifecycle_persistence.py](files/tests/test_lifecycle_persistence.py.md), [tests/test_project_intake.py](files/tests/test_project_intake.py.md), [tests/test_signal_intake_gui.py](files/tests/test_signal_intake_gui.py.md)

### freecad/IntegraCADAlpha/contract.py

[Source](../../freecad/IntegraCADAlpha/contract.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/contract.py.md)

Validates data crossing into CAD, creates a physical conductor and its graph edge together, and exposes canonical report snapshots.

**Connects to:** [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/intake.py](files/integracad/intake.py.md), [integracad/portable.py](files/integracad/portable.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_cad_contract.py](files/tests/test_cad_contract.py.md), [tests/test_exports.py](files/tests/test_exports.py.md)

### freecad/IntegraCADAlpha/drawings.py

[Source](../../freecad/IntegraCADAlpha/drawings.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/drawings.py.md)

Creates native TechDraw sheets with geometry, editable dimensions, and paginated schedules.

**Connects to:** [integracad/exports.py](files/integracad/exports.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_drawings_debug.FCMacro](files/tests/freecad/integracad_drawings_debug.FCMacro.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md), [tests/test_acceptance_package.py](files/tests/test_acceptance_package.py.md), [tests/test_exports.py](files/tests/test_exports.py.md), [tests/test_techdraw_overflow.py](files/tests/test_techdraw_overflow.py.md), [tests/test_ul508a_gate.py](files/tests/test_ul508a_gate.py.md)

### freecad/IntegraCADAlpha/hardware_browser.py

[Source](../../freecad/IntegraCADAlpha/hardware_browser.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/hardware_browser.py.md)

Reads a catalog, filters products by category/search, and returns an explicit native Qt product selection.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/catalog.py](files/integracad/catalog.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_catalog_32_gap_roles.py](files/tests/test_catalog_32_gap_roles.py.md), [tests/test_catalog_32_remaining.py](files/tests/test_catalog_32_remaining.py.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_issue32.py](files/tests/test_catalog_issue32.py.md), [tests/test_catalog_issue33.py](files/tests/test_catalog_issue33.py.md), [tests/test_catalog_issue33_safety.py](files/tests/test_catalog_issue33_safety.py.md), [tests/test_catalog_power_control.py](files/tests/test_catalog_power_control.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_gui_edge_cases.py](files/tests/test_gui_edge_cases.py.md), [tests/test_hardware_browser.py](files/tests/test_hardware_browser.py.md), [tests/test_panel_accessory_gaps.py](files/tests/test_panel_accessory_gaps.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md)

### freecad/IntegraCADAlpha/init_gui.py

[Source](../../freecad/IntegraCADAlpha/init_gui.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/init_gui.py.md)

Registers the namespaced workbench with FreeCAD while keeping GUI imports out of the pure Python domain.

**Connects to:** [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md)

**Referenced by:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [tests/freecad/integracad_icons.FCMacro](files/tests/freecad/integracad_icons.FCMacro.md), [tests/test_packaging.py](files/tests/test_packaging.py.md)

### freecad/IntegraCADAlpha/integrations.py

[Source](../../freecad/IntegraCADAlpha/integrations.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/integrations.py.md)

Adapts installed Cables, Fasteners, and Bill of Materials workbenches to route wires, create fasteners, and export native BOMs.

**Connects to:** [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/parts.py](files/integracad/parts.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/test_bom_reconciliation.py](files/tests/test_bom_reconciliation.py.md), [tests/test_integrations.py](files/tests/test_integrations.py.md)

### freecad/IntegraCADAlpha/lifecycle.py

[Source](../../freecad/IntegraCADAlpha/lifecycle.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/lifecycle.py.md)

Keeps FreeCAD documents, embedded snapshots, and SQLite project stores synchronized across edits, save/reopen, undo/redo, and reconciliation.

**Connects to:** [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/freecad/integracad_drawings_debug.FCMacro](files/tests/freecad/integracad_drawings_debug.FCMacro.md), [tests/freecad/integracad_gui_global_library.FCMacro](files/tests/freecad/integracad_gui_global_library.FCMacro.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_import_formats.FCMacro](files/tests/freecad/integracad_import_formats.FCMacro.md), [tests/freecad/integracad_lifecycle_extended.FCMacro](files/tests/freecad/integracad_lifecycle_extended.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md), [tests/test_lifecycle.py](files/tests/test_lifecycle.py.md), [tests/test_lifecycle_persistence.py](files/tests/test_lifecycle_persistence.py.md)

### freecad/IntegraCADAlpha/machine_placement_dialog.py

[Source](../../freecad/IntegraCADAlpha/machine_placement_dialog.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/machine_placement_dialog.py.md)

Collects optional machine drawing, placement, and wire-length estimate facts.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### freecad/IntegraCADAlpha/managed_load_dialog.py

[Source](../../freecad/IntegraCADAlpha/managed_load_dialog.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md)

Collects Stage 3 Controlled Load and Motor Plate facts separately from controller I/O.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md)

### freecad/IntegraCADAlpha/objects.py

[Source](../../freecad/IntegraCADAlpha/objects.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/objects.py.md)

Binds persistent record IDs and ownership to native FreeCAD objects, proxies, terminal markers, and envelope geometry.

**Connects to:** [freecad/IntegraCADAlpha/resources/icons/integracad.svg](files/freecad/IntegraCADAlpha/resources/icons/integracad.svg.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/freecad/integracad_drawings_debug.FCMacro](files/tests/freecad/integracad_drawings_debug.FCMacro.md), [tests/freecad/integracad_gui_global_library.FCMacro](files/tests/freecad/integracad_gui_global_library.FCMacro.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_import_formats.FCMacro](files/tests/freecad/integracad_import_formats.FCMacro.md), [tests/freecad/integracad_lifecycle_extended.FCMacro](files/tests/freecad/integracad_lifecycle_extended.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md), [tests/test_lifecycle.py](files/tests/test_lifecycle.py.md)

### freecad/IntegraCADAlpha/preferences.py

[Source](../../freecad/IntegraCADAlpha/preferences.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/preferences.py.md)

Registers native preferences, reads explicitly sourced wire-rule profiles, and applies selected rules to physical wires.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_preferences.py](files/tests/test_preferences.py.md)

### freecad/IntegraCADAlpha/project_intake_dialog.py

[Source](../../freecad/IntegraCADAlpha/project_intake_dialog.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md)

Collects project, supply, standards-edition, and owner-request facts without inventing unknown values.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/infeed_proposal.py](files/integracad/infeed_proposal.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_project_intake.py](files/tests/test_project_intake.py.md)

### freecad/IntegraCADAlpha/resources/icons/bom.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/bom.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/bom.svg.md)

Vector artwork for the bom icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/calculations.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/calculations.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/calculations.svg.md)

Vector artwork for the calculations icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/circuit.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/circuit.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/circuit.svg.md)

Vector artwork for the circuit icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/documents.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/documents.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/documents.svg.md)

Vector artwork for the documents icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/edit.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/edit.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/edit.svg.md)

Vector artwork for the edit icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/fasteners.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/fasteners.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/fasteners.svg.md)

Vector artwork for the fasteners icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/forms.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/forms.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/forms.svg.md)

Vector artwork for the forms icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/global_library.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/global_library.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/global_library.svg.md)

Vector artwork for the global library icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/hardware.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/hardware.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/hardware.svg.md)

Vector artwork for the hardware icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/import.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/import.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/import.svg.md)

Vector artwork for the import icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/integracad.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/integracad.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/integracad.svg.md)

Vector artwork for the integracad icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [package.xml](files/package.xml.md)

### freecad/IntegraCADAlpha/resources/icons/ladder.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/ladder.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/ladder.svg.md)

Vector artwork for the ladder icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/library.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/library.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/library.svg.md)

Vector artwork for the library icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/manager.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/manager.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/manager.svg.md)

Vector artwork for the manager icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/open.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/open.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/open.svg.md)

Vector artwork for the open icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/panel.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/panel.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/panel.svg.md)

Vector artwork for the panel icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/place_terminal.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/place_terminal.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/place_terminal.svg.md)

Vector artwork for the place terminal icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg.md)

Vector artwork for the preferences-integracadalpha icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md)

### freecad/IntegraCADAlpha/resources/icons/preferences.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/preferences.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/preferences.svg.md)

Vector artwork for the preferences icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/project.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/project.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/project.svg.md)

Vector artwork for the project icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/remount.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/remount.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/remount.svg.md)

Vector artwork for the remount icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/safety.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/safety.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/safety.svg.md)

Vector artwork for the safety icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/signal.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/signal.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/signal.svg.md)

Vector artwork for the signal icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/terminal.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/terminal.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/terminal.svg.md)

Vector artwork for the terminal icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md)

### freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/terminal_metadata.svg.md)

Vector artwork for the terminal metadata icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/trace.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/trace.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/trace.svg.md)

Vector artwork for the trace icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/resources/icons/wiring.svg

[Source](../../freecad/IntegraCADAlpha/resources/icons/wiring.svg) · [Explanation and every line](files/freecad/IntegraCADAlpha/resources/icons/wiring.svg.md)

Vector artwork for the wiring icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

### freecad/IntegraCADAlpha/terminal_placement.py

[Source](../../freecad/IntegraCADAlpha/terminal_placement.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/terminal_placement.py.md)

Maps selected part terminals from metadata or manual entry and preserves stable terminal identities during remapping.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_gui_edge_cases.py](files/tests/test_gui_edge_cases.py.md), [tests/test_terminal_placement.py](files/tests/test_terminal_placement.py.md)

### freecad/IntegraCADAlpha/workbench.py

[Source](../../freecad/IntegraCADAlpha/workbench.py) · [Explanation and every line](files/freecad/IntegraCADAlpha/workbench.py.md)

Declares the ordered Workflow and Designer toolbars/menus and initializes command registration.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/preferences.py](files/freecad/IntegraCADAlpha/preferences.py.md), [freecad/IntegraCADAlpha/resources/icons/integracad.svg](files/freecad/IntegraCADAlpha/resources/icons/integracad.svg.md)

**Referenced by:** [freecad/IntegraCADAlpha/init_gui.py](files/freecad/IntegraCADAlpha/init_gui.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md)

## integracad (17 files)

### integracad/__init__.py

[Source](../../integracad/__init__.py) · [Explanation and every line](files/integracad/__init__.py.md)

Pure Python IntegraCAD domain services; no FreeCAD dependency. This is a package entry point, not a standalone application.

**Connects to:** [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/agent_inventory/AGENTS_ON_FILE.schema.json](files/docs/agent_inventory/AGENTS_ON_FILE.schema.json.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/portable.py](files/integracad/portable.py.md), [pyproject.toml](files/pyproject.toml.md), [tests/test_repository_guide.py](files/tests/test_repository_guide.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md), [tests/test_service.py](files/tests/test_service.py.md)

### integracad/bundle.py

[Source](../../integracad/bundle.py) · [Explanation and every line](files/integracad/bundle.py.md)

Exports portable project ZIP archives using a consistent database backup and validates imports before creating a new project directory.

**Connects to:** [integracad/portable.py](files/integracad/portable.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_bundle.py](files/tests/test_bundle.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md)

### integracad/calculations.py

[Source](../../integracad/calculations.py) · [Explanation and every line](files/integracad/calculations.py.md)

Persists versioned calculation records, fingerprints their governing inputs, detects stale results, and guards local review dispositions.

**Connects to:** No direct scanned reference found.

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [integracad/exports.py](files/integracad/exports.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_acceptance_package.py](files/tests/test_acceptance_package.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md)

### integracad/catalog.py

[Source](../../integracad/catalog.py) · [Explanation and every line](files/integracad/catalog.py.md)

Loads modular Sourced Hardware Catalog manifests or single-file JSON catalogs and validates provenance, units, generation segregation, and review-status invariants.

**Connects to:** [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_catalog_32_gap_roles.py](files/tests/test_catalog_32_gap_roles.py.md), [tests/test_catalog_32_remaining.py](files/tests/test_catalog_32_remaining.py.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_issue32.py](files/tests/test_catalog_issue32.py.md), [tests/test_catalog_issue33.py](files/tests/test_catalog_issue33.py.md), [tests/test_catalog_issue33_safety.py](files/tests/test_catalog_issue33_safety.py.md), [tests/test_catalog_power_control.py](files/tests/test_catalog_power_control.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_panel_accessory_gaps.py](files/tests/test_panel_accessory_gaps.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md)

### integracad/configurator.py

[Source](../../integracad/configurator.py) · [Explanation and every line](files/integracad/configurator.py.md)

Coordinates I/O demand, Controlled Loads, Siemens hardware generation filtering, and panel subsystem proposals into one Configurator result.

**Connects to:** [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/parts.py](files/integracad/parts.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_configurator.py](files/tests/test_configurator.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md)

### integracad/controlled_loads.py

[Source](../../integracad/controlled_loads.py) · [Explanation and every line](files/integracad/controlled_loads.py.md)

Normalizes legacy and canonical Controlled Load records, validates Motor Plate data, and derives required branch and panel roles.

**Connects to:** No direct scanned reference found.

**Referenced by:** [freecad/IntegraCADAlpha/managed_load_dialog.py](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad_server/app.py](files/integracad_server/app.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/test_controlled_loads.py](files/tests/test_controlled_loads.py.md)

### integracad/engineering.py

[Source](../../integracad/engineering.py) · [Explanation and every line](files/integracad/engineering.py.md)

Calculates source-governed hardware, wiring, load, layout, safety-documentation, branch, SCCR, and thermal proposals from records and explicit rule data.

**Connects to:** [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/intake.py](files/integracad/intake.py.md)

**Referenced by:** [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/machine_placement_dialog.py](files/freecad/IntegraCADAlpha/machine_placement_dialog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_acceptance_package.py](files/tests/test_acceptance_package.py.md), [tests/test_cad_contract.py](files/tests/test_cad_contract.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md), [tests/test_catalog.py](files/tests/test_catalog.py.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_configurator.py](files/tests/test_configurator.py.md), [tests/test_controlled_loads.py](files/tests/test_controlled_loads.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_engineering.py](files/tests/test_engineering.py.md), [tests/test_intake.py](files/tests/test_intake.py.md), [tests/test_layout_axes.py](files/tests/test_layout_axes.py.md), [tests/test_machine_placement.py](files/tests/test_machine_placement.py.md), [tests/test_managed_loads.py](files/tests/test_managed_loads.py.md), [tests/test_preferences.py](files/tests/test_preferences.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md)

### integracad/exports.py

[Source](../../integracad/exports.py) · [Explanation and every line](files/integracad/exports.py.md)

Builds CSV schedules, framed SVG drawings, and review packages from record snapshots and calculation/standards findings.

**Connects to:** [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/parts.py](files/integracad/parts.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_acceptance_package.py](files/tests/test_acceptance_package.py.md), [tests/test_bom_reconciliation.py](files/tests/test_bom_reconciliation.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md), [tests/test_controlled_loads.py](files/tests/test_controlled_loads.py.md), [tests/test_exports.py](files/tests/test_exports.py.md), [tests/test_intake.py](files/tests/test_intake.py.md), [tests/test_standards_guardrails.py](files/tests/test_standards_guardrails.py.md), [tests/test_ul508a_gate.py](files/tests/test_ul508a_gate.py.md)

### integracad/infeed_proposal.py

[Source](../../integracad/infeed_proposal.py) · [Explanation and every line](files/integracad/infeed_proposal.py.md)

Reads sourced infeed rules and proposes a preliminary conductor candidate or reports exactly which facts and rules are missing.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_infeed_proposal.py](files/tests/test_infeed_proposal.py.md)

### integracad/intake.py

[Source](../../integracad/intake.py) · [Explanation and every line](files/integracad/intake.py.md)

Builds and validates I/O intake records and translates declared Physical Channels into hardware requirements while keeping Network Data Points separate.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md), [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad_server/app.py](files/integracad_server/app.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_intake.py](files/tests/test_intake.py.md)

### integracad/library.py

[Source](../../integracad/library.py) · [Explanation and every line](files/integracad/library.py.md)

Publishes and imports shared part prototypes, geometry, and terminal metadata while creating independent project identities.

**Connects to:** [integracad/project.py](files/integracad/project.py.md), [integracad/terminals.py](files/integracad/terminals.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_library.py](files/tests/test_library.py.md), [tests/test_terminals_persistence.py](files/tests/test_terminals_persistence.py.md)

### integracad/panel_configurator.py

[Source](../../integracad/panel_configurator.py) · [Explanation and every line](files/integracad/panel_configurator.py.md)

Matches sourced catalog items to explicit panel accessory and subsystem requirements and reports unresolved roles.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** [docs/ControlPanelStandard.md](files/docs/ControlPanelStandard.md.md), [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_catalog_32_gap_roles.py](files/tests/test_catalog_32_gap_roles.py.md), [tests/test_catalog_32_remaining.py](files/tests/test_catalog_32_remaining.py.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_issue32.py](files/tests/test_catalog_issue32.py.md), [tests/test_catalog_issue33.py](files/tests/test_catalog_issue33.py.md), [tests/test_catalog_issue33_safety.py](files/tests/test_catalog_issue33_safety.py.md), [tests/test_catalog_power_control.py](files/tests/test_catalog_power_control.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_configurator.py](files/tests/test_configurator.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_panel_accessory_gaps.py](files/tests/test_panel_accessory_gaps.py.md), [tests/test_panel_configurator.py](files/tests/test_panel_configurator.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md)

### integracad/parts.py

[Source](../../integracad/parts.py) · [Explanation and every line](files/integracad/parts.py.md)

Defines the common physical-parts filter used to avoid duplicate or nonphysical entries in native and exported bills of materials.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](files/docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/standards.py](files/integracad/standards.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md)

### integracad/portable.py

[Source](../../integracad/portable.py) · [Explanation and every line](files/integracad/portable.py.md)

Manages offline drafts, immutable requests, local reviews, and manually transferred responses tied to project identity.

**Connects to:** [integracad/__init__.py](files/integracad/__init__.py.md)

**Referenced by:** [docs/evidence/2026-11-06-pm-roadmap-consolidation.md](files/docs/evidence/2026-11-06-pm-roadmap-consolidation.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [docs/superpowers/specs/2026-11-06-integracad-alpha.md](files/docs/superpowers/specs/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [integracad/bundle.py](files/integracad/bundle.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_bundle.py](files/tests/test_bundle.py.md), [tests/test_exports.py](files/tests/test_exports.py.md), [tests/test_portable.py](files/tests/test_portable.py.md)

### integracad/project.py

[Source](../../integracad/project.py) · [Explanation and every line](files/integracad/project.py.md)

Stores project objects, ownership, connections, audit history, and portable exchange state in SQLite. ProjectStore provides transactional changes and stable object IDs.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/INDEPENDENT_REVIEW_2026-11-06.md](files/docs/INDEPENDENT_REVIEW_2026-11-06.md.md), [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [integracad/__init__.py](files/integracad/__init__.py.md), [integracad/library.py](files/integracad/library.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [tests/freecad/integracad_addons_portable.FCMacro](files/tests/freecad/integracad_addons_portable.FCMacro.md), [tests/freecad/integracad_drawings_debug.FCMacro](files/tests/freecad/integracad_drawings_debug.FCMacro.md), [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md), [tests/freecad/integracad_hardware_terminal.FCMacro](files/tests/freecad/integracad_hardware_terminal.FCMacro.md), [tests/freecad/integracad_import_formats.FCMacro](files/tests/freecad/integracad_import_formats.FCMacro.md), [tests/freecad/integracad_lifecycle_extended.FCMacro](files/tests/freecad/integracad_lifecycle_extended.FCMacro.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/freecad/integracad_techdraw_overflow.FCMacro](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md), [tests/test_acceptance_package.py](files/tests/test_acceptance_package.py.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_bundle.py](files/tests/test_bundle.py.md), [tests/test_cad_contract.py](files/tests/test_cad_contract.py.md), [tests/test_calculations_persistence.py](files/tests/test_calculations_persistence.py.md), [tests/test_configurator_workflow.py](files/tests/test_configurator_workflow.py.md), [tests/test_exports.py](files/tests/test_exports.py.md), [tests/test_gui_edge_cases.py](files/tests/test_gui_edge_cases.py.md), [tests/test_library.py](files/tests/test_library.py.md), [tests/test_lifecycle.py](files/tests/test_lifecycle.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md), [tests/test_portable.py](files/tests/test_portable.py.md), [tests/test_preferences.py](files/tests/test_preferences.py.md), [tests/test_project.py](files/tests/test_project.py.md), [tests/test_terminal_placement.py](files/tests/test_terminal_placement.py.md), [tests/test_terminals_persistence.py](files/tests/test_terminals_persistence.py.md)

### integracad/standards.py

[Source](../../integracad/standards.py) · [Explanation and every line](files/integracad/standards.py.md)

Evaluates structured UL 508A, profile-isolation, safety-architecture, and hazardous-location guardrails from supplied evidence; it does not certify designs.

**Connects to:** [integracad/parts.py](files/integracad/parts.py.md)

**Referenced by:** [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/exports.py](files/integracad/exports.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_catalog_32_remaining.py](files/tests/test_catalog_32_remaining.py.md), [tests/test_catalog_integration_34.py](files/tests/test_catalog_integration_34.py.md), [tests/test_catalog_issue32.py](files/tests/test_catalog_issue32.py.md), [tests/test_catalog_issue33.py](files/tests/test_catalog_issue33.py.md), [tests/test_catalog_issue33_safety.py](files/tests/test_catalog_issue33_safety.py.md), [tests/test_catalog_siemens_local.py](files/tests/test_catalog_siemens_local.py.md), [tests/test_enclosure_pilot_catalog.py](files/tests/test_enclosure_pilot_catalog.py.md), [tests/test_sourced_catalog.py](files/tests/test_sourced_catalog.py.md), [tests/test_standards_guardrails.py](files/tests/test_standards_guardrails.py.md), [tests/test_ul508a_gate.py](files/tests/test_ul508a_gate.py.md)

### integracad/terminals.py

[Source](../../integracad/terminals.py) · [Explanation and every line](files/integracad/terminals.py.md)

Reads and validates terminal sidecars and Siemens EPLAN XML/EDZ data, hashes terminal maps, and constructs pitch-based terminal positions.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/library.py](files/integracad/library.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/freecad/integracad_persistence_e2e.FCMacro](files/tests/freecad/integracad_persistence_e2e.FCMacro.md), [tests/test_terminals_persistence.py](files/tests/test_terminals_persistence.py.md)

## integracad_server (4 files)

### integracad_server/__init__.py

[Source](../../integracad_server/__init__.py) · [Explanation and every line](files/integracad_server/__init__.py.md)

Hosted authenticated form submission and designer review service. This is a package entry point, not a standalone application.

**Connects to:** No direct scanned reference found.

**Referenced by:** [pyproject.toml](files/pyproject.toml.md), [tests/test_repository_guide.py](files/tests/test_repository_guide.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md), [tests/test_service.py](files/tests/test_service.py.md)

### integracad_server/__main__.py

[Source](../../integracad_server/__main__.py) · [Explanation and every line](files/integracad_server/__main__.py.md)

Exposes operator commands for the optional service, including account administration and consistent database backup.

**Connects to:** [integracad_server/app.py](files/integracad_server/app.py.md)

**Referenced by:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_service.py](files/tests/test_service.py.md)

### integracad_server/app.py

[Source](../../integracad_server/app.py) · [Explanation and every line](files/integracad_server/app.py.md)

Implements the optional authenticated WSGI service, SQLite accounts/submissions, organization boundaries, review audit history, and trusted-proxy boundary.

**Connects to:** [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/intake.py](files/integracad/intake.py.md), [integracad_server/index.html](files/integracad_server/index.html.md)

**Referenced by:** [integracad_server/__main__.py](files/integracad_server/__main__.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_service.py](files/tests/test_service.py.md)

### integracad_server/index.html

[Source](../../integracad_server/index.html) · [Explanation and every line](files/integracad_server/index.html.md)

Provides the optional service browser UI for sign-in, private drafts, submission, designer review, and history through /api endpoints.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [integracad_server/app.py](files/integracad_server/app.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

## logs (1 files)

### logs/2026-11-23.md

[Source](../../logs/2026-11-23.md) · [Explanation and every line](files/logs/2026-11-23.md.md)

Historical activity or verification record: Activity log — 2026-11-23. The companion lists its sections and direct file references.

**Connects to:** [AGENTS.md](files/AGENTS.md.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md)

## scripts (11 files)

### scripts/build_sources_report.py

[Source](../../scripts/build_sources_report.py) · [Explanation and every line](files/scripts/build_sources_report.py.md)

Build docs/reports/manufacturer-sources.pdf for any project.

Usage: python3 scripts/build_sources_report.py [--root PATH]

Reads every catalogs/*.json under the project root and lists each manufacturer
source: a local copy in docs/datasheets (linked on the project's GitHub) or
the manufacturer page. Renders HTML and prints it to PDF with headless
Chromium (or the binary named by $CHROMIUM).

**Connects to:** [docs/reports/manufacturer-sources.pdf](files/docs/reports/manufacturer-sources.pdf.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### scripts/explain_repository.py

[Source](../../scripts/explain_repository.py) · [Explanation and every line](files/scripts/explain_repository.py.md)

Builds this file inventory and per-line companion pages by inspecting syntax, imports, literal paths, and source hashes without executing the workbench.

**Connects to:** [.gitignore](files/.gitignore.md), [AGENTS.md](files/AGENTS.md.md), [GLOSSARY.md](files/GLOSSARY.md.md), [LICENSE](files/LICENSE.md), [README.md](files/README.md.md), [catalogs/index.json](files/catalogs/index.json.md), [catalogs/s7_1200_g2.json](files/catalogs/s7_1200_g2.json.md), [docs/BACKLOG.md](files/docs/BACKLOG.md.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [examples/terminal-metadata.json](files/examples/terminal-metadata.json.md), [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md), [freecad/IntegraCADAlpha/collaboration.py](files/freecad/IntegraCADAlpha/collaboration.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [freecad/IntegraCADAlpha/init_gui.py](files/freecad/IntegraCADAlpha/init_gui.py.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/machine_placement_dialog.py](files/freecad/IntegraCADAlpha/machine_placement_dialog.py.md), [freecad/IntegraCADAlpha/managed_load_dialog.py](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/preferences.py](files/freecad/IntegraCADAlpha/preferences.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/infeed_proposal.py](files/integracad/infeed_proposal.py.md), [integracad/intake.py](files/integracad/intake.py.md), [integracad/library.py](files/integracad/library.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/parts.py](files/integracad/parts.py.md), [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md), [integracad/standards.py](files/integracad/standards.py.md), [integracad/terminals.py](files/integracad/terminals.py.md), [integracad_server/__main__.py](files/integracad_server/__main__.py.md), [integracad_server/app.py](files/integracad_server/app.py.md), [integracad_server/index.html](files/integracad_server/index.html.md), [package.xml](files/package.xml.md), [pyproject.toml](files/pyproject.toml.md), [scripts/install_workbench.py](files/scripts/install_workbench.py.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md), [scripts/templates/file_mindmap.html](files/scripts/templates/file_mindmap.html.md), [workflow.toml](files/workflow.toml.md)

**Referenced by:** [.github/workflows/ci.yml](files/.github/workflows/ci.yml.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [scripts/hooks/pre-commit](files/scripts/hooks/pre-commit.md), [tests/test_ci_workflow.py](files/tests/test_ci_workflow.py.md), [tests/test_repository_guide.py](files/tests/test_repository_guide.py.md)

### scripts/hooks/pre-commit

[Source](../../scripts/hooks/pre-commit) · [Explanation and every line](files/scripts/hooks/pre-commit.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### scripts/hooks/pre-push

[Source](../../scripts/hooks/pre-push) · [Explanation and every line](files/scripts/hooks/pre-push.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### scripts/install_workbench.py

[Source](../../scripts/install_workbench.py) · [Explanation and every line](files/scripts/install_workbench.py.md)

Installs a symlink from a chosen FreeCAD Mod directory to this checkout, refusing to overwrite another installation.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/IO_INTAKE_TEST_DRIVE.md](files/docs/IO_INTAKE_TEST_DRIVE.md.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### scripts/new_worktree.sh

[Source](../../scripts/new_worktree.sh) · [Explanation and every line](files/scripts/new_worktree.sh.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### scripts/package_workbench.py

[Source](../../scripts/package_workbench.py) · [Explanation and every line](files/scripts/package_workbench.py.md)

Builds a source add-on ZIP from a clean committed checkout and records its commit; refuses dirty source and runtime/private assets.

**Connects to:** [CLAUDE.md](files/CLAUDE.md.md), [LICENSE](files/LICENSE.md), [docs/STATUS.md](files/docs/STATUS.md.md), [docs/reports/manufacturer-sources.pdf](files/docs/reports/manufacturer-sources.pdf.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/init_gui.py](files/freecad/IntegraCADAlpha/init_gui.py.md), [integracad/project.py](files/integracad/project.py.md), [package.xml](files/package.xml.md)

**Referenced by:** [AGENTS.md](files/AGENTS.md.md), [CLAUDE.md](files/CLAUDE.md.md), [docs/evidence/2026-11-06-source-package-audit.md](files/docs/evidence/2026-11-06-source-package-audit.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [tests/test_packaging.py](files/tests/test_packaging.py.md)

### scripts/pr_sanity.sh

[Source](../../scripts/pr_sanity.sh) · [Explanation and every line](files/scripts/pr_sanity.sh.md)

Repository text/configuration file; its original content and line explanations follow.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### scripts/run_qt_tests.py

[Source](../../scripts/run_qt_tests.py) · [Explanation and every line](files/scripts/run_qt_tests.py.md)

Run the PySide6-dependent tests inside FreeCAD's Python, where PySide6 exists.

The plain suite skips these tests on a system Python without PySide6. Run from
the repository root:

    QT_QPA_PLATFORM=offscreen freecadcmd -c "exec(open('scripts/run_qt_tests.py').read())"

Exits non-zero on any failure, or if any of these tests is skipped (which
would mean this run proved nothing). Qt runs offscreen, so this is not a
visible-window acceptance run.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md)

**Referenced by:** [.github/workflows/ci.yml](files/.github/workflows/ci.yml.md), [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [tests/test_actual_io_workflow.py](files/tests/test_actual_io_workflow.py.md), [tests/test_ci_workflow.py](files/tests/test_ci_workflow.py.md), [tests/test_project_intake.py](files/tests/test_project_intake.py.md)

### scripts/templates/file_mindmap.html

[Source](../../scripts/templates/file_mindmap.html) · [Explanation and every line](files/scripts/templates/file_mindmap.html.md)

Defines the standalone interactive mind-map page; the guide generator fills its file-data placeholder to produce docs/file-guide/MINDMAP.html.

**Connects to:** No direct scanned reference found.

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

### scripts/vendor_classify.py

[Source](../../scripts/vendor_classify.py) · [Explanation and every line](files/scripts/vendor_classify.py.md)

Classify a file as belonging to a manufacturer, by explicit word.

Word boundaries stop substrings from matching: 'nvent' must not match 'Inventory' or
'Convention', and 'hammond' must not match an unrelated word. Used when sorting
downloaded files into vendor folders; a non-vendor file must classify as [].

**Connects to:** No direct scanned reference found.

**Referenced by:** [tests/test_vendor_classify.py](files/tests/test_vendor_classify.py.md)

## tests (62 files)

### tests/freecad/integracad_addons_portable.FCMacro

[Source](../../tests/freecad/integracad_addons_portable.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_addons_portable.FCMacro.md)

Native FreeCAD acceptance macro: addons portable Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/freecad/integracad_drawings_debug.FCMacro

[Source](../../tests/freecad/integracad_drawings_debug.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_drawings_debug.FCMacro.md)

Native FreeCAD acceptance macro: drawings debug Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md)

### tests/freecad/integracad_gui_global_library.FCMacro

[Source](../../tests/freecad/integracad_gui_global_library.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_gui_global_library.FCMacro.md)

Native FreeCAD acceptance macro: gui global library Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/freecad/integracad_gui_intake_edge_cases.FCMacro

[Source](../../tests/freecad/integracad_gui_intake_edge_cases.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md)

Native FreeCAD acceptance macro: Isolated FreeCAD 1.1.4 GUI acceptance for guided intake, Controlled Loads, Configurator & R43/R44 edge cases (#9).

Run with: INTEGRACAD_QA_ISOLATED=1 INTEGRACAD_QA_CLOSE=1 FreeCAD <macro> Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [docs/evidence/integracad_gui_intake_edge_cases.json](files/docs/evidence/integracad_gui_intake_edge_cases.json.md), [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/managed_load_dialog.py](files/freecad/IntegraCADAlpha/managed_load_dialog.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md)

### tests/freecad/integracad_hardware_terminal.FCMacro

[Source](../../tests/freecad/integracad_hardware_terminal.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_hardware_terminal.FCMacro.md)

Native FreeCAD acceptance macro: Synthetic hardware-browser/terminal acceptance in an isolated FreeCAD process.

Launch with separate FreeCAD user/system parameter files and set
INTEGRACAD_QA_ISOLATED=1. This macro refuses pre-existing documents. Optional:
INTEGRACAD_QA_REPORT=/absolute/report.json, INTEGRACAD_QA_TEMP_ROOT=/scratch,
INTEGRACAD_QA_CLOSE=1 to close the dedicated test process after completion.
No real manufacturer model, terminal map or production catalog is used. Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/workbench.py](files/freecad/IntegraCADAlpha/workbench.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md), [docs/TOOLBAR_WORKFLOW.md](files/docs/TOOLBAR_WORKFLOW.md.md), [docs/evidence/2026-11-06-hardware-terminal-integration-qa.md](files/docs/evidence/2026-11-06-hardware-terminal-integration-qa.md.md)

### tests/freecad/integracad_icons.FCMacro

[Source](../../tests/freecad/integracad_icons.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_icons.FCMacro.md)

Native FreeCAD acceptance macro: icons Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/init_gui.py](files/freecad/IntegraCADAlpha/init_gui.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/freecad/integracad_import_formats.FCMacro

[Source](../../tests/freecad/integracad_import_formats.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_import_formats.FCMacro.md)

Native FreeCAD acceptance macro: Native STEP, IGES, IGS, FCStd import and corrupt/empty IGES rollback verification (R10). Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/STATUS.md](files/docs/STATUS.md.md)

### tests/freecad/integracad_lifecycle_extended.FCMacro

[Source](../../tests/freecad/integracad_lifecycle_extended.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_lifecycle_extended.FCMacro.md)

Native FreeCAD acceptance macro: lifecycle extended Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/freecad/integracad_persistence_e2e.FCMacro

[Source](../../tests/freecad/integracad_persistence_e2e.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_persistence_e2e.FCMacro.md)

Native FreeCAD acceptance macro: End-to-end FreeCAD 1.1.4 verification for WP1 (EPLAN/manual terminals), WP2 (CI_Calculation), and WP3 (reopen/reconcile/bundle). Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/library.py](files/integracad/library.py.md), [integracad/project.py](files/integracad/project.py.md), [integracad/terminals.py](files/integracad/terminals.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/freecad/integracad_techdraw_overflow.FCMacro

[Source](../../tests/freecad/integracad_techdraw_overflow.FCMacro) · [Explanation and every line](files/tests/freecad/integracad_techdraw_overflow.FCMacro.md)

Native FreeCAD acceptance macro: Isolated FreeCAD 1.1.4 TechDraw multi-page table overflow acceptance macro (#8 / R34).

Stress-tests TechDraw pagination with 55+ BOM/I/O/Terminal/UL-508A rows, long
manufacturer article numbers, and wire/form rows carrying full UUIDs; verifies Sheet N of M pagination,
zero dropped rows, valid SVG XML, and non-empty exported PDFs. Run inside the documented FreeCAD environment; it may create documents and evidence files.

**Connects to:** [docs/evidence/integracad_techdraw_overflow.json](files/docs/evidence/integracad_techdraw_overflow.json.md), [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/evidence/2026-12-09-techdraw-overflow-r34.md](files/docs/evidence/2026-12-09-techdraw-overflow-r34.md.md)

### tests/test_acceptance_package.py

[Source](../../tests/test_acceptance_package.py) · [Explanation and every line](files/tests/test_acceptance_package.py.md)

Automated regression tests for acceptance package. Tests for Acceptance Documentation Package disclaimers and blocker banners (#7).

**Connects to:** [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_actual_io_workflow.py

[Source](../../tests/test_actual_io_workflow.py) · [Explanation and every line](files/tests/test_actual_io_workflow.py.md)

Automated regression tests for actual io workflow. Regression coverage for Actual I/O drafts and their persisted labels.

**Connects to:** [docs/QUICK_START.md](files/docs/QUICK_START.md.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/actual_io_dialog.py](files/freecad/IntegraCADAlpha/actual_io_dialog.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/intake.py](files/integracad/intake.py.md), [integracad/project.py](files/integracad/project.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md)

**Referenced by:** [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md)

### tests/test_bom_reconciliation.py

[Source](../../tests/test_bom_reconciliation.py) · [Explanation and every line](files/tests/test_bom_reconciliation.py.md)

Automated regression tests for bom reconciliation. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md), [integracad/exports.py](files/integracad/exports.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_bundle.py

[Source](../../tests/test_bundle.py) · [Explanation and every line](files/tests/test_bundle.py.md)

Automated regression tests for bundle. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_cad_contract.py

[Source](../../tests/test_cad_contract.py) · [Explanation and every line](files/tests/test_cad_contract.py.md)

Automated regression tests for cad contract. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### tests/test_calculations_persistence.py

[Source](../../tests/test_calculations_persistence.py) · [Explanation and every line](files/tests/test_calculations_persistence.py.md)

Automated regression tests for calculations persistence. Tests for Gate 3 versioned CI_Calculation persistence, staleness, SCCR preconditions, exports, and bundles.

**Connects to:** [integracad/bundle.py](files/integracad/bundle.py.md), [integracad/calculations.py](files/integracad/calculations.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/parts.py](files/integracad/parts.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog.py

[Source](../../tests/test_catalog.py) · [Explanation and every line](files/tests/test_catalog.py.md)

Automated regression tests for catalog. The shipped catalog must exercise real sourced expansion constraints.

**Connects to:** [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_32_gap_roles.py

[Source](../../tests/test_catalog_32_gap_roles.py) · [Explanation and every line](files/tests/test_catalog_32_gap_roles.py.md)

Automated regression tests for catalog 32 gap roles. Issue #32 final gap roles: remote_io (PROFINET ET 200SP head) and fuse_assembly (UL 248 cylindrical fuse links).

Seams: catalog validator + manifest scope, recommend_system, Hardware Browser categories.
Every entry cites a Siemens online page checked 2026-12-19 and 2026-12-20; unprinted ratings stay null.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_32_remaining.py

[Source](../../tests/test_catalog_32_remaining.py) · [Explanation and every line](files/tests/test_catalog_32_remaining.py.md)

Automated regression tests for catalog 32 remaining. Issue #32 remaining roles: distribution block, supplementary protector, relay.

Seams: catalog validator + manifest scope, recommend_system, evaluate_ul508a_listing_gate
(UL 1077 hard-block in branch/feeder slots), and the Hardware Browser. Every populated
product cites a manufacturer product page checked 2026-12-19; unprinted ratings stay null.
fuse_assembly and remote_io remain open gaps (no cited assembly rating / S7-1200 G2 compatibility yet).

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_integration_34.py

[Source](../../tests/test_catalog_integration_34.py) · [Explanation and every line](files/tests/test_catalog_integration_34.py.md)

Automated regression tests for catalog integration 34. End-to-end integration checks for Ticket #34 against the loaded Sourced Hardware Catalog.

Runs the Configurator, panel recommender, UL 508A Listing Gate, and Hardware
Browser directly on the shipped manifest (no mocked provenance or ratings).
Roles without sourced products are asserted as explicit open gaps rather than
silently passing.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_issue32.py

[Source](../../tests/test_catalog_issue32.py) · [Explanation and every line](files/tests/test_catalog_issue32.py.md)

Automated regression tests for catalog issue32. Issue #32 seams: controlled loads and protection slice (manufacturer-cited).

Seams covered: catalog validator + manifest scope, recommend_system,
evaluate_ul508a_listing_gate, and the Hardware Browser. Each populated role
is backed by a SiePortal (Siemens official product page) citation with the
checked date 2026-12-19; unprinted ratings stay null/Unverified.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_issue33.py

[Source](../../tests/test_catalog_issue33.py) · [Explanation and every line](files/tests/test_catalog_issue33.py.md)

Automated regression tests for catalog issue33. Issue #33 seams: terminal strip, PE ground terminal, wire duct, and power-circuit SPD.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_issue33_safety.py

[Source](../../tests/test_catalog_issue33_safety.py) · [Explanation and every line](files/tests/test_catalog_issue33_safety.py.md)

Automated regression tests for catalog issue33 safety. Issue #33 remainder: safety_contactor, safety_device, and ground_bar seams.

Seams covered: scope partition, catalog integrity validator, panel recommender,
UL 508A Listing Gate, and the Hardware Browser. Every value is sourced from a
manufacturer page checked 2026-12-19; UL, SCCR, HazLoc and PFHd stay unresolved.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_power_control.py

[Source](../../tests/test_catalog_power_control.py) · [Explanation and every line](files/tests/test_catalog_power_control.py.md)

Automated regression tests for catalog power control. Power & control catalog slice: sourced roles populated, the rest stay explicit open gaps.

Seams: validate_catalog (governance + schema), recommend_system (per-role candidates),
and the Hardware Browser default manifest path.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_catalog_siemens_local.py

[Source](../../tests/test_catalog_siemens_local.py) · [Explanation and every line](files/tests/test_catalog_siemens_local.py.md)

Automated regression tests for catalog siemens local. Vertical-slice tests for Ticket #30: local Siemens S7-1200 G2, SITOP, HMI, and SCALANCE catalog slices.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_ci_workflow.py

[Source](../../tests/test_ci_workflow.py) · [Explanation and every line](files/tests/test_ci_workflow.py.md)

Automated regression tests for ci workflow. Verify the GitHub Actions CI workflow covers required Python, docs, and FreeCAD Qt/QC gates.

**Connects to:** [scripts/explain_repository.py](files/scripts/explain_repository.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md), [tests/test_retired_modules.py](files/tests/test_retired_modules.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_configurator.py

[Source](../../tests/test_configurator.py) · [Explanation and every line](files/tests/test_configurator.py.md)

Automated regression tests for configurator. Tests for Siemens S7-1200 Configurator covering Actual I/O, Controlled Loads, and 13 panel subsystems (#6).

**Connects to:** [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_configurator_workflow.py

[Source](../../tests/test_configurator_workflow.py) · [Explanation and every line](files/tests/test_configurator_workflow.py.md)

Automated regression tests for configurator workflow. Hardware workflow behavior with real calculations and isolated GUI interaction.

**Connects to:** [examples/siemens-g2-catalog.json](files/examples/siemens-g2-catalog.json.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_controlled_loads.py

[Source](../../tests/test_controlled_loads.py) · [Explanation and every line](files/tests/test_controlled_loads.py.md)

Automated regression tests for controlled loads. Tests for Controlled Loads, Motor Plate schema, legacy migration, and branch mapping (#5).

**Connects to:** [integracad/controlled_loads.py](files/integracad/controlled_loads.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_enclosure_pilot_catalog.py

[Source](../../tests/test_enclosure_pilot_catalog.py) · [Explanation and every line](files/tests/test_enclosure_pilot_catalog.py.md)

Automated regression tests for enclosure pilot catalog. Vertical-slice tests for #31: enclosures, backplates, pilot devices, stack lights, 3SK safety relays.

Seams used (public functions only):
- integracad.catalog.validate_catalog / load_catalog            (validator seam)
- integracad.panel_configurator.recommend_system                 (recommendation seam)
- integracad.configurator.run_s7_1200_configurator               (3SK pairing seam)
- integracad.standards.evaluate_ul508a_listing_gate              (UL 508A gate seam)
- freecad.IntegraCADAlpha.hardware_browser catalog/filter API    (browser seam)

Expected values are transcribed from the local vendor PDFs cited in each
product's source block, not recomputed from the code under test.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_engineering.py

[Source](../../tests/test_engineering.py) · [Explanation and every line](files/tests/test_engineering.py.md)

Automated regression tests for engineering. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### tests/test_example_terminal_maps.py

[Source](../../tests/test_example_terminal_maps.py) · [Explanation and every line](files/tests/test_example_terminal_maps.py.md)

Automated regression tests for example terminal maps. Checks for the example terminal maps built from Siemens EPLAN connection points.

**Connects to:** No direct scanned reference found.

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_exports.py

[Source](../../tests/test_exports.py) · [Explanation and every line](files/tests/test_exports.py.md)

Automated regression tests for exports. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/contract.py](files/freecad/IntegraCADAlpha/contract.py.md), [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### tests/test_gui_edge_cases.py

[Source](../../tests/test_gui_edge_cases.py) · [Explanation and every line](files/tests/test_gui_edge_cases.py.md)

Automated regression tests for gui edge cases. Pure-Python / isolated PySide regressions for R43/R44 edge cases (#9).

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_hardware_browser.py

[Source](../../tests/test_hardware_browser.py) · [Explanation and every line](files/tests/test_hardware_browser.py.md)

Automated regression tests for hardware browser. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_infeed_proposal.py

[Source](../../tests/test_infeed_proposal.py) · [Explanation and every line](files/tests/test_infeed_proposal.py.md)

Automated regression tests for infeed proposal. Engineering guard tests for preliminary breaker-to-panel sizing.

**Connects to:** [integracad/infeed_proposal.py](files/integracad/infeed_proposal.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_intake.py

[Source](../../tests/test_intake.py) · [Explanation and every line](files/tests/test_intake.py.md)

Automated regression tests for intake. Behavioral coverage for guided intake and the hardware handoff.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/intake.py](files/integracad/intake.py.md)

**Referenced by:** [docs/DECISION_HISTORY.md](files/docs/DECISION_HISTORY.md.md)

### tests/test_integrations.py

[Source](../../tests/test_integrations.py) · [Explanation and every line](files/tests/test_integrations.py.md)

Automated regression tests for integrations. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/integrations.py](files/freecad/IntegraCADAlpha/integrations.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_layout_axes.py

[Source](../../tests/test_layout_axes.py) · [Explanation and every line](files/tests/test_layout_axes.py.md)

Automated regression tests for layout axes. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_library.py

[Source](../../tests/test_library.py) · [Explanation and every line](files/tests/test_library.py.md)

Automated regression tests for library. A shared library must move real assets without sharing live project IDs.

**Connects to:** [integracad/library.py](files/integracad/library.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_lifecycle.py

[Source](../../tests/test_lifecycle.py) · [Explanation and every line](files/tests/test_lifecycle.py.md)

Automated regression tests for lifecycle. Design records without CAD geometry must survive CAD synchronization.

**Connects to:** [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md), [freecad/IntegraCADAlpha/objects.py](files/freecad/IntegraCADAlpha/objects.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_lifecycle_persistence.py

[Source](../../tests/test_lifecycle_persistence.py) · [Explanation and every line](files/tests/test_lifecycle_persistence.py.md)

Automated regression tests for lifecycle persistence. Tests for P0 lifecycle persistence hardening, snapshot_diff, non-destructive routes, and unbounded STEP guards.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/lifecycle.py](files/freecad/IntegraCADAlpha/lifecycle.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_machine_placement.py

[Source](../../tests/test_machine_placement.py) · [Explanation and every line](files/tests/test_machine_placement.py.md)

Automated regression tests for machine placement. Stage 8 machine-placement and wire-length planning contract.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_managed_loads.py

[Source](../../tests/test_managed_loads.py) · [Explanation and every line](files/tests/test_managed_loads.py.md)

Automated regression tests for managed loads. Stage 3 managed-load contract.

**Connects to:** [integracad/engineering.py](files/integracad/engineering.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_packaging.py

[Source](../../tests/test_packaging.py) · [Explanation and every line](files/tests/test_packaging.py.md)

Automated regression tests for packaging. Source archives must never label uncommitted bytes with a committed SHA.

**Connects to:** [.agents/skills/tdd/SKILL.md](files/.agents/skills/tdd/SKILL.md.md), [.github/workflows/ci.yml](files/.github/workflows/ci.yml.md), [LICENSE](files/LICENSE.md), [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/init_gui.py](files/freecad/IntegraCADAlpha/init_gui.py.md), [integracad/project.py](files/integracad/project.py.md), [package.xml](files/package.xml.md), [pyproject.toml](files/pyproject.toml.md), [scripts/package_workbench.py](files/scripts/package_workbench.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_panel_accessory_gaps.py

[Source](../../tests/test_panel_accessory_gaps.py) · [Explanation and every line](files/tests/test_panel_accessory_gaps.py.md)

Automated regression tests for panel accessory gaps. Panel-accessory slice seams: DIN rail and DIN rail end clamp (Phoenix / Weidmuller online sources).

Seams covered: scope partition (validator-visible roles), the integrity validator, the
recommend_system candidate path, and the hardware browser listing.

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_panel_configurator.py

[Source](../../tests/test_panel_configurator.py) · [Explanation and every line](files/tests/test_panel_configurator.py.md)

Automated regression tests for panel configurator. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_portable.py

[Source](../../tests/test_portable.py) · [Explanation and every line](files/tests/test_portable.py.md)

Automated regression tests for portable. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/portable.py](files/integracad/portable.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_preferences.py

[Source](../../tests/test_preferences.py) · [Explanation and every line](files/tests/test_preferences.py.md)

Automated regression tests for preferences. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/preferences.py](files/freecad/IntegraCADAlpha/preferences.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_project.py

[Source](../../tests/test_project.py) · [Explanation and every line](files/tests/test_project.py.md)

Automated regression tests for project. Persistence contract tests exercise SQLite across independent instances.

**Connects to:** [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### tests/test_project_intake.py

[Source](../../tests/test_project_intake.py) · [Explanation and every line](files/tests/test_project_intake.py.md)

Automated regression tests for project intake. Project discovery contract without a FreeCAD process.

**Connects to:** [freecad/IntegraCADAlpha/__init__.py](files/freecad/IntegraCADAlpha/__init__.py.md), [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md), [freecad/IntegraCADAlpha/project_intake_dialog.py](files/freecad/IntegraCADAlpha/project_intake_dialog.py.md), [scripts/run_qt_tests.py](files/scripts/run_qt_tests.py.md)

**Referenced by:** [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md)

### tests/test_repository_guide.py

[Source](../../tests/test_repository_guide.py) · [Explanation and every line](files/tests/test_repository_guide.py.md)

Automated regression tests for repository guide. Protect line coverage, reference accuracy, and reproducible guide output.

**Connects to:** [integracad/__init__.py](files/integracad/__init__.py.md), [integracad_server/__init__.py](files/integracad_server/__init__.py.md), [scripts/explain_repository.py](files/scripts/explain_repository.py.md)

**Referenced by:** [docs/RESTART_HANDOFF.md](files/docs/RESTART_HANDOFF.md.md)

### tests/test_retired_modules.py

[Source](../../tests/test_retired_modules.py) · [Explanation and every line](files/tests/test_retired_modules.py.md)

Automated regression tests for retired modules. Retired modules must not return through a stale import or copy-paste.

**Connects to:** [integracad/__init__.py](files/integracad/__init__.py.md), [integracad_server/__init__.py](files/integracad_server/__init__.py.md), [package.xml](files/package.xml.md), [pyproject.toml](files/pyproject.toml.md), [workflow.toml](files/workflow.toml.md)

**Referenced by:** [.github/workflows/ci.yml](files/.github/workflows/ci.yml.md), [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [scripts/hooks/pre-commit](files/scripts/hooks/pre-commit.md), [tests/test_ci_workflow.py](files/tests/test_ci_workflow.py.md)

### tests/test_service.py

[Source](../../tests/test_service.py) · [Explanation and every line](files/tests/test_service.py.md)

Automated regression tests for service. The test methods below specify the individual success and failure cases.

**Connects to:** [integracad/__init__.py](files/integracad/__init__.py.md), [integracad_server/__init__.py](files/integracad_server/__init__.py.md), [integracad_server/__main__.py](files/integracad_server/__main__.py.md), [integracad_server/app.py](files/integracad_server/app.py.md)

**Referenced by:** [docs/superpowers/plans/2026-11-06-integracad-alpha.md](files/docs/superpowers/plans/2026-11-06-integracad-alpha.md.md)

### tests/test_signal_intake_gui.py

[Source](../../tests/test_signal_intake_gui.py) · [Explanation and every line](files/tests/test_signal_intake_gui.py.md)

Automated regression tests for signal intake gui. Pure adapter checks for the guided Signal/I-O manager.

**Connects to:** [freecad/IntegraCADAlpha/commands.py](files/freecad/IntegraCADAlpha/commands.py.md)

**Referenced by:** [docs/FILE_CLEANUP_AUDIT.md](files/docs/FILE_CLEANUP_AUDIT.md.md), [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](files/docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md)

### tests/test_sourced_catalog.py

[Source](../../tests/test_sourced_catalog.py) · [Explanation and every line](files/tests/test_sourced_catalog.py.md)

Automated regression tests for sourced catalog. End-to-end tests for the Sourced Hardware Catalog vertical slice (#29).

**Connects to:** [freecad/IntegraCADAlpha/hardware_browser.py](files/freecad/IntegraCADAlpha/hardware_browser.py.md), [integracad/catalog.py](files/integracad/catalog.py.md), [integracad/configurator.py](files/integracad/configurator.py.md), [integracad/engineering.py](files/integracad/engineering.py.md), [integracad/panel_configurator.py](files/integracad/panel_configurator.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_standards_guardrails.py

[Source](../../tests/test_standards_guardrails.py) · [Explanation and every line](files/tests/test_standards_guardrails.py.md)

Automated regression tests for standards guardrails. Tests for Standards Profile Guardrails: NFPA 79, UL 508A, IEC isolation, Cat 3, and HazLoc (#4).

**Connects to:** [integracad/exports.py](files/integracad/exports.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_techdraw_overflow.py

[Source](../../tests/test_techdraw_overflow.py) · [Explanation and every line](files/tests/test_techdraw_overflow.py.md)

Automated regression tests for techdraw overflow. Pure-Python pagination & overflow regressions for TechDraw multi-page schedules (#8 / R34).

**Connects to:** [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_terminal_placement.py

[Source](../../tests/test_terminal_placement.py) · [Explanation and every line](files/tests/test_terminal_placement.py.md)

Automated regression tests for terminal placement. The test methods below specify the individual success and failure cases.

**Connects to:** [freecad/IntegraCADAlpha/terminal_placement.py](files/freecad/IntegraCADAlpha/terminal_placement.py.md), [integracad/project.py](files/integracad/project.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_terminals_persistence.py

[Source](../../tests/test_terminals_persistence.py) · [Explanation and every line](files/tests/test_terminals_persistence.py.md)

Automated regression tests for terminals persistence. Tests for Siemens EPLAN XML/EDZ parsing, hash-bound terminal sidecars, pitch arrays, and GlobalLibrary terminal updates.

**Connects to:** [integracad/library.py](files/integracad/library.py.md), [integracad/project.py](files/integracad/project.py.md), [integracad/terminals.py](files/integracad/terminals.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_ul508a_gate.py

[Source](../../tests/test_ul508a_gate.py) · [Explanation and every line](files/tests/test_ul508a_gate.py.md)

Automated regression tests for ul508a gate. Tests for UL 508A Listing Gate across parts DB, CSV, SVG, review JSON, and TechDraw tables (#3).

**Connects to:** [freecad/IntegraCADAlpha/drawings.py](files/freecad/IntegraCADAlpha/drawings.py.md), [integracad/exports.py](files/integracad/exports.py.md), [integracad/standards.py](files/integracad/standards.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

### tests/test_vendor_classify.py

[Source](../../tests/test_vendor_classify.py) · [Explanation and every line](files/tests/test_vendor_classify.py.md)

Automated regression tests for vendor classify. Fixtures for scripts/vendor_classify.py: real vendor names match, look-alikes do not.

**Connects to:** [scripts/vendor_classify.py](files/scripts/vendor_classify.py.md)

**Referenced by:** No direct scanned reference found; entry points and external consumers may still use it.

