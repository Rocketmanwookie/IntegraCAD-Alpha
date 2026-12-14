# freecad/IntegraCADAlpha/workbench.py

[Original file](../../../../../freecad/IntegraCADAlpha/workbench.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Declares the ordered Workflow and Designer toolbars/menus and initializes command registration.

Source SHA-256: `431b2a4ae9373dd7d5420947efc4387054fd683a1261f23b293441cc3b260f7e`. Size: 949 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 11.
- [freecad/IntegraCADAlpha/lifecycle.py](lifecycle.py.md) — import on line 15.
- [freecad/IntegraCADAlpha/preferences.py](preferences.py.md) — import on line 13.
- [freecad/IntegraCADAlpha/resources/icons/integracad.svg](resources/icons/integracad.svg.md) — literal reference on line 8.

Incoming imports and literal references from other scanned files:

- [freecad/IntegraCADAlpha/init_gui.py](init_gui.py.md) — import on line 2.
- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 70.
- [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](../../tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md) — import on line 46; literal reference on line 46.
- [tests/freecad/integracad_hardware_terminal.FCMacro](../../tests/freecad/integracad_hardware_terminal.FCMacro.md) — import on line 41; literal reference on line 41.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCADGui`, `pathlib`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>IntegraCADWorkbench</code> | [L5](#L5) | Defines the IntegraCADWorkbench class, based on Gui.Workbench. Its methods and attributes are defined below. |
| <code>IntegraCADWorkbench.Initialize</code> | [L10](#L10) | Defines Initialize(self); its body runs when called. |
| <code>IntegraCADWorkbench.Activated</code> | [L20](#L20) | Defines Activated(self); its body runs when called. |
| <code>IntegraCADWorkbench.Deactivated</code> | [L22](#L22) | Defines Deactivated(self); its body runs when called. |
| <code>IntegraCADWorkbench.GetClassName</code> | [L24](#L24) | Defines GetClassName(self); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;One&#160;coherent&#160;workflow&#160;toolbar,&#160;plus&#160;project&#160;and&#160;designer&#160;commands.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>import&#160;FreeCADGui&#160;as&#160;Gui</code> | Imports FreeCADGui as Gui so this scope can use those modules. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>class&#160;IntegraCADWorkbench(Gui.Workbench):</code> | Defines the IntegraCADWorkbench class, based on Gui.Workbench. Its methods and attributes are defined below. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;MenuText&#160;=&#160;&#x27;IntegraCAD&#160;Alpha&#x27;</code> | Assigns &#x27;IntegraCAD Alpha&#x27; to MenuText. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;ToolTip&#160;=&#160;&#x27;Traceable&#160;controls&#160;design&#160;from&#160;machine&#160;terminal&#160;to&#160;panel&#x27;</code> | Assigns &#x27;Traceable controls design from machine terminal to panel&#x27; to ToolTip. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;Icon&#160;=&#160;str(Path(__file__).parent/&#x27;resources/icons/integracad.svg&#x27;)</code> | Assigns the text form of Path(__file__).parent divided by &#x27;resources/icons/integracad.svg&#x27; to Icon. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;def&#160;Initialize(self):</code> | Defines Initialize(self); its body runs when called. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;.commands&#160;import&#160;register,&#160;WORKFLOW,&#160;SUPPORT</code> | Imports register, WORKFLOW, SUPPORT from .commands. Leading dots refer to the current package. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;register()</code> | Calls register without arguments; its implementation determines the effects. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;.preferences&#160;import&#160;register_preferences</code> | Imports register_preferences from .preferences. Leading dots refer to the current package. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;register_preferences()</code> | Calls register_preferences without arguments; its implementation determines the effects. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;.lifecycle&#160;import&#160;ensure_observer</code> | Imports ensure_observer from .lifecycle. Leading dots refer to the current package. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;ensure_observer()</code> | Calls ensure_observer without arguments; its implementation determines the effects. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.appendToolbar(&#x27;IntegraCAD&#160;Workflow&#x27;,&#160;WORKFLOW)</code> | Calls self.appendToolbar with &#x27;IntegraCAD Workflow&#x27;; WORKFLOW; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.appendMenu(&#x27;IntegraCAD&#160;Alpha&#x27;,&#160;WORKFLOW&#160;+&#160;[&#x27;Separator&#x27;]&#160;+&#160;SUPPORT)</code> | Calls self.appendMenu with &#x27;IntegraCAD Alpha&#x27;; WORKFLOW plus a list containing &#x27;Separator&#x27; plus SUPPORT; its implementation determines the effects. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.appendToolbar(&#x27;IntegraCAD&#160;Designer&#x27;,&#160;SUPPORT)</code> | Calls self.appendToolbar with &#x27;IntegraCAD Designer&#x27;; SUPPORT; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;def&#160;Activated(self):</code> | Defines Activated(self); its body runs when called. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;def&#160;Deactivated(self):</code> | Defines Deactivated(self); its body runs when called. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;def&#160;GetClassName(self):</code> | Defines GetClassName(self); its body runs when called. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;&#x27;Gui::PythonWorkbench&#x27;</code> | Returns &#x27;Gui::PythonWorkbench&#x27; to the caller and leaves this function. |
