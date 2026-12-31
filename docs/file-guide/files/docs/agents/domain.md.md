# docs/agents/domain.md

[Original file](../../../../agents/domain.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Agent workflow instructions: Domain docs. The companion lists its sections and direct file references.

Source SHA-256: `19714fb18f0fa798307e3c091d133ebd267c7e11b1bf288f2a022bc4a49d23fc`. Size: 2,109 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [GLOSSARY.md](../../GLOSSARY.md.md) — literal reference on line 7.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](../../.agents/skills/setup-matt-pocock-skills/SKILL.md.md) — literal reference on line 25.
- [AGENTS.md](../../AGENTS.md.md) — literal reference on line 24.
- [CLAUDE.md](../../CLAUDE.md.md) — literal reference on line 24.

## Document sections

- Domain docs
- Read for the task
- Layout
- Use the glossary's vocabulary
- Flag ADR conflicts

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Domain&#160;docs</code> | Starts the section “Domain docs”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>How&#160;the&#160;engineering&#160;skills&#160;use&#160;IntegraCAD&#160;Alpha&#x27;s&#160;domain&#160;documentation&#160;when&#160;exploring&#160;the&#160;codebase.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Read&#160;for&#160;the&#160;task</code> | Starts the section “Read for the task”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;Read&#160;the&#160;root&#160;`GLOSSARY.md`&#160;for&#160;IntegraCAD&#160;Alpha&#160;terms.&#160;If&#160;`GLOSSARY-MAP.md`&#160;is&#160;added&#160;later,&#160;follow&#160;it&#160;to&#160;the&#160;relevant&#160;context&#160;glossaries.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;Read&#160;relevant&#160;decisions&#160;in&#160;`docs/adr/`&#160;before&#160;changing&#160;the&#160;area&#160;they&#160;cover.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>-&#160;Read&#160;`/home/egrantjr/.agents/GLOSSARY.md`&#160;for&#160;shared&#160;AI-assisted&#160;engineering&#160;vocabulary.&#160;Use&#160;the&#160;repository&#160;glossary&#160;for&#160;project-specific&#160;terms&#160;when&#160;wording&#160;differs.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>If&#160;any&#160;of&#160;these&#160;files&#160;don&#x27;t&#160;exist,&#160;**proceed&#160;silently**.&#160;Don&#x27;t&#160;flag&#160;their&#160;absence&#160;or&#160;suggest&#160;creating&#160;them&#160;upfront.&#160;The&#160;`/domain-modeling`&#160;skill&#160;(reached&#160;via&#160;`/grill-with-docs`&#160;and&#160;`/improve-codebase-architecture`)&#160;creates&#160;them&#160;when&#160;terms&#160;or&#160;decisions&#160;actually&#160;get&#160;resolved.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>##&#160;Layout</code> | Starts the section “Layout”. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>IntegraCAD&#160;Alpha&#160;is&#160;single-context:&#160;keep&#160;the&#160;project&#160;glossary&#160;at&#160;the&#160;repository&#160;root&#160;(`GLOSSARY.md`)&#160;and&#160;architecture&#160;decision&#160;records&#160;in&#160;the&#160;root&#160;`docs/adr/`&#160;directory.&#160;There&#160;is&#160;no&#160;context&#160;map&#160;or&#160;context-scoped&#160;ADR&#160;tree.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>```</code> | Opens a literal example/code block. |
| <a id="L18"></a>18 | <code>/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code>├──&#160;GLOSSARY.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code>├──&#160;docs/adr/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L21"></a>21 | <code>│&#160;&#160;&#160;├──&#160;0001-acceptance-documentation-not-certification.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>│&#160;&#160;&#160;└──&#160;...</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L23"></a>23 | <code>└──&#160;integracad/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L24"></a>24 | <code>```</code> | Closes the literal example/code block. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>If&#160;the&#160;project&#160;ever&#160;splits&#160;into&#160;several&#160;bounded&#160;contexts,&#160;add&#160;a&#160;root&#160;`GLOSSARY-MAP.md`&#160;pointing&#160;to&#160;one&#160;`GLOSSARY.md`&#160;per&#160;context,&#160;and&#160;keep&#160;context-specific&#160;ADRs&#160;in&#160;`&lt;context&gt;/docs/adr/`&#160;beside&#160;system-wide&#160;ones&#160;in&#160;the&#160;root&#160;`docs/adr/`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>##&#160;Use&#160;the&#160;glossary&#x27;s&#160;vocabulary</code> | Starts the section “Use the glossary&#x27;s vocabulary”. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>When&#160;your&#160;output&#160;names&#160;a&#160;domain&#160;concept&#160;(an&#160;issue&#160;title,&#160;a&#160;refactor&#160;proposal,&#160;a&#160;hypothesis,&#160;a&#160;test&#160;name),&#160;use&#160;the&#160;term&#160;as&#160;defined&#160;in&#160;`GLOSSARY.md`.&#160;Don&#x27;t&#160;drift&#160;to&#160;synonyms&#160;the&#160;glossary&#160;explicitly&#160;avoids.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>If&#160;the&#160;concept&#160;you&#160;need&#160;isn&#x27;t&#160;in&#160;the&#160;glossary&#160;yet,&#160;that&#x27;s&#160;a&#160;signal:&#160;either&#160;you&#x27;re&#160;inventing&#160;language&#160;the&#160;project&#160;doesn&#x27;t&#160;use&#160;(reconsider)&#160;or&#160;there&#x27;s&#160;a&#160;real&#160;gap&#160;(note&#160;it&#160;for&#160;`/domain-modeling`).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>##&#160;Flag&#160;ADR&#160;conflicts</code> | Starts the section “Flag ADR conflicts”. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>If&#160;a&#160;proposal&#160;conflicts&#160;with&#160;an&#160;ADR,&#160;identify&#160;the&#160;ADR&#160;and&#160;surface&#160;the&#160;conflict&#160;instead&#160;of&#160;silently&#160;overriding&#160;it:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>&gt;&#160;_Contradicts&#160;ADR-0001&#160;(acceptance&#160;documentation,&#160;not&#160;certification),&#160;but&#160;worth&#160;reopening&#160;because…_</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
