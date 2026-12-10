# tests/test_project_intake.py

[Original file](../../../../tests/test_project_intake.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for project intake. Project discovery contract without a FreeCAD process.

Source SHA-256: `1126c43839d6e16ab36888291ba4f9be37e3a5ccf5a6430a9c6048d345c05e86`. Size: 5,988 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/__init__.py](../freecad/IntegraCADAlpha/__init__.py.md) — import on line 91; literal reference on line 91.
- [freecad/IntegraCADAlpha/commands.py](../freecad/IntegraCADAlpha/commands.py.md) — import on line 91.
- [freecad/IntegraCADAlpha/project_intake_dialog.py](../freecad/IntegraCADAlpha/project_intake_dialog.py.md) — import on line 4; import on line 92; literal reference on line 4.
- [scripts/run_qt_tests.py](../scripts/run_qt_tests.py.md) — literal reference on line 90.

Incoming imports and literal references from other scanned files:

- [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](../docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md) — literal reference on line 27.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`PySide6`, `os`, `unittest`, `unittest.mock`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>ProjectIntakeTests</code> | [L11](#L11) | Defines the ProjectIntakeTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>ProjectIntakeTests.test_new_project_preserves_explicit_assumptions_and_unknown_supply</code> | [L12](#L12) | Regression scenario: new project preserves explicit assumptions and unknown supply. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_voltage_breaker_and_edition_dropdowns_have_custom_path</code> | [L28](#L28) | Regression scenario: voltage breaker and edition dropdowns have custom path. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_equipment_quantities_group_controls_and_motors_without_remote_io</code> | [L35](#L35) | Regression scenario: equipment quantities group controls and motors without remote io. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_protocols_and_design_flags_are_requests</code> | [L51](#L51) | Regression scenario: protocols and design flags are requests. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_verified_state_names_reviewer</code> | [L63](#L63) | Regression scenario: verified state names reviewer. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_optional_infeed_measurements_are_bounded_and_distinct</code> | [L70](#L70) | Regression scenario: optional infeed measurements are bounded and distinct. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_clearing_legacy_distance_clears_both_units_in_dialog</code> | [L83](#L83) | Regression scenario: clearing legacy distance clears both units in dialog. Read the assertions for the exact expected result. |
| <code>ProjectIntakeTests.test_clearing_legacy_distance_clears_both_units_in_dialog.clear_and_save</code> | [L98](#L98) | Defines clear_and_save(); its body runs when called. |
| <code>ProjectIntakeTests.test_iec_naming_is_fixed</code> | [L115](#L115) | Regression scenario: iec naming is fixed. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Project&#160;discovery&#160;contract&#160;without&#160;a&#160;FreeCAD&#160;process.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>from&#160;freecad.IntegraCADAlpha.project_intake_dialog&#160;import&#160;(</code> | Imports BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES, EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS, VOLTAGE_CHOICES, project_defaults, validate_project_data from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;BREAKER_CHOICES,&#160;DISTANCE_HELP,&#160;DISTANCE_LABEL,&#160;EQUIPMENT_CHOICES,</code> | Continues the operation begun on line 4: Imports BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES, EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS, VOLTAGE_CHOICES, project_defaults, validate_project_data from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;EQUIPMENT_GROUPS,&#160;NFPA79_EDITIONS,&#160;PROTOCOL_CHOICES,&#160;UL508A_EDITIONS,</code> | Continues the operation begun on line 4: Imports BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES, EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS, VOLTAGE_CHOICES, project_defaults, validate_project_data from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;VOLTAGE_CHOICES,&#160;project_defaults,&#160;validate_project_data,</code> | Continues the operation begun on line 4: Imports BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES, EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS, VOLTAGE_CHOICES, project_defaults, validate_project_data from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L8"></a>8 | <code>)</code> | Closes or continues the expression begun on line 4: Imports BREAKER_CHOICES, DISTANCE_HELP, DISTANCE_LABEL, EQUIPMENT_CHOICES, EQUIPMENT_GROUPS, NFPA79_EDITIONS, PROTOCOL_CHOICES, UL508A_EDITIONS, VOLTAGE_CHOICES, project_defaults, validate_project_data from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code>class&#160;ProjectIntakeTests(unittest.TestCase):</code> | Defines the ProjectIntakeTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;def&#160;test_new_project_preserves_explicit_assumptions_and_unknown_supply(self):</code> | Defines test_new_project_preserves_explicit_assumptions_and_unknown_supply(self); its body runs when called. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(data[&#x27;grounding_assumed_adequate&#x27;])</code> | Runs the test check self.assertTrue(data[&#x27;grounding_assumed_adequate&#x27;]); a failed assertion marks the test as failed. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;conduit&#x27;,&#160;data)</code> | Runs the test check self.assertNotIn(&#x27;conduit&#x27;, data); a failed assertion marks the test as failed. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(data[&#x27;infeed_length_ft&#x27;])</code> | Runs the test check self.assertIsNone(data[&#x27;infeed_length_ft&#x27;]); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(data[&#x27;upstream_breaker_a&#x27;])</code> | Runs the test check self.assertIsNone(data[&#x27;upstream_breaker_a&#x27;]); a failed assertion marks the test as failed. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(data[&#x27;amps&#x27;])</code> | Runs the test check self.assertIsNone(data[&#x27;amps&#x27;]); a failed assertion marks the test as failed. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(data[&#x27;load_duty&#x27;])</code> | Runs the test check self.assertIsNone(data[&#x27;load_duty&#x27;]); a failed assertion marks the test as failed. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(data[&#x27;ul508a_enabled&#x27;])</code> | Runs the test check self.assertFalse(data[&#x27;ul508a_enabled&#x27;]); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(data[&#x27;standards_editions&#x27;][&#x27;UL508A&#x27;])</code> | Runs the test check self.assertIsNone(data[&#x27;standards_editions&#x27;][&#x27;UL508A&#x27;]); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(data[&#x27;naming_profile&#x27;],&#160;&#x27;IEC&#x27;)</code> | Runs the test check self.assertEqual(data[&#x27;naming_profile&#x27;], &#x27;IEC&#x27;); a failed assertion marks the test as failed. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(data[&#x27;verified_by&#x27;],&#160;&#x27;&#x27;)</code> | Runs the test check self.assertEqual(data[&#x27;verified_by&#x27;], &#x27;&#x27;); a failed assertion marks the test as failed. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(validate_project_data(data),&#160;[])</code> | Runs the test check self.assertEqual(validate_project_data(data), []); a failed assertion marks the test as failed. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;Breaker&#160;to&#160;machine&#x27;,&#160;DISTANCE_LABEL)</code> | Runs the test check self.assertIn(&#x27;Breaker to machine&#x27;, DISTANCE_LABEL); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;not&#160;a&#160;motor&#x27;,&#160;DISTANCE_HELP)</code> | Runs the test check self.assertIn(&#x27;not a motor&#x27;, DISTANCE_HELP); a failed assertion marks the test as failed. |
| <a id="L27"></a>27 | <code></code> | Blank separator; no executable instruction. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;def&#160;test_voltage_breaker_and_edition_dropdowns_have_custom_path(self):</code> | Defines test_voltage_breaker_and_edition_dropdowns_have_custom_path(self); its body runs when called. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue({24,&#160;120,&#160;208,&#160;240,&#160;480,&#160;600}&#160;&lt;=&#160;set(VOLTAGE_CHOICES))</code> | Runs the test check self.assertTrue({24, 120, 208, 240, 480, 600} &lt;= set(VOLTAGE_CHOICES)); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue({15,&#160;20,&#160;100,&#160;200,&#160;400}&#160;&lt;=&#160;set(BREAKER_CHOICES))</code> | Runs the test check self.assertTrue({15, 20, 100, 200, 400} &lt;= set(BREAKER_CHOICES)); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(NFPA79_EDITIONS[0],&#160;&#x27;2024&#x27;)</code> | Runs the test check self.assertEqual(NFPA79_EDITIONS[0], &#x27;2024&#x27;); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;2021&#x27;,&#160;NFPA79_EDITIONS)</code> | Runs the test check self.assertIn(&#x27;2021&#x27;, NFPA79_EDITIONS); a failed assertion marks the test as failed. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;2025-06-26&#x27;&#160;in&#160;item&#160;for&#160;item&#160;in&#160;UL508A_EDITIONS))</code> | Runs the test check self.assertTrue(any((&#x27;2025-06-26&#x27; in item for item in UL508A_EDITIONS))); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code></code> | Blank separator; no executable instruction. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;def&#160;test_equipment_quantities_group_controls_and_motors_without_remote_io(self):</code> | Defines test_equipment_quantities_group_controls_and_motors_without_remote_io(self); its body runs when called. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;groups&#160;=&#160;{name:&#160;{key&#160;for&#160;key,&#160;_&#160;in&#160;items}&#160;for&#160;name,&#160;items&#160;in&#160;EQUIPMENT_GROUPS}</code> | Assigns values built from name: values built from key, for (key, _) in items, for (name, items) in EQUIPMENT_GROUPS to groups. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;Controls&#160;and&#160;operator&#160;devices&#x27;,&#160;groups)</code> | Runs the test check self.assertIn(&#x27;Controls and operator devices&#x27;, groups); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;Motors&#160;and&#160;drives&#x27;,&#160;groups)</code> | Runs the test check self.assertIn(&#x27;Motors and drives&#x27;, groups); a failed assertion marks the test as failed. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue({&#x27;vfd&#x27;,&#160;&#x27;servo&#x27;,&#160;&#x27;motor_starter&#x27;}&#160;&lt;=&#160;groups[&#x27;Motors&#160;and&#160;drives&#x27;])</code> | Runs the test check self.assertTrue({&#x27;vfd&#x27;, &#x27;servo&#x27;, &#x27;motor_starter&#x27;} &lt;= groups[&#x27;Motors and drives&#x27;]); a failed assertion marks the test as failed. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;labels&#160;=&#160;{key&#160;for&#160;key,&#160;_&#160;in&#160;EQUIPMENT_CHOICES}</code> | Assigns values built from key, for (key, _) in EQUIPMENT_CHOICES to labels. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;remote_io&#x27;,&#160;labels)</code> | Runs the test check self.assertNotIn(&#x27;remote_io&#x27;, labels); a failed assertion marks the test as failed. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(project_defaults()[&#x27;planned_equipment_counts&#x27;],&#160;{})</code> | Runs the test check self.assertEqual(project_defaults()[&#x27;planned_equipment_counts&#x27;], {}); a failed assertion marks the test as failed. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;manufacturer&#x27;,&#160;project_defaults())</code> | Runs the test check self.assertNotIn(&#x27;manufacturer&#x27;, project_defaults()); a failed assertion marks the test as failed. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;article_number&#x27;,&#160;project_defaults())</code> | Runs the test check self.assertNotIn(&#x27;article_number&#x27;, project_defaults()); a failed assertion marks the test as failed. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;planned_equipment_counts&#x27;]&#160;=&#160;{&#x27;vfd&#x27;:&#160;2,&#160;&#x27;hmi&#x27;:&#160;1}</code> | Assigns a dictionary with keys &#x27;vfd&#x27;, &#x27;hmi&#x27; to data[&#x27;planned_equipment_counts&#x27;]. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(validate_project_data(data),&#160;[])</code> | Runs the test check self.assertEqual(validate_project_data(data), []); a failed assertion marks the test as failed. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;planned_equipment_counts&#x27;][&#x27;vfd&#x27;]&#160;=&#160;0</code> | Assigns 0 to data[&#x27;planned_equipment_counts&#x27;][&#x27;vfd&#x27;]. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;vfd&#x27;&#160;in&#160;issue&#160;for&#160;issue&#160;in&#160;validate_project_data(data)))</code> | Runs the test check self.assertTrue(any((&#x27;vfd&#x27; in issue for issue in validate_project_data(data)))); a failed assertion marks the test as failed. |
| <a id="L50"></a>50 | <code></code> | Blank separator; no executable instruction. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;def&#160;test_protocols_and_design_flags_are_requests(self):</code> | Defines test_protocols_and_design_flags_are_requests(self); its body runs when called. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue({&#x27;PROFINET&#x27;,&#160;&#x27;PROFIBUS&#160;DP&#x27;,&#160;&#x27;CAN&#160;bus&#x27;}&#160;&lt;=&#160;set(PROTOCOL_CHOICES))</code> | Runs the test check self.assertTrue({&#x27;PROFINET&#x27;, &#x27;PROFIBUS DP&#x27;, &#x27;CAN bus&#x27;} &lt;= set(PROTOCOL_CHOICES)); a failed assertion marks the test as failed. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(data[&#x27;communication_protocols&#x27;],&#160;[])</code> | Runs the test check self.assertEqual(data[&#x27;communication_protocols&#x27;], []); a failed assertion marks the test as failed. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(data[&#x27;safety_category_3_requested&#x27;])</code> | Runs the test check self.assertFalse(data[&#x27;safety_category_3_requested&#x27;]); a failed assertion marks the test as failed. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(data[&#x27;explosion_proof_requested&#x27;])</code> | Runs the test check self.assertFalse(data[&#x27;explosion_proof_requested&#x27;]); a failed assertion marks the test as failed. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(data[&#x27;harsh_environment_requested&#x27;])</code> | Runs the test check self.assertFalse(data[&#x27;harsh_environment_requested&#x27;]); a failed assertion marks the test as failed. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(data[&#x27;hazardous_location_classification&#x27;],&#160;&#x27;&#x27;)</code> | Runs the test check self.assertEqual(data[&#x27;hazardous_location_classification&#x27;], &#x27;&#x27;); a failed assertion marks the test as failed. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;communication_protocols&#x27;]&#160;=&#160;[&#x27;PROFINET&#x27;,&#160;&#x27;CAN&#160;bus&#x27;]</code> | Assigns a list containing &#x27;PROFINET&#x27;, &#x27;CAN bus&#x27; to data[&#x27;communication_protocols&#x27;]. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;safety_category_3_requested&#x27;]&#160;=&#160;True</code> | Assigns True to data[&#x27;safety_category_3_requested&#x27;]. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(validate_project_data(data),&#160;[])</code> | Runs the test check self.assertEqual(validate_project_data(data), []); a failed assertion marks the test as failed. |
| <a id="L62"></a>62 | <code></code> | Blank separator; no executable instruction. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;def&#160;test_verified_state_names_reviewer(self):</code> | Defines test_verified_state_names_reviewer(self); its body runs when called. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;engineering_review&#x27;]&#160;=&#160;&#x27;verified&#x27;</code> | Assigns &#x27;verified&#x27; to data[&#x27;engineering_review&#x27;]. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;Verified&#160;by&#x27;&#160;in&#160;issue&#160;for&#160;issue&#160;in&#160;validate_project_data(data)))</code> | Runs the test check self.assertTrue(any((&#x27;Verified by&#x27; in issue for issue in validate_project_data(data)))); a failed assertion marks the test as failed. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;verified_by&#x27;]&#160;=&#160;&#x27;E.&#160;Grant&#x27;</code> | Assigns &#x27;E. Grant&#x27; to data[&#x27;verified_by&#x27;]. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(validate_project_data(data),&#160;[])</code> | Runs the test check self.assertEqual(validate_project_data(data), []); a failed assertion marks the test as failed. |
| <a id="L69"></a>69 | <code></code> | Blank separator; no executable instruction. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;def&#160;test_optional_infeed_measurements_are_bounded_and_distinct(self):</code> | Defines test_optional_infeed_measurements_are_bounded_and_distinct(self); its body runs when called. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;value&#160;in&#160;(&#x27;bad&#x27;,&#160;&#x27;-2&#x27;,&#160;&#x27;nan&#x27;,&#160;&#x27;inf&#x27;):</code> | Loops through a tuple containing &#x27;bad&#x27;, &#x27;-2&#x27;, &#x27;nan&#x27;, &#x27;inf&#x27;, assigning each item to value. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;infeed_length_ft&#x27;]&#160;=&#160;value</code> | Assigns value to data[&#x27;infeed_length_ft&#x27;]. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;Infeed&#160;length&#x27;&#160;in&#160;issue&#160;for&#160;issue&#160;in&#160;validate_project_data(data)))</code> | Runs the test check self.assertTrue(any((&#x27;Infeed length&#x27; in issue for issue in validate_project_data(data)))); a failed assertion marks the test as failed. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;infeed_length_ft&#x27;]&#160;=&#160;30</code> | Assigns 30 to data[&#x27;infeed_length_ft&#x27;]. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;upstream_breaker_a&#x27;]&#160;=&#160;100</code> | Assigns 100 to data[&#x27;upstream_breaker_a&#x27;]. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;amps&#x27;]&#160;=&#160;42</code> | Assigns 42 to data[&#x27;amps&#x27;]. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;available_fault_current_ka&#x27;]&#160;=&#160;10</code> | Assigns 10 to data[&#x27;available_fault_current_ka&#x27;]. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(validate_project_data(data),&#160;[])</code> | Runs the test check self.assertEqual(validate_project_data(data), []); a failed assertion marks the test as failed. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;spare_fraction&#x27;]&#160;=&#160;.1</code> | Assigns 0.1 to data[&#x27;spare_fraction&#x27;]. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;at&#160;least&#x27;&#160;in&#160;issue&#160;for&#160;issue&#160;in&#160;validate_project_data(data)))</code> | Runs the test check self.assertTrue(any((&#x27;at least&#x27; in issue for issue in validate_project_data(data)))); a failed assertion marks the test as failed. |
| <a id="L82"></a>82 | <code></code> | Blank separator; no executable instruction. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;def&#160;test_clearing_legacy_distance_clears_both_units_in_dialog(self):</code> | Defines test_clearing_legacy_distance_clears_both_units_in_dialog(self); its body runs when called. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;os</code> | Imports os so this scope can use those modules. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;unittest.mock&#160;import&#160;patch</code> | Imports patch from unittest.mock. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;os.environ.setdefault(&#x27;QT_QPA_PLATFORM&#x27;,&#160;&#x27;offscreen&#x27;)</code> | Calls os.environ.setdefault with &#x27;QT_QPA_PLATFORM&#x27;; &#x27;offscreen&#x27;; its implementation determines the effects. |
| <a id="L87"></a>87 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L88"></a>88 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;PySide6&#160;import&#160;QtCore,&#160;QtWidgets</code> | Imports QtCore, QtWidgets from PySide6. |
| <a id="L89"></a>89 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;except&#160;ImportError:</code> | Handles ImportError raised by the protected block. |
| <a id="L90"></a>90 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.skipTest(&#x27;PySide6&#160;is&#160;unavailable;&#160;run&#160;scripts/run_qt_tests.py&#160;under&#160;FreeCAD&#x27;)</code> | Calls self.skipTest with &#x27;PySide6 is unavailable; run scripts/run_qt_tests.py under FreeCAD&#x27;; its implementation determines the effects. |
| <a id="L91"></a>91 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha&#160;import&#160;commands</code> | Imports commands from freecad.IntegraCADAlpha. |
| <a id="L92"></a>92 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha.project_intake_dialog&#160;import&#160;edit_project</code> | Imports edit_project from freecad.IntegraCADAlpha.project_intake_dialog. |
| <a id="L93"></a>93 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;app&#160;=&#160;QtWidgets.QApplication.instance()&#160;or&#160;QtWidgets.QApplication([])</code> | Assigns (the result of QtWidgets.QApplication.instance()) or (the result of QtWidgets.QApplication(an empty list)) to app. |
| <a id="L94"></a>94 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;legacy&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to legacy. |
| <a id="L95"></a>95 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;legacy[&#x27;distance_m&#x27;]&#160;=&#160;30.48</code> | Assigns 30.48 to legacy[&#x27;distance_m&#x27;]. |
| <a id="L96"></a>96 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;observed&#160;=&#160;[]</code> | Assigns an empty list to observed. |
| <a id="L97"></a>97 | <code></code> | Blank separator; no executable instruction. |
| <a id="L98"></a>98 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;def&#160;clear_and_save():</code> | Defines clear_and_save(); its body runs when called. |
| <a id="L99"></a>99 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;dialog&#160;=&#160;QtWidgets.QApplication.activeModalWidget()</code> | Assigns the result of QtWidgets.QApplication.activeModalWidget() to dialog. |
| <a id="L100"></a>100 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNotNone(dialog)</code> | Runs the test check self.assertIsNotNone(dialog); a failed assertion marks the test as failed. |
| <a id="L101"></a>101 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;distance&#160;=&#160;next(widget&#160;for&#160;widget&#160;in&#160;dialog.findChildren(QtWidgets.QLineEdit)</code> | Assigns the result of next(values built from widget, for widget in the result of dialog.findChildren(QtWidgets.QLineEdit) when &#x27;feet from breaker&#x27; is in the result of widget.placeholderText()) to distance. |
| <a id="L102"></a>102 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;&#x27;feet&#160;from&#160;breaker&#x27;&#160;in&#160;widget.placeholderText())</code> | Continues the operation begun on line 101: Assigns the result of next(values built from widget, for widget in the result of dialog.findChildren(QtWidgets.QLineEdit) when &#x27;feet from breaker&#x27; is in the result of widget.placeholderText()) to distance. |
| <a id="L103"></a>103 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;observed.append(distance.text())</code> | Calls observed.append with the result of distance.text(); its implementation determines the effects. |
| <a id="L104"></a>104 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;distance.clear()</code> | Calls distance.clear without arguments; its implementation determines the effects. |
| <a id="L105"></a>105 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;buttons&#160;=&#160;dialog.findChildren(QtWidgets.QDialogButtonBox)[0]</code> | Assigns the result of dialog.findChildren(QtWidgets.QDialogButtonBox)[0] to buttons. |
| <a id="L106"></a>106 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;buttons.button(QtWidgets.QDialogButtonBox.Save).click()</code> | Calls buttons.button(QtWidgets.QDialogButtonBox.Save).click without arguments; its implementation determines the effects. |
| <a id="L107"></a>107 | <code></code> | Blank separator; no executable instruction. |
| <a id="L108"></a>108 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;QtCore.QTimer.singleShot(0,&#160;clear_and_save)</code> | Calls QtCore.QTimer.singleShot with 0; clear_and_save; its implementation determines the effects. |
| <a id="L109"></a>109 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;patch.object(commands,&#160;&#x27;qt&#x27;,&#160;return_value=(QtWidgets,&#160;QtCore)):</code> | Enters the result of patch.object(commands, &#x27;qt&#x27;, return_value=a tuple containing QtWidgets, QtCore); the context manager handles exit, including exceptions. |
| <a id="L110"></a>110 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result&#160;=&#160;edit_project(legacy)</code> | Assigns the result of edit_project(legacy) to result. |
| <a id="L111"></a>111 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(observed,&#160;[&#x27;100.0&#x27;])</code> | Runs the test check self.assertEqual(observed, [&#x27;100.0&#x27;]); a failed assertion marks the test as failed. |
| <a id="L112"></a>112 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(result[&#x27;infeed_length_ft&#x27;])</code> | Runs the test check self.assertIsNone(result[&#x27;infeed_length_ft&#x27;]); a failed assertion marks the test as failed. |
| <a id="L113"></a>113 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(result[&#x27;distance_m&#x27;])</code> | Runs the test check self.assertIsNone(result[&#x27;distance_m&#x27;]); a failed assertion marks the test as failed. |
| <a id="L114"></a>114 | <code></code> | Blank separator; no executable instruction. |
| <a id="L115"></a>115 | <code>&#160;&#160;&#160;&#160;def&#160;test_iec_naming_is_fixed(self):</code> | Defines test_iec_naming_is_fixed(self); its body runs when called. |
| <a id="L116"></a>116 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;project_defaults()</code> | Assigns the result of project_defaults() to data. |
| <a id="L117"></a>117 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data[&#x27;naming_profile&#x27;]&#160;=&#160;&#x27;other&#x27;</code> | Assigns &#x27;other&#x27; to data[&#x27;naming_profile&#x27;]. |
| <a id="L118"></a>118 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;Device&#160;naming&#160;must&#160;use&#160;IEC&#x27;,&#160;validate_project_data(data))</code> | Runs the test check self.assertIn(&#x27;Device naming must use IEC&#x27;, validate_project_data(data)); a failed assertion marks the test as failed. |
| <a id="L119"></a>119 | <code></code> | Blank separator; no executable instruction. |
| <a id="L120"></a>120 | <code></code> | Blank separator; no executable instruction. |
| <a id="L121"></a>121 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L122"></a>122 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
