# Unnecessary-file audit

Inspected 2026-12-08 on `integration/actual-io-points`, starting from
`9a5681d`. This is a source-inspection audit, not a deletion list. No files
were deleted. The original 231 tracked files contain **no byte-identical
duplicates**, checked by SHA-256. Similar purposes and similar filenames do
not by themselves establish redundancy.

## Retired: native intake editor

> **Retired 2026-12-09** in commit `af71d6e` (issue #20), with the owner's approval (recorded in a comment on issue #20). **Outcome: removed.** The module and its generated guide page were removed, and `tests/test_retired_modules.py` guards against it returning. The text below is the original audit finding and describes the file as it was; it no longer exists.

**File:** `freecad/IntegraCADAlpha/signal_intake_dialog.py` (removed)
— 26,105 bytes at inspection.

This implements the old function/device/signal editor. The current command
paths import `actual_io_dialog.edit_intake` instead, at `commands.py` lines
396, 798, and 998 in the inspected source. Searching application and test
sources found no import or reference to `signal_intake_dialog`. The historical
`docs/DECISION_HISTORY.md` mentions it as an earlier implementation.
`tests/test_signal_intake_gui.py` tests `commands.signal_manager_rows`, not
this old dialog, despite its similar name.

**Recommendation (superseded; the file was removed as above):** a strong candidate for removal in a separately reviewed
cleanup. First confirm there are no external macros or users importing it,
retain old-record migration support in `actual_io_dialog.py` and `intake.py`,
then run the Python suite and native Actual I/O create/edit/cancel/legacy-data
smokes. Keep the decision-history reference as history; it does not require
keeping obsolete executable UI code forever. An import search cannot prove
absence of external consumers.

## Optional debug artifact: retain until diagnostics are replaced

**File:** [`tests/freecad/integracad_drawings_debug.FCMacro`](../tests/freecad/integracad_drawings_debug.FCMacro)
— 2,900 bytes at inspection.

Much of its panel/rail/device movement, undo/redo, two-document, and reopen
fixture overlaps `integracad_lifecycle_extended.FCMacro`. Its distinct part
creates drawings and records TechDraw view scales, visible edges, source
bounding boxes, and volumes in `/tmp/integracad_drawings.json`. No repository
file directly refers to the macro by its filename, but a macro is a manually
run entry point and does not need an import to be useful.

**Recommendation:** keep for now. Move its unique drawing diagnostics into a
documented acceptance macro before considering removal. Do not remove the
other lifecycle or TechDraw tests because their fixtures overlap.

## Convention-based icon: do not classify as unnecessary

**File:** [`freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg`](../freecad/IntegraCADAlpha/resources/icons/preferences-integracadalpha.svg).

`docs/ICON_DESIGN.md` calls this an extra preferences emblem. Application/test
searches found no literal reference to its name. The toolbar command resolves
`preferences.svg`; the preferences registration adds the icons directory and
registers the `IntegraCADAlpha` category. A framework may look up a category
emblem by naming convention without a literal source reference. Python packaging includes all icons
through the `resources/icons/*.svg` pattern, so being packaged is not evidence
of runtime use. FreeCAD or other outside consumers could still resolve an
icon by a convention or saved resource path.

**Recommendation:** retain pending a native preferences-category icon check.
The documented emblem purpose and possible framework lookup make the absence
of a literal reference insufficient evidence for removal. Retain the standard
preferences icon and the workbench brand icon as well.

## Historical agent records: useful provenance, possible archive organization

**Files:** `docs/agent_inventory/agents/runtime/` contains 22 profiles
(13,687 bytes); `agents/roles/` contains 28 profiles (21,202 bytes).

These are distinct runtime-thread snapshots and standing role descriptions,
not running agents or executable application modules. They are linked from
`AGENT_PROFILES_INDEX.md` and related to `AGENTS_ON_FILE.json` and its schema.
The inventory README said 21 runtime instances, whereas 22 profile files exist.
That drift was reconciled on 2026-12-09: 21 profiles are registered, and
`infeed_docs` is a kept but unregistered profile. It is not evidence that an
arbitrary profile is disposable.

**Recommendation:** retain. If navigation is too crowded, a later change can
label/archive dated runtime snapshots while updating links and retaining
provenance. Do not treat the role profiles as duplicates of runtime profiles.

## Planning/status documents: reconcile ownership before pruning

- [`docs/BACKLOG.md`](BACKLOG.md) contains broader owner priorities and other
  projects. It is not required by the workbench runtime, but it is deliberately
  recorded planning information. Consider moving it to the owner’s workspace
  planning documents only with a migration decision and preserved links.
- [`docs/STATUS.md`](STATUS.md) and
  [`docs/agent_inventory/REMAINING_ITEMS.md`](agent_inventory/REMAINING_ITEMS.md)
  repeat some gate/workflow information and contain dated test counts and
  ticket snapshots. They have different historical contexts and are not exact
  duplicates. GitHub Issues is the project’s current task tracker. Reconcile
  stale statements and choose one home for current status rather than deleting
  evidence or assuming dated counts are current. *Update 2026-12-09:* the
  remaining-items file is now labelled a dated snapshot that links to
  `docs/STATUS.md` and GitHub Issues; its stale tables were left as provenance.
- [`logs/2026-11-23.md`](../logs/2026-11-23.md) is a 567-byte historical activity
  entry. Current activity belongs in `/home/egrantjr/Work/logs/`; retain the old
  record unless it is deliberately consolidated with provenance.

## Regenerable local files: excluded from the project guide

The ignored-file scan found Python `__pycache__/*.pyc` files for Python 3.14
and 3.15. Python can regenerate these; they are not authored source and are
already excluded by `.gitignore`. They may be cleared during an approved
cache cleanup, but doing so does not reduce tracked code complexity.

The ignored `BUILD_INFO.json` is a build artifact. `package_workbench.py`
generates fresh archive build information from the committed SHA and does not
need this local copy to run. Do not rely on a local build-info file as proof
of the current source revision. `.freebuff/` contains ignored tool state;
its owner and active use were not established, so it is not classified as
disposable.

## Location audit: files that may belong elsewhere

“Dislocated” here means a file whose responsibility does not match its current
folder, or current guidance stored among historical snapshots. No files were
moved. An unconventional folder is not automatically a broken installation.

| Current path | Evidence | Recommended home or action |
| --- | --- | --- |
| `docs/BACKLOG.md` | Most sections concern other businesses, training, job search, home-lab hardware, and future projects rather than this application. | Candidate for workspace-level owner planning documents, preserving its original path and provenance if migrated. Keep the IntegraCAD-specific future handoff decision linked from this project. |
| `logs/2026-11-23.md` | Historical repo-local log; current workspace rules designate `/home/egrantjr/Work/logs/YYYY-MM-DD.md` as the activity log of record. | Candidate for consolidation into the matching workspace log, preserving its timestamp, original path, and nonduplicate content. Do not overwrite an existing day’s log. |
| `docs/agent_inventory/REMAINING_ITEMS.md` | Contains current-looking workflow/gate tables inside a dated agent-inventory snapshot, overlapping `docs/STATUS.md` and GitHub Issues. | Keep the dated snapshot; put current status in `docs/STATUS.md` and current tasks in GitHub Issues. Labelled and linked as a dated snapshot on 2026-12-09. |
| `tests/freecad/integracad_drawings_debug.FCMacro` | A manually run diagnostics macro sits beside pass/fail native acceptance macros. | Its folder is reasonable, but a documented diagnostics subsection or `tests/freecad/diagnostics/` would clarify the distinction. Moving it requires updating `ROOT = Path(__file__).resolve().parents[2]`, because that calculation depends on directory depth. |

The following placements are deliberate and should remain:

- `freecad/IntegraCADAlpha/` is the namespaced FreeCAD adapter described by
  `package.xml`; moving it would break package discovery/imports.
- `integracad/` is the pure domain package; GUI classes remain in the adapter.
- `integracad_server/index.html` is adjacent to `app.py`, which reads it via
  `Path(__file__).parent / 'index.html'`; `pyproject.toml` includes it as package
  data. Moving it to a generic web folder would require code/packaging changes.
- `examples/` catalogs and terminal metadata are fixtures/examples; keep them
  distinct from private CAD assets and reviewed production rule data.
- The new `docs/file-guide/files/` intentionally mirrors original paths.
  `scripts/templates/file_mindmap.html` is a generator input; the browser-ready
  map belongs with its generated guide in `docs/file-guide/MINDMAP.html`.

Before any later migration, update links and path-depth assumptions, record
the old/new path and checksum in destination migration history as the owner’s
workspace rules require, and verify the destination before removing originals.

## Files to keep even though they are not core runtime code

- The optional `integracad_server/` is secondary, not required hosted
  deployment; it still implements an authenticated workflow and has tests.
  Removing an optional supported feature requires a scope decision.
- `__init__.py`, `init_gui.py`, `workbench.py`, `package.xml`, and the installer
  are package/framework entry points. An import count is not a deletion test.
- `workflow.toml` is linked as the governing workflow model. Lack of a TOML
  runtime loader does not make the design document unnecessary.
- Evidence JSON and PNG files record earlier verification. They are not a
  substitute for current tests, but preserve what was actually checked.
- `LICENSE`, metadata, catalogs, schemas, tests, and SVG resources have
  distribution, validation, or UI roles beyond direct Python imports.
- `docs/file-guide/` is intentionally generated at the owner’s request. Its
  source copies and repeated line explanations trade repository size for a
  readable learning reference. The generator excludes its own output from
  recursive documentation; its check detects obsolete pages without deleting
  them.

## How these findings were checked

Inspected the Git-tracked inventory, grouped original file bytes by SHA-256,
searched application/test/documentation references with `rg`, compared the
current command imports with the legacy editor, inspected both native macros,
and checked packaging inclusion and ignored-file inventory. Generated
explanation pages and generator responsibility strings were excluded from
dead-reference searches, because describing a file is not evidence that the
application uses it. No native GUI acceptance or external-user import audit
was performed for these cleanup candidates at inspection. Later, on 2026-12-09,
an external-consumer search was run before the legacy editor was removed (no
references found outside this repository); native GUI acceptance remains
tracked in issue #22.
