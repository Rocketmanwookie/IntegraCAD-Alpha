# .agents/skills/prototype/SKILL.md

[Original file](../../../../../../.agents/skills/prototype/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Prototype. The companion lists its sections and direct file references.

Source SHA-256: `04a5df3294f0af9d45607555c356cb80853ae13c6e93cfa5eb7eb8f8e22aff7a`. Size: 2,603 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/prototype/LOGIC.md](LOGIC.md.md) — literal reference on line 14.
- [.agents/skills/prototype/UI.md](UI.md.md) — literal reference on line 15.

Incoming imports and literal references from other scanned files:

- [.agents/skills/prototype/LOGIC.md](LOGIC.md.md) — literal reference on line 58.
- [.agents/skills/prototype/UI.md](UI.md.md) — literal reference on line 100.

## Document sections

- Prototype
- Pick a branch
- Rules that apply to both

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;prototype</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Build&#160;a&#160;throwaway&#160;prototype&#160;to&#160;answer&#160;a&#160;design&#160;question.&#160;Use&#160;when&#160;the&#160;user&#160;wants&#160;to&#160;sanity-check&#160;whether&#160;a&#160;state&#160;model&#160;or&#160;logic&#160;feels&#160;right,&#160;or&#160;explore&#160;what&#160;a&#160;UI&#160;should&#160;look&#160;like.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Prototype</code> | Starts the section “Prototype”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>A&#160;prototype&#160;is&#160;**throwaway&#160;code&#160;that&#160;answers&#160;a&#160;question**.&#160;The&#160;question&#160;decides&#160;the&#160;shape.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>##&#160;Pick&#160;a&#160;branch</code> | Starts the section “Pick a branch”. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>Identify&#160;which&#160;question&#160;is&#160;being&#160;answered,&#160;using&#160;the&#160;user&#x27;s&#160;prompt,&#160;the&#160;surrounding&#160;code,&#160;or&#160;by&#160;asking&#160;if&#160;the&#160;user&#160;is&#160;around:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>-&#160;**&quot;Does&#160;this&#160;logic&#160;/&#160;state&#160;model&#160;feel&#160;right?&quot;**&#160;→&#160;read&#160;[LOGIC.md](LOGIC.md).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>-&#160;**&quot;What&#160;should&#160;this&#160;look&#160;like?&quot;**&#160;→&#160;read&#160;[UI.md](UI.md).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>The&#160;two&#160;branches&#160;produce&#160;very&#160;different&#160;artifacts,&#160;so&#160;getting&#160;this&#160;wrong&#160;wastes&#160;the&#160;whole&#160;prototype.&#160;If&#160;the&#160;question&#160;is&#160;genuinely&#160;ambiguous&#160;and&#160;the&#160;user&#160;isn&#x27;t&#160;reachable,&#160;default&#160;to&#160;whichever&#160;branch&#160;better&#160;matches&#160;the&#160;surrounding&#160;code&#160;(a&#160;backend&#160;module&#160;→&#160;logic;&#160;a&#160;page&#160;or&#160;component&#160;→&#160;UI)&#160;and&#160;state&#160;the&#160;assumption&#160;at&#160;the&#160;top&#160;of&#160;the&#160;prototype.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;Rules&#160;that&#160;apply&#160;to&#160;both</code> | Starts the section “Rules that apply to both”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>1.&#160;**Throwaway&#160;from&#160;day&#160;one,&#160;and&#160;clearly&#160;marked&#160;as&#160;such.**&#160;Locate&#160;the&#160;prototype&#160;code&#160;close&#160;to&#160;where&#160;it&#160;will&#160;actually&#160;be&#160;used&#160;(next&#160;to&#160;the&#160;module&#160;or&#160;page&#160;it&#x27;s&#160;prototyping&#160;for)&#160;so&#160;context&#160;is&#160;obvious,&#160;but&#160;name&#160;it&#160;so&#160;a&#160;casual&#160;reader&#160;can&#160;see&#160;it&#x27;s&#160;a&#160;prototype,&#160;not&#160;production.&#160;For&#160;throwaway&#160;UI&#160;routes,&#160;obey&#160;whatever&#160;routing&#160;convention&#160;the&#160;project&#160;already&#160;uses;&#160;don&#x27;t&#160;invent&#160;a&#160;new&#160;top-level&#160;structure.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>2.&#160;**Trivial&#160;to&#160;run.**&#160;A&#160;UI&#160;prototype&#160;starts&#160;from&#160;one&#160;command&#160;in&#160;the&#160;project&#x27;s&#160;task&#160;runner:&#160;`pnpm&#160;&lt;name&gt;`,&#160;`python&#160;&lt;path&gt;`,&#160;`bun&#160;&lt;path&gt;`,&#160;etc.&#160;A&#160;logic&#160;demo&#160;is&#160;a&#160;single&#160;HTML&#160;file&#160;the&#160;user&#160;double-clicks.&#160;Either&#160;way,&#160;no&#160;thinking&#160;required&#160;to&#160;start&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>3.&#160;**No&#160;persistence&#160;by&#160;default.**&#160;State&#160;lives&#160;in&#160;memory.&#160;Persistence&#160;is&#160;the&#160;thing&#160;the&#160;prototype&#160;is&#160;_checking_,&#160;not&#160;something&#160;it&#160;should&#160;depend&#160;on.&#160;If&#160;the&#160;question&#160;explicitly&#160;involves&#160;a&#160;database,&#160;hit&#160;a&#160;scratch&#160;DB&#160;or&#160;a&#160;local&#160;file&#160;with&#160;a&#160;clear&#160;&quot;PROTOTYPE,&#160;wipe&#160;me&quot;&#160;name.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>4.&#160;**Skip&#160;the&#160;polish.**&#160;No&#160;tests,&#160;no&#160;error&#160;handling&#160;beyond&#160;what&#160;makes&#160;the&#160;prototype&#160;_runnable_,&#160;no&#160;abstractions.&#160;The&#160;point&#160;is&#160;to&#160;learn&#160;something&#160;fast.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>5.&#160;**Surface&#160;the&#160;state.**&#160;After&#160;every&#160;action&#160;(logic)&#160;or&#160;on&#160;every&#160;variant&#160;switch&#160;(UI),&#160;print&#160;or&#160;render&#160;the&#160;full&#160;relevant&#160;state&#160;so&#160;the&#160;user&#160;can&#160;see&#160;what&#160;changed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>6.&#160;**Capture&#160;it&#160;when&#160;done.**&#160;Fold&#160;any&#160;validated&#160;decision&#160;into&#160;the&#160;real&#160;code,&#160;then&#160;capture&#160;the&#160;prototype&#160;itself&#160;as&#160;a&#160;**primary&#160;source**:&#160;commit&#160;it&#160;to&#160;a&#160;throwaway&#160;branch,&#160;out&#160;of&#160;main,&#160;and&#160;leave&#160;a&#160;context&#160;pointer&#160;to&#160;that&#160;branch&#160;on&#160;the&#160;implementation&#160;issue.&#160;Capture&#160;the&#160;answer&#160;too&#160;(the&#160;verdict&#160;and&#160;the&#160;question&#160;it&#160;settled)&#160;in&#160;the&#160;issue&#160;or&#160;a&#160;commit.&#160;The&#160;main&#160;branch&#160;keeps&#160;only&#160;the&#160;validated&#160;decision.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
