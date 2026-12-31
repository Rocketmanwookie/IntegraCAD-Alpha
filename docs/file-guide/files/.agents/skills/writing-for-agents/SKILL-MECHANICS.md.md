# .agents/skills/writing-for-agents/SKILL-MECHANICS.md

[Original file](../../../../../../.agents/skills/writing-for-agents/SKILL-MECHANICS.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Skill mechanics. The companion lists its sections and direct file references.

Source SHA-256: `c768e6307c7c10728c401c213f2c4ba71c542127eeb7ad2956aabd15a0fa0059`. Size: 2,629 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/writing-for-agents/SKILL.md](SKILL.md.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

- [.agents/skills/writing-for-agents/SKILL.md](SKILL.md.md) — literal reference on line 8.

## Document sections

- Skill mechanics
- Invocation
- Splitting by invocation
- Router skills

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Skill&#160;mechanics</code> | Starts the section “Skill mechanics”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>The&#160;skill-specific&#160;branch&#160;of&#160;[`writing-for-agents`](SKILL.md):&#160;what&#160;changes&#160;when&#160;the&#160;document&#160;is&#160;a&#160;skill&#160;(frontmatter,&#160;the&#160;invocation&#160;choice,&#160;and&#160;router&#160;skills).&#160;Everything&#160;else&#160;about&#160;writing&#160;it&#160;is&#160;the&#160;universal&#160;reference&#160;in&#160;`SKILL.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Invocation</code> | Starts the section “Invocation”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>Two&#160;choices,&#160;trading&#160;the&#160;two&#160;loads:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;A&#160;**model-invoked**&#160;skill&#160;keeps&#160;a&#160;`description`,&#160;so&#160;the&#160;agent&#160;can&#160;fire&#160;it&#160;autonomously,&#160;and&#160;other&#160;skills&#160;can&#160;reach&#160;it.&#160;You&#160;can&#160;still&#160;type&#160;its&#160;name:&#160;model-invocation&#160;always&#160;_includes_&#160;user&#160;reach;&#160;a&#160;description&#160;only&#160;ever&#160;adds&#160;agent&#160;discovery,&#160;never&#160;removes&#160;the&#160;human&#x27;s.&#160;The&#160;description&#160;is&#160;the&#160;skill&#x27;s&#160;top-level&#160;context&#160;pointer,&#160;forced&#160;to&#160;stay&#160;loaded&#160;at&#160;all&#160;times:&#160;permanent&#160;context&#160;load&#160;in&#160;exchange&#160;for&#160;discoverability.&#160;A&#160;model-invoked&#160;skill&#160;whose&#160;content&#160;is&#160;all&#160;reference&#160;is&#160;also&#160;one&#160;home&#160;for&#160;shared&#160;reference:&#160;another&#160;skill&#160;can&#160;invoke&#160;it,&#160;so&#160;reference&#160;needed&#160;by&#160;several&#160;skills&#160;lives&#160;in&#160;one&#160;place.&#160;Mechanics:&#160;omit&#160;`disable-model-invocation`,&#160;and&#160;write&#160;a&#160;model-facing&#160;description&#160;carrying&#160;the&#160;trigger&#160;branches&#160;(the&#160;pointer-writing&#160;rules&#160;in&#160;`SKILL.md`&#160;apply&#160;in&#160;full).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;A&#160;**user-invoked**&#160;skill&#160;strips&#160;the&#160;description&#160;from&#160;the&#160;agent&#x27;s&#160;reach:&#160;only&#160;the&#160;human&#160;typing&#160;its&#160;name&#160;can&#160;invoke&#160;it,&#160;and&#160;no&#160;other&#160;skill&#160;can.&#160;Zero&#160;context&#160;load,&#160;but&#160;it&#160;spends&#160;cognitive&#160;load:&#160;you&#160;are&#160;the&#160;index&#160;that&#160;must&#160;remember&#160;it&#160;exists.&#160;Mechanics:&#160;set&#160;`disable-model-invocation:&#160;true`;&#160;the&#160;`description`&#160;becomes&#160;human-facing:&#160;a&#160;one-line&#160;summary,&#160;trigger&#160;lists&#160;stripped.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>Pick&#160;model-invocation&#160;only&#160;when&#160;the&#160;agent&#160;must&#160;reach&#160;the&#160;skill&#160;on&#160;its&#160;own,&#160;or&#160;another&#160;skill&#160;must.&#160;If&#160;it&#160;only&#160;ever&#160;fires&#160;by&#160;hand,&#160;make&#160;it&#160;user-invoked&#160;and&#160;pay&#160;no&#160;context&#160;load.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>Shared&#160;reference&#160;that&#160;two&#160;user-invoked&#160;skills&#160;both&#160;need&#160;can&#160;live&#160;in&#160;neither:&#160;with&#160;no&#160;descriptions,&#160;neither&#160;can&#160;fire&#160;the&#160;other.&#160;Push&#160;it&#160;to&#160;a&#160;plain&#160;file&#160;outside&#160;the&#160;skill&#160;system:&#160;external&#160;reference&#160;any&#160;skill&#160;can&#160;point&#160;at.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>##&#160;Splitting&#160;by&#160;invocation</code> | Starts the section “Splitting by invocation”. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>The&#160;invocation&#160;cut&#160;of&#160;splitting&#160;(the&#160;sequence&#160;cut&#160;lives&#160;in&#160;`SKILL.md`):&#160;split&#160;off&#160;a&#160;model-invoked&#160;skill&#160;when&#160;you&#160;have&#160;a&#160;distinct&#160;leading&#160;word&#160;that&#160;should&#160;trigger&#160;it&#160;on&#160;its&#160;own&#160;(a&#160;trigger&#160;word&#160;you&#160;actually&#160;use&#160;in&#160;your&#160;prompts),&#160;or&#160;another&#160;skill&#160;must&#160;reach&#160;it.&#160;You&#160;pay&#160;context&#160;load&#160;for&#160;the&#160;new&#160;always-loaded&#160;description,&#160;so&#160;that&#160;independent&#160;reach&#160;has&#160;to&#160;be&#160;worth&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>##&#160;Router&#160;skills</code> | Starts the section “Router skills”. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>When&#160;user-invoked&#160;skills&#160;multiply&#160;past&#160;what&#160;you&#160;can&#160;remember,&#160;that&#160;piled-up&#160;cognitive&#160;load&#160;is&#160;cured&#160;by&#160;a&#160;**router&#160;skill**:&#160;one&#160;user-invoked&#160;skill&#160;that&#160;names&#160;the&#160;others&#160;and&#160;when&#160;to&#160;reach&#160;for&#160;each,&#160;so&#160;the&#160;human&#160;has&#160;one&#160;skill&#160;to&#160;remember&#160;instead&#160;of&#160;many.&#160;It&#160;can&#160;only&#160;hint,&#160;never&#160;fire&#160;them:&#160;user-invoked&#160;skills&#160;have&#160;no&#160;description,&#160;so&#160;nothing&#160;but&#160;the&#160;human&#160;can&#160;reach&#160;them.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
