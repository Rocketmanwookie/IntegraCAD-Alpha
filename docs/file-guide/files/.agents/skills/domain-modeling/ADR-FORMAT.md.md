# .agents/skills/domain-modeling/ADR-FORMAT.md

[Original file](../../../../../../.agents/skills/domain-modeling/ADR-FORMAT.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: ADR Format. The companion lists its sections and direct file references.

Source SHA-256: `76f8be226ec34c6dbc298f6cdecade75f012b30001ff13cf0ca3a620761656b4`. Size: 2,981 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/domain-modeling/SKILL.md](SKILL.md.md) — literal reference on line 74.

## Document sections

- ADR Format
- Template
- {Short title of the decision}
- Optional sections
- When a decision changes
- Numbering
- When to offer an ADR
- What qualifies

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;ADR&#160;Format</code> | Starts the section “ADR Format”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>ADRs&#160;live&#160;in&#160;`docs/adr/`&#160;and&#160;use&#160;sequential&#160;numbering:&#160;`0001-slug.md`,&#160;`0002-slug.md`,&#160;etc.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>Create&#160;the&#160;`docs/adr/`&#160;directory&#160;lazily:&#160;only&#160;when&#160;the&#160;first&#160;ADR&#160;is&#160;needed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Template</code> | Starts the section “Template”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>```md</code> | Opens a literal example/code block. |
| <a id="L10"></a>10 | <code>#&#160;{Short&#160;title&#160;of&#160;the&#160;decision}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>{1-3&#160;sentences:&#160;what&#x27;s&#160;the&#160;context,&#160;what&#160;did&#160;we&#160;decide,&#160;and&#160;why.}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>```</code> | Closes the literal example/code block. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>That&#x27;s&#160;it.&#160;An&#160;ADR&#160;can&#160;be&#160;a&#160;single&#160;paragraph.&#160;The&#160;value&#160;is&#160;in&#160;recording&#160;*that*&#160;a&#160;decision&#160;was&#160;made&#160;and&#160;*why*,&#160;not&#160;in&#160;filling&#160;out&#160;sections.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Optional&#160;sections</code> | Starts the section “Optional sections”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Only&#160;include&#160;these&#160;when&#160;they&#160;add&#160;genuine&#160;value.&#160;Most&#160;ADRs&#160;won&#x27;t&#160;need&#160;them.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>-&#160;**Considered&#160;Options**:&#160;only&#160;when&#160;the&#160;rejected&#160;alternatives&#160;are&#160;worth&#160;remembering</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;**Consequences**:&#160;only&#160;when&#160;non-obvious&#160;downstream&#160;effects&#160;need&#160;to&#160;be&#160;called&#160;out</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>##&#160;When&#160;a&#160;decision&#160;changes</code> | Starts the section “When a decision changes”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>The&#160;code&#160;says&#160;_what_&#160;the&#160;app&#160;does,&#160;and&#160;stays&#160;the&#160;source&#160;of&#160;truth&#160;for&#160;it.&#160;An&#160;ADR&#160;adds&#160;_why_.&#160;When&#160;the&#160;code&#160;moves&#160;on&#160;from&#160;an&#160;ADR,&#160;write&#160;a&#160;new&#160;ADR&#160;for&#160;the&#160;new&#160;decision,&#160;list&#160;the&#160;old&#160;approach&#160;in&#160;its&#160;Considered&#160;Options&#160;(&quot;we&#160;did&#160;this,&#160;and&#160;dropped&#160;it,&#160;because...&quot;),&#160;and&#160;delete&#160;the&#160;old&#160;ADR.&#160;Git&#160;keeps&#160;it.&#160;Also&#160;delete&#160;any&#160;ADR&#160;that&#160;fails&#160;the&#160;bar&#160;below.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>##&#160;Numbering</code> | Starts the section “Numbering”. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>Scan&#160;`docs/adr/`&#160;for&#160;the&#160;highest&#160;existing&#160;number&#160;and&#160;increment&#160;by&#160;one.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>##&#160;When&#160;to&#160;offer&#160;an&#160;ADR</code> | Starts the section “When to offer an ADR”. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>All&#160;three&#160;of&#160;these&#160;must&#160;be&#160;true:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>1.&#160;**Hard&#160;to&#160;reverse**:&#160;the&#160;cost&#160;of&#160;changing&#160;your&#160;mind&#160;later&#160;is&#160;meaningful</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>2.&#160;**Surprising&#160;without&#160;context**:&#160;a&#160;future&#160;reader&#160;will&#160;look&#160;at&#160;the&#160;code&#160;and&#160;wonder&#160;&quot;why&#160;on&#160;earth&#160;did&#160;they&#160;do&#160;it&#160;this&#160;way?&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>3.&#160;**The&#160;result&#160;of&#160;a&#160;real&#160;trade-off**:&#160;there&#160;were&#160;genuine&#160;alternatives&#160;and&#160;you&#160;picked&#160;one&#160;for&#160;specific&#160;reasons</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>If&#160;a&#160;decision&#160;is&#160;easy&#160;to&#160;reverse,&#160;skip&#160;it:&#160;you&#x27;ll&#160;just&#160;reverse&#160;it.&#160;If&#160;it&#x27;s&#160;not&#160;surprising,&#160;nobody&#160;will&#160;wonder&#160;why.&#160;If&#160;there&#160;was&#160;no&#160;real&#160;alternative,&#160;there&#x27;s&#160;nothing&#160;to&#160;record&#160;beyond&#160;&quot;we&#160;did&#160;the&#160;obvious&#160;thing.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>###&#160;What&#160;qualifies</code> | Starts the section “What qualifies”. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>-&#160;**Architectural&#160;shape.**&#160;&quot;We&#x27;re&#160;using&#160;a&#160;monorepo.&quot;&#160;&quot;The&#160;write&#160;model&#160;is&#160;event-sourced,&#160;the&#160;read&#160;model&#160;is&#160;projected&#160;into&#160;Postgres.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;**Integration&#160;patterns&#160;between&#160;contexts.**&#160;&quot;Ordering&#160;and&#160;Billing&#160;communicate&#160;via&#160;domain&#160;events,&#160;not&#160;synchronous&#160;HTTP.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>-&#160;**Technology&#160;choices&#160;that&#160;carry&#160;lock-in.**&#160;Database,&#160;message&#160;bus,&#160;auth&#160;provider,&#160;deployment&#160;target.&#160;Not&#160;every&#160;library:&#160;just&#160;the&#160;ones&#160;that&#160;would&#160;take&#160;a&#160;quarter&#160;to&#160;swap&#160;out.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code>-&#160;**Boundary&#160;and&#160;scope&#160;decisions.**&#160;&quot;Customer&#160;data&#160;is&#160;owned&#160;by&#160;the&#160;Customer&#160;context;&#160;other&#160;contexts&#160;reference&#160;it&#160;by&#160;ID&#160;only.&quot;&#160;The&#160;explicit&#160;no-s&#160;are&#160;as&#160;valuable&#160;as&#160;the&#160;yes-s.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code>-&#160;**Deliberate&#160;deviations&#160;from&#160;the&#160;obvious&#160;path.**&#160;&quot;We&#x27;re&#160;using&#160;manual&#160;SQL&#160;instead&#160;of&#160;an&#160;ORM&#160;because&#160;X.&quot;&#160;Anything&#160;where&#160;a&#160;reasonable&#160;reader&#160;would&#160;assume&#160;the&#160;opposite.&#160;These&#160;stop&#160;the&#160;next&#160;engineer&#160;from&#160;&quot;fixing&quot;&#160;something&#160;that&#160;was&#160;deliberate.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L49"></a>49 | <code>-&#160;**Constraints&#160;not&#160;visible&#160;in&#160;the&#160;code.**&#160;&quot;We&#160;can&#x27;t&#160;use&#160;AWS&#160;because&#160;of&#160;compliance&#160;requirements.&quot;&#160;&quot;Response&#160;times&#160;must&#160;be&#160;under&#160;200ms&#160;because&#160;of&#160;the&#160;partner&#160;API&#160;contract.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L50"></a>50 | <code>-&#160;**Rejected&#160;alternatives&#160;when&#160;the&#160;rejection&#160;is&#160;non-obvious.**&#160;If&#160;you&#160;considered&#160;GraphQL&#160;and&#160;picked&#160;REST&#160;for&#160;subtle&#160;reasons,&#160;record&#160;it;&#160;otherwise&#160;someone&#160;will&#160;suggest&#160;GraphQL&#160;again&#160;in&#160;six&#160;months.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
