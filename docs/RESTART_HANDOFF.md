# Restart handoff — 2026-12-10

The owner is restarting the computer and asked to preserve this conversation’s
working context. This file is a task handoff, not a verbatim chat transcript.

## Resume here

Project: `/home/egrantjr/Work/IntegraCAD-Alpha`.

At the restart check, the branch was **main**, HEAD was **b584221**
(`Merge pull request #27 from Rocketmanwookie/test/techdraw-overflow-8`),
and `git status --short` was empty. The guide and audit files below were
present. The current generated guide reports **250 project files**, **238
text files**, and **24,567 text lines**. Recent guide-history commits include
`b52c573` and `d6d6ce1` (merge synchronization and regeneration), indicating
later work beyond the original documentation pass. This supersedes the older conversation’s branch/status references:
the documentation was originally created on `integration/actual-io-points`,
but the current checkout has since advanced. Recheck Git before new work.

The immediate user request is to save context for restarting. No new code
implementation, deletion, migration, commit, or push is requested by that action.

## What the owner requested and what was created

The owner wanted:

1. A file explaining every project file, what it does, and its connections.
2. A matching companion for each file explaining the code line by line.
3. A search for unnecessary files.
4. A visual file mind map and a check for files located in the wrong place.

Delivered entry points:

- [Every-file guide](file-guide/FILE_GUIDE.md).
- [How to read and regenerate the guide](file-guide/README.md).
- [Interactive file mind map](file-guide/MINDMAP.html), opened in a browser.
- [Cleanup and location audit](FILE_CLEANUP_AUDIT.md).
- Generator: `scripts/explain_repository.py`.
- Map template: `scripts/templates/file_mindmap.html`.
- Generator regression checks: `tests/test_repository_guide.py`.

Companions mirror repository paths under `docs/file-guide/files/`, keeping
the original basename plus `.md`, such as
`docs/file-guide/files/integracad/project.py.md`. The manifest records source
hashes, sizes, line counts, and outgoing references.

The original completed pass covered **235 source/project files**,
**24,414 physical text lines**, and **four binary PNG images**. The original
verification checked all source hashes, physical-line row coverage, generated
Markdown links, JavaScript syntax, and deterministic generator output.
Headless Chromium exercised search, file selection, expansion/collapse, and
reference lists; its rendered screenshot was inspected. The suite at that
checkpoint ran **279 tests**, with **14 skipped** and no failures. These are
historical results, not a claim that today’s larger checkout was retested.

The explanations are generated reading aids using Python syntax, existing
docstrings, and hand-written file responsibilities. Connections use imports,
literal file/module references, and an inspected toolbar icon-name rule.
They are not a complete runtime call graph. The generator excludes its own
output folder, Git internals, and ignored runtime/cache/build files.

Regenerate and verify after source changes:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py --check
```

This handoff itself is a newly added source document and will join the guide
inventory on the next regeneration. No regeneration was needed just to save
the restart context.

## Cleanup findings to carry forward

No deletion or file move was performed during the documentation pass.

- Strongest original candidate: the old
  `freecad/IntegraCADAlpha/signal_intake_dialog.py`; the inspected command
  paths used `actual_io_dialog.py` and no application/test import of the old
  editor was found. Confirm current references and outside consumers before
  removing it; preserve legacy-record migration support.
- `integracad_drawings_debug.FCMacro` overlaps lifecycle acceptance fixtures
  but retains unique TechDraw diagnostics; it was recommended to keep until
  those diagnostics have a documented replacement.
- The preferences emblem may be resolved by a FreeCAD naming convention;
  lack of literal imports is insufficient evidence to delete it.
- Historical agent profiles and evidence retain provenance. They are not
  automatically unnecessary because they do not run in the application.
- Potential location mismatches: broader owner priorities in `docs/BACKLOG.md`,
  the old repo-local `logs/2026-11-23.md`, and current-looking status material
  inside `docs/agent_inventory/REMAINING_ITEMS.md`. Audit first; preserve links
  and migration history before a separately authorized move.
- No byte-identical duplicates were found among the original 231 tracked
  files. Ignored bytecode caches are regenerable; ignored tool state was not
  classified as disposable.

## Earlier HUD troubleshooting

The owner asked to launch Codex HUD. The HUD checkout is
`/home/egrantjr/Work/codex-hud`. Attempting to attach to this conversation’s
then-observed thread ID (`01a257f1-c4ae-7740-a81f-f9b48755d582`) exited with
`Selected thread is not loaded`. It was reachable as a chat but absent from
the local daemon’s loaded-session list.

Launching the project with `hud.launcher --inside` opened Codex and HUD panes
in IntegraCAD-Alpha, but the HUD presented older sessions before the new
conversation was available. A selected screenshot confirmed this. Do not
claim that merely opening a new project terminal binds the HUD to its new
conversation. No launcher fix was implemented or successful attachment
verified in this conversation. Old terminal sessions may not survive reboot.
Reinspect current launcher behavior and daemon state before restarting it.

The owner asked how to set Review phase: HUD `p` opens the phase picker, but
the selected Session must first be the correct project conversation. The
owner later asked for code review, then replaced that immediate work with the
documentation requests above; no two-axis code review was completed here.

The owner also wanted a file picker to share a path. Tkinter was available;
a native `askopenfilename` picker returned
`/home/egrantjr/Pictures/Screenshots/screenshot-2026-12-08_18-36-15-kitty.png`.
That screenshot showed Codex in IntegraCAD-Alpha on the left and the old-session
HUD picker on the right. A file picker can be opened again if needed.

## Working rules

Read current `AGENTS.md` and applicable instructions before new changes.
Issues/specs use GitHub Issues via `gh`; canonical domain vocabulary is in
`GLOSSARY.md`. The workspace activity log is
`/home/egrantjr/Work/logs/YYYY-MM-DD.md` using US/Eastern timestamps.
Do not infer current Git state, test results, or daemon behavior from this
historical conversation. No pending request authorizes deleting files.

Suggested reopening message:

> Open `/home/egrantjr/Work/IntegraCAD-Alpha` and read
> `docs/RESTART_HANDOFF.md` to restore context, then check the current Git state.
