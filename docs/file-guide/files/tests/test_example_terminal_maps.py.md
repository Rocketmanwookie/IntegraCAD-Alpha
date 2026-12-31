# tests/test_example_terminal_maps.py

[Original file](../../../../tests/test_example_terminal_maps.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for example terminal maps. Checks for the example terminal maps built from Siemens EPLAN connection points.

Source SHA-256: `9cc0bb6d19150176b97bbc458ab6617e0c8fbfe8162101861c4787b56382467a`. Size: 2,341 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`json`, `pathlib`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>ExampleTerminalMapTests</code> | [L17](#L17) | Defines the ExampleTerminalMapTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>ExampleTerminalMapTests.load</code> | [L18](#L18) | Defines load(self, article); its body runs when called. |
| <code>ExampleTerminalMapTests.test_every_example_article_has_a_map_with_the_expected_terminal_count</code> | [L24](#L24) | Regression scenario: every example article has a map with the expected terminal count. Read the assertions for the exact expected result. |
| <code>ExampleTerminalMapTests.test_positions_are_millimetre_triples_and_directions_are_present</code> | [L31](#L31) | Regression scenario: positions are millimetre triples and directions are present. Read the assertions for the exact expected result. |
| <code>ExampleTerminalMapTests.test_labels_are_unique_per_article</code> | [L40](#L40) | Regression scenario: labels are unique per article. Read the assertions for the exact expected result. |
| <code>ExampleTerminalMapTests.test_unwired_terminals_default_to_terminating_cap_and_each_map_cites_its_file</code> | [L45](#L45) | Regression scenario: unwired terminals default to terminating cap and each map cites its file. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Checks&#160;for&#160;the&#160;example&#160;terminal&#160;maps&#160;built&#160;from&#160;Siemens&#160;EPLAN&#160;connection&#160;points.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L3"></a>3 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L4"></a>4 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to ROOT. |
| <a id="L7"></a>7 | <code>MAPS&#160;=&#160;ROOT&#160;/&#160;&#x27;docs/cad/terminal-maps&#x27;</code> | Assigns ROOT divided by &#x27;docs/cad/terminal-maps&#x27; to MAPS. |
| <a id="L8"></a>8 | <code>EXPECTED&#160;=&#160;{</code> | Assigns a dictionary with keys &#x27;6ES7214-1AH50-0XB0&#x27;, &#x27;6ES7221-1BH50-0XB0&#x27;, &#x27;6ES7222-5BH50-0XB0&#x27;, &#x27;6ES7231-4HF50-0XB0&#x27;, &#x27;6ES7232-4HF50-0XB0&#x27; to EXPECTED. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#x27;6ES7214-1AH50-0XB0&#x27;:&#160;33,</code> | Part of the operation begun on line 8. Adds dictionary entry &#x27;6ES7214-1AH50-0XB0&#x27; → 33. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#x27;6ES7221-1BH50-0XB0&#x27;:&#160;20,</code> | Part of the operation begun on line 8. Adds dictionary entry &#x27;6ES7221-1BH50-0XB0&#x27; → 20. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#x27;6ES7222-5BH50-0XB0&#x27;:&#160;20,</code> | Part of the operation begun on line 8. Adds dictionary entry &#x27;6ES7222-5BH50-0XB0&#x27; → 20. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#x27;6ES7231-4HF50-0XB0&#x27;:&#160;20,</code> | Part of the operation begun on line 8. Adds dictionary entry &#x27;6ES7231-4HF50-0XB0&#x27; → 20. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#x27;6ES7232-4HF50-0XB0&#x27;:&#160;20,</code> | Part of the operation begun on line 8. Adds dictionary entry &#x27;6ES7232-4HF50-0XB0&#x27; → 20. |
| <a id="L14"></a>14 | <code>}</code> | Closes or continues the expression begun on line 8: Assigns a dictionary with keys &#x27;6ES7214-1AH50-0XB0&#x27;, &#x27;6ES7221-1BH50-0XB0&#x27;, &#x27;6ES7222-5BH50-0XB0&#x27;, &#x27;6ES7231-4HF50-0XB0&#x27;, &#x27;6ES7232-4HF50-0XB0&#x27; to EXPECTED. |
| <a id="L15"></a>15 | <code></code> | Blank separator; no executable instruction. |
| <a id="L16"></a>16 | <code></code> | Blank separator; no executable instruction. |
| <a id="L17"></a>17 | <code>class&#160;ExampleTerminalMapTests(unittest.TestCase):</code> | Defines the ExampleTerminalMapTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;load(self,&#160;article):</code> | Defines load(self, article); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;(MAPS&#160;/&#160;f&#x27;{article}.json&#x27;).read_text(encoding=&#x27;utf-8&#x27;)</code> | Assigns the result of (MAPS / f&#x27;{article}.json&#x27;).read_text(encoding=&#x27;utf-8&#x27;) to text. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;text.startswith(&#x27;version&#160;https://git-lfs.github.com/spec/v1&#x27;):</code> | Checks whether the result of text.startswith(&#x27;version https://git-lfs.github.com/spec/v1&#x27;); runs this branch only when true. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.fail(f&quot;{article}.json&#160;is&#160;an&#160;unpulled&#160;Git&#160;LFS&#160;pointer;&#160;install&#160;git-lfs&#160;and&#160;run&#160;&#x27;git&#160;lfs&#160;pull&#x27;&quot;)</code> | Calls self.fail with formatted text f&quot;{article}.json is an unpulled Git LFS pointer; install git-lfs and run &#x27;git lfs pull&#x27;&quot;; its implementation determines the effects. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;json.loads(text)</code> | Returns the result of json.loads(text) to the caller and leaves this function. |
| <a id="L23"></a>23 | <code></code> | Blank separator; no executable instruction. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;def&#160;test_every_example_article_has_a_map_with_the_expected_terminal_count(self):</code> | Defines test_every_example_article_has_a_map_with_the_expected_terminal_count(self); its body runs when called. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;article,&#160;count&#160;in&#160;EXPECTED.items():</code> | Loops through the result of EXPECTED.items(), assigning each item to (article, count). |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.subTest(article=article):</code> | Enters the result of self.subTest(article=article); the context manager handles exit, including exceptions. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;doc&#160;=&#160;self.load(article)</code> | Assigns the result of self.load(article) to doc. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(doc[&#x27;article_number&#x27;],&#160;article)</code> | Runs the test check self.assertEqual(doc[&#x27;article_number&#x27;], article); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(doc[&#x27;terminals&#x27;]),&#160;count)</code> | Runs the test check self.assertEqual(len(doc[&#x27;terminals&#x27;]), count); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code></code> | Blank separator; no executable instruction. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;def&#160;test_positions_are_millimetre_triples_and_directions_are_present(self):</code> | Defines test_positions_are_millimetre_triples_and_directions_are_present(self); its body runs when called. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;article&#160;in&#160;EXPECTED:</code> | Loops through EXPECTED, assigning each item to article. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;doc&#160;=&#160;self.load(article)</code> | Assigns the result of self.load(article) to doc. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(doc[&#x27;units&#x27;],&#160;&#x27;mm&#x27;)</code> | Runs the test check self.assertEqual(doc[&#x27;units&#x27;], &#x27;mm&#x27;); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;t&#160;in&#160;doc[&#x27;terminals&#x27;]:</code> | Loops through doc[&#x27;terminals&#x27;], assigning each item to t. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.subTest(article=article,&#160;label=t[&#x27;label&#x27;]):</code> | Enters the result of self.subTest(article=article, label=t[&#x27;label&#x27;]); the context manager handles exit, including exceptions. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(t[&#x27;position&#x27;]),&#160;3)</code> | Runs the test check self.assertEqual(len(t[&#x27;position&#x27;]), 3); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(t[&#x27;direction&#x27;]),&#160;3)</code> | Runs the test check self.assertEqual(len(t[&#x27;direction&#x27;]), 3); a failed assertion marks the test as failed. |
| <a id="L39"></a>39 | <code></code> | Blank separator; no executable instruction. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;def&#160;test_labels_are_unique_per_article(self):</code> | Defines test_labels_are_unique_per_article(self); its body runs when called. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;article&#160;in&#160;EXPECTED:</code> | Loops through EXPECTED, assigning each item to article. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;labels&#160;=&#160;[t[&#x27;label&#x27;]&#160;for&#160;t&#160;in&#160;self.load(article)[&#x27;terminals&#x27;]]</code> | Assigns values built from t[&#x27;label&#x27;], for t in the result of self.load(article)[&#x27;terminals&#x27;] to labels. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(labels),&#160;len(set(labels)),&#160;article)</code> | Runs the test check self.assertEqual(len(labels), len(set(labels)), article); a failed assertion marks the test as failed. |
| <a id="L44"></a>44 | <code></code> | Blank separator; no executable instruction. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;def&#160;test_unwired_terminals_default_to_terminating_cap_and_each_map_cites_its_file(self):</code> | Defines test_unwired_terminals_default_to_terminating_cap_and_each_map_cites_its_file(self); its body runs when called. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;article&#160;in&#160;EXPECTED:</code> | Loops through EXPECTED, assigning each item to article. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;doc&#160;=&#160;self.load(article)</code> | Assigns the result of self.load(article) to doc. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(doc[&#x27;review_status&#x27;],&#160;&#x27;needs_review&#x27;)</code> | Runs the test check self.assertEqual(doc[&#x27;review_status&#x27;], &#x27;needs_review&#x27;); a failed assertion marks the test as failed. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(doc[&#x27;source&#x27;][&#x27;cad_file&#x27;].startswith(&#x27;docs/cad/&#x27;))</code> | Runs the test check self.assertTrue(doc[&#x27;source&#x27;][&#x27;cad_file&#x27;].startswith(&#x27;docs/cad/&#x27;)); a failed assertion marks the test as failed. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;t&#160;in&#160;doc[&#x27;terminals&#x27;]:</code> | Loops through doc[&#x27;terminals&#x27;], assigning each item to t. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.subTest(article=article,&#160;label=t[&#x27;label&#x27;]):</code> | Enters the result of self.subTest(article=article, label=t[&#x27;label&#x27;]); the context manager handles exit, including exceptions. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(t[&#x27;wire&#x27;])</code> | Runs the test check self.assertIsNone(t[&#x27;wire&#x27;]); a failed assertion marks the test as failed. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(t[&#x27;terminating_cap&#x27;])</code> | Runs the test check self.assertTrue(t[&#x27;terminating_cap&#x27;]); a failed assertion marks the test as failed. |
| <a id="L54"></a>54 | <code></code> | Blank separator; no executable instruction. |
| <a id="L55"></a>55 | <code></code> | Blank separator; no executable instruction. |
| <a id="L56"></a>56 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
