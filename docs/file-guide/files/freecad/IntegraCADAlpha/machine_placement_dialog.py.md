# freecad/IntegraCADAlpha/machine_placement_dialog.py

[Original file](../../../../../freecad/IntegraCADAlpha/machine_placement_dialog.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Collects optional machine drawing, placement, and wire-length estimate facts.

Source SHA-256: `d1a39286d0492db46482ccc2cd98b7c1be5df7f6aa4c74f4fbe5189088db6ba4`. Size: 3,408 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 7.
- [integracad/engineering.py](../../integracad/engineering.py.md) — import on line 6; literal reference on line 6.

Incoming imports and literal references from other scanned files:

- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 673.
- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 59.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`copy`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>edit_machine_placement</code> | [L5](#L5) | Defines edit_machine_placement(existing=None); its body runs when called. |
| <code>edit_machine_placement.collect</code> | [L43](#L43) | Defines collect(); its body runs when called. |
| <code>edit_machine_placement.refresh</code> | [L48](#L48) | Defines refresh(*_); its body runs when called. |
| <code>edit_machine_placement.choose_drawing</code> | [L57](#L57) | Defines choose_drawing(); its body runs when called. |
| <code>edit_machine_placement.save</code> | [L62](#L62) | Defines save(); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Optional&#160;Stage&#160;8&#160;machine-placement&#160;facts&#160;and&#160;estimate&#160;basis.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>from&#160;copy&#160;import&#160;deepcopy</code> | Imports deepcopy from copy. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>def&#160;edit_machine_placement(existing=None):</code> | Defines edit_machine_placement(existing=None); its body runs when called. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;from&#160;integracad.engineering&#160;import&#160;machine_placement_defaults,&#160;wire_length_plan</code> | Imports machine_placement_defaults, wire_length_plan from integracad.engineering. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;from&#160;.commands&#160;import&#160;qt</code> | Imports qt from .commands. Leading dots refer to the current package. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;W,&#160;_&#160;=&#160;qt()</code> | Assigns the result of qt() to (W, _). |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;data&#160;=&#160;machine_placement_defaults()</code> | Assigns the result of machine_placement_defaults() to data. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;if&#160;existing:</code> | Checks whether existing; runs this branch only when true. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data.update(deepcopy(existing))</code> | Calls data.update with an independent nested copy of existing; its implementation determines the effects. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;dialog&#160;=&#160;W.QDialog()</code> | Assigns the result of W.QDialog() to dialog. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;dialog.setWindowTitle(&#x27;Machine&#160;placement&#160;and&#160;wire-length&#160;basis&#x27;)</code> | Calls dialog.setWindowTitle with &#x27;Machine placement and wire-length basis&#x27;; its implementation determines the effects. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;layout&#160;=&#160;W.QVBoxLayout(dialog)</code> | Assigns the result of W.QVBoxLayout(dialog) to layout. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;note&#160;=&#160;W.QLabel(&#x27;Machine&#160;CAD&#160;is&#160;optional.&#160;Without&#160;it,&#160;the&#160;entered&#160;field&#160;and&#160;managed-load&#160;run&#160;estimates&#160;are&#160;retained&#160;as&#160;estimates&#160;for&#160;later&#160;wire&#160;scheduling.&#x27;)</code> | Assigns the result of W.QLabel(&#x27;Machine CAD is optional. Without it, the entered field and managed-load run estimates are retained as estimat…&#x27;) to note. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;note.setWordWrap(True)</code> | Calls note.setWordWrap with True; its implementation determines the effects. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;layout.addWidget(note)</code> | Calls layout.addWidget with note; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;form&#160;=&#160;W.QFormLayout()</code> | Assigns the result of W.QFormLayout() to form. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;layout.addLayout(form)</code> | Calls layout.addLayout with form; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;drawing&#160;=&#160;W.QLineEdit(str(data.get(&#x27;machine_drawing&#x27;)&#160;or&#160;&#x27;&#x27;))</code> | Assigns the result of W.QLineEdit(the text form of (the result of data.get(&#x27;machine_drawing&#x27;)) or (&#x27;&#x27;)) to drawing. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;browse&#160;=&#160;W.QPushButton(&#x27;Browse…&#x27;)</code> | Assigns the result of W.QPushButton(&#x27;Browse…&#x27;) to browse. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;row&#160;=&#160;W.QWidget()</code> | Assigns the result of W.QWidget() to row. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;row_layout&#160;=&#160;W.QHBoxLayout(row)</code> | Assigns the result of W.QHBoxLayout(row) to row_layout. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;row_layout.setContentsMargins(0,&#160;0,&#160;0,&#160;0)</code> | Calls row_layout.setContentsMargins with 0; 0; 0; 0; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;row_layout.addWidget(drawing)</code> | Calls row_layout.addWidget with drawing; its implementation determines the effects. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;row_layout.addWidget(browse)</code> | Calls row_layout.addWidget with browse; its implementation determines the effects. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;mcc&#160;=&#160;W.QLineEdit(str(data.get(&#x27;mcc_location&#x27;)&#160;or&#160;&#x27;&#x27;))</code> | Assigns the result of W.QLineEdit(the text form of (the result of data.get(&#x27;mcc_location&#x27;)) or (&#x27;&#x27;)) to mcc. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;field_run&#160;=&#160;W.QLineEdit(str(data.get(&#x27;field_run_ft&#x27;,&#160;25)))</code> | Assigns the result of W.QLineEdit(the text form of the result of data.get(&#x27;field_run_ft&#x27;, 25)) to field_run. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;load_run&#160;=&#160;W.QLineEdit(str(data.get(&#x27;load_run_ft&#x27;,&#160;30)))</code> | Assigns the result of W.QLineEdit(the text form of the result of data.get(&#x27;load_run_ft&#x27;, 30)) to load_run. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;slack&#160;=&#160;W.QLineEdit(str(data.get(&#x27;slack_pct&#x27;,&#160;10)))</code> | Assigns the result of W.QLineEdit(the text form of the result of data.get(&#x27;slack_pct&#x27;, 10)) to slack. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;source&#160;=&#160;W.QLineEdit(str(data.get(&#x27;placement_source&#x27;)&#160;or&#160;&#x27;&#x27;))</code> | Assigns the result of W.QLineEdit(the text form of (the result of data.get(&#x27;placement_source&#x27;)) or (&#x27;&#x27;)) to source. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;for&#160;label,&#160;widget&#160;in&#160;((&#x27;Machine&#160;drawing&#160;(optional)&#x27;,&#160;row),&#160;(&#x27;MCC&#160;/&#160;panel&#160;location&#x27;,&#160;mcc),</code> | Loops through a tuple containing a tuple containing &#x27;Machine drawing (optional)&#x27;, row, a tuple containing &#x27;MCC / panel location&#x27;, mcc, a tuple containing &#x27;Default field-device run (ft)&#x27;, field_run, a tuple containing &#x27;Defa…, assigning each item to (label, widget). |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(&#x27;Default&#160;field-device&#160;run&#160;(ft)&#x27;,&#160;field_run),</code> | Continues the operation begun on line 32: Loops through a tuple containing a tuple containing &#x27;Machine drawing (optional)&#x27;, row, a tuple containing &#x27;MCC / panel location&#x27;, mcc, a tuple containing &#x27;Default field-device run (ft)&#x27;, field_run, a tuple containing &#x27;Defa…, assigning each item to (label, widget). |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(&#x27;Default&#160;managed-load&#160;run&#160;(ft)&#x27;,&#160;load_run),</code> | Continues the operation begun on line 32: Loops through a tuple containing a tuple containing &#x27;Machine drawing (optional)&#x27;, row, a tuple containing &#x27;MCC / panel location&#x27;, mcc, a tuple containing &#x27;Default field-device run (ft)&#x27;, field_run, a tuple containing &#x27;Defa…, assigning each item to (label, widget). |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(&#x27;Routing&#160;slack&#160;(%)&#x27;,&#160;slack),&#160;(&#x27;Placement&#160;source&#160;/&#160;note&#x27;,&#160;source)):</code> | Continues the operation begun on line 32: Loops through a tuple containing a tuple containing &#x27;Machine drawing (optional)&#x27;, row, a tuple containing &#x27;MCC / panel location&#x27;, mcc, a tuple containing &#x27;Default field-device run (ft)&#x27;, field_run, a tuple containing &#x27;Defa…, assigning each item to (label, widget). |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;form.addRow(label,&#160;widget)</code> | Calls form.addRow with label; widget; its implementation determines the effects. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;summary&#160;=&#160;W.QLabel()</code> | Assigns the result of W.QLabel() to summary. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;summary.setWordWrap(True)</code> | Calls summary.setWordWrap with True; its implementation determines the effects. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;layout.addWidget(summary)</code> | Calls layout.addWidget with summary; its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;buttons&#160;=&#160;W.QDialogButtonBox(W.QDialogButtonBox.Save&#160;&#124;&#160;W.QDialogButtonBox.Cancel)</code> | Assigns the result of W.QDialogButtonBox(W.QDialogButtonBox.Save combined with &#124; W.QDialogButtonBox.Cancel) to buttons. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;layout.addWidget(buttons)</code> | Calls layout.addWidget with buttons; its implementation determines the effects. |
| <a id="L42"></a>42 | <code></code> | Blank separator; no executable instruction. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;def&#160;collect():</code> | Defines collect(); its body runs when called. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;dict(machine_drawing=drawing.text().strip(),&#160;mcc_location=mcc.text().strip(),</code> | Returns a dictionary made from machine_drawing=the result of drawing.text().strip(), mcc_location=the result of mcc.text().strip(), field_run_ft=the result of field_run.text().strip(), … to the caller and leaves this function. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;field_run_ft=field_run.text().strip(),&#160;load_run_ft=load_run.text().strip(),</code> | Part of the operation begun on line 44. Supplies named argument field_run_ft with the result of field_run.text().strip(). Supplies named argument load_run_ft with the result of load_run.text().strip(). |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;slack_pct=slack.text().strip(),&#160;placement_source=source.text().strip())</code> | Part of the operation begun on line 44. Supplies named argument slack_pct with the result of slack.text().strip(). Supplies named argument placement_source with the result of source.text().strip(). |
| <a id="L47"></a>47 | <code></code> | Blank separator; no executable instruction. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;def&#160;refresh(*_):</code> | Defines refresh(*_); its body runs when called. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;plan&#160;=&#160;wire_length_plan(collect(),&#160;field_devices=0,&#160;managed_loads=0)</code> | Assigns the result of wire_length_plan(the result of collect(), field_devices=0, managed_loads=0) to plan. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;summary.setText(&#x27;Length&#160;basis:&#160;&#x27;&#160;+&#160;plan[&#x27;method&#x27;].replace(&#x27;_&#x27;,&#160;&#x27;&#160;&#x27;)&#160;+&#160;&#x27;;&#160;review&#160;required:&#160;&#x27;&#160;+&#160;str(plan[&#x27;review_required&#x27;]))</code> | Calls summary.setText with &#x27;Length basis:&#x27; plus the result of plan[&#x27;method&#x27;].replace(&#x27;_&#x27;, &#x27;&#x27;) plus &#x27;; review required:&#x27; plus the text form of plan[&#x27;review_required&#x27;]; its implementation determines the effects. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;plan</code> | Returns plan to the caller and leaves this function. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;except&#160;ValueError&#160;as&#160;exc:</code> | Handles ValueError as exc raised by the protected block. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;summary.setText(&#x27;Needs&#160;correction:&#160;&#x27;&#160;+&#160;str(exc))</code> | Calls summary.setText with &#x27;Needs correction:&#x27; plus the text form of exc; its implementation determines the effects. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;None</code> | Returns None (no supplied value) to the caller and leaves this function. |
| <a id="L56"></a>56 | <code></code> | Blank separator; no executable instruction. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;def&#160;choose_drawing():</code> | Defines choose_drawing(); its body runs when called. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path,&#160;_&#160;=&#160;W.QFileDialog.getOpenFileName(dialog,&#160;&#x27;Machine&#160;drawing&#x27;,&#160;&#x27;&#x27;,&#160;&#x27;Machine&#160;drawing&#160;(*.dxf&#160;*.dwg&#160;*.step&#160;*.stp&#160;*.pdf&#160;*.PDF);;All&#160;files&#160;(*)&#x27;)</code> | Assigns the result of W.QFileDialog.getOpenFileName(dialog, &#x27;Machine drawing&#x27;, &#x27;&#x27;, …) to (path, _). |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;path:</code> | Checks whether path; runs this branch only when true. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;drawing.setText(path)</code> | Calls drawing.setText with path; its implementation determines the effects. |
| <a id="L61"></a>61 | <code></code> | Blank separator; no executable instruction. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;def&#160;save():</code> | Defines save(); its body runs when called. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;refresh()&#160;is&#160;None:</code> | Checks whether the result of refresh() is the same object as None (no supplied value); runs this branch only when true. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return</code> | Returns no value to the caller and leaves this function. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result&#160;=&#160;collect()</code> | Assigns the result of collect() to result. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;key&#160;in&#160;(&#x27;field_run_ft&#x27;,&#160;&#x27;load_run_ft&#x27;,&#160;&#x27;slack_pct&#x27;):</code> | Loops through a tuple containing &#x27;field_run_ft&#x27;, &#x27;load_run_ft&#x27;, &#x27;slack_pct&#x27;, assigning each item to key. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result[key]&#160;=&#160;float(result[key])</code> | Assigns the floating-point form of result[key] to result[key]. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;dialog._placement&#160;=&#160;result</code> | Assigns result to dialog._placement. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;dialog.accept()</code> | Calls dialog.accept without arguments; its implementation determines the effects. |
| <a id="L70"></a>70 | <code></code> | Blank separator; no executable instruction. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;browse.clicked.connect(choose_drawing)</code> | Calls browse.clicked.connect with choose_drawing; its implementation determines the effects. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;for&#160;widget&#160;in&#160;(drawing,&#160;mcc,&#160;field_run,&#160;load_run,&#160;slack,&#160;source):</code> | Loops through a tuple containing drawing, mcc, field_run, load_run, slack, source, assigning each item to widget. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;widget.textChanged.connect(refresh)</code> | Calls widget.textChanged.connect with refresh; its implementation determines the effects. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;buttons.accepted.connect(save)</code> | Calls buttons.accepted.connect with save; its implementation determines the effects. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;buttons.rejected.connect(dialog.reject)</code> | Calls buttons.rejected.connect with dialog.reject; its implementation determines the effects. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;refresh()</code> | Calls refresh without arguments; its implementation determines the effects. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;return&#160;dialog._placement&#160;if&#160;dialog.exec_()&#160;else&#160;None</code> | Returns dialog._placement if the result of dialog.exec_(); otherwise None (no supplied value) to the caller and leaves this function. |
