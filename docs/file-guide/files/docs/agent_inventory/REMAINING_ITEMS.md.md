# docs/agent_inventory/REMAINING_ITEMS.md

[Original file](../../../../agent_inventory/REMAINING_ITEMS.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Remaining IntegraCAD Alpha items. The companion lists its sections and direct file references.

Source SHA-256: `c811e7abd0ec682d84dfde61ce8381164bce42a0cc9dd1b49369e071ebbf7e8a`. Size: 4,608 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/ControlPanelStandard.md](../ControlPanelStandard.md.md) — literal reference on line 27.
- [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](../STANDARDS_GUARDRAILS_AND_GAPS.md.md) — literal reference on line 28.
- [docs/STATUS.md](../STATUS.md.md) — literal reference on line 3.
- [docs/evidence/integracad_icons.json](../evidence/integracad_icons.json.md) — literal reference on line 24.
- [docs/evidence/integracad_import_formats.json](../evidence/integracad_import_formats.json.md) — literal reference on line 26.
- [docs/evidence/integracad_persistence_e2e.json](../evidence/integracad_persistence_e2e.json.md) — literal reference on line 25.

Incoming imports and literal references from other scanned files:

- [docs/FILE_CLEANUP_AUDIT.md](../FILE_CLEANUP_AUDIT.md.md) — literal reference on line 90.
- [docs/RESTART_HANDOFF.md](../RESTART_HANDOFF.md.md) — literal reference on line 91.
- [docs/agent_inventory/README.md](README.md.md) — literal reference on line 15.

## Document sections

