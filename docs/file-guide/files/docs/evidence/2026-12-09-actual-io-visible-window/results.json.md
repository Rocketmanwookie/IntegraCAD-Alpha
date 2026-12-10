# docs/evidence/2026-12-09-actual-io-visible-window/results.json

[Original file](../../../../../evidence/2026-12-09-actual-io-visible-window/results.json) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Saved machine-readable acceptance evidence for results. Recorded results apply to their captured run, not automatically to this checkout.

Source SHA-256: `9f033edf11658101a542f23f2b428d8f8eaeba938a5777bcf96dafe450aad1c2`. Size: 1,081 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/evidence/2026-12-09-actual-io-visible-window/run_in_freecad.py](run_in_freecad.py.md) — literal reference on line 3.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;runtime&quot;:&#160;&quot;FreeCAD&#160;1.1.4&#160;R45040&#160;(Git)&quot;,</code> | Defines the runtime field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;scenarios&quot;:&#160;{</code> | Defines the scenarios field under item: starts a nested object. |
| <a id="L4"></a>4 | <code>&#160;&#160;&#160;&#160;&quot;A_create&quot;:&#160;{</code> | Defines the A_create field under item.scenarios: starts a nested object. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;saved&quot;:&#160;true,</code> | Defines the saved field under item.scenarios.A_create with the literal value shown here. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;signals&quot;:&#160;[</code> | Defines the signals field under item.scenarios.A_create: starts a list of values/records. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;Start&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;scope_confirmed&quot;:&#160;true,</code> | Defines the scope_confirmed field under item.scenarios.A_create with the literal value shown here. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;notes&quot;:&#160;{</code> | Defines the notes field under item.scenarios.A_create: starts a nested object. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;dialog_title&quot;:&#160;&quot;Actual&#160;I/O&#160;definition&quot;,</code> | Defines the dialog_title field under item.scenarios.A_create.notes with the literal value shown here. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;visible&quot;:&#160;true</code> | Defines the visible field under item.scenarios.A_create.notes with the literal value shown here. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&quot;B_edit&quot;:&#160;{</code> | Defines the B_edit field under item.scenarios: starts a nested object. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;saved&quot;:&#160;true,</code> | Defines the saved field under item.scenarios.B_edit with the literal value shown here. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;signals&quot;:&#160;[</code> | Defines the signals field under item.scenarios.B_edit: starts a list of values/records. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;Start&#160;edited&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;id_preserved&quot;:&#160;true,</code> | Defines the id_preserved field under item.scenarios.B_edit with the literal value shown here. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;input_unmodified&quot;:&#160;true,</code> | Defines the input_unmodified field under item.scenarios.B_edit with the literal value shown here. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;notes&quot;:&#160;{</code> | Defines the notes field under item.scenarios.B_edit: starts a nested object. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;dialog_title&quot;:&#160;&quot;Actual&#160;I/O&#160;definition&quot;,</code> | Defines the dialog_title field under item.scenarios.B_edit.notes with the literal value shown here. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;visible&quot;:&#160;true</code> | Defines the visible field under item.scenarios.B_edit.notes with the literal value shown here. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&quot;C_cancel&quot;:&#160;{</code> | Defines the C_cancel field under item.scenarios: starts a nested object. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;returned_none&quot;:&#160;true,</code> | Defines the returned_none field under item.scenarios.C_cancel with the literal value shown here. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;input_unmodified&quot;:&#160;true,</code> | Defines the input_unmodified field under item.scenarios.C_cancel with the literal value shown here. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;notes&quot;:&#160;{</code> | Defines the notes field under item.scenarios.C_cancel: starts a nested object. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;dialog_title&quot;:&#160;&quot;Actual&#160;I/O&#160;definition&quot;,</code> | Defines the dialog_title field under item.scenarios.C_cancel.notes with the literal value shown here. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;visible&quot;:&#160;true</code> | Defines the visible field under item.scenarios.C_cancel.notes with the literal value shown here. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&quot;D_legacy&quot;:&#160;{</code> | Defines the D_legacy field under item.scenarios: starts a nested object. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;saved&quot;:&#160;true,</code> | Defines the saved field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;input_unmodified&quot;:&#160;true,</code> | Defines the input_unmodified field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;legacy_function_kept&quot;:&#160;true,</code> | Defines the legacy_function_kept field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;legacy_extra_provenance_kept&quot;:&#160;true,</code> | Defines the legacy_extra_provenance_kept field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;review_status_kept&quot;:&#160;true,</code> | Defines the review_status_kept field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;custom_row_data_kept&quot;:&#160;true,</code> | Defines the custom_row_data_kept field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;validation_warnings&quot;:&#160;[],</code> | Defines the validation_warnings field under item.scenarios.D_legacy with the literal value shown here. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;notes&quot;:&#160;{</code> | Defines the notes field under item.scenarios.D_legacy: starts a nested object. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;dialog_title&quot;:&#160;&quot;Actual&#160;I/O&#160;definition&quot;,</code> | Defines the dialog_title field under item.scenarios.D_legacy.notes with the literal value shown here. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;visible&quot;:&#160;true</code> | Defines the visible field under item.scenarios.D_legacy.notes with the literal value shown here. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L48"></a>48 | <code>&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L49"></a>49 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
