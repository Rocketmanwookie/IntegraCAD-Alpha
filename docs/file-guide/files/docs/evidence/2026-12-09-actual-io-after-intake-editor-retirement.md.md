# docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md

[Original file](../../../../evidence/2026-12-09-actual-io-after-intake-editor-retirement.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Historical activity or verification record: Actual I/O verification after retiring the legacy intake editor. The companion lists its sections and direct file references.

Source SHA-256: `49dfc908e0ebe064d01865c43910844f2e9155337e0fe05053fc6c59fc7097c7`. Size: 2,170 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/evidence/integracad_gui_intake_edge_cases.json](integracad_gui_intake_edge_cases.json.md) — literal reference on line 23.
- [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](../../tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md) — literal reference on line 20.
- [tests/test_actual_io_workflow.py](../../tests/test_actual_io_workflow.py.md) — literal reference on line 26.
- [tests/test_project_intake.py](../../tests/test_project_intake.py.md) — literal reference on line 27.
- [tests/test_signal_intake_gui.py](../../tests/test_signal_intake_gui.py.md) — literal reference on line 27.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Actual I/O verification after retiring the legacy intake editor
- 20 removed `signal_intake_dialog.py`).
- Runtime
- Results
- Correction to the plain Python suite
- Not run

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Actual&#160;I/O&#160;verification&#160;after&#160;retiring&#160;the&#160;legacy&#160;intake&#160;editor</code> | Starts the section “Actual I/O verification after retiring the legacy intake editor”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Run&#160;2026-12-09&#160;on&#160;`integration/actual-io-points`&#160;at&#160;`1185526`&#160;(issue&#160;#22,&#160;after</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>#20&#160;removed&#160;`signal_intake_dialog.py`).</code> | Starts the section “20 removed `signal_intake_dialog.py`).”. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>##&#160;Runtime</code> | Starts the section “Runtime”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>-&#160;FreeCAD&#160;1.1.4&#160;(R45040),&#160;system&#160;install&#160;at&#160;`/usr/bin/freecad`,&#160;x86_64&#160;Linux.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>&#160;&#160;This&#160;is&#160;**not**&#160;the&#160;aarch64&#160;AppImage&#160;named&#160;in&#160;the&#160;README&#160;as&#160;the&#160;primary</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code>&#160;&#160;validation&#160;runtime;&#160;that&#160;AppImage&#160;cannot&#160;run&#160;on&#160;this&#160;machine.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code>-&#160;Qt&#160;ran&#160;with&#160;`QT_QPA_PLATFORM=offscreen`;&#160;FreeCAD&#160;reported&#160;&quot;No&#160;valid&#160;GL</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>&#160;&#160;context&quot;&#160;and&#160;&quot;QOpenGLWidget&#160;is&#160;not&#160;supported&quot;.&#160;No&#160;visible&#160;window&#160;was&#160;shown</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>&#160;&#160;and&#160;no&#160;one&#160;clicked&#160;through&#160;the&#160;dialogs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code>-&#160;PySide6&#160;6.12.1,&#160;available&#160;inside&#160;FreeCAD&#x27;s&#160;Python&#160;but&#160;not&#160;in&#160;the&#160;system</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>&#160;&#160;Python&#160;used&#160;by&#160;the&#160;plain&#160;`unittest`&#160;suite.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Results</code> | Starts the section “Results”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>1.&#160;**Guided-intake&#160;edge-case&#160;macro**</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;(`tests/freecad/integracad_gui_intake_edge_cases.FCMacro`,&#160;run&#160;with</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;`INTEGRACAD_QA_ISOLATED=1&#160;INTEGRACAD_QA_CLOSE=1`):&#160;11&#160;of&#160;11&#160;checks&#160;true.&#160;The</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;report&#160;is&#160;identical&#160;to&#160;the&#160;committed</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;`integracad_gui_intake_edge_cases.json`,&#160;so&#160;that&#160;file&#160;was&#160;left&#160;unchanged.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;This&#160;macro&#160;covers&#160;project&#160;intake&#160;and&#160;Controlled&#160;Loads,&#160;not&#160;the&#160;Actual&#160;I/O</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;dialog.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code>2.&#160;**Actual&#160;I/O&#160;dialog&#160;tests&#160;inside&#160;FreeCAD&#x27;s&#160;Python**&#160;(`tests.test_actual_io_workflow`,</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;`tests.test_project_intake`,&#160;`tests.test_signal_intake_gui`):&#160;26&#160;run,&#160;0</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;failures,&#160;0&#160;errors,&#160;0&#160;skipped.&#160;These&#160;include&#160;create&#160;(new&#160;channel&#160;with</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;default&#160;device),&#160;edit,&#160;cancel&#160;leaving&#160;the&#160;stored&#160;payload&#160;untouched,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;legacy&#160;intake&#160;retaining&#160;function&#160;and&#160;unknown-channel&#160;data,&#160;and&#160;separate</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;Network&#160;Data&#160;Point&#160;counting.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>##&#160;Correction&#160;to&#160;the&#160;plain&#160;Python&#160;suite</code> | Starts the section “Correction to the plain Python suite”. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>`PYTHONPATH=.&#160;python&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests`&#160;reports&#160;&quot;OK&#160;(skipped=14)&quot;.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code>Thirteen&#160;of&#160;those&#160;skips&#160;are&#160;the&#160;Actual&#160;I/O&#160;dialog&#160;tests&#160;and&#160;one&#160;is&#160;a&#160;project</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code>intake&#160;test,&#160;all&#160;skipped&#160;because&#160;system&#160;Python&#160;has&#160;no&#160;PySide6.&#160;The&#160;plain&#160;suite</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code>therefore&#160;does&#160;**not**&#160;exercise&#160;the&#160;dialog.&#160;Result&#160;2&#160;above&#160;is&#160;the&#160;evidence&#160;that</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code>it&#160;still&#160;works&#160;after&#160;the&#160;retirement.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>##&#160;Not&#160;run</code> | Starts the section “Not run”. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>-&#160;Interactive,&#160;visible-window&#160;create/edit/cancel/legacy-project&#160;walkthrough.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;The&#160;same&#160;checks&#160;on&#160;the&#160;aarch64&#160;AppImage&#160;runtime.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;Other&#160;native&#160;macros&#160;under&#160;`tests/freecad/`,&#160;which&#160;do&#160;not&#160;touch&#160;the&#160;retired</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>&#160;&#160;module.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
