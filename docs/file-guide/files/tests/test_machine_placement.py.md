# tests/test_machine_placement.py

[Original file](../../../../tests/test_machine_placement.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for machine placement. Stage 8 machine-placement and wire-length planning contract.

Source SHA-256: `1db41c9d00c5723d80da9232c31876f95824112c76f3238356c580c484bbe0e9`. Size: 857 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/engineering.py](../integracad/engineering.py.md) — import on line 4; literal reference on line 4.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>MachinePlacementTests</code> | [L7](#L7) | Defines the MachinePlacementTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>MachinePlacementTests.test_optional_machine_drawing_uses_explicit_estimate_basis</code> | [L8](#L8) | Regression scenario: optional machine drawing uses explicit estimate basis. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Stage&#160;8&#160;machine-placement&#160;and&#160;wire-length&#160;planning&#160;contract.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>import&#160;integracad.engineering&#160;as&#160;engineering</code> | Imports integracad.engineering as engineering so this scope can use those modules. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code></code> | Blank separator; no executable instruction. |
| <a id="L7"></a>7 | <code>class&#160;MachinePlacementTests(unittest.TestCase):</code> | Defines the MachinePlacementTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;def&#160;test_optional_machine_drawing_uses_explicit_estimate_basis(self):</code> | Defines test_optional_machine_drawing_uses_explicit_estimate_basis(self); its body runs when called. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(hasattr(engineering,&#160;&#x27;machine_placement_defaults&#x27;))</code> | Runs the test check self.assertTrue(hasattr(engineering, &#x27;machine_placement_defaults&#x27;)); a failed assertion marks the test as failed. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(hasattr(engineering,&#160;&#x27;wire_length_plan&#x27;))</code> | Runs the test check self.assertTrue(hasattr(engineering, &#x27;wire_length_plan&#x27;)); a failed assertion marks the test as failed. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;placement&#160;=&#160;engineering.machine_placement_defaults()</code> | Assigns the result of engineering.machine_placement_defaults() to placement. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(placement[&#x27;machine_drawing&#x27;],&#160;&#x27;&#x27;)</code> | Runs the test check self.assertEqual(placement[&#x27;machine_drawing&#x27;], &#x27;&#x27;); a failed assertion marks the test as failed. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;plan&#160;=&#160;engineering.wire_length_plan(placement,&#160;field_devices=2,&#160;managed_loads=1)</code> | Assigns the result of engineering.wire_length_plan(placement, field_devices=2, managed_loads=1) to plan. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(plan[&#x27;method&#x27;],&#160;&#x27;estimated&#x27;)</code> | Runs the test check self.assertEqual(plan[&#x27;method&#x27;], &#x27;estimated&#x27;); a failed assertion marks the test as failed. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(plan[&#x27;field_run_ft&#x27;],&#160;25)</code> | Runs the test check self.assertEqual(plan[&#x27;field_run_ft&#x27;], 25); a failed assertion marks the test as failed. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(plan[&#x27;load_run_ft&#x27;],&#160;30)</code> | Runs the test check self.assertEqual(plan[&#x27;load_run_ft&#x27;], 30); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(plan[&#x27;review_required&#x27;])</code> | Runs the test check self.assertTrue(plan[&#x27;review_required&#x27;]); a failed assertion marks the test as failed. |
| <a id="L18"></a>18 | <code></code> | Blank separator; no executable instruction. |
| <a id="L19"></a>19 | <code></code> | Blank separator; no executable instruction. |
| <a id="L20"></a>20 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
