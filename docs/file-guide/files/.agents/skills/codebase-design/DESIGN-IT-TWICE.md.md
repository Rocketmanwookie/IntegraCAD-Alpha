# .agents/skills/codebase-design/DESIGN-IT-TWICE.md

[Original file](../../../../../../.agents/skills/codebase-design/DESIGN-IT-TWICE.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Design It Twice. The companion lists its sections and direct file references.

Source SHA-256: `c222ab5a82e0405672eb9062d62496139a08828e45d07fc5f18e4952c10fac1a`. Size: 2,699 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/codebase-design/DEEPENING.md](DEEPENING.md.md) — literal reference on line 14.
- [.agents/skills/codebase-design/SKILL.md](SKILL.md.md) — literal reference on line 5.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 30.

Incoming imports and literal references from other scanned files:

- [.agents/skills/codebase-design/SKILL.md](SKILL.md.md) — literal reference on line 114.

## Document sections

- Design It Twice
- Process
- 1. Frame the problem space
- 2. Spawn sub-agents
- 3. Present and compare

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Design&#160;It&#160;Twice</code> | Starts the section “Design It Twice”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>When&#160;the&#160;user&#160;wants&#160;to&#160;explore&#160;alternative&#160;interfaces&#160;for&#160;a&#160;chosen&#160;deepening&#160;candidate,&#160;use&#160;this&#160;parallel&#160;sub-agent&#160;pattern.&#160;Based&#160;on&#160;&quot;Design&#160;It&#160;Twice&quot;&#160;(Ousterhout):&#160;your&#160;first&#160;idea&#160;is&#160;unlikely&#160;to&#160;be&#160;the&#160;best.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>Uses&#160;the&#160;vocabulary&#160;in&#160;[SKILL.md](SKILL.md):&#160;**module**,&#160;**interface**,&#160;**seam**,&#160;**adapter**,&#160;**leverage**.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>###&#160;1.&#160;Frame&#160;the&#160;problem&#160;space</code> | Starts the section “1. Frame the problem space”. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>Before&#160;spawning&#160;sub-agents,&#160;write&#160;a&#160;user-facing&#160;explanation&#160;of&#160;the&#160;problem&#160;space&#160;for&#160;the&#160;chosen&#160;candidate:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>-&#160;The&#160;constraints&#160;any&#160;new&#160;interface&#160;would&#160;need&#160;to&#160;satisfy</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;The&#160;dependencies&#160;it&#160;would&#160;rely&#160;on,&#160;and&#160;which&#160;category&#160;they&#160;fall&#160;into&#160;(see&#160;[DEEPENING.md](DEEPENING.md))</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>-&#160;A&#160;rough&#160;illustrative&#160;code&#160;sketch&#160;to&#160;ground&#160;the&#160;constraints,&#160;not&#160;a&#160;proposal,&#160;just&#160;a&#160;way&#160;to&#160;make&#160;the&#160;constraints&#160;concrete</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Show&#160;this&#160;to&#160;the&#160;user,&#160;then&#160;immediately&#160;proceed&#160;to&#160;Step&#160;2.&#160;The&#160;user&#160;reads&#160;and&#160;thinks&#160;while&#160;the&#160;sub-agents&#160;work&#160;in&#160;parallel.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>###&#160;2.&#160;Spawn&#160;sub-agents</code> | Starts the section “2. Spawn sub-agents”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>Spawn&#160;3+&#160;sub-agents&#160;in&#160;parallel,&#160;each&#160;with&#160;a&#160;fresh&#160;context&#160;window.&#160;Each&#160;must&#160;produce&#160;a&#160;**radically&#160;different**&#160;interface&#160;for&#160;the&#160;deepened&#160;module.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>Prompt&#160;each&#160;sub-agent&#160;with&#160;a&#160;separate&#160;technical&#160;brief&#160;(file&#160;paths,&#160;coupling&#160;details,&#160;dependency&#160;category&#160;from&#160;[DEEPENING.md](DEEPENING.md),&#160;what&#160;sits&#160;behind&#160;the&#160;seam).&#160;The&#160;brief&#160;is&#160;independent&#160;of&#160;the&#160;user-facing&#160;problem-space&#160;explanation&#160;in&#160;Step&#160;1.&#160;Give&#160;each&#160;agent&#160;a&#160;different&#160;design&#160;constraint:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>-&#160;Agent&#160;1:&#160;&quot;Minimize&#160;the&#160;interface:&#160;aim&#160;for&#160;1–3&#160;entry&#160;points&#160;max.&#160;Maximise&#160;leverage&#160;per&#160;entry&#160;point.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;Agent&#160;2:&#160;&quot;Maximise&#160;flexibility:&#160;support&#160;many&#160;use&#160;cases&#160;and&#160;extension.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>-&#160;Agent&#160;3:&#160;&quot;Optimise&#160;for&#160;the&#160;most&#160;common&#160;caller:&#160;make&#160;the&#160;default&#160;case&#160;trivial.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;Agent&#160;4&#160;(if&#160;applicable):&#160;&quot;Design&#160;around&#160;ports&#160;&amp;&#160;adapters&#160;for&#160;cross-seam&#160;dependencies.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>Include&#160;both&#160;[SKILL.md](SKILL.md)&#160;vocabulary&#160;and&#160;GLOSSARY.md&#160;vocabulary&#160;in&#160;the&#160;brief&#160;so&#160;each&#160;sub-agent&#160;names&#160;things&#160;consistently&#160;with&#160;the&#160;architecture&#160;language&#160;and&#160;the&#160;project&#x27;s&#160;domain&#160;language.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>Each&#160;sub-agent&#160;outputs:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>1.&#160;Interface&#160;(types,&#160;methods,&#160;params,&#160;plus&#160;invariants,&#160;ordering,&#160;error&#160;modes)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>2.&#160;Usage&#160;example&#160;showing&#160;how&#160;callers&#160;use&#160;it</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>3.&#160;What&#160;the&#160;implementation&#160;hides&#160;behind&#160;the&#160;seam</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>4.&#160;Dependency&#160;strategy&#160;and&#160;adapters&#160;(see&#160;[DEEPENING.md](DEEPENING.md))</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>5.&#160;Trade-offs:&#160;where&#160;leverage&#160;is&#160;high,&#160;where&#160;it&#x27;s&#160;thin</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>###&#160;3.&#160;Present&#160;and&#160;compare</code> | Starts the section “3. Present and compare”. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>Present&#160;designs&#160;sequentially&#160;so&#160;the&#160;user&#160;can&#160;absorb&#160;each&#160;one,&#160;then&#160;compare&#160;them&#160;in&#160;prose.&#160;Contrast&#160;by&#160;**depth**&#160;(leverage&#160;at&#160;the&#160;interface),&#160;**locality**&#160;(where&#160;change&#160;concentrates),&#160;and&#160;**seam&#160;placement**.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>After&#160;comparing,&#160;give&#160;your&#160;own&#160;recommendation:&#160;which&#160;design&#160;you&#160;think&#160;is&#160;strongest&#160;and&#160;why.&#160;If&#160;elements&#160;from&#160;different&#160;designs&#160;would&#160;combine&#160;well,&#160;propose&#160;a&#160;hybrid.&#160;Be&#160;opinionated:&#160;the&#160;user&#160;wants&#160;a&#160;strong&#160;read,&#160;not&#160;a&#160;menu.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
