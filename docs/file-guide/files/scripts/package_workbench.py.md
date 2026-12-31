# scripts/package_workbench.py

[Original file](../../../../scripts/package_workbench.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Builds a source add-on ZIP from a clean committed checkout and records its commit; refuses dirty source and runtime/private assets.

Source SHA-256: `4d7a18d4e5ffe80daf0341f4de95aacaacf9bcd0d019d2f12574f09d6e53b49e`. Size: 2,531 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [CLAUDE.md](../CLAUDE.md.md) — literal reference on line 28.
- [LICENSE](../LICENSE.md) — literal reference on line 20.
- [docs/STATUS.md](../docs/STATUS.md.md) — literal reference on line 34.
- [docs/reports/manufacturer-sources.pdf](../docs/reports/manufacturer-sources.pdf.md) — literal reference on line 28.
- [freecad/IntegraCADAlpha/__init__.py](../freecad/IntegraCADAlpha/__init__.py.md) — literal reference on line 20.
- [freecad/IntegraCADAlpha/init_gui.py](../freecad/IntegraCADAlpha/init_gui.py.md) — literal reference on line 20.
- [integracad/project.py](../integracad/project.py.md) — literal reference on line 20.
- [package.xml](../package.xml.md) — literal reference on line 20.

Incoming imports and literal references from other scanned files:

- [AGENTS.md](../AGENTS.md.md) — literal reference on line 10.
- [CLAUDE.md](../CLAUDE.md.md) — literal reference on line 10.
- [docs/evidence/2026-11-06-source-package-audit.md](../docs/evidence/2026-11-06-source-package-audit.md.md) — literal reference on line 9.
- [scripts/explain_repository.py](explain_repository.py.md) — literal reference on line 75.
- [tests/test_packaging.py](../tests/test_packaging.py.md) — literal reference on line 11.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`argparse`, `json`, `pathlib`, `subprocess`, `zipfile`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>main</code> | [L9](#L9) | Defines main(); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Build&#160;a&#160;source&#160;Addon&#160;archive&#160;from&#160;tracked&#160;files,&#160;never&#160;runtime&#160;secrets/data.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>import&#160;argparse</code> | Imports argparse so this scope can use those modules. |
| <a id="L4"></a>4 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L5"></a>5 | <code>import&#160;subprocess</code> | Imports subprocess so this scope can use those modules. |
| <a id="L6"></a>6 | <code>from&#160;zipfile&#160;import&#160;ZipFile,&#160;ZIP_DEFLATED</code> | Imports ZipFile, ZIP_DEFLATED from zipfile. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code>def&#160;main():</code> | Defines main(); its body runs when called. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;parser=argparse.ArgumentParser()</code> | Assigns the result of argparse.ArgumentParser() to parser. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;parser.add_argument(&#x27;output&#x27;,type=Path)</code> | Calls parser.add_argument with &#x27;output&#x27;; type=Path; its implementation determines the effects. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;args=parser.parse_args()</code> | Assigns the result of parser.parse_args() to args. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;root=Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to root. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;if&#160;args.output.exists():raise&#160;SystemExit(&#x27;Output&#160;exists;&#160;choose&#160;a&#160;new&#160;archive&#160;name&#x27;)</code> | Checks whether the result of args.output.exists(); runs this branch only when true. Raises the result of SystemExit(&#x27;Output exists; choose a new archive name&#x27;); normal execution stops here unless handled. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;#&#160;BUILD_INFO&#160;names&#160;HEAD;&#160;never&#160;package&#160;different&#160;working-tree&#160;bytes&#160;or</code> | Comment for the reader; Python does not execute it. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;#&#160;silently&#160;omit&#160;new&#160;modules&#160;that&#160;have&#160;not&#160;been&#160;committed&#160;yet.&#160;Ignored&#160;build</code> | Comment for the reader; Python does not execute it. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;#&#160;outputs&#160;are&#160;intentionally&#160;excluded&#160;by&#160;Git&#x27;s&#160;normal&#160;status&#160;rules.</code> | Comment for the reader; Python does not execute it. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;dirty=subprocess.check_output([&#x27;git&#x27;,&#x27;status&#x27;,&#x27;--porcelain=v1&#x27;,&#x27;-z&#x27;,&#x27;--untracked-files=all&#x27;],cwd=root)</code> | Assigns the result of subprocess.check_output(a list containing &#x27;git&#x27;, &#x27;status&#x27;, &#x27;--porcelain=v1&#x27;, &#x27;-z&#x27;, &#x27;--untracked-files=all&#x27;, cwd=root) to dirty. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;if&#160;dirty:raise&#160;SystemExit(&#x27;Source&#160;tree&#160;is&#160;not&#160;clean;&#160;commit&#160;intended&#160;changes&#160;before&#160;packaging&#x27;)</code> | Checks whether dirty; runs this branch only when true. Raises the result of SystemExit(&#x27;Source tree is not clean; commit intended changes before packaging&#x27;); normal execution stops here unless handled. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;required=[&#x27;package.xml&#x27;,&#x27;LICENSE&#x27;,&#x27;freecad/IntegraCADAlpha/__init__.py&#x27;,&#x27;freecad/IntegraCADAlpha/init_gui.py&#x27;,&#x27;integracad/project.py&#x27;]</code> | Assigns a list containing &#x27;package.xml&#x27;, &#x27;LICENSE&#x27;, &#x27;freecad/IntegraCADAlpha/__init__.py&#x27;, &#x27;freecad/IntegraCADAlpha/init_gui.py&#x27;, &#x27;integracad/project.py&#x27; to required. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;files=subprocess.check_output([&#x27;git&#x27;,&#x27;ls-files&#x27;,&#x27;-z&#x27;],cwd=root).decode().split(&#x27;\0&#x27;)</code> | Assigns the result of subprocess.check_output([&#x27;git&#x27;, &#x27;ls-files&#x27;, &#x27;-z&#x27;], cwd=root).decode().split(&#x27;\x00&#x27;) to files. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;files=[name&#160;for&#160;name&#160;in&#160;files&#160;if&#160;name]</code> | Assigns values built from name, for name in files when name to files. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;if&#160;not&#160;all(name&#160;in&#160;files&#160;for&#160;name&#160;in&#160;required):raise&#160;SystemExit(&#x27;Commit&#160;the&#160;complete&#160;workbench&#160;sources&#160;before&#160;packaging&#x27;)</code> | Checks whether not (whether every supplied item is true in values built from name is in files, for name in required); runs this branch only when true. Raises the result of SystemExit(&#x27;Commit the complete workbench sources before packaging&#x27;); normal execution stops here unless handled. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;commit=subprocess.check_output([&#x27;git&#x27;,&#x27;rev-parse&#x27;,&#x27;HEAD&#x27;],cwd=root,text=True).strip()</code> | Assigns the result of subprocess.check_output([&#x27;git&#x27;, &#x27;rev-parse&#x27;, &#x27;HEAD&#x27;], cwd=root, text=True).strip() to commit. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;args.output.parent.mkdir(parents=True,exist_ok=True)</code> | Calls args.output.parent.mkdir with parents=True; exist_ok=True; its implementation determines the effects. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;with&#160;ZipFile(args.output,&#x27;w&#x27;,ZIP_DEFLATED)&#160;as&#160;archive:</code> | Enters the result of ZipFile(args.output, &#x27;w&#x27;, ZIP_DEFLATED) as archive; the context manager handles exit, including exceptions. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;files:</code> | Loops through files, assigning each item to name. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name&#160;in&#160;(&#x27;BUILD_INFO.json&#x27;,&#x27;CLAUDE.md&#x27;,&#x27;docs/reports/manufacturer-sources.pdf&#x27;)&#160;or&#160;name.startswith((&#x27;.agents/&#x27;,&#x27;.github/&#x27;)):continue</code> | Checks whether (name is in a tuple containing &#x27;BUILD_INFO.json&#x27;, &#x27;CLAUDE.md&#x27;, &#x27;docs/reports/manufacturer-sources.pdf&#x27;) or (the result of name.startswith(a tuple containing &#x27;.agents/&#x27;, &#x27;.github/&#x27;)); runs this branch only when true. Skips the rest of this loop iteration and starts the next one. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=root/name</code> | Assigns root divided by name to path. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;path.is_file()&#160;or&#160;path.is_symlink():raise&#160;SystemExit(&#x27;Unexpected&#160;tracked&#160;entry:&#160;&#x27;+name)</code> | Checks whether (not (the result of path.is_file())) or (the result of path.is_symlink()); runs this branch only when true. Raises the result of SystemExit(&#x27;Unexpected tracked entry:&#x27; plus name); normal execution stops here unless handled. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;path.suffix.lower()&#160;in&#160;(&#x27;.sqlite&#x27;,&#x27;.db&#x27;,&#x27;.fcstd&#x27;,&#x27;.pdf&#x27;)&#160;or&#160;path.name==&#x27;.env&#x27;:</code> | Checks whether (the result of path.suffix.lower() is in a tuple containing &#x27;.sqlite&#x27;, &#x27;.db&#x27;, &#x27;.fcstd&#x27;, &#x27;.pdf&#x27;) or (path.name equals &#x27;.env&#x27;); runs this branch only when true. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;SystemExit(&#x27;Runtime/private&#160;asset&#160;is&#160;not&#160;part&#160;of&#160;a&#160;source&#160;Addon:&#160;&#x27;+name)</code> | Raises the result of SystemExit(&#x27;Runtime/private asset is not part of a source Addon:&#x27; plus name); normal execution stops here unless handled. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;archive.write(path,&#x27;IntegraCADAlpha/&#x27;+name)</code> | Calls archive.write with path; &#x27;IntegraCADAlpha/&#x27; plus name; its implementation determines the effects. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;archive.writestr(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;,json.dumps({&#x27;commit&#x27;:commit,&#x27;status&#x27;:&#x27;development&#160;checkpoint;&#160;see&#160;docs/STATUS.md&#x27;},indent=2))</code> | Calls archive.writestr with &#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;; the result of json.dumps(a dictionary with keys &#x27;commit&#x27;, &#x27;status&#x27;, indent=2); its implementation determines the effects. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;with&#160;ZipFile(args.output)&#160;as&#160;archive:</code> | Enters the result of ZipFile(args.output) as archive; the context manager handles exit, including exceptions. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;archive.testzip():raise&#160;SystemExit(&#x27;Archive&#160;validation&#160;failed&#x27;)</code> | Checks whether the result of archive.testzip(); runs this branch only when true. Raises the result of SystemExit(&#x27;Archive validation failed&#x27;); normal execution stops here unless handled. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;names=archive.namelist()</code> | Assigns the result of archive.namelist() to names. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;len(names)!=len(set(names)):raise&#160;SystemExit(&#x27;Archive&#160;contains&#160;duplicate&#160;entries&#x27;)</code> | Checks whether the number of items in names does not equal the number of items in a set of unique values from names; runs this branch only when true. Raises the result of SystemExit(&#x27;Archive contains duplicate entries&#x27;); normal execution stops here unless handled. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;print(args.output)</code> | Calls print with args.output; its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;print(&#x27;Source&#160;commit:&#x27;,commit)</code> | Calls print with &#x27;Source commit:&#x27;; commit; its implementation determines the effects. |
| <a id="L41"></a>41 | <code></code> | Blank separator; no executable instruction. |
| <a id="L42"></a>42 | <code>if&#160;__name__==&#x27;__main__&#x27;:main()</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. Calls main without arguments; its implementation determines the effects. |
