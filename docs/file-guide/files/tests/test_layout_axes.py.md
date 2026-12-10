# tests/test_layout_axes.py

[Original file](../../../../tests/test_layout_axes.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for layout axes. The test methods below specify the individual success and failure cases.

Source SHA-256: `6d3580f49b4f0a215b84afedce6c520a71ae1d4ee41ccbc19c1e69e49a89e41d`. Size: 2,415 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/engineering.py](../integracad/engineering.py.md) — import on line 2; literal reference on line 2.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>FrontLayoutTests</code> | [L4](#L4) | Defines the FrontLayoutTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>FrontLayoutTests.test_front_plane_uses_height_z_not_depth_y_and_accepts_relative_negative</code> | [L5](#L5) | Regression scenario: front plane uses height z not depth y and accepts relative negative. Read the assertions for the exact expected result. |
| <code>FrontLayoutTests.records</code> | [L13](#L13) | Defines records(self); its body runs when called. |
| <code>FrontLayoutTests.test_rotated_child_and_nonpanel_ancestor_require_actual_projected_bounds</code> | [L19](#L19) | Regression scenario: rotated child and nonpanel ancestor require actual projected bounds. Read the assertions for the exact expected result. |
| <code>FrontLayoutTests.test_identity_quaternions_and_root_global_rotation_keep_local_fit</code> | [L28](#L28) | Regression scenario: identity quaternions and root global rotation keep local fit. Read the assertions for the exact expected result. |
| <code>FrontLayoutTests.test_boolean_nonfinite_zero_or_malformed_quaternion_is_blocked</code> | [L36](#L36) | Regression scenario: boolean nonfinite zero or malformed quaternion is blocked. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L2"></a>2 | <code>from&#160;integracad.engineering&#160;import&#160;layout_fit</code> | Imports layout_fit from integracad.engineering. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>class&#160;FrontLayoutTests(unittest.TestCase):</code> | Defines the FrontLayoutTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;def&#160;test_front_plane_uses_height_z_not_depth_y_and_accepts_relative_negative(self):</code> | Defines test_front_plane_uses_height_z_not_depth_y_and_accepts_relative_negative(self); its body runs when called. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;panel={&#x27;id&#x27;:&#x27;p&#x27;,&#x27;kind&#x27;:&#x27;CI_Panel&#x27;,&#x27;properties&#x27;:{&#x27;width_mm&#x27;:500,&#x27;height_mm&#x27;:500},&#x27;parent_id&#x27;:None}</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27; to panel. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rail={&#x27;id&#x27;:&#x27;r&#x27;,&#x27;kind&#x27;:&#x27;CI_DINRail&#x27;,&#x27;properties&#x27;:{&#x27;position&#x27;:[100,200,50]},&#x27;parent_id&#x27;:&#x27;p&#x27;}</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27; to rail. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;child={&#x27;id&#x27;:&#x27;c&#x27;,&#x27;kind&#x27;:&#x27;CI_Device&#x27;,&#x27;properties&#x27;:{&#x27;layout_plane&#x27;:&#x27;XZ&#x27;,&#x27;layout&#x27;:{&#x27;x&#x27;:-5,&#x27;y&#x27;:5,&#x27;width&#x27;:20,&#x27;height&#x27;:30}},&#x27;parent_id&#x27;:&#x27;r&#x27;}</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27; to child. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=layout_fit([panel,rail,child])</code> | Assigns the result of layout_fit(a list containing panel, rail, child) to result. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(result[&#x27;issues&#x27;],[])</code> | Runs the test check self.assertEqual(result[&#x27;issues&#x27;], []); a failed assertion marks the test as failed. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual((result[&#x27;rectangles&#x27;][0][&#x27;x&#x27;],result[&#x27;rectangles&#x27;][0][&#x27;y&#x27;]),(95,55))</code> | Runs the test check self.assertEqual((result[&#x27;rectangles&#x27;][0][&#x27;x&#x27;], result[&#x27;rectangles&#x27;][0][&#x27;y&#x27;]), (95, 55)); a failed assertion marks the test as failed. |
| <a id="L12"></a>12 | <code></code> | Blank separator; no executable instruction. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;records(self):</code> | Defines records(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;[</code> | Returns a list containing a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27;, a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27;, a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27; to the caller and leaves this function. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#x27;p&#x27;,&#x27;kind&#x27;:&#x27;CI_Panel&#x27;,&#x27;properties&#x27;:{&#x27;width_mm&#x27;:500,&#x27;height_mm&#x27;:500},&#x27;parent_id&#x27;:None},</code> | Part of the operation begun on line 14. Adds dictionary entry &#x27;id&#x27; → &#x27;p&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_Panel&#x27;. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;width_mm&#x27;, &#x27;height_mm&#x27;. Adds dictionary entry &#x27;parent_id&#x27; → None (no supplied value). Adds dictionary entry &#x27;width_mm&#x27; → 500. Adds dictionary entry &#x27;height_mm&#x27; → 500. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#x27;r&#x27;,&#x27;kind&#x27;:&#x27;CI_DINRail&#x27;,&#x27;properties&#x27;:{&#x27;position&#x27;:[100,0,50]},&#x27;parent_id&#x27;:&#x27;p&#x27;},</code> | Part of the operation begun on line 14. Adds dictionary entry &#x27;id&#x27; → &#x27;r&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_DINRail&#x27;. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;position&#x27;. Adds dictionary entry &#x27;parent_id&#x27; → &#x27;p&#x27;. Adds dictionary entry &#x27;position&#x27; → a list containing 100, 0, 50. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#x27;c&#x27;,&#x27;kind&#x27;:&#x27;CI_Device&#x27;,&#x27;properties&#x27;:{&#x27;layout_plane&#x27;:&#x27;XZ&#x27;,&#x27;layout&#x27;:{&#x27;x&#x27;:0,&#x27;y&#x27;:0,&#x27;width&#x27;:20,&#x27;height&#x27;:30}},&#x27;parent_id&#x27;:&#x27;r&#x27;}]</code> | Part of the operation begun on line 14. Adds dictionary entry &#x27;id&#x27; → &#x27;c&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_Device&#x27;. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;layout_plane&#x27;, &#x27;layout&#x27;. Adds dictionary entry &#x27;parent_id&#x27; → &#x27;r&#x27;. Adds dictionary entry &#x27;layout_plane&#x27; → &#x27;XZ&#x27;. Adds dictionary entry &#x27;layout&#x27; → a dictionary with keys &#x27;x&#x27;, &#x27;y&#x27;, &#x27;width&#x27;, &#x27;height&#x27;. Adds dictionary entry &#x27;x&#x27; → 0. Adds dictionary entry &#x27;y&#x27; → 0. Adds dictionary entry &#x27;width&#x27; → 20. Adds dictionary entry &#x27;height&#x27; → 30. |
| <a id="L18"></a>18 | <code></code> | Blank separator; no executable instruction. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;def&#160;test_rotated_child_and_nonpanel_ancestor_require_actual_projected_bounds(self):</code> | Defines test_rotated_child_and_nonpanel_ancestor_require_actual_projected_bounds(self); its body runs when called. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;index&#160;in&#160;(1,2):</code> | Loops through a tuple containing 1, 2, assigning each item to index. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.subTest(index=index):</code> | Enters the result of self.subTest(index=index); the context manager handles exit, including exceptions. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=self.records();records[index][&#x27;properties&#x27;][&#x27;rotation&#x27;]=[0,0,1,0]</code> | Assigns the result of self.records() to records. Assigns a list containing 0, 0, 1, 0 to records[index][&#x27;properties&#x27;][&#x27;rotation&#x27;]. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=layout_fit(records)</code> | Assigns the result of layout_fit(records) to result. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(result[&#x27;status&#x27;],&#x27;blocked_missing_input&#x27;)</code> | Runs the test check self.assertEqual(result[&#x27;status&#x27;], &#x27;blocked_missing_input&#x27;); a failed assertion marks the test as failed. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;projected&#160;bounds&#x27;&#160;in&#160;issue&#160;for&#160;issue&#160;in&#160;result[&#x27;issues&#x27;]))</code> | Runs the test check self.assertTrue(any((&#x27;projected bounds&#x27; in issue for issue in result[&#x27;issues&#x27;]))); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(result[&#x27;rectangles&#x27;],[])</code> | Runs the test check self.assertEqual(result[&#x27;rectangles&#x27;], []); a failed assertion marks the test as failed. |
| <a id="L27"></a>27 | <code></code> | Blank separator; no executable instruction. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;def&#160;test_identity_quaternions_and_root_global_rotation_keep_local_fit(self):</code> | Defines test_identity_quaternions_and_root_global_rotation_keep_local_fit(self); its body runs when called. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;sign&#160;in&#160;(1,-1):</code> | Loops through a tuple containing 1, -1, assigning each item to sign. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=self.records()</code> | Assigns the result of self.records() to records. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records[0][&#x27;properties&#x27;][&#x27;rotation&#x27;]=[0,0,1,0]</code> | Assigns a list containing 0, 0, 1, 0 to records[0][&#x27;properties&#x27;][&#x27;rotation&#x27;]. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records[1][&#x27;properties&#x27;][&#x27;rotation&#x27;]=[0,0,0,sign]</code> | Assigns a list containing 0, 0, 0, sign to records[1][&#x27;properties&#x27;][&#x27;rotation&#x27;]. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records[2][&#x27;properties&#x27;][&#x27;rotation&#x27;]=[0,0,0,sign]</code> | Assigns a list containing 0, 0, 0, sign to records[2][&#x27;properties&#x27;][&#x27;rotation&#x27;]. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(layout_fit(records)[&#x27;issues&#x27;],[])</code> | Runs the test check self.assertEqual(layout_fit(records)[&#x27;issues&#x27;], []); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code></code> | Blank separator; no executable instruction. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;def&#160;test_boolean_nonfinite_zero_or_malformed_quaternion_is_blocked(self):</code> | Defines test_boolean_nonfinite_zero_or_malformed_quaternion_is_blocked(self); its body runs when called. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;rotation&#160;in&#160;([True,0,0,1],[0,float(&#x27;nan&#x27;),0,1],[0,0,0,0],[0,0,1],[0,0,0,2]):</code> | Loops through a tuple containing a list containing True, 0, 0, 1, a list containing 0, the floating-point form of &#x27;nan&#x27;, 0, 1, a list containing 0, 0, 0, 0, a list containing 0, 0, 1, a list containing 0, 0, 0, 2, assigning each item to rotation. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.subTest(rotation=rotation):</code> | Enters the result of self.subTest(rotation=rotation); the context manager handles exit, including exceptions. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=self.records();records[2][&#x27;properties&#x27;][&#x27;rotation&#x27;]=rotation</code> | Assigns the result of self.records() to records. Assigns rotation to records[2][&#x27;properties&#x27;][&#x27;rotation&#x27;]. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(layout_fit(records)[&#x27;status&#x27;],&#x27;blocked_missing_input&#x27;)</code> | Runs the test check self.assertEqual(layout_fit(records)[&#x27;status&#x27;], &#x27;blocked_missing_input&#x27;); a failed assertion marks the test as failed. |
