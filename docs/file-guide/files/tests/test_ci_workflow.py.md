# tests/test_ci_workflow.py

[Original file](../../../../tests/test_ci_workflow.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for ci workflow. Verify the GitHub Actions CI workflow covers required Python, docs, and FreeCAD Qt/QC gates.

Source SHA-256: `c9df7d7d9ac4ecc75a2f01b4c99251f1673a07a67df4b1d08c8a3f8ff5edcfb4`. Size: 1,910 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 25.
- [scripts/run_qt_tests.py](../scripts/run_qt_tests.py.md) — literal reference on line 37.
- [tests/test_retired_modules.py](test_retired_modules.py.md) — literal reference on line 26.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`pathlib`, `re`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>CiWorkflowTests</code> | [L10](#L10) | Defines the CiWorkflowTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>CiWorkflowTests.test_ci_workflow_exists_and_triggers_on_main_and_pull_request</code> | [L11](#L11) | Regression scenario: ci workflow exists and triggers on main and pull request. Read the assertions for the exact expected result. |
| <code>CiWorkflowTests.test_unit_and_docs_job_covers_python_matrix_and_required_checks</code> | [L18](#L18) | Regression scenario: unit and docs job covers python matrix and required checks. Read the assertions for the exact expected result. |
| <code>CiWorkflowTests.test_freecad_qt_qc_job_caches_appimage_and_runs_qt_tests_offscreen</code> | [L28](#L28) | Regression scenario: freecad qt qc job caches appimage and runs qt tests offscreen. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Verify&#160;the&#160;GitHub&#160;Actions&#160;CI&#160;workflow&#160;covers&#160;required&#160;Python,&#160;docs,&#160;and&#160;FreeCAD&#160;Qt/QC&#160;gates.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>import&#160;re</code> | Imports re so this scope can use those modules. |
| <a id="L4"></a>4 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to ROOT. |
| <a id="L7"></a>7 | <code>WORKFLOW&#160;=&#160;ROOT&#160;/&#160;&#x27;.github&#x27;&#160;/&#160;&#x27;workflows&#x27;&#160;/&#160;&#x27;ci.yml&#x27;</code> | Assigns ROOT divided by &#x27;.github&#x27; divided by &#x27;workflows&#x27; divided by &#x27;ci.yml&#x27; to WORKFLOW. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code>class&#160;CiWorkflowTests(unittest.TestCase):</code> | Defines the CiWorkflowTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;def&#160;test_ci_workflow_exists_and_triggers_on_main_and_pull_request(self):</code> | Defines test_ci_workflow_exists_and_triggers_on_main_and_pull_request(self); its body runs when called. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(WORKFLOW.is_file(),&#160;f&#x27;Missing&#160;CI&#160;workflow:&#160;{WORKFLOW}&#x27;)</code> | Runs the test check self.assertTrue(WORKFLOW.is_file(), f&#x27;Missing CI workflow: {WORKFLOW}&#x27;); a failed assertion marks the test as failed. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;)</code> | Assigns the result of WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;) to text. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;(?m)^\s*push:\s*$&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;(?m)^\\s*push:\\s*$&#x27;); a failed assertion marks the test as failed. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;branches:\s*\[[^\]]*\bmain\b&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;branches:\\s*\\[[^\\]]*\\bmain\\b&#x27;); a failed assertion marks the test as failed. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;(?m)^\s*pull_request:\s*$&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;(?m)^\\s*pull_request:\\s*$&#x27;); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code></code> | Blank separator; no executable instruction. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;test_unit_and_docs_job_covers_python_matrix_and_required_checks(self):</code> | Defines test_unit_and_docs_job_covers_python_matrix_and_required_checks(self); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;)</code> | Assigns the result of WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;) to text. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;(?m)^\s*unit-and-docs:\s*$&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;(?m)^\\s*unit-and-docs:\\s*$&#x27;); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;python-version:\s*\[\s*[&quot;\&#x27;]3\.10[&quot;\&#x27;]\s*,\s*[&quot;\&#x27;]3\.12[&quot;\&#x27;]\s*\]&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;python-version:\\s*\\[\\s*[&quot;\\\&#x27;]3\\.10[&quot;\\\&#x27;]\\s*,\\s*[&quot;\\\&#x27;]3\\.12[&quot;\\\&#x27;]\\s*\\]&#x27;); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;PYTHONDONTWRITEBYTECODE&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;PYTHONDONTWRITEBYTECODE&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;-W&#160;error::ResourceWarning&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;-W error::ResourceWarning&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;unittest&#160;discover&#160;-s&#160;tests&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;unittest discover -s tests&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;scripts/explain_repository.py&#160;--check&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;scripts/explain_repository.py --check&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;tests.test_retired_modules&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;tests.test_retired_modules&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L27"></a>27 | <code></code> | Blank separator; no executable instruction. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;def&#160;test_freecad_qt_qc_job_caches_appimage_and_runs_qt_tests_offscreen(self):</code> | Defines test_freecad_qt_qc_job_caches_appimage_and_runs_qt_tests_offscreen(self); its body runs when called. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;)</code> | Assigns the result of WORKFLOW.read_text(encoding=&#x27;utf-8&#x27;) to text. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertRegex(text,&#160;r&#x27;(?m)^\s*freecad-qt-qc:\s*$&#x27;)</code> | Runs the test check self.assertRegex(text, &#x27;(?m)^\\s*freecad-qt-qc:\\s*$&#x27;); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;ubuntu-latest&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;ubuntu-latest&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;actions/cache@&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;actions/cache@&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;FreeCAD_1.1.4-Linux-x86_64-py311.AppImage&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;FreeCAD_1.1.4-Linux-x86_64-py311.AppImage&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;xvfb-run&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;xvfb-run&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;QT_QPA_PLATFORM&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;QT_QPA_PLATFORM&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;offscreen&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;offscreen&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;scripts/run_qt_tests.py&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;scripts/run_qt_tests.py&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;--console&#160;-c&#x27;,&#160;text)</code> | Runs the test check self.assertNotIn(&#x27;--console -c&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L39"></a>39 | <code></code> | Blank separator; no executable instruction. |
| <a id="L40"></a>40 | <code></code> | Blank separator; no executable instruction. |
| <a id="L41"></a>41 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
