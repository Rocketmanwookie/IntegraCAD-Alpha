# tests/test_repository_guide.py

[Original file](../../../../tests/test_repository_guide.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for repository guide. Protect line coverage, reference accuracy, and reproducible guide output.

Source SHA-256: `13015108fe64fdafbcebd068105f31206b4f063b86589f128a805f47fa662e18`. Size: 3,774 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/__init__.py](../integracad/__init__.py.md) — literal reference on line 66.
- [integracad_server/__init__.py](../integracad_server/__init__.py.md) — literal reference on line 67.
- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — import on line 8.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`ast`, `html`, `pathlib`, `re`, `scripts`, `struct`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>source</code> | [L11](#L11) | Defines source(text); its body runs when called. |
| <code>RepositoryGuideTests</code> | [L16](#L16) | Defines the RepositoryGuideTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>RepositoryGuideTests.test_every_physical_line_has_exact_source_and_a_unique_anchor</code> | [L17](#L17) | Regression scenario: every physical line has exact source and a unique anchor. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_nested_conditions_retain_grouping</code> | [L34](#L34) | Regression scenario: nested conditions retain grouping. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_loop_else_and_try_else_describe_different_triggers</code> | [L38](#L38) | Regression scenario: loop else and try else describe different triggers. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_relative_and_lazy_imports_connect_to_real_sources</code> | [L47](#L47) | Regression scenario: relative and lazy imports connect to real sources. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_source_references_do_not_match_companion_filename_prefixes</code> | [L59](#L59) | Regression scenario: source references do not match companion filename prefixes. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_same_basename_in_different_packages_has_a_distinct_companion</code> | [L65](#L65) | Regression scenario: same basename in different packages has a distinct companion. Read the assertions for the exact expected result. |
| <code>RepositoryGuideTests.test_binary_image_gets_dimensions_without_fake_line_rows</code> | [L71](#L71) | Regression scenario: binary image gets dimensions without fake line rows. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Protect&#160;line&#160;coverage,&#160;reference&#160;accuracy,&#160;and&#160;reproducible&#160;guide&#160;output.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;ast</code> | Imports ast so this scope can use those modules. |
| <a id="L3"></a>3 | <code>import&#160;html</code> | Imports html so this scope can use those modules. |
| <a id="L4"></a>4 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L5"></a>5 | <code>import&#160;re</code> | Imports re so this scope can use those modules. |
| <a id="L6"></a>6 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code>from&#160;scripts&#160;import&#160;explain_repository&#160;as&#160;guide</code> | Imports explain_repository as guide from scripts. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code>def&#160;source(text):</code> | Defines source(text); its body runs when called. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;return&#160;{&#x27;text&#x27;:&#160;text,&#160;&#x27;data&#x27;:&#160;text.encode(),&#160;&#x27;tree&#x27;:&#160;ast.parse(text),</code> | Returns a dictionary with keys &#x27;text&#x27;, &#x27;data&#x27;, &#x27;tree&#x27;, &#x27;sha256&#x27; to the caller and leaves this function. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;sha256&#x27;:&#160;&#x27;fixture-source-hash&#x27;}</code> | Part of the operation begun on line 12. Adds dictionary entry &#x27;sha256&#x27; → &#x27;fixture-source-hash&#x27;. |
| <a id="L14"></a>14 | <code></code> | Blank separator; no executable instruction. |
| <a id="L15"></a>15 | <code></code> | Blank separator; no executable instruction. |
| <a id="L16"></a>16 | <code>class&#160;RepositoryGuideTests(unittest.TestCase):</code> | Defines the RepositoryGuideTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;def&#160;test_every_physical_line_has_exact_source_and_a_unique_anchor(self):</code> | Defines test_every_physical_line_has_exact_source_and_a_unique_anchor(self); its body runs when called. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;(&#x27;def&#160;check(value):\n&#x27;</code> | Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;&quot;&quot;&quot;Keep&#160;the&#160;supplied&#160;value.&quot;&quot;&quot;\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;#&#160;a&#160;&#124;&#160;b&#160;&lt;&#160;c\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;if&#160;value:\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;{&quot;value&quot;:&#160;value,\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;other&quot;:&#160;None}\n&#x27;</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;&#160;&#160;&#160;&#160;return&#160;None\n&#x27;)</code> | Continues the operation begun on line 18: Assigns &#x27;def check(value): &quot;&quot;&quot;Keep the supplied value.&quot;&quot;&quot; # a &#124; b &lt; c if value: return {&quot;value&quot;: value, &quot;other&quot;: None}…&#x27; to text. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;page&#160;=&#160;guide.page_for(Path(&#x27;sample.py&#x27;),&#160;source(text),&#160;{},&#160;{},&#160;set())</code> | Assigns the result of guide.page_for(the result of Path(&#x27;sample.py&#x27;), the result of source(text), an empty dictionary, …) to page. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rows&#160;=&#160;re.findall(r&#x27;^\&#124;&#160;&lt;a&#160;id=&quot;L(\d+)&quot;&gt;&lt;/a&gt;\d+&#160;\&#124;&#160;&lt;code&gt;(.*?)&lt;/code&gt;&#160;\&#124;&#160;(.+)&#160;\&#124;$&#x27;,&#160;page,&#160;re.M)</code> | Assigns the result of re.findall(&#x27;^\\&#124; &lt;a id=&quot;L(\\d+)&quot;&gt;&lt;/a&gt;\\d+ \\&#124; &lt;code&gt;(.*?)&lt;/code&gt; \\&#124; (.+) \\&#124;$&#x27;, page, re.M) to rows. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([int(row[0])&#160;for&#160;row&#160;in&#160;rows],&#160;list(range(1,&#160;9)))</code> | Runs the test check self.assertEqual([int(row[0]) for row in rows], list(range(1, 9))); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;decoded&#160;=&#160;[html.unescape(row[1]).replace(&#x27;\u00a0&#x27;,&#160;&#x27;&#160;&#x27;)&#160;for&#160;row&#160;in&#160;rows]</code> | Assigns values built from the result of html.unescape(row[1]).replace(&#x27;&#x27;, &#x27;&#x27;), for row in rows to decoded. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(decoded,&#160;text.splitlines())</code> | Runs the test check self.assertEqual(decoded, text.splitlines()); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(all(row[2]&#160;for&#160;row&#160;in&#160;rows))</code> | Runs the test check self.assertTrue(all((row[2] for row in rows))); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;dictionary&#160;entry&#x27;,&#160;html.unescape(rows[6][2]))</code> | Runs the test check self.assertIn(&#x27;dictionary entry&#x27;, html.unescape(rows[6][2])); a failed assertion marks the test as failed. |
| <a id="L33"></a>33 | <code></code> | Blank separator; no executable instruction. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;def&#160;test_nested_conditions_retain_grouping(self):</code> | Defines test_nested_conditions_retain_grouping(self); its body runs when called. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;expression&#160;=&#160;ast.parse(&#x27;a&#160;and&#160;(b&#160;or&#160;c)&#x27;,&#160;mode=&#x27;eval&#x27;).body</code> | Assigns ast.parse(&#x27;a and (b or c)&#x27;, mode=&#x27;eval&#x27;).body to expression. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(guide.expr(expression),&#160;&#x27;(a)&#160;and&#160;((b)&#160;or&#160;(c))&#x27;)</code> | Runs the test check self.assertEqual(guide.expr(expression), &#x27;(a) and ((b) or (c))&#x27;); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code></code> | Blank separator; no executable instruction. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;def&#160;test_loop_else_and_try_else_describe_different_triggers(self):</code> | Defines test_loop_else_and_try_else_describe_different_triggers(self); its body runs when called. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;(&#x27;for&#160;item&#160;in&#160;values:\n&#160;&#160;&#160;&#160;consume(item)\nelse:\n&#160;&#160;&#160;&#160;complete()\n&#x27;</code> | Assigns &#x27;for item in values: consume(item) else: complete() try: operation() except ValueError: recover() else: succes…&#x27; to text. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;try:\n&#160;&#160;&#160;&#160;operation()\nexcept&#160;ValueError:\n&#160;&#160;&#160;&#160;recover()\n&#x27;</code> | Continues the operation begun on line 39: Assigns &#x27;for item in values: consume(item) else: complete() try: operation() except ValueError: recover() else: succes…&#x27; to text. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;else:\n&#160;&#160;&#160;&#160;success()\nfinally:\n&#160;&#160;&#160;&#160;cleanup()\n&#x27;)</code> | Continues the operation begun on line 39: Assigns &#x27;for item in values: consume(item) else: complete() try: operation() except ValueError: recover() else: succes…&#x27; to text. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;notes&#160;=&#160;guide.python_notes(text,&#160;ast.parse(text))</code> | Assigns the result of guide.python_notes(text, the result of ast.parse(text)) to notes. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;without&#160;break&#x27;,&#160;notes[2])</code> | Runs the test check self.assertIn(&#x27;without break&#x27;, notes[2]); a failed assertion marks the test as failed. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;protected&#160;block&#160;succeeds&#x27;,&#160;notes[8])</code> | Runs the test check self.assertIn(&#x27;protected block succeeds&#x27;, notes[8]); a failed assertion marks the test as failed. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;whether&#x27;,&#160;notes[10])</code> | Runs the test check self.assertIn(&#x27;whether&#x27;, notes[10]); a failed assertion marks the test as failed. |
| <a id="L46"></a>46 | <code></code> | Blank separator; no executable instruction. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;def&#160;test_relative_and_lazy_imports_connect_to_real_sources(self):</code> | Defines test_relative_and_lazy_imports_connect_to_real_sources(self); its body runs when called. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;sources&#160;=&#160;{</code> | Assigns a dictionary with keys Path(&#x27;pkg/__init__.py&#x27;), Path(&#x27;pkg/editor.py&#x27;), Path(&#x27;pkg/model.py&#x27;), Path(&#x27;pkg/model_helpers.py&#x27;) to sources. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;Path(&#x27;pkg/__init__.py&#x27;):&#160;source(&#x27;&#x27;),</code> | Part of the operation begun on line 48. Adds dictionary entry the result of Path(&#x27;pkg/__init__.py&#x27;) → the result of source(&#x27;&#x27;). |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;Path(&#x27;pkg/editor.py&#x27;):&#160;source(&#x27;def&#160;open_editor():\n&#160;&#160;&#160;&#160;from&#160;.model&#160;import&#160;Record\n&#x27;),</code> | Part of the operation begun on line 48. Adds dictionary entry the result of Path(&#x27;pkg/editor.py&#x27;) → the result of source(&#x27;def open_editor(): from .model import Record&#x27;). |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;Path(&#x27;pkg/model.py&#x27;):&#160;source(&#x27;class&#160;Record:\n&#160;&#160;&#160;&#160;pass\n&#x27;),</code> | Part of the operation begun on line 48. Adds dictionary entry the result of Path(&#x27;pkg/model.py&#x27;) → the result of source(&#x27;class Record: pass&#x27;). |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;Path(&#x27;pkg/model_helpers.py&#x27;):&#160;source(&#x27;&#x27;),</code> | Part of the operation begun on line 48. Adds dictionary entry the result of Path(&#x27;pkg/model_helpers.py&#x27;) → the result of source(&#x27;&#x27;). |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes or continues the expression begun on line 48: Assigns a dictionary with keys Path(&#x27;pkg/__init__.py&#x27;), Path(&#x27;pkg/editor.py&#x27;), Path(&#x27;pkg/model.py&#x27;), Path(&#x27;pkg/model_helpers.py&#x27;) to sources. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;outgoing,&#160;incoming,&#160;_&#160;=&#160;guide.connections(sources)</code> | Assigns the result of guide.connections(sources) to (outgoing, incoming, _). |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(Path(&#x27;pkg/model.py&#x27;),&#160;outgoing[Path(&#x27;pkg/editor.py&#x27;)])</code> | Runs the test check self.assertIn(Path(&#x27;pkg/model.py&#x27;), outgoing[Path(&#x27;pkg/editor.py&#x27;)]); a failed assertion marks the test as failed. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(Path(&#x27;pkg/editor.py&#x27;),&#160;incoming[Path(&#x27;pkg/model.py&#x27;)])</code> | Runs the test check self.assertIn(Path(&#x27;pkg/editor.py&#x27;), incoming[Path(&#x27;pkg/model.py&#x27;)]); a failed assertion marks the test as failed. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(Path(&#x27;pkg/model_helpers.py&#x27;),&#160;outgoing[Path(&#x27;pkg/editor.py&#x27;)])</code> | Runs the test check self.assertNotIn(Path(&#x27;pkg/model_helpers.py&#x27;), outgoing[Path(&#x27;pkg/editor.py&#x27;)]); a failed assertion marks the test as failed. |
| <a id="L58"></a>58 | <code></code> | Blank separator; no executable instruction. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;def&#160;test_source_references_do_not_match_companion_filename_prefixes(self):</code> | Defines test_source_references_do_not_match_companion_filename_prefixes(self); its body runs when called. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;sources&#160;=&#160;{Path(&#x27;model.py&#x27;):&#160;source(&#x27;&#x27;),</code> | Assigns a dictionary with keys Path(&#x27;model.py&#x27;), Path(&#x27;reader.py&#x27;) to sources. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;Path(&#x27;reader.py&#x27;):&#160;source(&#x27;page&#160;=&#160;&quot;model.py.md&quot;\n&#x27;)}</code> | Part of the operation begun on line 60. Adds dictionary entry the result of Path(&#x27;reader.py&#x27;) → the result of source(&#x27;page = &quot;model.py.md&quot;&#x27;). |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;outgoing,&#160;_,&#160;_&#160;=&#160;guide.connections(sources)</code> | Assigns the result of guide.connections(sources) to (outgoing, _, _). |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(Path(&#x27;model.py&#x27;),&#160;outgoing[Path(&#x27;reader.py&#x27;)])</code> | Runs the test check self.assertNotIn(Path(&#x27;model.py&#x27;), outgoing[Path(&#x27;reader.py&#x27;)]); a failed assertion marks the test as failed. |
| <a id="L64"></a>64 | <code></code> | Blank separator; no executable instruction. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;def&#160;test_same_basename_in_different_packages_has_a_distinct_companion(self):</code> | Defines test_same_basename_in_different_packages_has_a_distinct_companion(self); its body runs when called. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;left&#160;=&#160;guide.companion(Path(&#x27;integracad/__init__.py&#x27;))</code> | Assigns the result of guide.companion(the result of Path(&#x27;integracad/__init__.py&#x27;)) to left. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;right&#160;=&#160;guide.companion(Path(&#x27;integracad_server/__init__.py&#x27;))</code> | Assigns the result of guide.companion(the result of Path(&#x27;integracad_server/__init__.py&#x27;)) to right. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotEqual(left,&#160;right)</code> | Runs the test check self.assertNotEqual(left, right); a failed assertion marks the test as failed. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(left.name,&#160;&#x27;__init__.py.md&#x27;)</code> | Runs the test check self.assertEqual(left.name, &#x27;__init__.py.md&#x27;); a failed assertion marks the test as failed. |
| <a id="L70"></a>70 | <code></code> | Blank separator; no executable instruction. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;def&#160;test_binary_image_gets_dimensions_without_fake_line_rows(self):</code> | Defines test_binary_image_gets_dimensions_without_fake_line_rows(self); its body runs when called. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;struct</code> | Imports struct so this scope can use those modules. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data&#160;=&#160;b&#x27;\x89PNG\r\n\x1a\n&#x27;&#160;+&#160;b&#x27;\0&#x27;&#160;*&#160;8&#160;+&#160;struct.pack(&#x27;&gt;II&#x27;,&#160;120,&#160;80)</code> | Assigns b&#x27;\x89PNG\r\n\x1a\n&#x27; plus b&#x27;\x00&#x27; multiplied by 8 plus the result of struct.pack(&#x27;&gt;II&#x27;, 120, 80) to data. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;entry&#160;=&#160;{&#x27;data&#x27;:&#160;data,&#160;&#x27;text&#x27;:&#160;None,&#160;&#x27;tree&#x27;:&#160;None,&#160;&#x27;sha256&#x27;:&#160;&#x27;fixture&#x27;}</code> | Assigns a dictionary with keys &#x27;data&#x27;, &#x27;text&#x27;, &#x27;tree&#x27;, &#x27;sha256&#x27; to entry. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;page&#160;=&#160;guide.page_for(Path(&#x27;image.png&#x27;),&#160;entry,&#160;{},&#160;{},&#160;set())</code> | Assigns the result of guide.page_for(the result of Path(&#x27;image.png&#x27;), entry, an empty dictionary, …) to page. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;120&#160;×&#160;80&#x27;,&#160;page)</code> | Runs the test check self.assertIn(&#x27;120 × 80&#x27;, page); a failed assertion marks the test as failed. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;id=&quot;L1&quot;&#x27;,&#160;page)</code> | Runs the test check self.assertNotIn(&#x27;id=&quot;L1&quot;&#x27;, page); a failed assertion marks the test as failed. |
| <a id="L78"></a>78 | <code></code> | Blank separator; no executable instruction. |
| <a id="L79"></a>79 | <code></code> | Blank separator; no executable instruction. |
| <a id="L80"></a>80 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
