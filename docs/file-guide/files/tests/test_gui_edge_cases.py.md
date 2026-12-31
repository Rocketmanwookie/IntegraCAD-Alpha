# tests/test_gui_edge_cases.py

[Original file](../../../../tests/test_gui_edge_cases.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for gui edge cases. Pure-Python / isolated PySide regressions for R43/R44 edge cases (#9).

Source SHA-256: `aa1c511a6a5b7a745560dd8aed20e63d5c0c94824e292cb64ee8547ddccb1e21`. Size: 2,623 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/__init__.py](../freecad/IntegraCADAlpha/__init__.py.md) — import on line 41; literal reference on line 41.
- [freecad/IntegraCADAlpha/commands.py](../freecad/IntegraCADAlpha/commands.py.md) — import on line 41.
- [freecad/IntegraCADAlpha/hardware_browser.py](../freecad/IntegraCADAlpha/hardware_browser.py.md) — import on line 8; literal reference on line 8.
- [freecad/IntegraCADAlpha/terminal_placement.py](../freecad/IntegraCADAlpha/terminal_placement.py.md) — import on line 9; literal reference on line 9.
- [integracad/project.py](../integracad/project.py.md) — import on line 7; literal reference on line 7.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`math`, `pathlib`, `sys`, `tempfile`, `types`, `unittest`, `unittest.mock`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>GuiAndTerminalEdgeCaseTests</code> | [L12](#L12) | Defines the GuiAndTerminalEdgeCaseTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>GuiAndTerminalEdgeCaseTests.test_r43_empty_search_and_unsupported_category_return_no_items</code> | [L13](#L13) | Regression scenario: r43 empty search and unsupported category return no items. Read the assertions for the exact expected result. |
| <code>GuiAndTerminalEdgeCaseTests.test_r44_invalid_owner_and_nonfinite_coordinates_leave_store_clean</code> | [L23](#L23) | Regression scenario: r44 invalid owner and nonfinite coordinates leave store clean. Read the assertions for the exact expected result. |
| <code>CommandRegistrationTests</code> | [L36](#L36) | Defines the CommandRegistrationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>CommandRegistrationTests.test_register_does_not_register_duplicate_command_ids</code> | [L37](#L37) | Regression scenario: register does not register duplicate command ids. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Pure-Python&#160;/&#160;isolated&#160;PySide&#160;regressions&#160;for&#160;R43/R44&#160;edge&#160;cases&#160;(#9).&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;math</code> | Imports math so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L4"></a>4 | <code>import&#160;tempfile</code> | Imports tempfile so this scope can use those modules. |
| <a id="L5"></a>5 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L6"></a>6 | <code></code> | Blank separator; no executable instruction. |
| <a id="L7"></a>7 | <code>from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L8"></a>8 | <code>from&#160;freecad.IntegraCADAlpha.hardware_browser&#160;import&#160;catalog_items,&#160;filter_items</code> | Imports catalog_items, filter_items from freecad.IntegraCADAlpha.hardware_browser. |
| <a id="L9"></a>9 | <code>from&#160;freecad.IntegraCADAlpha.terminal_placement&#160;import&#160;apply_mapping</code> | Imports apply_mapping from freecad.IntegraCADAlpha.terminal_placement. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code></code> | Blank separator; no executable instruction. |
| <a id="L12"></a>12 | <code>class&#160;GuiAndTerminalEdgeCaseTests(unittest.TestCase):</code> | Defines the GuiAndTerminalEdgeCaseTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;test_r43_empty_search_and_unsupported_category_return_no_items(self):</code> | Defines test_r43_empty_search_and_unsupported_category_return_no_items(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;catalog&#160;=&#160;{&#x27;products&#x27;:&#160;[</code> | Assigns a dictionary with keys &#x27;products&#x27; to catalog. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;article_number&#x27;:&#160;&#x27;CPU-1&#x27;,&#160;&#x27;manufacturer&#x27;:&#160;&#x27;Siemens&#x27;,&#160;&#x27;kind&#x27;:&#160;&#x27;cpu&#x27;,&#160;&#x27;label&#x27;:&#160;&#x27;CPU&#160;1214C&#x27;},</code> | Part of the operation begun on line 14. Adds dictionary entry &#x27;article_number&#x27; → &#x27;CPU-1&#x27;. Adds dictionary entry &#x27;manufacturer&#x27; → &#x27;Siemens&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;cpu&#x27;. Adds dictionary entry &#x27;label&#x27; → &#x27;CPU 1214C&#x27;. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;article_number&#x27;:&#160;&#x27;SM-1&#x27;,&#160;&#x27;manufacturer&#x27;:&#160;&#x27;Siemens&#x27;,&#160;&#x27;kind&#x27;:&#160;&#x27;module&#x27;,&#160;&#x27;label&#x27;:&#160;&#x27;SM&#160;1221&#x27;},</code> | Part of the operation begun on line 14. Adds dictionary entry &#x27;article_number&#x27; → &#x27;SM-1&#x27;. Adds dictionary entry &#x27;manufacturer&#x27; → &#x27;Siemens&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;module&#x27;. Adds dictionary entry &#x27;label&#x27; → &#x27;SM 1221&#x27;. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]}</code> | Closes or continues the expression begun on line 14: Assigns a dictionary with keys &#x27;products&#x27; to catalog. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;items&#160;=&#160;catalog_items(catalog)</code> | Assigns the result of catalog_items(catalog) to items. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(filter_items(items,&#160;category=&#x27;UnsupportedCategory&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(filter_items(items, category=&#x27;UnsupportedCategory&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(filter_items(items,&#160;category=&#x27;CPU&#x27;,&#160;search=&#x27;NONEXISTENT&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(filter_items(items, category=&#x27;CPU&#x27;, search=&#x27;NONEXISTENT&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(filter_items(items,&#160;category=&#x27;Signal&#160;module&#x27;)),&#160;1)</code> | Runs the test check self.assertEqual(len(filter_items(items, category=&#x27;Signal module&#x27;)), 1); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code></code> | Blank separator; no executable instruction. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;def&#160;test_r44_invalid_owner_and_nonfinite_coordinates_leave_store_clean(self):</code> | Defines test_r44_invalid_owner_and_nonfinite_coordinates_leave_store_clean(self); its body runs when called. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;tempfile.TemporaryDirectory()&#160;as&#160;d:</code> | Enters the result of tempfile.TemporaryDirectory() as d; the context manager handles exit, including exceptions. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ProjectStore(Path(d)&#160;/&#160;&#x27;project.sqlite&#x27;)&#160;as&#160;store:</code> | Enters the result of ProjectStore(the result of Path(d) divided by &#x27;project.sqlite&#x27;) as store; the context manager handles exit, including exceptions. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;panel&#160;=&#160;store.create(&#x27;CI_Panel&#x27;,&#160;&#x27;Panel&#x27;,&#160;{&#x27;width&#x27;:&#160;600,&#160;&#x27;height&#x27;:&#160;800,&#160;&#x27;depth&#x27;:&#160;250})</code> | Assigns the result of store.create(&#x27;CI_Panel&#x27;, &#x27;Panel&#x27;, a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;) to panel. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;dev&#160;=&#160;store.create(&#x27;CI_Device&#x27;,&#160;&#x27;CPU&#x27;,&#160;{&#x27;article_number&#x27;:&#160;&#x27;6ES7214-1AH50-0XB0&#x27;})</code> | Assigns the result of store.create(&#x27;CI_Device&#x27;, &#x27;CPU&#x27;, a dictionary with keys &#x27;article_number&#x27;) to dev. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;apply_mapping(store,&#160;panel[&#x27;id&#x27;],&#160;{&#x27;pin&#x27;:&#160;&#x27;X1:1&#x27;,&#160;&#x27;position&#x27;:&#160;[0,&#160;0,&#160;0],&#160;&#x27;direction&#x27;:&#160;[0,&#160;0,&#160;1],&#160;&#x27;mapping&#x27;:&#160;&#x27;manual&#x27;})</code> | Calls apply_mapping with store; panel[&#x27;id&#x27;]; a dictionary with keys &#x27;pin&#x27;, &#x27;position&#x27;, &#x27;direction&#x27;, &#x27;mapping&#x27;; its implementation determines the effects. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;bad_pos&#160;in&#160;([float(&#x27;nan&#x27;),&#160;0,&#160;0],&#160;[float(&#x27;inf&#x27;),&#160;0,&#160;0],&#160;[0,&#160;-float(&#x27;inf&#x27;),&#160;0]):</code> | Loops through a tuple containing a list containing the floating-point form of &#x27;nan&#x27;, 0, 0, a list containing the floating-point form of &#x27;inf&#x27;, 0, 0, a list containing 0, -float(&#x27;inf&#x27;), 0, assigning each item to bad_pos. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;apply_mapping(store,&#160;dev[&#x27;id&#x27;],&#160;{&#x27;pin&#x27;:&#160;&#x27;X1:1&#x27;,&#160;&#x27;position&#x27;:&#160;bad_pos,&#160;&#x27;direction&#x27;:&#160;[0,&#160;0,&#160;1],&#160;&#x27;mapping&#x27;:&#160;&#x27;manual&#x27;})</code> | Calls apply_mapping with store; dev[&#x27;id&#x27;]; a dictionary with keys &#x27;pin&#x27;, &#x27;position&#x27;, &#x27;direction&#x27;, &#x27;mapping&#x27;; its implementation determines the effects. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(store.list(&#x27;CI_Terminal&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(store.list(&#x27;CI_Terminal&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code></code> | Blank separator; no executable instruction. |
| <a id="L35"></a>35 | <code></code> | Blank separator; no executable instruction. |
| <a id="L36"></a>36 | <code>class&#160;CommandRegistrationTests(unittest.TestCase):</code> | Defines the CommandRegistrationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;def&#160;test_register_does_not_register_duplicate_command_ids(self):</code> | Defines test_register_does_not_register_duplicate_command_ids(self); its body runs when called. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;sys</code> | Imports sys so this scope can use those modules. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;types&#160;import&#160;SimpleNamespace</code> | Imports SimpleNamespace from types. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;unittest.mock&#160;import&#160;patch</code> | Imports patch from unittest.mock. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha&#160;import&#160;commands</code> | Imports commands from freecad.IntegraCADAlpha. |
| <a id="L42"></a>42 | <code></code> | Blank separator; no executable instruction. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;registered&#160;=&#160;[]</code> | Assigns an empty list to registered. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;fake_gui&#160;=&#160;SimpleNamespace(addCommand=lambda&#160;name,&#160;cmd:&#160;registered.append(name))</code> | Assigns the result of SimpleNamespace(addCommand=a small function returning the result of registered.append(name)) to fake_gui. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;patch.dict(sys.modules,&#160;{&#x27;FreeCADGui&#x27;:&#160;fake_gui}):</code> | Enters the result of patch.dict(sys.modules, a dictionary with keys &#x27;FreeCADGui&#x27;); the context manager handles exit, including exceptions. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;commands.register()</code> | Calls commands.register without arguments; its implementation determines the effects. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(registered.count(&#x27;IA_BOM&#x27;),&#160;1)</code> | Runs the test check self.assertEqual(registered.count(&#x27;IA_BOM&#x27;), 1); a failed assertion marks the test as failed. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(registered),&#160;len(set(registered)))</code> | Runs the test check self.assertEqual(len(registered), len(set(registered))); a failed assertion marks the test as failed. |
| <a id="L49"></a>49 | <code></code> | Blank separator; no executable instruction. |
| <a id="L50"></a>50 | <code></code> | Blank separator; no executable instruction. |
| <a id="L51"></a>51 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
