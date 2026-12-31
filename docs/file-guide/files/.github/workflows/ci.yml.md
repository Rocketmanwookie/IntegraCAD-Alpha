# .github/workflows/ci.yml

[Original file](../../../../../.github/workflows/ci.yml) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Repository text/configuration file; its original content and line explanations follow.

Source SHA-256: `32ee8355d58f89111e867ac6c2dd23769a2235cd2c90683098a41ba6d02112db`. Size: 2,306 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 33.
- [scripts/run_qt_tests.py](../../scripts/run_qt_tests.py.md) — literal reference on line 75.
- [tests/test_retired_modules.py](../../tests/test_retired_modules.py.md) — literal reference on line 36.

Incoming imports and literal references from other scanned files:

- [tests/test_packaging.py](../../tests/test_packaging.py.md) — literal reference on line 77.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>name:&#160;CI</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>on:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L4"></a>4 | <code>&#160;&#160;push:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;branches:&#160;[main]</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L6"></a>6 | <code>&#160;&#160;pull_request:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>jobs:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L9"></a>9 | <code>&#160;&#160;unit-and-docs:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;runs-on:&#160;ubuntu-latest</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;strategy:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;fail-fast:&#160;false</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;matrix:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;python-version:&#160;[&quot;3.10&quot;,&#160;&quot;3.12&quot;]</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;steps:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;uses:&#160;actions/checkout@v4</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;lfs:&#160;true</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Set&#160;up&#160;Python&#160;${{&#160;matrix.python-version&#160;}}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;uses:&#160;actions/setup-python@v5</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;python-version:&#160;${{&#160;matrix.python-version&#160;}}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Run&#160;unit&#160;test&#160;suite</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;env:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;PYTHONDONTWRITEBYTECODE:&#160;&quot;1&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;python3&#160;-W&#160;error::ResourceWarning&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Check&#160;repository&#160;file&#160;guide</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if:&#160;matrix.python-version&#160;==&#160;&#x27;3.12&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;python3&#160;scripts/explain_repository.py&#160;--check</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Check&#160;retired&#160;modules&#160;guard</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;python3&#160;-m&#160;unittest&#160;tests.test_retired_modules</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>&#160;&#160;freecad-qt-qc:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;runs-on:&#160;ubuntu-latest</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;env:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;FREECAD_APPIMAGE_URL:&#160;https://github.com/FreeCAD/FreeCAD/releases/download/1.1.4/FreeCAD_1.1.4-Linux-x86_64-py311.AppImage</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;steps:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;uses:&#160;actions/checkout@v4</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;lfs:&#160;true</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Cache&#160;FreeCAD&#160;1.1.4&#160;AppImage</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;id:&#160;cache-freecad</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;uses:&#160;actions/cache@v4</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path:&#160;${{&#160;runner.temp&#160;}}/freecad-cache/FreeCAD_1.1.4-Linux-x86_64-py311.AppImage</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;key:&#160;freecad-appimage-1.1.4-linux-x86_64-py311</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Download&#160;FreeCAD&#160;1.1.4&#160;AppImage</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if:&#160;steps.cache-freecad.outputs.cache-hit&#160;!=&#160;&#x27;true&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;&#124;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;APPIMAGE=&quot;${RUNNER_TEMP}/freecad-cache/FreeCAD_1.1.4-Linux-x86_64-py311.AppImage&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;mkdir&#160;-p&#160;&quot;$(dirname&#160;&quot;${APPIMAGE}&quot;)&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;curl&#160;-fSL&#160;--retry&#160;3&#160;-o&#160;&quot;${APPIMAGE}&quot;&#160;&quot;${FREECAD_APPIMAGE_URL}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;chmod&#160;+x&#160;&quot;${APPIMAGE}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L62"></a>62 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Extract&#160;FreeCAD&#160;AppImage</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;&#124;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;APPIMAGE=&quot;${RUNNER_TEMP}/freecad-cache/FreeCAD_1.1.4-Linux-x86_64-py311.AppImage&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;mkdir&#160;-p&#160;&quot;${RUNNER_TEMP}/freecad-extract&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;cd&#160;&quot;${RUNNER_TEMP}/freecad-extract&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;chmod&#160;+x&#160;&quot;${APPIMAGE}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;${APPIMAGE}&quot;&#160;--appimage-extract&#160;&gt;/dev/null</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L70"></a>70 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;-&#160;name:&#160;Run&#160;Qt/QC&#160;tests&#160;under&#160;headless&#160;FreeCAD</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;env:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;QT_QPA_PLATFORM:&#160;offscreen</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;run:&#160;&#124;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;xvfb-run&#160;-a&#160;&quot;${RUNNER_TEMP}/freecad-extract/squashfs-root/AppRun&quot;&#160;-c&#160;scripts/run_qt_tests.py</code> | Literal repository text; its content is preserved in the source column. |
