# docs/evidence/2026-12-09-techdraw-overflow-r34.md

[Original file](../../../../evidence/2026-12-09-techdraw-overflow-r34.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Historical activity or verification record: TechDraw multi-page overflow acceptance (issue #8 / R34). The companion lists its sections and direct file references.

Source SHA-256: `9ca9446209711e91944b8837abb3665a83a61ffb0788a19ae8e9683ca17320b2`. Size: 2,478 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/evidence/integracad_techdraw_overflow.json](integracad_techdraw_overflow.json.md) — literal reference on line 10.
- [tests/freecad/integracad_techdraw_overflow.FCMacro](../../tests/freecad/integracad_techdraw_overflow.FCMacro.md) — literal reference on line 9.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- TechDraw multi-page overflow acceptance (issue #8 / R34)
- Result
- Independent checks (not part of the macro)
- Unit coverage added
- Limits

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;TechDraw&#160;multi-page&#160;overflow&#160;acceptance&#160;(issue&#160;#8&#160;/&#160;R34)</code> | Starts the section “TechDraw multi-page overflow acceptance (issue #8 / R34)”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Run&#160;2026-12-09&#160;on&#160;FreeCAD&#160;1.1.4&#160;(R45040),&#160;the&#160;system&#160;build&#160;on&#160;x86_64&#160;Linux,&#160;not</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>the&#160;aarch64&#160;AppImage&#160;named&#160;in&#160;the&#160;README.&#160;Qt&#160;ran&#160;offscreen</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>(`INTEGRACAD_QA_ISOLATED=1&#160;INTEGRACAD_QA_CLOSE=1&#160;QT_QPA_PLATFORM=offscreen`).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Result</code> | Starts the section “Result”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>`tests/freecad/integracad_techdraw_overflow.FCMacro`:&#160;**all&#160;13&#160;recorded&#160;checks</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code>true**&#160;(`integracad_techdraw_overflow.json`).&#160;The&#160;fixture&#160;has&#160;55+&#160;BOM,&#160;I/O&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code>UL&#160;508A&#160;rows&#160;with&#160;long&#160;manufacturer&#160;article&#160;numbers,&#160;plus&#160;12&#160;wires&#160;and&#160;8&#160;form</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code>submissions&#160;carrying&#160;40&#160;full&#160;UUIDs.&#160;It&#160;produced&#160;**16&#160;sheets**&#160;(219&#160;schedule</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>lines),&#160;all&#160;labelled&#160;`Sheet&#160;N&#160;of&#160;16`,&#160;16&#160;SVGs&#160;that&#160;parse&#160;and&#160;16&#160;non-empty&#160;PDFs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>##&#160;Independent&#160;checks&#160;(not&#160;part&#160;of&#160;the&#160;macro)</code> | Starts the section “Independent checks (not part of the macro)”. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Run&#160;on&#160;the&#160;exported&#160;PDFs&#160;with&#160;`pdftotext`&#160;and&#160;`pdftoppm`:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>-&#160;16&#160;PDFs,&#160;one&#160;A3&#160;page&#160;each;&#160;`Sheet&#160;1&#160;of&#160;16`&#160;through&#160;`Sheet&#160;16&#160;of&#160;16`&#160;all&#160;present.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code>-&#160;40&#160;distinct&#160;full&#160;UUIDs&#160;printed,&#160;every&#160;one&#160;intact&#160;on&#160;one&#160;line&#160;(none&#160;split).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>-&#160;Wires&#160;`W001`&#160;to&#160;`W012`&#160;and&#160;`Form&#160;01`&#160;to&#160;`Form&#160;08`&#160;all&#160;present;&#160;the&#160;25&#160;device</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>&#160;&#160;rows&#160;`DEV-001`&#160;to&#160;`DEV-025`&#160;and&#160;the&#160;signal&#160;rows&#160;are&#160;present.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code>-&#160;Visual&#160;inspection&#160;of&#160;sheets&#160;1,&#160;10&#160;and&#160;16&#160;(`2026-12-09-techdraw-overflow/`):</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>&#160;&#160;the&#160;schedule&#160;sits&#160;in&#160;its&#160;own&#160;band&#160;between&#160;the&#160;geometry&#160;frames&#160;and&#160;the&#160;title</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code>&#160;&#160;block;&#160;no&#160;text&#160;is&#160;clipped&#160;or&#160;overlaps&#160;a&#160;frame&#160;or&#160;the&#160;title&#160;block;&#160;long</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code>&#160;&#160;tokens&#160;fit&#160;within&#160;the&#160;page&#160;width&#160;and&#160;UUIDs&#160;wrap&#160;onto&#160;their&#160;own&#160;lines.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>##&#160;Unit&#160;coverage&#160;added</code> | Starts the section “Unit coverage added”. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>`test_full_uuids_in_wire_and_form_columns_are_printed_intact_across_sheets`</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code>builds&#160;20&#160;wires&#160;and&#160;15&#160;form&#160;submissions&#160;with&#160;full&#160;UUIDs&#160;and&#160;asserts&#160;every&#160;UUID</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code>survives&#160;pagination&#160;intact.&#160;A&#160;mutation&#160;check&#160;(a&#160;narrower&#160;wrapper&#160;that&#160;splits</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code>36-character&#160;tokens)&#160;makes&#160;it&#160;fail,&#160;so&#160;it&#160;is&#160;not&#160;vacuous.&#160;The&#160;older</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code>`test_55_rows_..._and_uuids_...`&#160;test&#160;never&#160;asserted&#160;a&#160;UUID,&#160;because&#160;the&#160;ids&#160;it</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code>builds&#160;are&#160;not&#160;printed&#160;in&#160;any&#160;schedule&#160;column.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>##&#160;Limits</code> | Starts the section “Limits”. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>-&#160;Only&#160;sheets&#160;1,&#160;10&#160;and&#160;16&#160;were&#160;inspected&#160;by&#160;eye;&#160;the&#160;rest&#160;were&#160;checked&#160;by</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code>&#160;&#160;extracted&#160;text.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code>-&#160;Wire&#160;rows&#160;in&#160;this&#160;fixture&#160;print&#160;`label&#160;&#124;&#160;status`,&#160;not&#160;endpoints,&#160;because&#160;the</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>&#160;&#160;fixture&#x27;s&#160;endpoints&#160;are&#160;not&#160;project&#160;records;&#160;the&#160;40&#160;UUIDs&#160;checked&#160;are&#160;the&#160;ones</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code>&#160;&#160;the&#160;schedule&#160;does&#160;print.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L44"></a>44 | <code>-&#160;Row&#160;text&#160;is&#160;small&#160;at&#160;A3&#160;(vector&#160;PDF&#160;text,&#160;legible&#160;when&#160;zoomed).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;The&#160;macro&#160;wrote&#160;its&#160;report&#160;but&#160;FreeCAD&#160;did&#160;not&#160;exit&#160;within&#160;280&#160;seconds&#160;under</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>&#160;&#160;offscreen&#160;Qt;&#160;the&#160;process&#160;was&#160;left&#160;to&#160;the&#160;timeout.&#160;Not&#160;investigated.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L47"></a>47 | <code>-&#160;Not&#160;run:&#160;the&#160;aarch64&#160;AppImage,&#160;or&#160;a&#160;visible-window&#160;run.&#160;Real-machine</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code>&#160;&#160;dimensional&#160;tolerance&#160;sign-off&#160;(R35)&#160;is&#160;out&#160;of&#160;scope.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
