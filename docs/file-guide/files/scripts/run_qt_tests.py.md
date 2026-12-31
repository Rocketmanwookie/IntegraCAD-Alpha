# scripts/run_qt_tests.py

[Original file](../../../../scripts/run_qt_tests.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Run the PySide6-dependent tests inside FreeCAD's Python, where PySide6 exists.

The plain suite skips these tests on a system Python without PySide6. Run from
the repository root:

    QT_QPA_PLATFORM=offscreen freecadcmd -c "exec(open('scripts/run_qt_tests.py').read())"

Exits non-zero on any failure, or if any of these tests is skipped (which
would mean this run proved nothing). Qt runs offscreen, so this is not a
visible-window acceptance run.

Source SHA-256: `d87d71a9dbbc8ec8d1e19e247fafa9bf09dbf1f566bb5cb43dbfd09500caf543`. Size: 1,638 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/__init__.py](../freecad/IntegraCADAlpha/__init__.py.md) — literal reference on line 21.

Incoming imports and literal references from other scanned files:

- [.github/workflows/ci.yml](../.github/workflows/ci.yml.md) — literal reference on line 69.
- [docs/QUICK_START.md](../docs/QUICK_START.md.md) — literal reference on line 38.
- [tests/test_actual_io_workflow.py](../tests/test_actual_io_workflow.py.md) — literal reference on line 21.
- [tests/test_ci_workflow.py](../tests/test_ci_workflow.py.md) — literal reference on line 37.
- [tests/test_project_intake.py](../tests/test_project_intake.py.md) — literal reference on line 90.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`freecad`, `os`, `pathlib`, `sys`, `unittest`.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Run&#160;the&#160;PySide6-dependent&#160;tests&#160;inside&#160;FreeCAD&#x27;s&#160;Python,&#160;where&#160;PySide6&#160;exists.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L3"></a>3 | <code>The&#160;plain&#160;suite&#160;skips&#160;these&#160;tests&#160;on&#160;a&#160;system&#160;Python&#160;without&#160;PySide6.&#160;Run&#160;from</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L4"></a>4 | <code>the&#160;repository&#160;root:</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L5"></a>5 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;QT_QPA_PLATFORM=offscreen&#160;freecadcmd&#160;-c&#160;&quot;exec(open(&#x27;scripts/run_qt_tests.py&#x27;).read())&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L7"></a>7 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L8"></a>8 | <code>Exits&#160;non-zero&#160;on&#160;any&#160;failure,&#160;or&#160;if&#160;any&#160;of&#160;these&#160;tests&#160;is&#160;skipped&#160;(which</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L9"></a>9 | <code>would&#160;mean&#160;this&#160;run&#160;proved&#160;nothing).&#160;Qt&#160;runs&#160;offscreen,&#160;so&#160;this&#160;is&#160;not&#160;a</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L10"></a>10 | <code>visible-window&#160;acceptance&#160;run.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L11"></a>11 | <code>&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L12"></a>12 | <code>import&#160;os</code> | Imports os so this scope can use those modules. |
| <a id="L13"></a>13 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L14"></a>14 | <code>import&#160;sys</code> | Imports sys so this scope can use those modules. |
| <a id="L15"></a>15 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L16"></a>16 | <code></code> | Blank separator; no executable instruction. |
| <a id="L17"></a>17 | <code>ROOT&#160;=&#160;Path(os.getcwd())</code> | Assigns the result of Path(the result of os.getcwd()) to ROOT. |
| <a id="L18"></a>18 | <code>if&#160;not&#160;(ROOT&#160;/&#160;&#x27;tests&#x27;).is_dir()&#160;or&#160;not&#160;(ROOT&#160;/&#160;&#x27;freecad/IntegraCADAlpha&#x27;).is_dir():</code> | Checks whether (not (the result of (ROOT / &#x27;tests&#x27;).is_dir())) or (not (the result of (ROOT / &#x27;freecad/IntegraCADAlpha&#x27;).is_dir())); runs this branch only when true. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;sys.exit(&#x27;Run&#160;from&#160;the&#160;IntegraCAD-Alpha&#160;repository&#160;root.&#x27;)</code> | Calls sys.exit with &#x27;Run from the IntegraCAD-Alpha repository root.&#x27;; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>sys.path.insert(0,&#160;str(ROOT))</code> | Calls sys.path.insert with 0; the text form of ROOT; its implementation determines the effects. |
| <a id="L21"></a>21 | <code>import&#160;freecad&#160;&#160;#&#160;FreeCAD&#x27;s&#160;own&#160;package;&#160;extend&#160;it&#160;so&#160;freecad.IntegraCADAlpha&#160;resolves.</code> | Imports freecad so this scope can use those modules. The trailing # comment is explanatory text. |
| <a id="L22"></a>22 | <code>if&#160;str(ROOT&#160;/&#160;&#x27;freecad&#x27;)&#160;not&#160;in&#160;freecad.__path__:</code> | Checks whether the text form of ROOT divided by &#x27;freecad&#x27; is not in freecad.__path__; runs this branch only when true. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;freecad.__path__.append(str(ROOT&#160;/&#160;&#x27;freecad&#x27;))</code> | Calls freecad.__path__.append with the text form of ROOT divided by &#x27;freecad&#x27;; its implementation determines the effects. |
| <a id="L24"></a>24 | <code></code> | Blank separator; no executable instruction. |
| <a id="L25"></a>25 | <code>modules&#160;=&#160;sorted(path.stem&#160;for&#160;path&#160;in&#160;(ROOT&#160;/&#160;&#x27;tests&#x27;).glob(&#x27;test_*.py&#x27;)</code> | Assigns a sorted copy of values built from path.stem, for path in the result of (ROOT / &#x27;tests&#x27;).glob(&#x27;test_*.py&#x27;) when &#x27;PySide6&#x27; is in the result of path.read_text(encoding=&#x27;utf-8&#x27;) to modules. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;&#x27;PySide6&#x27;&#160;in&#160;path.read_text(encoding=&#x27;utf-8&#x27;))</code> | Part of the operation begun on line 25. Supplies named argument encoding with &#x27;utf-8&#x27;. |
| <a id="L27"></a>27 | <code>suite&#160;=&#160;unittest.defaultTestLoader.loadTestsFromNames([f&#x27;tests.{name}&#x27;&#160;for&#160;name&#160;in&#160;modules])</code> | Assigns the result of unittest.defaultTestLoader.loadTestsFromNames(values built from formatted text f&#x27;tests.{name}&#x27;, for name in modules) to suite. |
| <a id="L28"></a>28 | <code>result&#160;=&#160;unittest.TextTestRunner(verbosity=1,&#160;stream=sys.stdout).run(suite)</code> | Assigns the result of unittest.TextTestRunner(verbosity=1, stream=sys.stdout).run(suite) to result. |
| <a id="L29"></a>29 | <code>qt_skips&#160;=&#160;[f&#x27;{test}:&#160;{reason}&#x27;&#160;for&#160;test,&#160;reason&#160;in&#160;result.skipped]</code> | Assigns values built from formatted text f&#x27;{test}: {reason}&#x27;, for (test, reason) in result.skipped to qt_skips. |
| <a id="L30"></a>30 | <code>print(f&#x27;Qt&#160;test&#160;modules:&#160;{&quot;,&#160;&quot;.join(modules)}&#x27;)</code> | Calls print with formatted text f&quot;Qt test modules: {&#x27;, &#x27;.join(modules)}&quot;; its implementation determines the effects. |
| <a id="L31"></a>31 | <code>print(f&#x27;RESULT&#160;run={result.testsRun}&#160;failures={len(result.failures)}&#160;&#x27;</code> | Calls print with formatted text f&#x27;RESULT run={result.testsRun} failures={len(result.failures)} errors={len(result.errors)} skipped={len(result.skipped)}&#x27;; its implementation determines the effects. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;f&#x27;errors={len(result.errors)}&#160;skipped={len(result.skipped)}&#x27;)</code> | Continues the operation begun on line 31: Calls print with formatted text f&#x27;RESULT run={result.testsRun} failures={len(result.failures)} errors={len(result.errors)} skipped={len(result.skipped)}&#x27;; its implementation determines the effects. |
| <a id="L33"></a>33 | <code>if&#160;qt_skips:</code> | Checks whether qt_skips; runs this branch only when true. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;print(&#x27;FAIL:&#160;Qt&#160;tests&#160;were&#160;skipped:&#x27;,&#160;*qt_skips,&#160;sep=&#x27;\n&#160;&#160;&#x27;)</code> | Calls print with &#x27;FAIL: Qt tests were skipped:&#x27;; *qt_skips; sep=&#x27;&#x27;; its implementation determines the effects. |
| <a id="L35"></a>35 | <code>sys.stdout.flush()</code> | Calls sys.stdout.flush without arguments; its implementation determines the effects. |
| <a id="L36"></a>36 | <code>sys.exit(0&#160;if&#160;result.wasSuccessful()&#160;and&#160;not&#160;qt_skips&#160;else&#160;1)</code> | Calls sys.exit with 0 if (the result of result.wasSuccessful()) and (not (qt_skips)); otherwise 1; its implementation determines the effects. |
