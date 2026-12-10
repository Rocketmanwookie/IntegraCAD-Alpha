# freecad/IntegraCADAlpha/init_gui.py

[Original file](../../../../../freecad/IntegraCADAlpha/init_gui.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Registers the namespaced workbench with FreeCAD while keeping GUI imports out of the pure Python domain.

Source SHA-256: `35413967c68d9fa00ec3fe3bc5c8e3868dbef483a49605e7e3ee24ecf833fc03`. Size: 244 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/workbench.py](workbench.py.md) — import on line 2.

Incoming imports and literal references from other scanned files:

- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 68.
- [scripts/package_workbench.py](../../scripts/package_workbench.py.md) — literal reference on line 20.
- [tests/freecad/integracad_icons.FCMacro](../../tests/freecad/integracad_icons.FCMacro.md) — literal reference on line 12.
- [tests/test_packaging.py](../../tests/test_packaging.py.md) — literal reference on line 18.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCADGui`.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Register&#160;lazily&#160;so&#160;importing&#160;the&#160;domain&#160;never&#160;requires&#160;FreeCAD.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;.workbench&#160;import&#160;IntegraCADWorkbench</code> | Imports IntegraCADWorkbench from .workbench. Leading dots refer to the current package. |
| <a id="L3"></a>3 | <code>import&#160;FreeCADGui</code> | Imports FreeCADGui so this scope can use those modules. |
| <a id="L4"></a>4 | <code>if&#160;&#x27;IntegraCADWorkbench&#x27;&#160;not&#160;in&#160;FreeCADGui.listWorkbenches():</code> | Checks whether &#x27;IntegraCADWorkbench&#x27; is not in the result of FreeCADGui.listWorkbenches(); runs this branch only when true. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;FreeCADGui.addWorkbench(IntegraCADWorkbench())</code> | Calls FreeCADGui.addWorkbench with the result of IntegraCADWorkbench(); its implementation determines the effects. |
