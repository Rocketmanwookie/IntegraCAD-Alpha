# .agents/skills/to-spec/SKILL.md

[Original file](../../../../../../.agents/skills/to-spec/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Process. The companion lists its sections and direct file references.

Source SHA-256: `43ad9cf318e5e7d3d1fa360253a37021796dc87a0c2e595ad262661a10f85088`. Size: 3,043 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Process
- Problem Statement
- Solution
- User Stories
- Implementation Decisions
- Testing Decisions
- Out of Scope
- Further Notes

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;to-spec</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;&quot;Turn&#160;the&#160;current&#160;conversation&#160;into&#160;a&#160;spec&#160;and&#160;publish&#160;it&#160;to&#160;the&#160;project&#160;issue&#160;tracker:&#160;no&#160;interview,&#160;just&#160;synthesis&#160;of&#160;what&#160;you&#x27;ve&#160;already&#160;discussed.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>This&#160;skill&#160;takes&#160;the&#160;current&#160;conversation&#160;context&#160;and&#160;codebase&#160;understanding&#160;and&#160;produces&#160;a&#160;spec.&#160;Do&#160;NOT&#160;interview&#160;the&#160;user;&#160;just&#160;synthesize&#160;what&#160;you&#160;already&#160;know.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>The&#160;issue&#160;tracker&#160;and&#160;triage&#160;label&#160;vocabulary&#160;should&#160;have&#160;been&#160;provided&#160;to&#160;you.&#160;If&#160;not,&#160;tell&#160;the&#160;user&#160;to&#160;run&#160;`/setup-matt-pocock-skills`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>1.&#160;Explore&#160;the&#160;repo&#160;to&#160;understand&#160;the&#160;current&#160;state&#160;of&#160;the&#160;codebase,&#160;if&#160;you&#160;haven&#x27;t&#160;already.&#160;Use&#160;the&#160;project&#x27;s&#160;domain&#160;glossary&#160;vocabulary&#160;throughout&#160;the&#160;spec,&#160;and&#160;respect&#160;any&#160;ADRs&#160;in&#160;the&#160;area&#160;you&#x27;re&#160;touching.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>2.&#160;Sketch&#160;out&#160;the&#160;seams&#160;at&#160;which&#160;you&#x27;re&#160;going&#160;to&#160;test&#160;the&#160;feature.&#160;Existing&#160;seams&#160;should&#160;be&#160;preferred&#160;to&#160;new&#160;ones.&#160;Use&#160;the&#160;highest&#160;seam&#160;possible.&#160;If&#160;new&#160;seams&#160;are&#160;needed,&#160;propose&#160;them&#160;at&#160;the&#160;highest&#160;point&#160;you&#160;can.&#160;The&#160;fewer&#160;seams&#160;across&#160;the&#160;codebase,&#160;the&#160;better&#160;-&#160;the&#160;ideal&#160;number&#160;is&#160;one.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Check&#160;with&#160;the&#160;user&#160;that&#160;these&#160;seams&#160;match&#160;their&#160;expectations.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>3.&#160;Write&#160;the&#160;spec&#160;using&#160;the&#160;template&#160;below,&#160;then&#160;publish&#160;it&#160;to&#160;the&#160;project&#160;issue&#160;tracker.&#160;Apply&#160;the&#160;`ready-for-agent`&#160;triage&#160;label&#160;-&#160;no&#160;need&#160;for&#160;additional&#160;triage.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>&lt;spec-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>##&#160;Problem&#160;Statement</code> | Starts the section “Problem Statement”. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>The&#160;problem&#160;that&#160;the&#160;user&#160;is&#160;facing,&#160;from&#160;the&#160;user&#x27;s&#160;perspective.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>##&#160;Solution</code> | Starts the section “Solution”. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>The&#160;solution&#160;to&#160;the&#160;problem,&#160;from&#160;the&#160;user&#x27;s&#160;perspective.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>##&#160;User&#160;Stories</code> | Starts the section “User Stories”. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>A&#160;LONG,&#160;numbered&#160;list&#160;of&#160;user&#160;stories.&#160;Each&#160;user&#160;story&#160;should&#160;be&#160;in&#160;the&#160;format&#160;of:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>1.&#160;As&#160;an&#160;&lt;actor&gt;,&#160;I&#160;want&#160;a&#160;&lt;feature&gt;,&#160;so&#160;that&#160;&lt;benefit&gt;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>&lt;user-story-example&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code>1.&#160;As&#160;a&#160;mobile&#160;bank&#160;customer,&#160;I&#160;want&#160;to&#160;see&#160;balance&#160;on&#160;my&#160;accounts,&#160;so&#160;that&#160;I&#160;can&#160;make&#160;better&#160;informed&#160;decisions&#160;about&#160;my&#160;spending</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>&lt;/user-story-example&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>This&#160;list&#160;of&#160;user&#160;stories&#160;should&#160;be&#160;extremely&#160;extensive&#160;and&#160;cover&#160;all&#160;aspects&#160;of&#160;the&#160;feature.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>##&#160;Implementation&#160;Decisions</code> | Starts the section “Implementation Decisions”. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>A&#160;list&#160;of&#160;implementation&#160;decisions&#160;that&#160;were&#160;made.&#160;This&#160;can&#160;include:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>-&#160;The&#160;modules&#160;that&#160;will&#160;be&#160;built/modified</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code>-&#160;The&#160;interfaces&#160;of&#160;those&#160;modules&#160;that&#160;will&#160;be&#160;modified</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L49"></a>49 | <code>-&#160;Technical&#160;clarifications&#160;from&#160;the&#160;developer</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L50"></a>50 | <code>-&#160;Architectural&#160;decisions</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L51"></a>51 | <code>-&#160;Schema&#160;changes</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L52"></a>52 | <code>-&#160;API&#160;contracts</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L53"></a>53 | <code>-&#160;Specific&#160;interactions</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>Do&#160;NOT&#160;include&#160;specific&#160;file&#160;paths&#160;or&#160;code&#160;snippets.&#160;They&#160;may&#160;end&#160;up&#160;being&#160;outdated&#160;very&#160;quickly.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L57"></a>57 | <code>Exception:&#160;if&#160;a&#160;prototype&#160;produced&#160;a&#160;snippet&#160;that&#160;encodes&#160;a&#160;decision&#160;more&#160;precisely&#160;than&#160;prose&#160;can&#160;(state&#160;machine,&#160;reducer,&#160;schema,&#160;type&#160;shape),&#160;inline&#160;it&#160;within&#160;the&#160;relevant&#160;decision&#160;and&#160;note&#160;briefly&#160;that&#160;it&#160;came&#160;from&#160;a&#160;prototype.&#160;Trim&#160;to&#160;the&#160;decision-rich&#160;parts,&#160;not&#160;a&#160;working&#160;demo,&#160;just&#160;the&#160;important&#160;bits.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L58"></a>58 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L59"></a>59 | <code>##&#160;Testing&#160;Decisions</code> | Starts the section “Testing Decisions”. |
| <a id="L60"></a>60 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L61"></a>61 | <code>A&#160;list&#160;of&#160;testing&#160;decisions&#160;that&#160;were&#160;made.&#160;Include:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L62"></a>62 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L63"></a>63 | <code>-&#160;A&#160;description&#160;of&#160;what&#160;makes&#160;a&#160;good&#160;test&#160;(only&#160;test&#160;external&#160;behavior,&#160;not&#160;implementation&#160;details)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L64"></a>64 | <code>-&#160;Which&#160;modules&#160;will&#160;be&#160;tested</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L65"></a>65 | <code>-&#160;Prior&#160;art&#160;for&#160;the&#160;tests&#160;(i.e.&#160;similar&#160;types&#160;of&#160;tests&#160;in&#160;the&#160;codebase)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>##&#160;Out&#160;of&#160;Scope</code> | Starts the section “Out of Scope”. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>A&#160;description&#160;of&#160;the&#160;things&#160;that&#160;are&#160;out&#160;of&#160;scope&#160;for&#160;this&#160;spec.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L71"></a>71 | <code>##&#160;Further&#160;Notes</code> | Starts the section “Further Notes”. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>Any&#160;further&#160;notes&#160;about&#160;the&#160;feature.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>&lt;/spec-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
