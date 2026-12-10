# docs/agents/domain.md

[Original file](../../../../agents/domain.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Agent workflow instructions: Domain docs. The companion lists its sections and direct file references.

Source SHA-256: `b5793838ff3358f316e119ef6f974f130697a6711dcdde0442b1312f770aad55`. Size: 773 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [GLOSSARY.md](../../GLOSSARY.md.md) — literal reference on line 5.

Incoming imports and literal references from other scanned files:

- [AGENTS.md](../../AGENTS.md.md) — literal reference on line 13.

## Document sections

- Domain docs
- Read for the task
- Layout

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Domain&#160;docs</code> | Starts the section “Domain docs”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>##&#160;Read&#160;for&#160;the&#160;task</code> | Starts the section “Read for the task”. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>-&#160;Read&#160;the&#160;root&#160;`GLOSSARY.md`&#160;for&#160;IntegraCAD&#160;Alpha&#160;terms.&#160;If&#160;`GLOSSARY-MAP.md`&#160;is&#160;added&#160;later,&#160;follow&#160;it&#160;to&#160;the&#160;relevant&#160;context&#160;glossaries.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code>-&#160;Read&#160;relevant&#160;decisions&#160;in&#160;`docs/adr/`&#160;before&#160;changing&#160;the&#160;area&#160;they&#160;cover.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L7"></a>7 | <code>-&#160;Read&#160;`/home/egrantjr/.agents/GLOSSARY.md`&#160;for&#160;shared&#160;AI-assisted&#160;engineering&#160;vocabulary.&#160;Use&#160;the&#160;repository&#160;glossary&#160;for&#160;project-specific&#160;terms&#160;when&#160;wording&#160;differs.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>If&#160;a&#160;proposal&#160;conflicts&#160;with&#160;an&#160;ADR,&#160;identify&#160;the&#160;ADR&#160;and&#160;surface&#160;the&#160;conflict&#160;instead&#160;of&#160;silently&#160;overriding&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>##&#160;Layout</code> | Starts the section “Layout”. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>IntegraCAD&#160;Alpha&#160;is&#160;single-context:&#160;keep&#160;the&#160;project&#160;glossary&#160;at&#160;the&#160;repository&#160;root&#160;(`GLOSSARY.md`)&#160;and&#160;architecture&#160;decision&#160;records&#160;in&#160;the&#160;root&#160;`docs/adr/`&#160;directory.&#160;There&#160;is&#160;no&#160;context&#160;map&#160;or&#160;context-scoped&#160;ADR&#160;tree.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
