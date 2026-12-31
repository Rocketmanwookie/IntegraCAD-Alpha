# tests/test_retired_modules.py

[Original file](../../../../tests/test_retired_modules.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for retired modules. Retired modules must not return through a stale import or copy-paste.

Source SHA-256: `1cc5c2787ea6b94bb4179f77c09697bef47d42a77683665493d00282ea1e48e8`. Size: 1,633 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/__init__.py](../integracad/__init__.py.md) — literal reference on line 9.
- [integracad_server/__init__.py](../integracad_server/__init__.py.md) — literal reference on line 9.
- [package.xml](../package.xml.md) — literal reference on line 11.
- [pyproject.toml](../pyproject.toml.md) — literal reference on line 11.
- [workflow.toml](../workflow.toml.md) — literal reference on line 11.

Incoming imports and literal references from other scanned files:

- [.github/workflows/ci.yml](../.github/workflows/ci.yml.md) — literal reference on line 36.
- [docs/FILE_CLEANUP_AUDIT.md](../docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 11.
- [scripts/hooks/pre-commit](../scripts/hooks/pre-commit.md) — literal reference on line 14.
- [tests/test_ci_workflow.py](test_ci_workflow.py.md) — literal reference on line 26.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`pathlib`, `subprocess`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>source_files</code> | [L14](#L14) | Git-visible sources and packaging manifests; docs are historical. |
| <code>RetiredModuleTests</code> | [L26](#L26) | Defines the RetiredModuleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>RetiredModuleTests.test_no_source_imports_or_names_a_retired_module</code> | [L27](#L27) | Regression scenario: no source imports or names a retired module. Read the assertions for the exact expected result. |
| <code>RetiredModuleTests.test_retired_module_files_are_gone</code> | [L33](#L33) | Regression scenario: retired module files are gone. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Retired&#160;modules&#160;must&#160;not&#160;return&#160;through&#160;a&#160;stale&#160;import&#160;or&#160;copy-paste.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>import&#160;subprocess</code> | Imports subprocess so this scope can use those modules. |
| <a id="L4"></a>4 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to ROOT. |
| <a id="L7"></a>7 | <code>#&#160;Built&#160;from&#160;parts&#160;so&#160;this&#160;guard&#160;does&#160;not&#160;name&#160;the&#160;module&#160;it&#160;forbids.</code> | Comment for the reader; Python does not execute it. |
| <a id="L8"></a>8 | <code>RETIRED&#160;=&#160;[&#x27;signal_intake&#x27;&#160;+&#160;&#x27;_dialog&#x27;]</code> | Assigns a list containing &#x27;signal_intake&#x27; plus &#x27;_dialog&#x27; to RETIRED. |
| <a id="L9"></a>9 | <code>SOURCE_ROOTS&#160;=&#160;(&#x27;freecad&#x27;,&#160;&#x27;integracad&#x27;,&#160;&#x27;integracad_server&#x27;,&#160;&#x27;scripts&#x27;,&#160;&#x27;tests&#x27;)</code> | Assigns a tuple containing &#x27;freecad&#x27;, &#x27;integracad&#x27;, &#x27;integracad_server&#x27;, &#x27;scripts&#x27;, &#x27;tests&#x27; to SOURCE_ROOTS. |
| <a id="L10"></a>10 | <code>SOURCE_SUFFIXES&#160;=&#160;{&#x27;.py&#x27;,&#160;&#x27;.FCMacro&#x27;}</code> | Assigns a set containing &#x27;.py&#x27;, &#x27;.FCMacro&#x27; to SOURCE_SUFFIXES. |
| <a id="L11"></a>11 | <code>PACKAGING_FILES&#160;=&#160;{&#x27;package.xml&#x27;,&#160;&#x27;pyproject.toml&#x27;,&#160;&#x27;workflow.toml&#x27;}</code> | Assigns a set containing &#x27;package.xml&#x27;, &#x27;pyproject.toml&#x27;, &#x27;workflow.toml&#x27; to PACKAGING_FILES. |
| <a id="L12"></a>12 | <code></code> | Blank separator; no executable instruction. |
| <a id="L13"></a>13 | <code></code> | Blank separator; no executable instruction. |
| <a id="L14"></a>14 | <code>def&#160;source_files():</code> | Defines source_files(); its body runs when called. Purpose: Git-visible sources and packaging manifests; docs are historical. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Git-visible&#160;sources&#160;and&#160;packaging&#160;manifests;&#160;docs&#160;are&#160;historical.&quot;&quot;&quot;</code> | Documentation string: describes source_files; it supplies documentation rather than performing the described action. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;raw&#160;=&#160;subprocess.check_output(</code> | Assigns the result of subprocess.check_output([&#x27;git&#x27;, &#x27;ls-files&#x27;, &#x27;--cached&#x27;, &#x27;--others&#x27;, &#x27;--exclude-standard&#x27;, &#x27;-z&#x27;], cwd=ROOT).decode() to raw. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;[&#x27;git&#x27;,&#160;&#x27;ls-files&#x27;,&#160;&#x27;--cached&#x27;,&#160;&#x27;--others&#x27;,&#160;&#x27;--exclude-standard&#x27;,&#160;&#x27;-z&#x27;],&#160;cwd=ROOT</code> | Part of the operation begun on line 16. Supplies named argument cwd with ROOT. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;).decode()</code> | Closes or continues the expression begun on line 16: Assigns the result of subprocess.check_output([&#x27;git&#x27;, &#x27;ls-files&#x27;, &#x27;--cached&#x27;, &#x27;--others&#x27;, &#x27;--exclude-standard&#x27;, &#x27;-z&#x27;], cwd=ROOT).decode() to raw. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;filter(None,&#160;raw.split(&#x27;\0&#x27;)):</code> | Loops through the result of filter(None (no supplied value), the result of raw.split(&#x27;\x00&#x27;)), assigning each item to name. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path&#160;=&#160;Path(name)</code> | Assigns the result of Path(name) to path. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;in_source&#160;=&#160;path.parts[0]&#160;in&#160;SOURCE_ROOTS&#160;and&#160;path.suffix&#160;in&#160;SOURCE_SUFFIXES</code> | Assigns (path.parts[0] is in SOURCE_ROOTS) and (path.suffix is in SOURCE_SUFFIXES) to in_source. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;(in_source&#160;or&#160;str(path)&#160;in&#160;PACKAGING_FILES)&#160;and&#160;(ROOT&#160;/&#160;path).is_file():</code> | Checks whether ((in_source) or (the text form of path is in PACKAGING_FILES)) and (the result of (ROOT / path).is_file()); runs this branch only when true. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;yield&#160;path</code> | Yields path to the caller; execution can resume here later. |
| <a id="L24"></a>24 | <code></code> | Blank separator; no executable instruction. |
| <a id="L25"></a>25 | <code></code> | Blank separator; no executable instruction. |
| <a id="L26"></a>26 | <code>class&#160;RetiredModuleTests(unittest.TestCase):</code> | Defines the RetiredModuleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;def&#160;test_no_source_imports_or_names_a_retired_module(self):</code> | Defines test_no_source_imports_or_names_a_retired_module(self); its body runs when called. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;offenders&#160;=&#160;[f&#x27;{path}:&#160;{name}&#x27;&#160;for&#160;path&#160;in&#160;source_files()</code> | Assigns values built from formatted text f&#x27;{path}: {name}&#x27;, for path in the result of source_files(); for name in RETIRED when name is in the result of (ROOT / path).read_text(encoding=&#x27;utf-8&#x27;, errors=&#x27;replace&#x27;) to offenders. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;RETIRED</code> | Continues the operation begun on line 28: Assigns values built from formatted text f&#x27;{path}: {name}&#x27;, for path in the result of source_files(); for name in RETIRED when name is in the result of (ROOT / path).read_text(encoding=&#x27;utf-8&#x27;, errors=&#x27;replace&#x27;) to offenders. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name&#160;in&#160;(ROOT&#160;/&#160;path).read_text(encoding=&#x27;utf-8&#x27;,&#160;errors=&#x27;replace&#x27;)]</code> | Part of the operation begun on line 28. Supplies named argument encoding with &#x27;utf-8&#x27;. Supplies named argument errors with &#x27;replace&#x27;. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(offenders,&#160;[],&#160;&#x27;Retired&#160;modules&#160;are&#160;still&#160;referenced&#x27;)</code> | Runs the test check self.assertEqual(offenders, [], &#x27;Retired modules are still referenced&#x27;); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code></code> | Blank separator; no executable instruction. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;def&#160;test_retired_module_files_are_gone(self):</code> | Defines test_retired_module_files_are_gone(self); its body runs when called. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;present&#160;=&#160;[str(path)&#160;for&#160;path&#160;in&#160;source_files()&#160;if&#160;path.stem&#160;in&#160;RETIRED]</code> | Assigns values built from the text form of path, for path in the result of source_files() when path.stem is in RETIRED to present. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(present,&#160;[],&#160;&#x27;Retired&#160;module&#160;files&#160;are&#160;still&#160;present&#x27;)</code> | Runs the test check self.assertEqual(present, [], &#x27;Retired module files are still present&#x27;); a failed assertion marks the test as failed. |
| <a id="L36"></a>36 | <code></code> | Blank separator; no executable instruction. |
| <a id="L37"></a>37 | <code></code> | Blank separator; no executable instruction. |
| <a id="L38"></a>38 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
