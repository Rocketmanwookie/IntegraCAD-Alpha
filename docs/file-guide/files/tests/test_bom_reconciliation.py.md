# tests/test_bom_reconciliation.py

[Original file](../../../../tests/test_bom_reconciliation.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for bom reconciliation. The test methods below specify the individual success and failure cases.

Source SHA-256: `64f0615a88800e46e29239923511f44d88e0349d4ec9c9e137110d05d26b9b1f`. Size: 872 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/integrations.py](../freecad/IntegraCADAlpha/integrations.py.md) — import on line 3; literal reference on line 3.
- [integracad/exports.py](../integracad/exports.py.md) — import on line 2; literal reference on line 2.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>BOMReconciliationTests</code> | [L5](#L5) | Defines the BOMReconciliationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>BOMReconciliationTests.test_drawing_and_native_bom_contain_identical_physical_instances</code> | [L6](#L6) | Regression scenario: drawing and native bom contain identical physical instances. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L2"></a>2 | <code>from&#160;integracad.exports&#160;import&#160;schedule_rows</code> | Imports schedule_rows from integracad.exports. |
| <a id="L3"></a>3 | <code>from&#160;freecad.IntegraCADAlpha.integrations&#160;import&#160;bom_candidates</code> | Imports bom_candidates from freecad.IntegraCADAlpha.integrations. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>class&#160;BOMReconciliationTests(unittest.TestCase):</code> | Defines the BOMReconciliationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;def&#160;test_drawing_and_native_bom_contain_identical_physical_instances(self):</code> | Defines test_drawing_and_native_bom_contain_identical_physical_instances(self); its body runs when called. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;kinds=[&#x27;CI_Device&#x27;,&#x27;CI_LibraryPart&#x27;,&#x27;CI_Terminal&#x27;,&#x27;CI_Circuit&#x27;,&#x27;CI_Signal&#x27;,&#x27;CI_Fastener&#x27;,&#x27;CI_SafetyCircuit&#x27;,&#x27;CI_FormSubmission&#x27;,&#x27;CI_Wire&#x27;,&#x27;CI_Cable&#x27;]</code> | Assigns a list containing &#x27;CI_Device&#x27;, &#x27;CI_LibraryPart&#x27;, &#x27;CI_Terminal&#x27;, &#x27;CI_Circuit&#x27;, &#x27;CI_Signal&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyCircuit&#x27;, &#x27;CI_FormSubmission&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cable&#x27; to kinds. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=[{&#x27;id&#x27;:str(i),&#x27;kind&#x27;:k,&#x27;label&#x27;:k,&#x27;parent_id&#x27;:None,&#x27;properties&#x27;:{&#x27;quantity&#x27;:2}}&#160;for&#160;i,k&#160;in&#160;enumerate(kinds)]</code> | Assigns values built from a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;parent_id&#x27;, &#x27;properties&#x27;, for (i, k) in index/value pairs from kinds to records. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;native=[r[&#x27;id&#x27;]&#160;for&#160;r&#160;in&#160;bom_candidates(records)]</code> | Assigns values built from r[&#x27;id&#x27;], for r in the result of bom_candidates(records) to native. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;exported=schedule_rows(records,&#x27;bom&#x27;)</code> | Assigns the result of schedule_rows(records, &#x27;bom&#x27;) to exported. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([r[&#x27;id&#x27;]&#160;for&#160;r&#160;in&#160;exported],native)</code> | Runs the test check self.assertEqual([r[&#x27;id&#x27;] for r in exported], native); a failed assertion marks the test as failed. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([r[&#x27;kind&#x27;]&#160;for&#160;r&#160;in&#160;exported],[&#x27;CI_Device&#x27;,&#x27;CI_Fastener&#x27;,&#x27;CI_Wire&#x27;,&#x27;CI_Cable&#x27;])</code> | Runs the test check self.assertEqual([r[&#x27;kind&#x27;] for r in exported], [&#x27;CI_Device&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cable&#x27;]); a failed assertion marks the test as failed. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(all(r[&#x27;quantity&#x27;]==2&#160;for&#160;r&#160;in&#160;exported))</code> | Runs the test check self.assertTrue(all((r[&#x27;quantity&#x27;] == 2 for r in exported))); a failed assertion marks the test as failed. |
