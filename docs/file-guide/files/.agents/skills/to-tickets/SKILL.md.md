# .agents/skills/to-tickets/SKILL.md

[Original file](../../../../../../.agents/skills/to-tickets/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: To Tickets. The companion lists its sections and direct file references.

Source SHA-256: `d952e2e773ace0bf72e06356d37e375f06e7e89c6071668699b3f6dffb3543c1`. Size: 5,775 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- To Tickets
- Process
- 1. Gather context
- 2. Explore the codebase (optional)
- 3. Draft vertical slices
- 4. Quiz the user
- 5. Publish the tickets to the configured tracker
- <NN>: <Ticket title>
- Parent (optional)
- What to build
- Acceptance criteria
- Blocked by

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;to-tickets</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Break&#160;a&#160;plan,&#160;spec,&#160;or&#160;the&#160;current&#160;conversation&#160;into&#160;a&#160;set&#160;of&#160;tracer-bullet&#160;tickets,&#160;each&#160;declaring&#160;its&#160;blocking&#160;edges,&#160;published&#160;to&#160;the&#160;configured&#160;tracker&#160;(edges&#160;as&#160;text&#160;in&#160;one&#160;file&#160;per&#160;ticket&#160;locally,&#160;or&#160;native&#160;blocking&#160;links&#160;on&#160;a&#160;real&#160;tracker).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>#&#160;To&#160;Tickets</code> | Starts the section “To Tickets”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>Break&#160;a&#160;plan,&#160;spec,&#160;or&#160;conversation&#160;into&#160;a&#160;set&#160;of&#160;**tickets**:&#160;tracer-bullet&#160;vertical&#160;slices,&#160;each&#160;declaring&#160;the&#160;tickets&#160;that&#160;**block**&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>The&#160;issue&#160;tracker&#160;and&#160;triage&#160;label&#160;vocabulary&#160;should&#160;have&#160;been&#160;provided&#160;to&#160;you.&#160;If&#160;not,&#160;tell&#160;the&#160;user&#160;to&#160;run&#160;`/setup-matt-pocock-skills`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>###&#160;1.&#160;Gather&#160;context</code> | Starts the section “1. Gather context”. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Work&#160;from&#160;whatever&#160;is&#160;already&#160;in&#160;the&#160;conversation&#160;context.&#160;If&#160;the&#160;user&#160;passes&#160;a&#160;reference&#160;(a&#160;spec&#160;path,&#160;an&#160;issue&#160;number&#160;or&#160;URL)&#160;as&#160;an&#160;argument,&#160;fetch&#160;it&#160;and&#160;read&#160;its&#160;full&#160;body&#160;and&#160;comments.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>###&#160;2.&#160;Explore&#160;the&#160;codebase&#160;(optional)</code> | Starts the section “2. Explore the codebase (optional)”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>If&#160;you&#160;have&#160;not&#160;already&#160;explored&#160;the&#160;codebase,&#160;do&#160;so&#160;to&#160;understand&#160;the&#160;current&#160;state&#160;of&#160;the&#160;code.&#160;Ticket&#160;titles&#160;and&#160;descriptions&#160;should&#160;use&#160;the&#160;project&#x27;s&#160;domain&#160;glossary&#160;vocabulary,&#160;and&#160;respect&#160;ADRs&#160;in&#160;the&#160;area&#160;you&#x27;re&#160;touching.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>Look&#160;for&#160;opportunities&#160;to&#160;prefactor&#160;the&#160;code&#160;to&#160;make&#160;the&#160;implementation&#160;easier.&#160;&quot;Make&#160;the&#160;change&#160;easy,&#160;then&#160;make&#160;the&#160;easy&#160;change.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>###&#160;3.&#160;Draft&#160;vertical&#160;slices</code> | Starts the section “3. Draft vertical slices”. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>Break&#160;the&#160;work&#160;into&#160;**tracer&#160;bullet**&#160;tickets.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>&lt;vertical-slice-rules&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>-&#160;Each&#160;slice&#160;cuts&#160;a&#160;narrow&#160;but&#160;COMPLETE&#160;path&#160;through&#160;every&#160;layer&#160;(schema,&#160;API,&#160;UI,&#160;tests):&#160;vertical,&#160;NOT&#160;a&#160;horizontal&#160;slice&#160;of&#160;one&#160;layer</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>-&#160;A&#160;completed&#160;slice&#160;is&#160;demoable&#160;or&#160;verifiable&#160;on&#160;its&#160;own</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code>-&#160;Each&#160;slice&#160;is&#160;sized&#160;to&#160;fit&#160;in&#160;a&#160;single&#160;fresh&#160;context&#160;window</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code>-&#160;Any&#160;prefactoring&#160;should&#160;be&#160;done&#160;first</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>&lt;/vertical-slice-rules&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>Give&#160;each&#160;ticket&#160;its&#160;**blocking&#160;edges**:&#160;the&#160;other&#160;tickets&#160;that&#160;must&#160;complete&#160;before&#160;it&#160;can&#160;start.&#160;A&#160;ticket&#160;with&#160;no&#160;blockers&#160;can&#160;start&#160;immediately.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>**Wide&#160;refactors&#160;are&#160;the&#160;exception&#160;to&#160;vertical&#160;slicing.**&#160;A&#160;**wide&#160;refactor**&#160;is&#160;one&#160;mechanical&#160;change&#160;(rename&#160;a&#160;column,&#160;retype&#160;a&#160;shared&#160;symbol)&#160;whose&#160;**blast&#160;radius**&#160;fans&#160;across&#160;the&#160;whole&#160;codebase,&#160;so&#160;a&#160;single&#160;edit&#160;breaks&#160;thousands&#160;of&#160;call&#160;sites&#160;at&#160;once&#160;and&#160;no&#160;vertical&#160;slice&#160;can&#160;land&#160;green.&#160;Don&#x27;t&#160;force&#160;it&#160;into&#160;a&#160;tracer&#160;bullet;&#160;sequence&#160;it&#160;as&#160;**expand–contract**.&#160;First&#160;expand:&#160;add&#160;the&#160;new&#160;form&#160;beside&#160;the&#160;old&#160;so&#160;nothing&#160;breaks.&#160;Then&#160;migrate&#160;the&#160;call&#160;sites&#160;over&#160;in&#160;batches&#160;sized&#160;by&#160;blast&#160;radius&#160;(per&#160;package,&#160;per&#160;directory),&#160;each&#160;batch&#160;its&#160;own&#160;ticket&#160;blocked&#160;by&#160;the&#160;expand,&#160;keeping&#160;CI&#160;green&#160;batch&#160;to&#160;batch&#160;because&#160;the&#160;old&#160;form&#160;still&#160;exists.&#160;Finally&#160;contract:&#160;delete&#160;the&#160;old&#160;form&#160;once&#160;no&#160;caller&#160;remains,&#160;in&#160;a&#160;ticket&#160;blocked&#160;by&#160;every&#160;migrate&#160;batch.&#160;When&#160;even&#160;the&#160;batches&#160;can&#x27;t&#160;stay&#160;green&#160;alone,&#160;keep&#160;the&#160;sequence&#160;but&#160;let&#160;them&#160;share&#160;an&#160;integration&#160;branch&#160;that&#160;all&#160;block&#160;a&#160;final&#160;integrate-and-verify&#160;ticket;&#160;green&#160;is&#160;promised&#160;only&#160;there.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>###&#160;4.&#160;Quiz&#160;the&#160;user</code> | Starts the section “4. Quiz the user”. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>Present&#160;the&#160;proposed&#160;breakdown&#160;as&#160;a&#160;numbered&#160;list.&#160;For&#160;each&#160;ticket,&#160;show:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>-&#160;**Title**:&#160;short&#160;descriptive&#160;name</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code>-&#160;**Blocked&#160;by**:&#160;which&#160;other&#160;tickets&#160;(if&#160;any)&#160;must&#160;complete&#160;first</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code>-&#160;**What&#160;it&#160;delivers**:&#160;the&#160;end-to-end&#160;behaviour&#160;this&#160;ticket&#160;makes&#160;work</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>Ask&#160;the&#160;user:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L52"></a>52 | <code>-&#160;Does&#160;the&#160;granularity&#160;feel&#160;right?&#160;(too&#160;coarse&#160;/&#160;too&#160;fine)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L53"></a>53 | <code>-&#160;Are&#160;the&#160;blocking&#160;edges&#160;correct:&#160;does&#160;each&#160;ticket&#160;only&#160;depend&#160;on&#160;tickets&#160;that&#160;genuinely&#160;gate&#160;it?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L54"></a>54 | <code>-&#160;Should&#160;any&#160;tickets&#160;be&#160;merged&#160;or&#160;split&#160;further?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>Iterate&#160;until&#160;the&#160;user&#160;approves&#160;the&#160;breakdown.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>###&#160;5.&#160;Publish&#160;the&#160;tickets&#160;to&#160;the&#160;configured&#160;tracker</code> | Starts the section “5. Publish the tickets to the configured tracker”. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>Publish&#160;the&#160;approved&#160;tickets.&#160;**How**&#160;depends&#160;on&#160;the&#160;tracker&#160;`/setup-matt-pocock-skills`&#160;configured;&#160;the&#160;tickets&#160;are&#160;the&#160;same&#160;either&#160;way,&#160;only&#160;the&#160;shape&#160;of&#160;the&#160;blocking&#160;edges&#160;changes:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>-&#160;**Local&#160;files**&#160;→&#160;write&#160;one&#160;file&#160;per&#160;ticket&#160;under&#160;`.scratch/&lt;feature-slug&gt;/issues/&lt;NN&gt;-&lt;slug&gt;.md`,&#160;numbered&#160;from&#160;`01`&#160;in&#160;dependency&#160;order&#160;(blockers&#160;first).&#160;Each&#160;file&#x27;s&#160;&quot;Blocked&#160;by&quot;&#160;lists&#160;the&#160;numbers/titles&#160;it&#160;depends&#160;on.&#160;Use&#160;the&#160;per-ticket&#160;file&#160;template&#160;below:&#160;one&#160;ticket&#160;per&#160;file,&#160;never&#160;a&#160;single&#160;combined&#160;file.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L63"></a>63 | <code>-&#160;**A&#160;real&#160;issue&#160;tracker&#160;(GitHub,&#160;Linear,&#160;…)**&#160;→&#160;publish&#160;one&#160;issue&#160;per&#160;ticket&#160;in&#160;dependency&#160;order&#160;(blockers&#160;first)&#160;so&#160;each&#160;ticket&#x27;s&#160;blocking&#160;edges&#160;can&#160;reference&#160;real&#160;identifiers.&#160;Use&#160;the&#160;platform&#x27;s&#160;native&#160;blocking&#160;relationship&#160;where&#160;it&#160;has&#160;one;&#160;otherwise&#160;set&#160;each&#160;ticket&#x27;s&#160;&quot;Blocked&#160;by&quot;&#160;to&#160;the&#160;blocking&#160;issues.&#160;If&#160;the&#160;source&#160;was&#160;an&#160;existing&#160;issue,&#160;make&#160;each&#160;ticket&#160;its&#160;sub-issue&#160;(tracker&#160;doc&#x27;s&#160;operation).&#160;Apply&#160;the&#160;`ready-for-agent`&#160;triage&#160;label&#160;unless&#160;instructed&#160;otherwise;&#160;the&#160;tickets&#160;are&#160;agent-grabbable&#160;by&#160;construction.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L64"></a>64 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L65"></a>65 | <code>Work&#160;the&#160;**frontier**:&#160;any&#160;ticket&#160;whose&#160;blockers&#160;are&#160;all&#160;done.&#160;For&#160;a&#160;purely&#160;linear&#160;chain&#160;that&#160;means&#160;top&#160;to&#160;bottom.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>Do&#160;NOT&#160;close&#160;or&#160;modify&#160;any&#160;parent&#160;issue.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>&lt;local-ticket-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L71"></a>71 | <code>#&#160;&lt;NN&gt;:&#160;&lt;Ticket&#160;title&gt;</code> | Starts the section “&lt;NN&gt;: &lt;Ticket title&gt;”. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>**What&#160;to&#160;build:**&#160;the&#160;end-to-end&#160;behaviour&#160;this&#160;ticket&#160;makes&#160;work,&#160;from&#160;the&#160;user&#x27;s&#160;perspective,&#160;not&#160;a&#160;layer-by-layer&#160;implementation&#160;list.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>**Blocked&#160;by:**&#160;the&#160;numbers/titles&#160;of&#160;the&#160;tickets&#160;that&#160;gate&#160;this&#160;one,&#160;or&#160;&quot;None&#160;(can&#160;start&#160;immediately)&quot;.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L76"></a>76 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L77"></a>77 | <code>**Status:**&#160;ready-for-agent</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L78"></a>78 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L79"></a>79 | <code>-&#160;[&#160;]&#160;Acceptance&#160;criterion&#160;1</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L80"></a>80 | <code>-&#160;[&#160;]&#160;Acceptance&#160;criterion&#160;2</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L81"></a>81 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L82"></a>82 | <code>&lt;/local-ticket-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>&lt;issue-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>##&#160;Parent&#160;(optional)</code> | Starts the section “Parent (optional)”. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>The&#160;parent&#160;issue&#x27;s&#160;title&#160;followed&#160;by&#160;its&#160;reference&#160;on&#160;the&#160;tracker.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L89"></a>89 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L90"></a>90 | <code>##&#160;What&#160;to&#160;build</code> | Starts the section “What to build”. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>The&#160;end-to-end&#160;behaviour&#160;this&#160;ticket&#160;makes&#160;work,&#160;from&#160;the&#160;user&#x27;s&#160;perspective,&#160;not&#160;layer-by-layer&#160;implementation.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L93"></a>93 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L94"></a>94 | <code>##&#160;Acceptance&#160;criteria</code> | Starts the section “Acceptance criteria”. |
| <a id="L95"></a>95 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L96"></a>96 | <code>-&#160;[&#160;]&#160;Criterion&#160;1</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L97"></a>97 | <code>-&#160;[&#160;]&#160;Criterion&#160;2</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>##&#160;Blocked&#160;by</code> | Starts the section “Blocked by”. |
| <a id="L100"></a>100 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L101"></a>101 | <code>-&#160;A&#160;reference&#160;to&#160;each&#160;blocking&#160;ticket,&#160;or&#160;&quot;None&#160;(can&#160;start&#160;immediately)&quot;.&#160;Omit&#160;this&#160;section&#160;when&#160;blockers&#160;were&#160;set&#160;as&#160;native&#160;edges.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L102"></a>102 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L103"></a>103 | <code>&lt;/issue-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L104"></a>104 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L105"></a>105 | <code>In&#160;either&#160;form,&#160;avoid&#160;specific&#160;file&#160;paths&#160;or&#160;code&#160;snippets:&#160;they&#160;go&#160;stale&#160;fast.&#160;Exception:&#160;if&#160;a&#160;prototype&#160;produced&#160;a&#160;snippet&#160;that&#160;encodes&#160;a&#160;decision&#160;more&#160;precisely&#160;than&#160;prose&#160;can&#160;(state&#160;machine,&#160;reducer,&#160;schema,&#160;type&#160;shape),&#160;inline&#160;it&#160;and&#160;note&#160;briefly&#160;that&#160;it&#160;came&#160;from&#160;a&#160;prototype.&#160;Trim&#160;to&#160;the&#160;decision-rich&#160;parts,&#160;not&#160;a&#160;working&#160;demo,&#160;just&#160;the&#160;important&#160;bits.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
