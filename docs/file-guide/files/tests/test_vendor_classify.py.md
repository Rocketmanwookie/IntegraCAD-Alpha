# tests/test_vendor_classify.py

[Original file](../../../../tests/test_vendor_classify.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for vendor classify. Fixtures for scripts/vendor_classify.py: real vendor names match, look-alikes do not.

Source SHA-256: `0bac9bff61c3a2902b2f4fb7ed606c4f1eb36e4895da5be435b3a6b17d30d103`. Size: 1,210 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [scripts/vendor_classify.py](../scripts/vendor_classify.py.md) — literal reference on line 1.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`pathlib`, `sys`, `unittest`, `vendor_classify`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>VendorClassifyTests</code> | [L12](#L12) | Defines the VendorClassifyTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>VendorClassifyTests.test_real_vendor_names_match</code> | [L13](#L13) | Regression scenario: real vendor names match. Read the assertions for the exact expected result. |
| <code>VendorClassifyTests.test_look_alikes_do_not_match</code> | [L19](#L19) | Regression scenario: look alikes do not match. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Fixtures&#160;for&#160;scripts/vendor_classify.py:&#160;real&#160;vendor&#160;names&#160;match,&#160;look-alikes&#160;do&#160;not.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;sys</code> | Imports sys so this scope can use those modules. |
| <a id="L3"></a>3 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L4"></a>4 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to ROOT. |
| <a id="L7"></a>7 | <code>sys.path.insert(0,&#160;str(ROOT&#160;/&#160;&#x27;scripts&#x27;))</code> | Calls sys.path.insert with 0; the text form of ROOT divided by &#x27;scripts&#x27;; its implementation determines the effects. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code>from&#160;vendor_classify&#160;import&#160;classify&#160;&#160;#&#160;noqa:&#160;E402</code> | Imports classify from vendor_classify. The trailing # comment is explanatory text. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code></code> | Blank separator; no executable instruction. |
| <a id="L12"></a>12 | <code>class&#160;VendorClassifyTests(unittest.TestCase):</code> | Defines the VendorClassifyTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;test_real_vendor_names_match(self):</code> | Defines test_real_vendor_names_match(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;nVent&#160;Hoffman/11_DataSheets/Perforated&#160;Panels&#160;-&#160;Specification&#160;00310.pdf&#x27;),&#160;[&#x27;nvent_hoffman&#x27;])</code> | Runs the test check self.assertEqual(classify(&#x27;nVent Hoffman/11_DataSheets/Perforated Panels - Specification 00310.pdf&#x27;), [&#x27;nvent_hoffman&#x27;]); a failed assertion marks the test as failed. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;Hammond&#160;-&#160;EP3036&#160;-&#160;Dimensional&#160;Drawing.pdf&#x27;),&#160;[&#x27;hammond&#x27;])</code> | Runs the test check self.assertEqual(classify(&#x27;Hammond - EP3036 - Dimensional Drawing.pdf&#x27;), [&#x27;hammond&#x27;]); a failed assertion marks the test as failed. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;siemens&#x27;,&#160;classify(&#x27;6ES7214-1AH50-0XB0_datasheet_en.pdf&#x27;))</code> | Runs the test check self.assertIn(&#x27;siemens&#x27;, classify(&#x27;6ES7214-1AH50-0XB0_datasheet_en.pdf&#x27;)); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;siemens&#x27;,&#160;classify(&#x27;G_ST70_XX_10176V.stp&#x27;))</code> | Runs the test check self.assertIn(&#x27;siemens&#x27;, classify(&#x27;G_ST70_XX_10176V.stp&#x27;)); a failed assertion marks the test as failed. |
| <a id="L18"></a>18 | <code></code> | Blank separator; no executable instruction. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;def&#160;test_look_alikes_do_not_match(self):</code> | Defines test_look_alikes_do_not_match(self); its body runs when called. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;software-inventory.csv&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(classify(&#x27;software-inventory.csv&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;AutomationML&#160;-&#160;Konventionen&#160;fuer&#160;die&#160;Bibliotheksentwicklung.pdf&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(classify(&#x27;AutomationML - Konventionen fuer die Bibliotheksentwicklung.pdf&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;ASME&#160;Y14.2&#160;-&#160;Line&#160;Conventions&#160;and&#160;Lettering&#160;-&#160;2014.pdf&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(classify(&#x27;ASME Y14.2 - Line Conventions and Lettering - 2014.pdf&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(classify(&#x27;405200857-INCOSE-IS2016-RDS-a-Common-Naming-Convention.pdf&#x27;),&#160;[])</code> | Runs the test check self.assertEqual(classify(&#x27;405200857-INCOSE-IS2016-RDS-a-Common-Naming-Convention.pdf&#x27;), []); a failed assertion marks the test as failed. |
| <a id="L24"></a>24 | <code></code> | Blank separator; no executable instruction. |
| <a id="L25"></a>25 | <code></code> | Blank separator; no executable instruction. |
| <a id="L26"></a>26 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
