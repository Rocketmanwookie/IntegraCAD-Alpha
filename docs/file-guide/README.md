# Reading the source explanations

Start with [the every-file guide](FILE_GUIDE.md). It explains the architecture,
then lists every Git-visible project file with a purpose, connections, and a
link to its companion. For example, the companion to `integracad/project.py`
is [files/integracad/project.py.md](files/integracad/project.py.md).
The folder structure mirrors the repository, so identical basenames stay distinct.

Open [the interactive mind map](MINDMAP.html) in a browser to explore the folder
tree. Expand folders, search a full or partial path, and select a file to see its
purpose, direct references in both directions, source link, and companion page.
The map works offline and shares the guide’s source inventory. Its curved
branches mean folder containment; selected-file colors identify reference
directions. Connections are listed in the side panel rather than drawn as
hundreds of overlapping arrows.

## Read a companion

1. Read **What it is and what it does** for the file’s responsibility.
2. Follow **What it connects to** to see dependencies and incoming references.
3. Use **Definitions to know** to jump to a class, function, or test.
4. Read the source and explanation columns together, one physical line at a time.

Python reading reminders: `=` assigns a value; `==` compares values. `None`
means no supplied value. Dictionaries associate keys with values; lists are
ordered collections. `self` is the current object. An import makes another
module’s definitions available. A function definition creates a callable;
its body runs when called. Indentation groups branches and function bodies.
`and`/`or` evaluate left to right and stop early: `or` returns the first truthy
operand (or the last operand), while `and` returns the first falsey operand
(or the last). A truthy value behaves as true in a condition; empty collections,
empty text, zero, `False`, and `None` behave as false. Parentheses in explanations
preserve nested condition grouping. A `try` block pairs operations with
exception handling and cleanup.

The explanations are a generated reading aid. For Python, they explain actual
syntax, conditions, assignments, calls, and multiline statements using the AST
(Python’s parsed representation), existing docstrings, and hand-written file
responsibilities. Names are retained so you can find them in the real code.
They do not infer the hidden implementation of called functions, establish that
a test passed, or prove engineering correctness. Follow the dependency links
and tests for that evidence. Existing docstrings and test names describe intent;
the source and assertions determine behavior.

Text configuration, examples, documentation, XML, and SVG get a row for each
line as well. Prose rows identify document structure; they do not reinterpret
the author’s entire paragraph. SVG rows explain drawing elements. The compact
HTML/JavaScript UI has hand-written per-line behavior notes. Binary PNGs have
format/dimension notes instead of invented source lines.

## Coverage boundary

- Inputs: all tracked files still present plus unignored new project files
  reported by Git, including tests, macros, examples, icons, and historical docs.
- Excluded: `.git` internals and ignored runtime/cache/build files.
- This generated folder is excluded from its own inputs to avoid an infinite
  chain of explanation-of-explanation pages. This README explains the guide
  outputs themselves; `manifest.json` is the machine-readable coverage/hash list.
  `MINDMAP.html` is the interactive view, built from the annotated template at
  `scripts/templates/file_mindmap.html` and the same source records.
- Connections: imports and exact literal file/module paths with line evidence,
  plus the inspected `Command.GetResources` toolbar icon-name rule.
  Dynamic names, computed paths, shared record formats, and outside callers may
  add relationships. Absence of a reference is not proof of dead code.
- Snapshot: source hashes and line numbers reflect the working-tree bytes at
  generation time. They become stale when a source file changes.

## Refresh and verify

From the repository root, run:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py --check
```

Generation reads source without importing FreeCAD, Qt, the service, or the
application modules. It writes only this guide folder. The check command
rebuilds expected content in memory and fails for missing, changed, or obsolete
pages. Neither command deletes files. Obsolete pages are reported for manual
review after a source rename/removal.

If you add another hand-written reference here, update the generator’s output
rules so the check recognizes it. Keep new project source outside this generated
folder. Update hand-written responsibility/HTML notes in the generator when
their behavior changes; hashes catch stale output, not inaccurate prose.

## Cleanup findings

See [the unnecessary-file audit](../FILE_CLEANUP_AUDIT.md). The audit distinguishes
runtime candidates from useful tests, evidence, and historical planning records.
No file is deleted as part of creating this guide.
