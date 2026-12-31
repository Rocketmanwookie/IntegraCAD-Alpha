# freecad/IntegraCADAlpha/__init__.py

[Original file](../../../../../freecad/IntegraCADAlpha/__init__.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

IntegraCAD Alpha FreeCAD adapter. This is a package entry point, not a standalone application.

Source SHA-256: `a0caade23735824239d75b7ce6ab635f7bc08cc87da6971b973a5f7094fdb44b`. Size: 62 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py](../../docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py.md) — import on line 12; literal reference on line 12.
- [freecad/IntegraCADAlpha/terminal_placement.py](terminal_placement.py.md) — import on line 120.
- [pyproject.toml](../../pyproject.toml.md) — literal reference on line 13.
- [scripts/package_workbench.py](../../scripts/package_workbench.py.md) — literal reference on line 20.
- [scripts/run_qt_tests.py](../../scripts/run_qt_tests.py.md) — literal reference on line 21.
- [tests/freecad/integracad_gui_global_library.FCMacro](../../tests/freecad/integracad_gui_global_library.FCMacro.md) — import on line 12; literal reference on line 12.
- [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](../../tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md) — import on line 39; literal reference on line 39.
- [tests/freecad/integracad_hardware_terminal.FCMacro](../../tests/freecad/integracad_hardware_terminal.FCMacro.md) — import on line 37; literal reference on line 37.
- [tests/freecad/integracad_persistence_e2e.FCMacro](../../tests/freecad/integracad_persistence_e2e.FCMacro.md) — import on line 28; literal reference on line 28.
- [tests/test_actual_io_workflow.py](../../tests/test_actual_io_workflow.py.md) — import on line 12; literal reference on line 12.
- [tests/test_configurator_workflow.py](../../tests/test_configurator_workflow.py.md) — import on line 12; literal reference on line 12.
- [tests/test_gui_edge_cases.py](../../tests/test_gui_edge_cases.py.md) — import on line 41; literal reference on line 41.
- [tests/test_packaging.py](../../tests/test_packaging.py.md) — literal reference on line 21.
- [tests/test_project_intake.py](../../tests/test_project_intake.py.md) — import on line 91; literal reference on line 91.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;IntegraCAD&#160;Alpha&#160;FreeCAD&#160;adapter.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>__version__&#160;=&#160;&#x27;0.1.0&#x27;</code> | Assigns &#x27;0.1.0&#x27; to __version__. |
