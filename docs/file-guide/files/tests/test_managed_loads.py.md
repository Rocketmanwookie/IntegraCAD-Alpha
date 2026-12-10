# tests/test_managed_loads.py

[Original file](../../../../tests/test_managed_loads.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for managed loads. Stage 3 managed-load contract.

Source SHA-256: `30049a21821b0f975b40f6e2a8f8912ee2d67378adfecb0ca8f1b1abc0ed8b6a`. Size: 2,153 bytes.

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
| <code>ManagedLoadsTests</code> | [L7](#L7) | Defines the ManagedLoadsTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>ManagedLoadsTests.test_power_review_compares_recorded_fla_to_the_entered_infeed_breaker</code> | [L8](#L8) | Regression scenario: power review compares recorded fla to the entered infeed breaker. Read the assertions for the exact expected result. |
| <code>ManagedLoadsTests.test_manual_motor_load_is_ready_with_required_power_facts</code> | [L23](#L23) | Regression scenario: manual motor load is ready with required power facts. Read the assertions for the exact expected result. |
| <code>ManagedLoadsTests.test_datasheet_load_requires_a_selected_file_and_managed_loads_exclude_io</code> | [L31](#L31) | Regression scenario: datasheet load requires a selected file and managed loads exclude io. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Stage&#160;3&#160;managed-load&#160;contract.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>import&#160;integracad.engineering&#160;as&#160;engineering</code> | Imports integracad.engineering as engineering so this scope can use those modules. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code></code> | Blank separator; no executable instruction. |
| <a id="L7"></a>7 | <code>class&#160;ManagedLoadsTests(unittest.TestCase):</code> | Defines the ManagedLoadsTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;def&#160;test_power_review_compares_recorded_fla_to_the_entered_infeed_breaker(self):</code> | Defines test_power_review_compares_recorded_fla_to_the_entered_infeed_breaker(self); its body runs when called. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(hasattr(engineering,&#160;&#x27;infeed_power_review&#x27;))</code> | Runs the test check self.assertTrue(hasattr(engineering, &#x27;infeed_power_review&#x27;)); a failed assertion marks the test as failed. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;project&#160;=&#160;{&#x27;electrical_type&#x27;:&#160;&#x27;AC&#x27;,&#160;&#x27;voltage_v&#x27;:&#160;480,&#160;&#x27;phases&#x27;:&#160;3,</code> | Assigns a dictionary with keys &#x27;electrical_type&#x27;, &#x27;voltage_v&#x27;, &#x27;phases&#x27;, &#x27;upstream_breaker_a&#x27; to project. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;upstream_breaker_a&#x27;:&#160;100}</code> | Part of the operation begun on line 10. Adds dictionary entry &#x27;upstream_breaker_a&#x27; → 100. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records&#160;=&#160;[</code> | Assigns a list containing a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27; to records. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#160;&#x27;m1&#x27;,&#160;&#x27;kind&#x27;:&#160;&#x27;CI_Circuit&#x27;,&#160;&#x27;properties&#x27;:&#160;{&#x27;current_a&#x27;:&#160;42,&#160;&#x27;quantity&#x27;:&#160;1,</code> | Part of the operation begun on line 12. Adds dictionary entry &#x27;id&#x27; → &#x27;m1&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_Circuit&#x27;. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;current_a&#x27;, &#x27;quantity&#x27;, &#x27;voltage_v&#x27;, &#x27;phases&#x27;, &#x27;electrical_type&#x27;, &#x27;source&#x27;. Adds dictionary entry &#x27;current_a&#x27; → 42. Adds dictionary entry &#x27;quantity&#x27; → 1. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;voltage_v&#x27;:&#160;480,&#160;&#x27;phases&#x27;:&#160;3,&#160;&#x27;electrical_type&#x27;:&#160;&#x27;AC&#x27;,&#160;&#x27;source&#x27;:&#160;&#x27;nameplate&#x27;}},</code> | Part of the operation begun on line 12. Adds dictionary entry &#x27;voltage_v&#x27; → 480. Adds dictionary entry &#x27;phases&#x27; → 3. Adds dictionary entry &#x27;electrical_type&#x27; → &#x27;AC&#x27;. Adds dictionary entry &#x27;source&#x27; → &#x27;nameplate&#x27;. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#160;&#x27;m2&#x27;,&#160;&#x27;kind&#x27;:&#160;&#x27;CI_Circuit&#x27;,&#160;&#x27;properties&#x27;:&#160;{&#x27;current_a&#x27;:&#160;18,&#160;&#x27;quantity&#x27;:&#160;1,</code> | Part of the operation begun on line 12. Adds dictionary entry &#x27;id&#x27; → &#x27;m2&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_Circuit&#x27;. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;current_a&#x27;, &#x27;quantity&#x27;, &#x27;voltage_v&#x27;, &#x27;phases&#x27;, &#x27;electrical_type&#x27;, &#x27;source&#x27;. Adds dictionary entry &#x27;current_a&#x27; → 18. Adds dictionary entry &#x27;quantity&#x27; → 1. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;voltage_v&#x27;:&#160;480,&#160;&#x27;phases&#x27;:&#160;3,&#160;&#x27;electrical_type&#x27;:&#160;&#x27;AC&#x27;,&#160;&#x27;source&#x27;:&#160;&#x27;nameplate&#x27;}},</code> | Part of the operation begun on line 12. Adds dictionary entry &#x27;voltage_v&#x27; → 480. Adds dictionary entry &#x27;phases&#x27; → 3. Adds dictionary entry &#x27;electrical_type&#x27; → &#x27;AC&#x27;. Adds dictionary entry &#x27;source&#x27; → &#x27;nameplate&#x27;. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]</code> | Closes or continues the expression begun on line 12: Assigns a list containing a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27; to records. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;report&#160;=&#160;engineering.infeed_power_review(records,&#160;project)</code> | Assigns the result of engineering.infeed_power_review(records, project) to report. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(report[&#x27;recorded_fla_a&#x27;],&#160;60)</code> | Runs the test check self.assertEqual(report[&#x27;recorded_fla_a&#x27;], 60); a failed assertion marks the test as failed. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(report[&#x27;utilization_pct&#x27;],&#160;60)</code> | Runs the test check self.assertEqual(report[&#x27;utilization_pct&#x27;], 60); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(report[&#x27;status&#x27;],&#160;engineering.PROPOSED)</code> | Runs the test check self.assertEqual(report[&#x27;status&#x27;], engineering.PROPOSED); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code></code> | Blank separator; no executable instruction. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;def&#160;test_manual_motor_load_is_ready_with_required_power_facts(self):</code> | Defines test_manual_motor_load_is_ready_with_required_power_facts(self); its body runs when called. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(hasattr(engineering,&#160;&#x27;managed_load_defaults&#x27;))</code> | Runs the test check self.assertTrue(hasattr(engineering, &#x27;managed_load_defaults&#x27;)); a failed assertion marks the test as failed. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(hasattr(engineering,&#160;&#x27;validate_managed_load&#x27;))</code> | Runs the test check self.assertTrue(hasattr(engineering, &#x27;validate_managed_load&#x27;)); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;load&#160;=&#160;engineering.managed_load_defaults()</code> | Assigns the result of engineering.managed_load_defaults() to load. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;load.update(tag=&#x27;M1&#160;Conveyor&#x27;,&#160;load_type=&#x27;motor&#x27;,&#160;drive_method=&#x27;vfd&#x27;,</code> | Calls load.update with tag=&#x27;M1 Conveyor&#x27;; load_type=&#x27;motor&#x27;; drive_method=&#x27;vfd&#x27;; data_source=&#x27;manual&#x27;; voltage_v=480; phases=3; fla=4.2; its implementation determines the effects. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data_source=&#x27;manual&#x27;,&#160;voltage_v=480,&#160;phases=3,&#160;fla=4.2)</code> | Part of the operation begun on line 27. Supplies named argument data_source with &#x27;manual&#x27;. Supplies named argument voltage_v with 480. Supplies named argument phases with 3. Supplies named argument fla with 4.2. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(engineering.validate_managed_load(load)[&#x27;status&#x27;],&#160;&#x27;ready&#x27;)</code> | Runs the test check self.assertEqual(engineering.validate_managed_load(load)[&#x27;status&#x27;], &#x27;ready&#x27;); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code></code> | Blank separator; no executable instruction. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;def&#160;test_datasheet_load_requires_a_selected_file_and_managed_loads_exclude_io(self):</code> | Defines test_datasheet_load_requires_a_selected_file_and_managed_loads_exclude_io(self); its body runs when called. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;load&#160;=&#160;engineering.managed_load_defaults()</code> | Assigns the result of engineering.managed_load_defaults() to load. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;load.update(tag=&#x27;YV1&#x27;,&#160;load_type=&#x27;solenoid&#x27;,&#160;drive_method=&#x27;contactor&#x27;,&#160;data_source=&#x27;datasheet&#x27;)</code> | Calls load.update with tag=&#x27;YV1&#x27;; load_type=&#x27;solenoid&#x27;; drive_method=&#x27;contactor&#x27;; data_source=&#x27;datasheet&#x27;; its implementation determines the effects. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(engineering.validate_managed_load(load)[&#x27;status&#x27;],&#160;&#x27;draft&#x27;)</code> | Runs the test check self.assertEqual(engineering.validate_managed_load(load)[&#x27;status&#x27;], &#x27;draft&#x27;); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(any(&#x27;datasheet&#x27;&#160;in&#160;item.lower()&#160;for&#160;item&#160;in&#160;engineering.validate_managed_load(load)[&#x27;issues&#x27;]))</code> | Runs the test check self.assertTrue(any((&#x27;datasheet&#x27; in item.lower() for item in engineering.validate_managed_load(load)[&#x27;issues&#x27;]))); a failed assertion marks the test as failed. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;io_type&#x27;,&#160;engineering.managed_load_defaults())</code> | Runs the test check self.assertNotIn(&#x27;io_type&#x27;, engineering.managed_load_defaults()); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code></code> | Blank separator; no executable instruction. |
| <a id="L38"></a>38 | <code></code> | Blank separator; no executable instruction. |
| <a id="L39"></a>39 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
