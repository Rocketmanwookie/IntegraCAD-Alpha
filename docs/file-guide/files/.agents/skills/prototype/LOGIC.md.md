# .agents/skills/prototype/LOGIC.md

[Original file](../../../../../../.agents/skills/prototype/LOGIC.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Logic Prototype. The companion lists its sections and direct file references.

Source SHA-256: `f61c7d249e786a79ef289018901c348271e1798dd0b0bc5607b5c6f4d4a01ab9`. Size: 6,036 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/prototype/SKILL.md](SKILL.md.md) — literal reference on line 58.
- [.agents/skills/prototype/UI.md](UI.md.md) — literal reference on line 14.

Incoming imports and literal references from other scanned files:

- [.agents/skills/prototype/SKILL.md](SKILL.md.md) — literal reference on line 14.
- [.agents/skills/prototype/UI.md](UI.md.md) — literal reference on line 5.

## Document sections

- Logic Prototype
- When this is the right shape
- Process
- 1. State the question
- 2. Isolate the logic in a portable module
- 3. Build the shareable HTML file
- 4. Hand it over
- 5. Capture the answer and the prototype
- Anti-patterns

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Logic&#160;Prototype</code> | Starts the section “Logic Prototype”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>A&#160;single,&#160;self-contained&#160;HTML&#160;file&#160;(a&#160;**shareable&#160;demo**)&#160;that&#160;lets&#160;anyone&#160;drive&#160;a&#160;state&#160;model&#160;by&#160;clicking&#160;buttons.&#160;Use&#160;this&#160;when&#160;the&#160;question&#160;is&#160;about&#160;**business&#160;logic,&#160;state&#160;transitions,&#160;or&#160;data&#160;shape**:&#160;the&#160;kind&#160;of&#160;thing&#160;that&#160;looks&#160;reasonable&#160;on&#160;paper&#160;but&#160;only&#160;feels&#160;wrong&#160;once&#160;you&#160;push&#160;it&#160;through&#160;real&#160;cases.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>Because&#160;it&#x27;s&#160;one&#160;file&#160;with&#160;nothing&#160;to&#160;install,&#160;you&#160;can&#160;hand&#160;it&#160;to&#160;a&#160;non-developer&#160;(a&#160;designer,&#160;a&#160;PM,&#160;a&#160;domain&#160;expert)&#160;and&#160;let&#160;them&#160;feel&#160;the&#160;model&#160;for&#160;themselves.&#160;So&#160;it&#160;speaks&#160;their&#160;language,&#160;not&#160;the&#160;code&#x27;s.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;When&#160;this&#160;is&#160;the&#160;right&#160;shape</code> | Starts the section “When this is the right shape”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;&quot;I&#x27;m&#160;not&#160;sure&#160;if&#160;this&#160;state&#160;machine&#160;handles&#160;the&#160;edge&#160;case&#160;where&#160;X&#160;then&#160;Y.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;&quot;Does&#160;this&#160;data&#160;model&#160;actually&#160;let&#160;me&#160;represent&#160;the&#160;case&#160;where...&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;&quot;I&#160;want&#160;to&#160;feel&#160;out&#160;what&#160;the&#160;API&#160;should&#160;look&#160;like&#160;before&#160;writing&#160;it.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;Anything&#160;where&#160;someone&#160;wants&#160;to&#160;**press&#160;buttons&#160;and&#160;watch&#160;state&#160;change**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>If&#160;the&#160;question&#160;is&#160;&quot;what&#160;should&#160;this&#160;look&#160;like,&quot;&#160;this&#160;is&#160;the&#160;wrong&#160;branch.&#160;Use&#160;[UI.md](UI.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>###&#160;1.&#160;State&#160;the&#160;question</code> | Starts the section “1. State the question”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>Before&#160;writing&#160;code,&#160;write&#160;down&#160;what&#160;state&#160;model&#160;and&#160;what&#160;question&#160;you&#x27;re&#160;prototyping.&#160;One&#160;paragraph,&#160;at&#160;the&#160;top&#160;of&#160;the&#160;demo&#160;(in&#160;a&#160;visible&#160;intro,&#160;not&#160;just&#160;a&#160;comment).&#160;A&#160;logic&#160;prototype&#160;that&#160;answers&#160;the&#160;wrong&#160;question&#160;is&#160;pure&#160;waste,&#160;so&#160;make&#160;the&#160;question&#160;explicit&#160;so&#160;it&#160;can&#160;be&#160;checked&#160;later,&#160;whether&#160;the&#160;user&#160;is&#160;watching&#160;now&#160;or&#160;returning&#160;to&#160;it&#160;AFK.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>###&#160;2.&#160;Isolate&#160;the&#160;logic&#160;in&#160;a&#160;portable&#160;module</code> | Starts the section “2. Isolate the logic in a portable module”. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>Put&#160;the&#160;actual&#160;logic&#160;(the&#160;bit&#160;that&#x27;s&#160;answering&#160;the&#160;question)&#160;in&#160;a&#160;single&#160;`&lt;script&gt;`&#160;block&#160;written&#160;as&#160;a&#160;small,&#160;pure&#160;module&#160;that&#160;could&#160;be&#160;lifted&#160;out&#160;and&#160;dropped&#160;into&#160;the&#160;real&#160;codebase&#160;later.&#160;The&#160;page&#160;around&#160;it&#160;is&#160;throwaway;&#160;this&#160;module&#160;isn&#x27;t.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>The&#160;right&#160;shape&#160;depends&#160;on&#160;the&#160;question:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>-&#160;**A&#160;pure&#160;reducer**:&#160;`(state,&#160;action)&#160;=&gt;&#160;state`.&#160;Good&#160;when&#160;actions&#160;are&#160;discrete&#160;events&#160;and&#160;state&#160;is&#160;a&#160;single&#160;value.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;**A&#160;state&#160;machine**:&#160;explicit&#160;states&#160;and&#160;transitions.&#160;Good&#160;when&#160;&quot;which&#160;actions&#160;are&#160;even&#160;legal&#160;right&#160;now&quot;&#160;is&#160;part&#160;of&#160;the&#160;question.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;**A&#160;small&#160;set&#160;of&#160;pure&#160;functions**&#160;over&#160;a&#160;plain&#160;data&#160;type.&#160;Good&#160;when&#160;there&#x27;s&#160;no&#160;implicit&#160;current&#160;state,&#160;just&#160;transformations.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;**A&#160;class&#160;or&#160;module&#160;with&#160;a&#160;clear&#160;method&#160;surface**&#160;when&#160;the&#160;logic&#160;genuinely&#160;owns&#160;ongoing&#160;internal&#160;state.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>Pick&#160;whichever&#160;shape&#160;best&#160;fits&#160;the&#160;question&#160;being&#160;asked,&#160;*not*&#160;whichever&#160;is&#160;easiest&#160;to&#160;wire&#160;to&#160;a&#160;page.&#160;Keep&#160;it&#160;pure:&#160;no&#160;DOM,&#160;no&#160;`document`,&#160;no&#160;button&#160;handlers&#160;reaching&#160;inside&#160;it.&#160;The&#160;page&#160;calls&#160;into&#160;it;&#160;nothing&#160;flows&#160;the&#160;other&#160;direction.&#160;This&#160;is&#160;what&#160;makes&#160;the&#160;prototype&#160;useful&#160;past&#160;its&#160;own&#160;lifetime:&#160;once&#160;the&#160;question&#x27;s&#160;answered,&#160;the&#160;validated&#160;reducer&#160;/&#160;machine&#160;/&#160;function&#160;set&#160;lifts&#160;into&#160;the&#160;real&#160;module&#160;on&#160;its&#160;own.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>###&#160;3.&#160;Build&#160;the&#160;shareable&#160;HTML&#160;file</code> | Starts the section “3. Build the shareable HTML file”. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>One&#160;file,&#160;plain&#160;HTML/CSS/JS:&#160;no&#160;framework,&#160;no&#160;bundler,&#160;no&#160;server,&#160;everything&#160;inline&#160;so&#160;it&#160;opens&#160;by&#160;double-click&#160;and&#160;survives&#160;being&#160;emailed&#160;around.&#160;Anyone&#160;should&#160;be&#160;able&#160;to&#160;run&#160;it&#160;by&#160;opening&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>Write&#160;it&#160;for&#160;a&#160;non-developer.&#160;Every&#160;label&#160;is&#160;in&#160;**domain&#160;language**,&#160;not&#160;code:&#160;buttons&#160;and&#160;state&#160;read&#160;like&#160;the&#160;business,&#160;not&#160;the&#160;reducer.&#160;Explain&#160;in&#160;plain&#160;words&#160;what&#x27;s&#160;happening.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>Lay&#160;it&#160;out&#160;with&#160;a&#160;clean&#160;hierarchy,&#160;top&#160;to&#160;bottom:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>1.&#160;**Title&#160;and&#160;one-line&#160;explanation**&#160;of&#160;what&#160;this&#160;demo&#160;lets&#160;you&#160;explore&#160;(the&#160;question&#160;from&#160;step&#160;1).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>2.&#160;**Current&#160;state**:&#160;the&#160;full&#160;relevant&#160;state,&#160;rendered&#160;as&#160;a&#160;readable&#160;panel&#160;(labelled&#160;fields,&#160;not&#160;a&#160;raw&#160;JSON&#160;dump),&#160;re-rendered&#160;after&#160;every&#160;click&#160;so&#160;the&#160;change&#160;is&#160;visible.&#160;Where&#160;it&#160;helps&#160;a&#160;non-developer&#160;follow,&#160;call&#160;out&#160;what&#160;just&#160;changed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>3.&#160;**Free-play&#160;buttons**:&#160;one&#160;button&#160;per&#160;action,&#160;always&#160;available,&#160;so&#160;anyone&#160;can&#160;poke&#160;at&#160;the&#160;model&#160;in&#160;any&#160;order.&#160;Each&#160;click&#160;dispatches&#160;its&#160;action&#160;and&#160;re-renders&#160;the&#160;state.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>4.&#160;**Guided&#160;walkthroughs**:&#160;a&#160;set&#160;of&#160;**scenarios**,&#160;one&#160;per&#160;tab.&#160;Each&#160;tab&#160;holds&#160;a&#160;short&#160;plain-language&#160;description&#160;of&#160;the&#160;scenario&#160;(the&#160;situation&#160;it&#160;sets&#160;up&#160;and&#160;what&#160;to&#160;watch&#160;for)&#160;and&#160;underneath&#160;it,&#160;the&#160;ordered&#160;**buttons&#160;to&#160;press**&#160;for&#160;that&#160;scenario.&#160;Each&#160;step&#160;is&#160;a&#160;real&#160;button:&#160;clicking&#160;it&#160;performs&#160;that&#160;action&#160;and&#160;moves&#160;to&#160;the&#160;next&#160;step.&#160;Starting&#160;a&#160;walkthrough&#160;resets&#160;to&#160;a&#160;known&#160;initial&#160;state&#160;so&#160;the&#160;scenario&#160;runs&#160;the&#160;same&#160;way&#160;every&#160;time.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>Choose&#160;scenarios&#160;that&#160;demonstrate&#160;the&#160;awkward&#160;cases,&#160;the&#160;ones&#160;hard&#160;to&#160;reason&#160;about&#160;on&#160;paper:&#160;the&#160;happy&#160;path,&#160;a&#160;tricky&#160;edge&#160;case,&#160;an&#160;attempt&#160;at&#160;something&#160;that&#160;should&#160;be&#160;illegal.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>Keep&#160;it&#160;beautiful&#160;but&#160;restrained:&#160;clean&#160;typography,&#160;generous&#160;spacing,&#160;one&#160;accent&#160;colour.&#160;No&#160;animations,&#160;no&#160;gimmicks:&#160;nothing&#160;that&#160;competes&#160;with&#160;the&#160;state&#160;and&#160;the&#160;buttons.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L52"></a>52 | <code>###&#160;4.&#160;Hand&#160;it&#160;over</code> | Starts the section “4. Hand it over”. |
| <a id="L53"></a>53 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L54"></a>54 | <code>Send&#160;them&#160;the&#160;file,&#160;or&#160;open&#160;it&#160;for&#160;them.&#160;They&#x27;ll&#160;click&#160;through&#160;the&#160;walkthroughs&#160;and&#160;free-play&#160;whenever&#160;they&#160;get&#160;to&#160;it;&#160;the&#160;interesting&#160;moments&#160;are&#160;when&#160;they&#160;say&#160;&quot;wait,&#160;that&#160;shouldn&#x27;t&#160;be&#160;possible&quot;&#160;or&#160;&quot;huh,&#160;I&#160;assumed&#160;X&#160;would&#160;be&#160;different&quot;;&#160;those&#160;are&#160;the&#160;bugs&#160;in&#160;the&#160;_idea_,&#160;which&#160;is&#160;the&#160;whole&#160;point.&#160;If&#160;they&#160;want&#160;new&#160;actions&#160;or&#160;a&#160;new&#160;scenario,&#160;add&#160;them.&#160;Prototypes&#160;evolve.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>###&#160;5.&#160;Capture&#160;the&#160;answer&#160;and&#160;the&#160;prototype</code> | Starts the section “5. Capture the answer and the prototype”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>Once&#160;the&#160;prototype&#160;has&#160;answered&#160;its&#160;question,&#160;capture&#160;the&#160;answer,&#160;then&#160;capture&#160;the&#160;prototype&#160;the&#160;way&#160;the&#160;[SKILL](SKILL.md)&#160;describes.&#160;The&#160;logic-specific&#160;mapping:&#160;the&#160;validated&#160;reducer&#160;/&#160;machine&#160;/&#160;function&#160;set&#160;lifts&#160;into&#160;the&#160;real&#160;module&#160;(the&#160;decision,&#160;absorbed);&#160;the&#160;HTML&#160;shell&#160;rides&#160;along&#160;to&#160;the&#160;throwaway&#160;branch&#160;that&#160;keeps&#160;the&#160;prototype&#160;as&#160;a&#160;primary&#160;source,&#160;and&#160;being&#160;one&#160;self-contained&#160;file,&#160;it&#160;stays&#160;trivially&#160;re-runnable&#160;there.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>##&#160;Anti-patterns</code> | Starts the section “Anti-patterns”. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>-&#160;**Don&#x27;t&#160;add&#160;tests.**&#160;A&#160;prototype&#160;that&#160;needs&#160;tests&#160;is&#160;no&#160;longer&#160;a&#160;prototype.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L63"></a>63 | <code>-&#160;**Don&#x27;t&#160;wire&#160;it&#160;to&#160;the&#160;real&#160;database.**&#160;Use&#160;in-memory&#160;state&#160;unless&#160;the&#160;question&#160;is&#160;specifically&#160;about&#160;persistence.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L64"></a>64 | <code>-&#160;**Don&#x27;t&#160;generalise.**&#160;No&#160;&quot;what&#160;if&#160;we&#160;wanted&#160;to&#160;support&#160;X&#160;later.&quot;&#160;The&#160;prototype&#160;answers&#160;one&#160;question.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L65"></a>65 | <code>-&#160;**Don&#x27;t&#160;blur&#160;the&#160;logic&#160;and&#160;the&#160;page&#160;together.**&#160;If&#160;the&#160;pure&#160;module&#160;references&#160;the&#160;DOM,&#160;`document`,&#160;or&#160;button&#160;handlers,&#160;it&#x27;s&#160;no&#160;longer&#160;liftable.&#160;Keep&#160;the&#160;page&#160;as&#160;a&#160;thin&#160;shell&#160;over&#160;a&#160;pure&#160;module.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L66"></a>66 | <code>-&#160;**Don&#x27;t&#160;reach&#160;for&#160;a&#160;framework,&#160;bundler,&#160;or&#160;server.**&#160;One&#160;file&#160;the&#160;recipient&#160;double-clicks;&#160;a&#160;React&#160;app&#160;or&#160;a&#160;dev&#160;server&#160;defeats&#160;&quot;shareable&quot;.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L67"></a>67 | <code>-&#160;**Don&#x27;t&#160;ship&#160;the&#160;HTML&#160;shell&#160;into&#160;production.**&#160;The&#160;page&#160;is&#160;optimised&#160;for&#160;being&#160;clicked&#160;through&#160;by&#160;hand.&#160;The&#160;logic&#160;module&#160;behind&#160;it&#160;is&#160;the&#160;bit&#160;worth&#160;keeping.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
