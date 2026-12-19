# tests/test_preferences.py

[Original file](../../../../tests/test_preferences.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for preferences. The test methods below specify the individual success and failure cases.

Source SHA-256: `efad7a85bf22b35f508ccc8074c453cde8e93eacc7e8c5a1cde2e72225defddc`. Size: 2,402 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/preferences.py](../freecad/IntegraCADAlpha/preferences.py.md) — import on line 21; import on line 3; literal reference on line 3.
- [integracad/engineering.py](../integracad/engineering.py.md) — import on line 20; literal reference on line 20.
- [integracad/project.py](../integracad/project.py.md) — import on line 19; literal reference on line 19.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`json`, `pathlib`, `tempfile`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>PreferenceProfileTests</code> | [L5](#L5) | Defines the PreferenceProfileTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>PreferenceProfileTests.test_reads_sourced_circuit_rules_without_inventing_defaults</code> | [L6](#L6) | Regression scenario: reads sourced circuit rules without inventing defaults. Read the assertions for the exact expected result. |
| <code>PreferenceProfileTests.test_rejects_missing_source_and_nonfinite_rule_values</code> | [L12](#L12) | Regression scenario: rejects missing source and nonfinite rule values. Read the assertions for the exact expected result. |
| <code>PreferenceProfileTests.test_selected_rules_populate_real_wire_records_and_schedule</code> | [L18](#L18) | Regression scenario: selected rules populate real wire records and schedule. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;json,tempfile,unittest</code> | Imports json, tempfile, unittest so this scope can use those modules. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>from&#160;freecad.IntegraCADAlpha.preferences&#160;import&#160;read_wire_profile</code> | Imports read_wire_profile from freecad.IntegraCADAlpha.preferences. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>class&#160;PreferenceProfileTests(unittest.TestCase):</code> | Defines the PreferenceProfileTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;def&#160;test_reads_sourced_circuit_rules_without_inventing_defaults(self):</code> | Defines test_reads_sourced_circuit_rules_without_inventing_defaults(self); its body runs when called. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;tempfile.TemporaryDirectory()&#160;as&#160;directory:</code> | Enters the result of tempfile.TemporaryDirectory() as directory; the context manager handles exit, including exceptions. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=Path(directory)/&#x27;rules.json&#x27;</code> | Assigns the result of Path(directory) divided by &#x27;rules.json&#x27; to path. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rule={&#x27;profile&#x27;:&#x27;Reviewed&#160;project&#160;rules&#x27;,&#x27;source&#x27;:&#x27;Project&#160;rule&#160;sheet&#x27;,&#x27;color&#x27;:&#x27;blue&#x27;,&#x27;size&#x27;:18,&#x27;size_unit&#x27;:&#x27;AWG&#x27;}</code> | Assigns a dictionary with keys &#x27;profile&#x27;, &#x27;source&#x27;, &#x27;color&#x27;, &#x27;size&#x27;, &#x27;size_unit&#x27; to rule. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path.write_text(json.dumps({&#x27;circuits&#x27;:{&#x27;control&#x27;:rule}}))</code> | Calls path.write_text with the result of json.dumps(a dictionary with keys &#x27;circuits&#x27;); its implementation determines the effects. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(read_wire_profile(path),{&#x27;circuits&#x27;:{&#x27;control&#x27;:rule}})</code> | Runs the test check self.assertEqual(read_wire_profile(path), {&#x27;circuits&#x27;: {&#x27;control&#x27;: rule}}); a failed assertion marks the test as failed. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;def&#160;test_rejects_missing_source_and_nonfinite_rule_values(self):</code> | Defines test_rejects_missing_source_and_nonfinite_rule_values(self); its body runs when called. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;tempfile.TemporaryDirectory()&#160;as&#160;directory:</code> | Enters the result of tempfile.TemporaryDirectory() as directory; the context manager handles exit, including exceptions. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=Path(directory)/&#x27;rules.json&#x27;</code> | Assigns the result of Path(directory) divided by &#x27;rules.json&#x27; to path. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;content&#160;in&#160;[&#x27;{&quot;circuits&quot;:{&quot;control&quot;:{&quot;profile&quot;:&quot;US&quot;,&quot;color&quot;:&quot;blue&quot;,&quot;size&quot;:18,&quot;size_unit&quot;:&quot;AWG&quot;}}}&#x27;,&#160;&#x27;{&quot;circuits&quot;:{&quot;control&quot;:{&quot;profile&quot;:&quot;US&quot;,&quot;source&quot;:&quot;sheet&quot;,&quot;color&quot;:&quot;blue&quot;,&quot;size&quot;:NaN,&quot;size_unit&quot;:&quot;AWG&quot;}}}&#x27;]:</code> | Loops through a list containing &#x27;{&quot;circuits&quot;:{&quot;control&quot;:{&quot;profile&quot;:&quot;US&quot;,&quot;color&quot;:&quot;blue&quot;,&quot;size&quot;:18,&quot;size_unit&quot;:&quot;AWG&quot;}}}&#x27;, &#x27;{&quot;circuits&quot;:{&quot;control&quot;:{&quot;profile&quot;:&quot;US&quot;,&quot;source&quot;:&quot;sheet&quot;,&quot;color&quot;:&quot;blue&quot;,&quot;size&quot;:NaN,&quot;size_unit&quot;:&quot;AWG&quot;}…, assigning each item to content. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path.write_text(content)</code> | Calls path.write_text with content; its implementation determines the effects. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):read_wire_profile(path)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls read_wire_profile with path; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;test_selected_rules_populate_real_wire_records_and_schedule(self):</code> | Defines test_selected_rules_populate_real_wire_records_and_schedule(self); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;integracad.engineering&#160;import&#160;wire_schedule</code> | Imports wire_schedule from integracad.engineering. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha.preferences&#160;import&#160;populate_wire_profile</code> | Imports populate_wire_profile from freecad.IntegraCADAlpha.preferences. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;tempfile.TemporaryDirectory()&#160;as&#160;directory:</code> | Enters the result of tempfile.TemporaryDirectory() as directory; the context manager handles exit, including exceptions. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ProjectStore(Path(directory)/&#x27;project.sqlite&#x27;)&#160;as&#160;project:</code> | Enters the result of ProjectStore(the result of Path(directory) divided by &#x27;project.sqlite&#x27;) as project; the context manager handles exit, including exceptions. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;a=project.create(&#x27;CI_Terminal&#x27;,&#x27;A&#x27;,{});b=project.create(&#x27;CI_Terminal&#x27;,&#x27;B&#x27;,{})</code> | Assigns the result of project.create(&#x27;CI_Terminal&#x27;, &#x27;A&#x27;, an empty dictionary) to a. Assigns the result of project.create(&#x27;CI_Terminal&#x27;, &#x27;B&#x27;, an empty dictionary) to b. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;wire=project.create(&#x27;CI_Wire&#x27;,&#x27;W1&#x27;,{&#x27;from_id&#x27;:a[&#x27;id&#x27;],&#x27;to_id&#x27;:b[&#x27;id&#x27;],&#x27;circuit_id&#x27;:&#x27;control&#x27;,&#x27;wire_rule&#x27;:{&#x27;profile&#x27;:&#x27;old&#x27;,&#x27;color&#x27;:&#x27;red&#x27;,&#x27;size&#x27;:12,&#x27;size_unit&#x27;:&#x27;AWG&#x27;,&#x27;source&#x27;:&#x27;old&#x27;}})</code> | Assigns the result of project.create(&#x27;CI_Wire&#x27;, &#x27;W1&#x27;, a dictionary with keys &#x27;from_id&#x27;, &#x27;to_id&#x27;, &#x27;circuit_id&#x27;, &#x27;wire_rule&#x27;) to wire. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rule={&#x27;profile&#x27;:&#x27;Reviewed&#160;project&#160;profile&#x27;,&#x27;source&#x27;:&#x27;Project&#160;rule&#160;sheet&#x27;,&#x27;color&#x27;:&#x27;blue&#x27;,&#x27;size&#x27;:18,&#x27;size_unit&#x27;:&#x27;AWG&#x27;}</code> | Assigns a dictionary with keys &#x27;profile&#x27;, &#x27;source&#x27;, &#x27;color&#x27;, &#x27;size&#x27;, &#x27;size_unit&#x27; to rule. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;changed=populate_wire_profile(project,{&#x27;circuits&#x27;:{&#x27;control&#x27;:rule}})</code> | Assigns the result of populate_wire_profile(project, a dictionary with keys &#x27;circuits&#x27;) to changed. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(changed[0][&#x27;id&#x27;],wire[&#x27;id&#x27;])</code> | Runs the test check self.assertEqual(changed[0][&#x27;id&#x27;], wire[&#x27;id&#x27;]); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(wire_schedule(project.list())[&#x27;rows&#x27;][0][&#x27;color&#x27;],&#x27;blue&#x27;)</code> | Runs the test check self.assertEqual(wire_schedule(project.list())[&#x27;rows&#x27;][0][&#x27;color&#x27;], &#x27;blue&#x27;); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(project.get(wire[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;review_status&#x27;],&#x27;needs_review&#x27;)</code> | Runs the test check self.assertEqual(project.get(wire[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;review_status&#x27;], &#x27;needs_review&#x27;); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(populate_wire_profile(project,{&#x27;circuits&#x27;:{&#x27;control&#x27;:rule}}),[])</code> | Runs the test check self.assertEqual(populate_wire_profile(project, {&#x27;circuits&#x27;: {&#x27;control&#x27;: rule}}), []); a failed assertion marks the test as failed. |
