# README.md

[Original file](../../../README.md) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Introduces the workbench, its development status, review boundary, and starting documents.

Source SHA-256: `2d90e7ef1b9466f589e20e809ea03543d07050f39e23e44c779b6690f55f1e54`. Size: 1,650 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/AGENT_ROSTER.md](docs/AGENT_ROSTER.md.md) — literal reference on line 12.
- [docs/FILE_CLEANUP_AUDIT.md](docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 16.
- [docs/REQUIREMENTS_ACCEPTANCE.md](docs/REQUIREMENTS_ACCEPTANCE.md.md) — literal reference on line 11.
- [docs/STATUS.md](docs/STATUS.md.md) — literal reference on line 13.
- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 10.
- [docs/superpowers/specs/2026-11-06-integracad-alpha.md](docs/superpowers/specs/2026-11-06-integracad-alpha.md.md) — literal reference on line 9.

Incoming imports and literal references from other scanned files:

- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 42.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 35.

## Document sections

- IntegraCAD Alpha
- Project documents

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;IntegraCAD&#160;Alpha</code> | Starts the section “IntegraCAD Alpha”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>IntegraCAD&#160;Alpha&#160;is&#160;an&#160;industrial&#160;controls-design&#160;workbench&#160;for&#160;FreeCAD.&#160;Its&#160;intended&#160;workflow&#160;links&#160;machine&#160;terminals,&#160;signals,&#160;field&#160;wiring,&#160;Siemens&#160;hardware,&#160;control-panel&#160;layout&#160;and&#160;drawings,&#160;with&#160;portable&#160;submission/review&#160;exchange&#160;and&#160;locally&#160;recorded&#160;reviewer&#160;attribution.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>Development&#160;is&#160;in&#160;progress.&#160;This&#160;repository&#160;must&#160;not&#160;be&#160;described&#160;as&#160;production-ready&#160;until&#160;its&#160;requirement&#160;and&#160;engineering&#160;acceptance&#160;evidence&#160;has&#160;been&#160;recorded.&#160;The&#160;optional&#160;authenticated&#160;service&#160;is&#160;secondary;&#160;hosted&#160;internet&#160;operation&#160;is&#160;no&#160;longer&#160;required&#160;by&#160;the&#160;user.&#160;Source&#160;availability&#160;does&#160;not&#160;imply&#160;that&#160;a&#160;particular&#160;design&#160;has&#160;engineering&#160;approval.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Project&#160;documents</code> | Starts the section “Project documents”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;[Product&#160;specification](docs/superpowers/specs/2026-11-06-integracad-alpha.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;[Implementation&#160;plan](docs/superpowers/plans/2026-11-06-integracad-alpha.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;[Requirements&#160;and&#160;acceptance](docs/REQUIREMENTS_ACCEPTANCE.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;[Agent&#160;responsibilities](docs/AGENT_ROSTER.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>-&#160;[Project&#160;status](docs/STATUS.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;[Every-file&#160;guide&#160;and&#160;line-by-line&#160;code&#160;explanations](docs/file-guide/FILE_GUIDE.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>-&#160;[Interactive&#160;file&#160;mind&#160;map](docs/file-guide/MINDMAP.html)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code>-&#160;[Unnecessary-file&#160;audit](docs/FILE_CLEANUP_AUDIT.md)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>The&#160;approved&#160;primary&#160;validation&#160;runtime&#160;is&#160;the&#160;installed&#160;FreeCAD&#160;1.1.4&#160;AppImage.&#160;Compatibility&#160;with&#160;other&#160;requested&#160;versions&#160;must&#160;be&#160;demonstrated&#160;separately.&#160;Installation&#160;and&#160;service-operation&#160;instructions&#160;will&#160;be&#160;added&#160;against&#160;the&#160;delivered&#160;executable&#160;interfaces&#160;rather&#160;than&#160;guessed&#160;from&#160;the&#160;plan.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>The&#160;project&#160;license&#160;is&#160;MIT,&#160;selected&#160;by&#160;the&#160;user.&#160;Manufacturer&#160;models&#160;and&#160;reference&#160;publications&#160;retain&#160;their&#160;own&#160;licensing&#160;and&#160;redistribution&#160;conditions.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
