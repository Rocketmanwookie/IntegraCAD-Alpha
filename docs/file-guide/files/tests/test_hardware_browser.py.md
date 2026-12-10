# tests/test_hardware_browser.py

[Original file](../../../../tests/test_hardware_browser.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for hardware browser. The test methods below specify the individual success and failure cases.

Source SHA-256: `67bd25d704f33f2f0b435c7d91aab632ce081a54a9cb14c0ede597b0757b53dc`. Size: 2,271 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](../freecad/IntegraCADAlpha/commands.py.md) — import on line 23; literal reference on line 23.
- [freecad/IntegraCADAlpha/hardware_browser.py](../freecad/IntegraCADAlpha/hardware_browser.py.md) — import on line 2; literal reference on line 2.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>HardwareCatalogTests</code> | [L4](#L4) | Defines the HardwareCatalogTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>HardwareCatalogTests.test_cascading_category_and_search_keep_original_item_data</code> | [L5](#L5) | Regression scenario: cascading category and search keep original item data. Read the assertions for the exact expected result. |
| <code>HardwareCatalogTests.test_same_article_different_items_are_not_silently_merged</code> | [L14](#L14) | Regression scenario: same article different items are not silently merged. Read the assertions for the exact expected result. |
| <code>HardwareCatalogTests.test_bad_catalog_structure_is_rejected</code> | [L18](#L18) | Regression scenario: bad catalog structure is rejected. Read the assertions for the exact expected result. |
| <code>HardwareCatalogTests.test_cpu_category_does_not_assert_siemens_family</code> | [L22](#L22) | Regression scenario: cpu category does not assert siemens family. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L2"></a>2 | <code>from&#160;freecad.IntegraCADAlpha.hardware_browser&#160;import&#160;catalog_items,filter_items,categories</code> | Imports catalog_items, filter_items, categories from freecad.IntegraCADAlpha.hardware_browser. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>class&#160;HardwareCatalogTests(unittest.TestCase):</code> | Defines the HardwareCatalogTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;def&#160;test_cascading_category_and_search_keep_original_item_data(self):</code> | Defines test_cascading_category_and_search_keep_original_item_data(self); its body runs when called. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;source={&#x27;document&#x27;:&#x27;Fixture&#160;catalog&#x27;,&#x27;revision&#x27;:&#x27;test&#x27;}</code> | Assigns a dictionary with keys &#x27;document&#x27;, &#x27;revision&#x27; to source. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;catalog={&#x27;products&#x27;:[{&#x27;id&#x27;:&#x27;CPU-1&#x27;,&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Fixture&#x27;,&#x27;label&#x27;:&#x27;Controller&#x27;,&#x27;source&#x27;:source},{&#x27;article_number&#x27;:&#x27;DI-1&#x27;,&#x27;category&#x27;:&#x27;Digital&#160;input&#x27;,&#x27;manufacturer&#x27;:&#x27;Fixture&#x27;,&#x27;label&#x27;:&#x27;16&#160;input&#160;module&#x27;,&#x27;source&#x27;:source}]}</code> | Assigns a dictionary with keys &#x27;products&#x27; to catalog. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;items=catalog_items(catalog)</code> | Assigns the result of catalog_items(catalog) to items. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(categories(items),[&#x27;CPU&#x27;,&#x27;Digital&#160;input&#x27;])</code> | Runs the test check self.assertEqual(categories(items), [&#x27;CPU&#x27;, &#x27;Digital input&#x27;]); a failed assertion marks the test as failed. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([r[&#x27;article_number&#x27;]&#160;for&#160;r&#160;in&#160;filter_items(items,&#x27;CPU&#x27;,&#x27;controller&#x27;)],[&#x27;CPU-1&#x27;])</code> | Runs the test check self.assertEqual([r[&#x27;article_number&#x27;] for r in filter_items(items, &#x27;CPU&#x27;, &#x27;controller&#x27;)], [&#x27;CPU-1&#x27;]); a failed assertion marks the test as failed. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(filter_items(items,&#x27;Digital&#160;input&#x27;,&#x27;CPU-1&#x27;),[])</code> | Runs the test check self.assertEqual(filter_items(items, &#x27;Digital input&#x27;, &#x27;CPU-1&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(items[0][&#x27;product&#x27;][&#x27;source&#x27;],source)</code> | Runs the test check self.assertEqual(items[0][&#x27;product&#x27;][&#x27;source&#x27;], source); a failed assertion marks the test as failed. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;terminals&#x27;,items[0][&#x27;product&#x27;])</code> | Runs the test check self.assertNotIn(&#x27;terminals&#x27;, items[0][&#x27;product&#x27;]); a failed assertion marks the test as failed. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;def&#160;test_same_article_different_items_are_not_silently_merged(self):</code> | Defines test_same_article_different_items_are_not_silently_merged(self); its body runs when called. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;items=catalog_items({&#x27;products&#x27;:[{&#x27;id&#x27;:&#x27;123&#x27;,&#x27;manufacturer&#x27;:&#x27;A&#x27;,&#x27;kind&#x27;:&#x27;module&#x27;},{&#x27;id&#x27;:&#x27;123&#x27;,&#x27;manufacturer&#x27;:&#x27;B&#x27;,&#x27;kind&#x27;:&#x27;module&#x27;}]})</code> | Assigns the result of catalog_items(a dictionary with keys &#x27;products&#x27;) to items. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(items),2)</code> | Runs the test check self.assertEqual(len(items), 2); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotEqual(items[0][&#x27;key&#x27;],items[1][&#x27;key&#x27;])</code> | Runs the test check self.assertNotEqual(items[0][&#x27;key&#x27;], items[1][&#x27;key&#x27;]); a failed assertion marks the test as failed. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;test_bad_catalog_structure_is_rejected(self):</code> | Defines test_bad_catalog_structure_is_rejected(self); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;catalog&#160;in&#160;({&#x27;products&#x27;:{}},[42]):</code> | Loops through a tuple containing a dictionary with keys &#x27;products&#x27;, a list containing 42, assigning each item to catalog. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):catalog_items(catalog)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls catalog_items with catalog; its implementation determines the effects. |
| <a id="L21"></a>21 | <code></code> | Blank separator; no executable instruction. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;def&#160;test_cpu_category_does_not_assert_siemens_family(self):</code> | Defines test_cpu_category_does_not_assert_siemens_family(self); its body runs when called. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha.commands&#160;import&#160;_catalog_kind</code> | Imports _catalog_kind from freecad.IntegraCADAlpha.commands. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;product&#160;in&#160;({&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Fixture&#x27;},</code> | Loops through a tuple containing a dictionary with keys &#x27;kind&#x27;, &#x27;manufacturer&#x27;, a dictionary with keys &#x27;kind&#x27;, &#x27;manufacturer&#x27;, &#x27;family&#x27;, a dictionary with keys &#x27;kind&#x27;, &#x27;manufacturer&#x27;, &#x27;family&#x27;, a dictionary with keys &#x27;kind…, assigning each item to product. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Other&#x27;,&#x27;family&#x27;:&#x27;S7-1200&#x27;},</code> | Part of the operation begun on line 24. Adds dictionary entry &#x27;kind&#x27; → &#x27;cpu&#x27;. Adds dictionary entry &#x27;manufacturer&#x27; → &#x27;Other&#x27;. Adds dictionary entry &#x27;family&#x27; → &#x27;S7-1200&#x27;. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Siemens&#x27;,&#x27;family&#x27;:&#x27;S7-1500&#x27;},</code> | Part of the operation begun on line 24. Adds dictionary entry &#x27;kind&#x27; → &#x27;cpu&#x27;. Adds dictionary entry &#x27;manufacturer&#x27; → &#x27;Siemens&#x27;. Adds dictionary entry &#x27;family&#x27; → &#x27;S7-1500&#x27;. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Siemens&#x27;,&#x27;label&#x27;:&#x27;S7-1200&#160;compatible&#x27;}):</code> | Part of the operation begun on line 24. Adds dictionary entry &#x27;kind&#x27; → &#x27;cpu&#x27;. Adds dictionary entry &#x27;manufacturer&#x27; → &#x27;Siemens&#x27;. Adds dictionary entry &#x27;label&#x27; → &#x27;S7-1200 compatible&#x27;. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(_catalog_kind(product),&#x27;CI_Device&#x27;)</code> | Runs the test check self.assertEqual(_catalog_kind(product), &#x27;CI_Device&#x27;); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(_catalog_kind({&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Siemens&#160;AG&#x27;,&#x27;generation&#x27;:&#x27;S7-1200&#160;G2&#x27;}),&#x27;CI_SiemensS71200&#x27;)</code> | Runs the test check self.assertEqual(_catalog_kind({&#x27;kind&#x27;: &#x27;cpu&#x27;, &#x27;manufacturer&#x27;: &#x27;Siemens AG&#x27;, &#x27;generation&#x27;: &#x27;S7-1200 G2&#x27;}), &#x27;CI_SiemensS71200&#x27;); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(_catalog_kind({&#x27;kind&#x27;:&#x27;cpu&#x27;,&#x27;manufacturer&#x27;:&#x27;Siemens&#x27;,&#x27;family&#x27;:&#x27;S7-1200&#x27;}),&#x27;CI_SiemensS71200&#x27;)</code> | Runs the test check self.assertEqual(_catalog_kind({&#x27;kind&#x27;: &#x27;cpu&#x27;, &#x27;manufacturer&#x27;: &#x27;Siemens&#x27;, &#x27;family&#x27;: &#x27;S7-1200&#x27;}), &#x27;CI_SiemensS71200&#x27;); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(_catalog_kind({&#x27;roles&#x27;:[&#x27;din_rail&#x27;]}),&#x27;CI_DINRail&#x27;)</code> | Runs the test check self.assertEqual(_catalog_kind({&#x27;roles&#x27;: [&#x27;din_rail&#x27;]}), &#x27;CI_DINRail&#x27;); a failed assertion marks the test as failed. |
