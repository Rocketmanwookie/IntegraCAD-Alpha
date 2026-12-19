# docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md

[Original file](../../../../evidence/2026-12-09-actual-io-after-intake-editor-retirement.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Historical activity or verification record: Actual I/O verification after retiring the legacy intake editor. The companion lists its sections and direct file references.

Source SHA-256: `a46522e8d2bb3658b1ae40990ff794523a3bb45bf2b443f91d763c17cef6314f`. Size: 3,870 bytes.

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
| <a id="L11"></a>11 | <code>-&#160;Results&#160;1&#160;and&#160;2&#160;ran&#160;with&#160;`QT_QPA_PLATFORM=offscreen`;&#160;FreeCAD&#160;reported&#160;&quot;No</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>&#160;&#160;valid&#160;GL&#160;context&quot;&#160;and&#160;&quot;QOpenGLWidget&#160;is&#160;not&#160;supported&quot;&#160;and&#160;showed&#160;no&#160;window.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>&#160;&#160;Result&#160;3&#160;ran&#160;in&#160;a&#160;visible&#160;FreeCAD&#160;window.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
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
| <a id="L33"></a>33 | <code>3.&#160;**Visible-window&#160;run&#160;of&#160;the&#160;real&#160;Actual&#160;I/O&#160;dialog**&#160;(added&#160;later&#160;the&#160;same</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;day;&#160;files&#160;in&#160;`2026-12-09-actual-io-visible-window/`).&#160;The&#160;user&#x27;s&#160;own&#160;running</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;FreeCAD&#160;1.1.4&#160;R45040&#160;window&#160;was&#160;used,&#160;with&#160;the&#160;dialog&#160;shown&#160;on&#160;screen;&#160;Qt&#160;was</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;**not**&#160;offscreen.&#160;`run_in_freecad.py`&#160;was&#160;executed&#160;in&#160;that&#160;session&#160;through</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;the&#160;FreeCAD&#160;MCP&#160;addon&#x27;s&#160;local&#160;RPC&#160;server.&#160;It&#160;drives&#160;the&#160;dialog&#160;with&#160;widget</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;calls&#160;(`QPushButton.click()`,&#160;`setText`,&#160;`setCurrentText`)&#160;on&#160;a&#160;timer,&#160;not</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;with&#160;OS&#160;mouse&#160;events,&#160;and&#160;saves&#160;screenshots&#160;of&#160;the&#160;dialog&#160;widget.&#160;Results</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;(`results.json`):</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#124;&#160;Scenario&#160;&#124;&#160;Result&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#124;&#160;A.&#160;Create&#160;`Start`,&#160;DI,&#160;Dry&#160;contact,&#160;confirm&#160;scope,&#160;Save&#160;&#124;&#160;saved;&#160;one&#160;point;&#160;scope&#160;confirmed&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#124;&#160;B.&#160;Reopen,&#160;rename&#160;to&#160;`Start&#160;edited`,&#160;Save&#160;&#124;&#160;saved;&#160;point&#160;id&#160;preserved;&#160;input&#160;record&#160;unmodified&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#124;&#160;C.&#160;Reopen,&#160;edit,&#160;Cancel&#160;&#124;&#160;returned&#160;nothing;&#160;input&#160;record&#160;unmodified&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#124;&#160;D.&#160;Version-1&#160;legacy&#160;record&#160;(function/device/provenance&#160;+&#160;one&#160;row&#160;with&#160;extra&#160;data),&#160;rename&#160;row,&#160;Save&#160;&#124;&#160;saved;&#160;legacy&#160;function,&#160;provenance,&#160;review&#160;status&#160;and&#160;the&#160;row&#x27;s&#160;extra&#160;data&#160;all&#160;retained&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;Screenshots:&#160;`A_create_2_filled.png`,&#160;`B_edit_2_renamed.png`,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;`C_cancel_2_edited.png`,&#160;`D_legacy_2_loaded.png`,&#160;`D_legacy_3_renamed.png`</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;(the&#160;script&#160;names&#160;them&#160;with&#160;a&#160;`gui_`&#160;prefix).&#160;Two&#160;earlier&#160;runs&#160;of&#160;scenario&#160;D</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;failed&#160;because&#160;my&#160;first&#160;test&#160;records&#160;were&#160;incomplete&#160;(the&#160;dialog&#160;correctly</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;refused&#160;to&#160;save&#160;them);&#160;the&#160;passing&#160;run&#160;uses&#160;a&#160;valid&#160;row&#160;from&#160;scenario&#160;A</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;wrapped&#160;in&#160;the&#160;version-1&#160;format.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>##&#160;Correction&#160;to&#160;the&#160;plain&#160;Python&#160;suite</code> | Starts the section “Correction to the plain Python suite”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>`PYTHONPATH=.&#160;python&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests`&#160;reports&#160;&quot;OK&#160;(skipped=14)&quot;.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code>Thirteen&#160;of&#160;those&#160;skips&#160;are&#160;the&#160;Actual&#160;I/O&#160;dialog&#160;tests&#160;and&#160;one&#160;is&#160;a&#160;project</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L60"></a>60 | <code>intake&#160;test,&#160;all&#160;skipped&#160;because&#160;system&#160;Python&#160;has&#160;no&#160;PySide6.&#160;The&#160;plain&#160;suite</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L61"></a>61 | <code>therefore&#160;does&#160;**not**&#160;exercise&#160;the&#160;dialog.&#160;Result&#160;2&#160;above&#160;is&#160;the&#160;evidence&#160;that</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L62"></a>62 | <code>it&#160;still&#160;works&#160;after&#160;the&#160;retirement.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>##&#160;Not&#160;run</code> | Starts the section “Not run”. |
| <a id="L65"></a>65 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L66"></a>66 | <code>-&#160;A&#160;walkthrough&#160;with&#160;real&#160;OS&#160;mouse&#160;clicks&#160;through&#160;the&#160;workbench&#160;toolbar&#160;(project</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L67"></a>67 | <code>&#160;&#160;creation,&#160;Signal&#160;/&#160;I/O&#160;Manager).&#160;The&#160;automation&#160;tool&#160;could&#160;not&#160;see&#160;the&#160;window</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L68"></a>68 | <code>&#160;&#160;and&#160;no&#160;mouse-input&#160;tool&#160;is&#160;installed,&#160;so&#160;the&#160;dialog&#160;was&#160;driven&#160;by&#160;widget&#160;calls</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L69"></a>69 | <code>&#160;&#160;as&#160;described&#160;in&#160;result&#160;3.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code>-&#160;The&#160;same&#160;checks&#160;on&#160;the&#160;aarch64&#160;AppImage&#160;runtime.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L71"></a>71 | <code>-&#160;Other&#160;native&#160;macros&#160;under&#160;`tests/freecad/`,&#160;which&#160;do&#160;not&#160;touch&#160;the&#160;retired</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L72"></a>72 | <code>&#160;&#160;module.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
