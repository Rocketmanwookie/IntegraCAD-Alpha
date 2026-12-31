# integracad/__init__.py

[Original file](../../../../integracad/__init__.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Pure Python IntegraCAD domain services; no FreeCAD dependency. This is a package entry point, not a standalone application.

Source SHA-256: `603aa2eb7b042c3773848b2184b5f73a802e0023ef0bd27d19455c124e798ad7`. Size: 131 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/project.py](project.py.md) — import on line 2.

Incoming imports and literal references from other scanned files:

- [docs/agent_inventory/AGENTS_ON_FILE.schema.json](../docs/agent_inventory/AGENTS_ON_FILE.schema.json.md) — literal reference on line 3.
- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](../docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 38.
- [freecad/IntegraCADAlpha/collaboration.py](../freecad/IntegraCADAlpha/collaboration.py.md) — import on line 64; literal reference on line 64.
- [freecad/IntegraCADAlpha/commands.py](../freecad/IntegraCADAlpha/commands.py.md) — import on line 1027; literal reference on line 1027.
- [integracad/portable.py](portable.py.md) — literal reference on line 432.
- [pyproject.toml](../pyproject.toml.md) — literal reference on line 13.
- [tests/test_repository_guide.py](../tests/test_repository_guide.py.md) — literal reference on line 66.
- [tests/test_retired_modules.py](../tests/test_retired_modules.py.md) — literal reference on line 9.
- [tests/test_service.py](../tests/test_service.py.md) — literal reference on line 409.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Pure&#160;Python&#160;IntegraCAD&#160;domain&#160;services;&#160;no&#160;FreeCAD&#160;dependency.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from .project. Leading dots refer to the current package. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>__all__&#160;=&#160;[&#x27;ProjectStore&#x27;]</code> | Assigns a list containing &#x27;ProjectStore&#x27; to __all__. |
