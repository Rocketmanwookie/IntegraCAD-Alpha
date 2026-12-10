# scripts/install_workbench.py

[Original file](../../../../scripts/install_workbench.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Installs a symlink from a chosen FreeCAD Mod directory to this checkout, refusing to overwrite another installation.

Source SHA-256: `ed816e3a200a4f7751ff02b287368f450bcdd447cea964da1ce67356890495d4`. Size: 888 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/IO_INTAKE_TEST_DRIVE.md](../docs/IO_INTAKE_TEST_DRIVE.md.md) — literal reference on line 7.
- [docs/QUICK_START.md](../docs/QUICK_START.md.md) — literal reference on line 7.
- [scripts/explain_repository.py](explain_repository.py.md) — literal reference on line 73.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`argparse`, `pathlib`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>main</code> | [L5](#L5) | Defines main(); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Install&#160;a&#160;link&#160;to&#160;this&#160;checkout&#160;without&#160;replacing&#160;another&#160;workbench.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L3"></a>3 | <code>import&#160;argparse</code> | Imports argparse so this scope can use those modules. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>def&#160;main():</code> | Defines main(); its body runs when called. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;parser=argparse.ArgumentParser()</code> | Assigns the result of argparse.ArgumentParser() to parser. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;parser.add_argument(&#x27;--mod-directory&#x27;,type=Path,default=Path.home()/&#x27;.local/share/FreeCAD/Mod&#x27;)</code> | Calls parser.add_argument with &#x27;--mod-directory&#x27;; type=Path; default=the result of Path.home() divided by &#x27;.local/share/FreeCAD/Mod&#x27;; its implementation determines the effects. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;args=parser.parse_args()</code> | Assigns the result of parser.parse_args() to args. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;root=Path(__file__).resolve().parents[1]</code> | Assigns Path(__file__).resolve().parents[1] to root. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;target=args.mod_directory/&#x27;IntegraCADAlpha&#x27;</code> | Assigns args.mod_directory divided by &#x27;IntegraCADAlpha&#x27; to target. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;if&#160;target.is_symlink()&#160;and&#160;target.resolve()==root:</code> | Checks whether (the result of target.is_symlink()) and (the result of target.resolve() equals root); runs this branch only when true. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;print(&#x27;Already&#160;installed:&#x27;,target)</code> | Calls print with &#x27;Already installed:&#x27;; target; its implementation determines the effects. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return</code> | Returns no value to the caller and leaves this function. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;if&#160;target.exists()&#160;or&#160;target.is_symlink():</code> | Checks whether (the result of target.exists()) or (the result of target.is_symlink()); runs this branch only when true. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;SystemExit(&#x27;Existing&#160;path&#160;preserved;&#160;choose&#160;a&#160;different&#160;Mod&#160;directory:&#160;&#x27;+str(target))</code> | Raises the result of SystemExit(&#x27;Existing path preserved; choose a different Mod directory:&#x27; plus the text form of target); normal execution stops here unless handled. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;args.mod_directory.mkdir(parents=True,exist_ok=True)</code> | Calls args.mod_directory.mkdir with parents=True; exist_ok=True; its implementation determines the effects. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;target.symlink_to(root,target_is_directory=True)</code> | Calls target.symlink_to with root; target_is_directory=True; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;print(&#x27;Installed:&#x27;,target)</code> | Calls print with &#x27;Installed:&#x27;; target; its implementation determines the effects. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;print(&#x27;Select&#160;IntegraCAD&#160;Alpha&#160;after&#160;the&#160;next&#160;FreeCAD&#160;launch.&#x27;)</code> | Calls print with &#x27;Select IntegraCAD Alpha after the next FreeCAD launch.&#x27;; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>if&#160;__name__==&#x27;__main__&#x27;:main()</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. Calls main without arguments; its implementation determines the effects. |