- Remaining IntegraCAD Alpha items
- Corrected user workflow
- Remaining work (Reconciled 2026-11-23 against `main` and GitHub Issues `#1`–`#9`)
- Current evidence snapshot

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Remaining&#160;IntegraCAD&#160;Alpha&#160;items</code> | Starts the section “Remaining IntegraCAD Alpha items”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>&gt;&#160;**Dated&#160;snapshot,&#160;not&#160;current&#160;status.**&#160;This&#160;file&#160;records&#160;the&#160;inventory&#160;generated&#160;2026-11-07&#160;and&#160;is&#160;kept&#160;for&#160;provenance.&#160;Its&#160;gate&#160;tables&#160;and&#160;counts&#160;are&#160;not&#160;updated.&#160;Current&#160;project&#160;status&#160;is&#160;in&#160;[`../STATUS.md`](../STATUS.md);&#160;current&#160;tasks&#160;are&#160;in&#160;[GitHub&#160;Issues](https://github.com/Rocketmanwookie/IntegraCAD-Alpha/issues).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Corrected&#160;user&#160;workflow</code> | Starts the section “Corrected user workflow”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>1.&#160;Project&#160;Intake&#160;/&#160;Project&#160;Information&#160;Discovery</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>2.&#160;Signal/I/O&#160;definition&#160;—&#160;requirements&#160;determine&#160;the&#160;hardware&#160;needed</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>3.&#160;Hardware&#160;selection</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>4.&#160;Terminal&#160;Definition&#160;per&#160;selected&#160;hardware</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>5.&#160;CAD&#160;Import,&#160;with&#160;the&#160;selected&#160;hardware&#160;datasheets/CAD&#160;files</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>6.&#160;Panel&#160;Layout,&#160;after&#160;the&#160;actual&#160;contents&#160;are&#160;known</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>7.&#160;Wiring&#160;and&#160;route/length&#160;estimates</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>8.&#160;Circuit&#160;definition&#160;and&#160;ladder&#160;diagrams</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>9.&#160;Safety&#160;definition/review&#160;(can&#160;proceed&#160;in&#160;parallel&#160;with&#160;appropriate&#160;hardware/circuit&#160;work;&#160;complete&#160;before&#160;final&#160;safety&#160;sheets)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code>10.&#160;Drawings/Export&#160;Project</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>This&#160;sequence&#160;supersedes&#160;the&#160;previous&#160;proposed&#160;sequence.&#160;The&#160;current&#160;working-tree&#160;GUI&#160;toolbar&#160;order&#160;and&#160;documentation&#160;still&#160;need&#160;to&#160;be&#160;aligned&#160;to&#160;this&#160;latest&#160;user&#160;direction.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>##&#160;Remaining&#160;work&#160;(Reconciled&#160;2026-11-23&#160;against&#160;`main`&#160;and&#160;GitHub&#160;Issues&#160;`#1`–`#9`)</code> | Starts the section “Remaining work (Reconciled 2026-11-23 against `main` and GitHub Issues `#1`–`#9`)”. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>&#124;&#160;ID&#160;&#124;&#160;Priority&#160;&#124;&#160;Status&#160;&#124;&#160;Item&#160;&#124;&#160;Closure&#160;/&#160;Tracking&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L23"></a>23 | <code>&#124;---&#124;---&#124;---&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L24"></a>24 | <code>&#124;&#160;R-01&#160;&#124;&#160;high&#160;&#124;&#160;**Resolved&#160;(Gate&#160;1)**&#160;&#124;&#160;**Align&#160;UI,&#160;toolbar&#160;and&#160;walkthroughs&#160;to&#160;governing&#160;workflow**&#160;&#124;&#160;Verified&#160;`30/30`&#160;live&#160;commands&#160;and&#160;exact&#160;Workflow/Designer&#160;`QToolBar`&#160;order&#160;in&#160;FreeCAD&#160;1.1.4&#160;(`docs/evidence/integracad_icons.json`).&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L25"></a>25 | <code>&#124;&#160;R-02&#160;&#124;&#160;high&#160;&#124;&#160;**Partial&#160;—&#160;Real&#160;EPLAN&#160;Verified&#160;(Gate&#160;2)**&#160;&#124;&#160;**Obtain&#160;and&#160;verify&#160;real&#160;electro-enhanced&#160;CAD&#160;and&#160;datasheets**&#160;&#124;&#160;Real&#160;Siemens&#160;`6ES7212-1AG50-0XB0`&#160;EPLAN&#160;`connectionpoints.xml`/`part.xml`&#160;extraction&#160;verified&#160;(`23`&#160;terminals,&#160;`docs/evidence/integracad_persistence_e2e.json`).&#160;Remaining&#160;`.stp`-only&#160;vendor&#160;models&#160;still&#160;need&#160;manual/EPLAN&#160;mapping&#160;per&#160;BOM.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L26"></a>26 | <code>&#124;&#160;R-03&#160;&#124;&#160;high&#160;&#124;&#160;**Resolved&#160;(Gate&#160;2)**&#160;&#124;&#160;**Resolve&#160;IGES&#160;native&#160;import&#160;failure**&#160;&#124;&#160;Routed&#160;`.iges`/`.igs`&#160;through&#160;`Part.insert`&#160;with&#160;header&#160;guard;&#160;STEP/IGES/IGS/FCStd&#160;+&#160;corrupt/empty&#160;rollback&#160;verified&#160;`ok=true`&#160;(`docs/evidence/integracad_import_formats.json`).&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L27"></a>27 | <code>&#124;&#160;R-04&#160;&#124;&#160;high&#160;&#124;&#160;**Open&#160;(`#6`&#160;+&#160;human&#160;catalog)**&#160;&#124;&#160;**Expand&#160;and&#160;verify&#160;the&#160;project&#160;hardware&#160;catalog**&#160;&#124;&#160;`docs/ControlPanelStandard.md`&#160;defines&#160;all&#160;13&#160;subsystems&#160;and&#160;industry-leader&#160;categories;&#160;implementation&#160;tracked&#160;in&#160;`#6`,&#160;real&#160;vendor&#160;catalog&#160;population&#160;remains&#160;human-reviewed.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L28"></a>28 | <code>&#124;&#160;R-05&#160;&#124;&#160;high&#160;&#124;&#160;**Open&#160;(`#3`,&#160;`#4`&#160;+&#160;human&#160;rules)**&#160;&#124;&#160;**Supply&#160;reviewed&#160;engineering&#160;rule&#160;data,&#160;UL&#160;508A&#160;Listing&#160;Gate,&#160;and&#160;Standards&#160;Profile&#160;Guardrails**&#160;&#124;&#160;Guardrails&#160;&amp;&#160;gaps&#160;documented&#160;in&#160;`docs/STANDARDS_GUARDRAILS_AND_GAPS.md`;&#160;software&#160;gates&#160;tracked&#160;in&#160;`#3`&#160;and&#160;`#4`;&#160;missing&#160;primary&#160;normative&#160;texts&#160;(UL&#160;508A&#160;Ed.&#160;3,&#160;NFPA&#160;79:2024,&#160;NFPA&#160;496)&#160;remain&#160;human&#160;verification&#160;gates.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L29"></a>29 | <code>&#124;&#160;R-06&#160;&#124;&#160;medium&#160;&#124;&#160;**Resolved&#160;(Gate&#160;3)**&#160;&#124;&#160;**Persist&#160;calculation&#160;evidence&#160;and&#160;stale-result&#160;state**&#160;&#124;&#160;Versioned&#160;`CI_Calculation`,&#160;stale&#160;detection,&#160;SCCR&#160;preconditions,&#160;and&#160;`calculations.csv`/`engineering_review.json`&#160;export&#160;verified&#160;(`11aa7b7`,&#160;`docs/evidence/integracad_persistence_e2e.json`).&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L30"></a>30 | <code>&#124;&#160;R-07&#160;&#124;&#160;high&#160;&#124;&#160;**Open&#160;(`#5`,&#160;`#6`,&#160;`#9`&#160;+&#160;human&#160;acceptance)**&#160;&#124;&#160;**Complete&#160;Controlled&#160;Loads&#160;/&#160;Configurator&#160;and&#160;real-machine&#160;acceptance&#160;cases**&#160;&#124;&#160;Software&#160;slices&#160;tracked&#160;in&#160;`#5`,&#160;`#6`,&#160;`#9`;&#160;full&#160;real-machine&#160;acceptance&#160;and&#160;safety&#160;review&#160;remain&#160;human-signed&#160;gates.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L31"></a>31 | <code>&#124;&#160;R-08&#160;&#124;&#160;high&#160;&#124;&#160;**Open&#160;(`#7`,&#160;`#8`&#160;+&#160;human&#160;fab&#160;review)**&#160;&#124;&#160;**Close&#160;Acceptance&#160;Documentation&#160;Package&#160;&amp;&#160;TechDraw&#160;overflow&#160;acceptance**&#160;&#124;&#160;Software&#160;slices&#160;tracked&#160;in&#160;`#7`&#160;and&#160;`#8`;&#160;real-machine&#160;fabrication&#160;dimensions&#160;remain&#160;human&#160;engineering&#160;review.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L32"></a>32 | <code>&#124;&#160;R-09&#160;&#124;&#160;high&#160;&#124;&#160;**Resolved&#160;(`#1`&#160;closed,&#160;`main`&#160;pushed)**&#160;&#124;&#160;**Reconcile&#160;evidence/docs,&#160;fix&#160;packager,&#160;commit&#160;and&#160;push**&#160;&#124;&#160;Duplicate&#160;`BUILD_INFO.json`&#160;ZIP&#160;bug&#160;fixed&#160;(`#1`,&#160;`f36ffe5`);&#160;`main`&#160;synced&#160;to&#160;`origin/main`;&#160;clean&#160;release&#160;ZIP&#160;build&#160;occurs&#160;after&#160;remaining&#160;gates&#160;close.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L33"></a>33 | <code>&#124;&#160;R-10&#160;&#124;&#160;medium&#160;&#124;&#160;**Open&#160;(human&#160;compat)**&#160;&#124;&#160;**Verify&#160;supported&#160;FreeCAD/add-on&#160;compatibility&#160;and&#160;package&#160;assets**&#160;&#124;&#160;FreeCAD&#160;1.1.4&#160;verified&#160;for&#160;core&#160;gates;&#160;older&#160;versions&#160;and&#160;clean&#160;Addon&#160;Manager&#160;install&#160;walkthrough&#160;remain&#160;open&#160;before&#160;release.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>##&#160;Current&#160;evidence&#160;snapshot</code> | Starts the section “Current evidence snapshot”. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>-&#160;Latest&#160;verified&#160;unit&#160;suite&#160;on&#160;`main`&#160;(`f36ffe5`):&#160;**224&#160;tests&#160;passed**&#160;(`-W&#160;error::ResourceWarning`).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>-&#160;Live&#160;FreeCAD&#160;1.1.4&#160;verified&#160;evidence:&#160;`integracad_icons.json`&#160;(`30/30`),&#160;`integracad_import_formats.json`&#160;(`ok=true`),&#160;`integracad_persistence_e2e.json`&#160;(`14/14`,&#160;real&#160;Siemens&#160;`6ES7212-1AG50-0XB0`).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>-&#160;Active&#160;software&#160;tickets&#160;live&#160;on&#160;GitHub&#160;(`Rocketmanwookie/IntegraCAD-Alpha`,&#160;`#2`–`#9`);&#160;human&#160;engineering/release&#160;gates&#160;remain&#160;openly&#160;tracked.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
