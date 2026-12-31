# .agents/skills/setup-matt-pocock-skills/issue-tracker-local.md

[Original file](../../../../../../.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Issue tracker: Local Markdown. The companion lists its sections and direct file references.

Source SHA-256: `53615e49ad8a9d0bcfc2435274bff8c8e9802b769f2565f729324390b3d67f8d`. Size: 1,817 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/setup-matt-pocock-skills/triage-labels.md](triage-labels.md.md) — literal reference on line 10.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](SKILL.md.md) — literal reference on line 114.

## Document sections

- Issue tracker: Local Markdown
- Conventions
- When a skill says "publish to the issue tracker"
- When a skill says "fetch the relevant ticket"
- Wayfinding operations

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Issue&#160;tracker:&#160;Local&#160;Markdown</code> | Starts the section “Issue tracker: Local Markdown”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Issues&#160;and&#160;specs&#160;for&#160;this&#160;repo&#160;live&#160;as&#160;markdown&#160;files&#160;in&#160;`.scratch/`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Conventions</code> | Starts the section “Conventions”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;One&#160;feature&#160;per&#160;directory:&#160;`.scratch/&lt;feature-slug&gt;/`</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;The&#160;spec&#160;is&#160;`.scratch/&lt;feature-slug&gt;/spec.md`</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>-&#160;Implementation&#160;issues&#160;are&#160;one&#160;file&#160;per&#160;ticket&#160;at&#160;`.scratch/&lt;feature-slug&gt;/issues/&lt;NN&gt;-&lt;slug&gt;.md`,&#160;numbered&#160;from&#160;`01`,&#160;never&#160;a&#160;single&#160;combined&#160;tickets&#160;file</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;Triage&#160;state&#160;is&#160;recorded&#160;as&#160;a&#160;`Status:`&#160;line&#160;near&#160;the&#160;top&#160;of&#160;each&#160;issue&#160;file&#160;(see&#160;`triage-labels.md`&#160;for&#160;the&#160;role&#160;strings)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;Comments&#160;and&#160;conversation&#160;history&#160;append&#160;to&#160;the&#160;bottom&#160;of&#160;the&#160;file&#160;under&#160;a&#160;`##&#160;Comments`&#160;heading</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>##&#160;When&#160;a&#160;skill&#160;says&#160;&quot;publish&#160;to&#160;the&#160;issue&#160;tracker&quot;</code> | Starts the section “When a skill says &quot;publish to the issue tracker&quot;”. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Create&#160;a&#160;new&#160;file&#160;under&#160;`.scratch/&lt;feature-slug&gt;/`&#160;(creating&#160;the&#160;directory&#160;if&#160;needed).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;When&#160;a&#160;skill&#160;says&#160;&quot;fetch&#160;the&#160;relevant&#160;ticket&quot;</code> | Starts the section “When a skill says &quot;fetch the relevant ticket&quot;”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Read&#160;the&#160;file&#160;at&#160;the&#160;referenced&#160;path.&#160;The&#160;user&#160;will&#160;normally&#160;pass&#160;the&#160;path&#160;or&#160;the&#160;issue&#160;number&#160;directly.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>##&#160;Wayfinding&#160;operations</code> | Starts the section “Wayfinding operations”. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>Used&#160;by&#160;`/wayfinder`.&#160;The&#160;**map**&#160;is&#160;a&#160;file&#160;with&#160;one&#160;**child**&#160;file&#160;per&#160;ticket.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>-&#160;**Map**:&#160;`.scratch/&lt;effort&gt;/map.md`&#160;(the&#160;Notes&#160;/&#160;Decisions-so-far&#160;/&#160;Fog&#160;body).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;**Child&#160;ticket**:&#160;`.scratch/&lt;effort&gt;/issues/NN-&lt;slug&gt;.md`,&#160;numbered&#160;from&#160;`01`,&#160;with&#160;the&#160;question&#160;in&#160;the&#160;body.&#160;A&#160;`Type:`&#160;line&#160;records&#160;the&#160;ticket&#160;type&#160;(`research`/`prototype`/`grilling`/`task`);&#160;a&#160;`Status:`&#160;line&#160;records&#160;`claimed`/`resolved`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>-&#160;**Blocking**:&#160;a&#160;`Blocked&#160;by:&#160;NN,&#160;NN`&#160;line&#160;near&#160;the&#160;top.&#160;A&#160;ticket&#160;is&#160;unblocked&#160;when&#160;every&#160;file&#160;it&#160;lists&#160;is&#160;`resolved`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;**Frontier**:&#160;scan&#160;`.scratch/&lt;effort&gt;/issues/`&#160;for&#160;files&#160;that&#160;are&#160;open,&#160;unblocked,&#160;and&#160;unclaimed;&#160;first&#160;by&#160;number&#160;wins.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;**Claim**:&#160;set&#160;`Status:&#160;claimed`&#160;and&#160;save&#160;before&#160;any&#160;work.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;**Resolve**:&#160;append&#160;the&#160;answer&#160;under&#160;an&#160;`##&#160;Answer`&#160;heading,&#160;set&#160;`Status:&#160;resolved`,&#160;then&#160;add&#160;a&#160;context&#160;pointer&#160;(gist&#160;+&#160;link)&#160;under&#160;the&#160;`##&#160;Decisions&#160;so&#160;far`&#160;heading&#160;in&#160;`map.md`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
