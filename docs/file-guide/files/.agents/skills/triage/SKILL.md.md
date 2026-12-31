# .agents/skills/triage/SKILL.md

[Original file](../../../../../../.agents/skills/triage/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Triage. The companion lists its sections and direct file references.

Source SHA-256: `917b0baf74be583e74f110857ed45df2766617f75c00baf61fd136d7af515edf`. Size: 6,558 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/triage/AGENT-BRIEF.md](AGENT-BRIEF.md.md) — literal reference on line 21.
- [.agents/skills/triage/OUT-OF-SCOPE.md](OUT-OF-SCOPE.md.md) — literal reference on line 22.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 76.

Incoming imports and literal references from other scanned files:

- [.agents/skills/triage/AGENT-BRIEF.md](AGENT-BRIEF.md.md) — literal reference on line 93.

## Document sections

- Triage
- Reference docs
- Roles
- Invocation
- Show what needs attention
- Triage a specific issue or PR
- Quick state override
- Needs-info template
- Triage Notes
- Resuming a previous session

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;triage</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Move&#160;issues&#160;and&#160;external&#160;PRs&#160;through&#160;a&#160;state&#160;machine&#160;of&#160;triage&#160;roles,&#160;categorise,&#160;verify,&#160;grill&#160;if&#160;needed,&#160;and&#160;write&#160;agent-ready&#160;briefs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>#&#160;Triage</code> | Starts the section “Triage”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>Move&#160;issues&#160;on&#160;the&#160;project&#160;issue&#160;tracker&#160;through&#160;a&#160;small&#160;state&#160;machine&#160;of&#160;triage&#160;roles.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>If&#160;this&#160;repo&#160;treats&#160;external&#160;pull&#160;requests&#160;as&#160;a&#160;request&#160;surface&#160;(see&#160;the&#160;issue-tracker&#160;config),&#160;triage&#160;covers&#160;them&#160;too:&#160;**a&#160;PR&#160;is&#160;an&#160;issue&#160;with&#160;attached&#160;code**,&#160;using&#160;the&#160;same&#160;roles,&#160;same&#160;states,&#160;and&#160;same&#160;machine,&#160;with&#160;a&#160;few&#160;deltas&#160;marked&#160;&quot;for&#160;a&#160;PR&quot;&#160;below.&#160;Resolve&#160;a&#160;bare&#160;`#42`&#160;to&#160;an&#160;issue&#160;or&#160;PR&#160;per&#160;the&#160;tracker&#160;config.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>Every&#160;comment&#160;or&#160;issue&#160;posted&#160;to&#160;the&#160;issue&#160;tracker&#160;during&#160;triage&#160;**must**&#160;start&#160;with&#160;this&#160;disclaimer:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>```</code> | Opens a literal example/code block. |
| <a id="L16"></a>16 | <code>&gt;&#160;*This&#160;was&#160;generated&#160;by&#160;AI&#160;during&#160;triage.*</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code>```</code> | Closes the literal example/code block. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;Reference&#160;docs</code> | Starts the section “Reference docs”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>-&#160;[AGENT-BRIEF.md](AGENT-BRIEF.md):&#160;how&#160;to&#160;write&#160;durable&#160;agent&#160;briefs</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;[OUT-OF-SCOPE.md](OUT-OF-SCOPE.md):&#160;how&#160;the&#160;`.out-of-scope/`&#160;knowledge&#160;base&#160;works</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>##&#160;Roles</code> | Starts the section “Roles”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>Two&#160;**category**&#160;roles:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>-&#160;`bug`:&#160;something&#160;is&#160;broken</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;`enhancement`:&#160;new&#160;feature&#160;or&#160;improvement</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>Five&#160;**state**&#160;roles:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>-&#160;`needs-triage`:&#160;maintainer&#160;needs&#160;to&#160;evaluate</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code>-&#160;`needs-info`:&#160;waiting&#160;on&#160;reporter&#160;for&#160;more&#160;information</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>-&#160;`ready-for-agent`:&#160;fully&#160;specified,&#160;ready&#160;for&#160;an&#160;AFK&#160;agent</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>-&#160;`ready-for-human`:&#160;needs&#160;human&#160;implementation</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>-&#160;`wontfix`:&#160;will&#160;not&#160;be&#160;actioned</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>For&#160;a&#160;PR,&#160;the&#160;same&#160;states&#160;read&#160;against&#160;the&#160;attached&#160;code:&#160;`ready-for-agent`&#160;means&#160;a&#160;brief&#160;is&#160;attached&#160;and&#160;an&#160;agent&#160;should&#160;take&#160;the&#160;next&#160;step&#160;on&#160;the&#160;diff;&#160;`ready-for-human`&#160;means&#160;it&#x27;s&#160;ready&#160;for&#160;a&#160;human&#160;to&#160;merge.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>Every&#160;triaged&#160;issue&#160;should&#160;carry&#160;exactly&#160;one&#160;category&#160;role&#160;and&#160;one&#160;state&#160;role.&#160;If&#160;state&#160;roles&#160;conflict,&#160;flag&#160;it&#160;and&#160;ask&#160;the&#160;maintainer&#160;before&#160;doing&#160;anything&#160;else.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>These&#160;are&#160;canonical&#160;role&#160;names.&#160;The&#160;actual&#160;label&#160;strings&#160;used&#160;in&#160;the&#160;issue&#160;tracker&#160;may&#160;differ.&#160;The&#160;mapping&#160;should&#160;have&#160;been&#160;provided&#160;to&#160;you.&#160;If&#160;not,&#160;tell&#160;the&#160;user&#160;to&#160;run&#160;`/setup-matt-pocock-skills`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>State&#160;transitions:&#160;an&#160;unlabeled&#160;issue&#160;normally&#160;goes&#160;to&#160;`needs-triage`&#160;first;&#160;from&#160;there&#160;it&#160;moves&#160;to&#160;`needs-info`,&#160;`ready-for-agent`,&#160;`ready-for-human`,&#160;or&#160;`wontfix`.&#160;`needs-info`&#160;returns&#160;to&#160;`needs-triage`&#160;once&#160;the&#160;reporter&#160;replies.&#160;The&#160;maintainer&#160;can&#160;override&#160;at&#160;any&#160;time;&#160;flag&#160;transitions&#160;that&#160;look&#160;unusual&#160;and&#160;ask&#160;before&#160;proceeding.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>##&#160;Invocation</code> | Starts the section “Invocation”. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>The&#160;maintainer&#160;invokes&#160;`/triage`&#160;and&#160;describes&#160;what&#160;they&#160;want&#160;in&#160;natural&#160;language.&#160;Interpret&#160;the&#160;request&#160;and&#160;act.&#160;Examples:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>-&#160;&quot;Show&#160;me&#160;anything&#160;that&#160;needs&#160;my&#160;attention&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L52"></a>52 | <code>-&#160;&quot;Let&#x27;s&#160;look&#160;at&#160;#42&quot;&#160;(issue&#160;or&#160;PR)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L53"></a>53 | <code>-&#160;&quot;Move&#160;#42&#160;to&#160;ready-for-agent&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L54"></a>54 | <code>-&#160;&quot;What&#x27;s&#160;ready&#160;for&#160;agents&#160;to&#160;pick&#160;up?&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>##&#160;Show&#160;what&#160;needs&#160;attention</code> | Starts the section “Show what needs attention”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>Query&#160;the&#160;issue&#160;tracker&#160;and&#160;present&#160;three&#160;buckets,&#160;oldest&#160;first:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>1.&#160;**Unlabeled**:&#160;never&#160;triaged.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L61"></a>61 | <code>2.&#160;**`needs-triage`**:&#160;evaluation&#160;in&#160;progress.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L62"></a>62 | <code>3.&#160;**`needs-info`&#160;with&#160;reporter&#160;activity&#160;since&#160;the&#160;last&#160;triage&#160;notes**:&#160;needs&#160;re-evaluation.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>When&#160;PRs&#160;are&#160;in&#160;scope,&#160;include&#160;external&#160;PRs&#160;in&#160;these&#160;buckets&#160;and&#160;tag&#160;each&#160;line&#160;`[PR]`&#160;or&#160;`[issue]`.&#160;Discovery&#160;surfaces&#160;only&#160;*external*&#160;PRs&#160;(the&#160;tracker&#160;config&#160;defines&#160;who&#160;counts&#160;as&#160;external),&#160;so&#160;a&#160;collaborator&#x27;s&#160;in-flight&#160;PR&#160;is&#160;not&#160;triage&#160;work.&#160;This&#160;filter&#160;is&#160;discovery-only;&#160;an&#160;explicitly&#160;named&#160;PR&#160;is&#160;always&#160;triaged&#160;regardless&#160;of&#160;author.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L65"></a>65 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L66"></a>66 | <code>Show&#160;counts&#160;and&#160;a&#160;one-line&#160;summary&#160;per&#160;item.&#160;Let&#160;the&#160;maintainer&#160;pick.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L67"></a>67 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L68"></a>68 | <code>##&#160;Triage&#160;a&#160;specific&#160;issue&#160;or&#160;PR</code> | Starts the section “Triage a specific issue or PR”. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>1.&#160;**Gather&#160;context.**&#160;Read&#160;the&#160;full&#160;issue&#160;or&#160;PR&#160;(body,&#160;comments,&#160;labels,&#160;author,&#160;dates;&#160;for&#160;a&#160;PR,&#160;the&#160;diff&#160;too).&#160;Parse&#160;any&#160;prior&#160;triage&#160;notes&#160;so&#160;you&#160;don&#x27;t&#160;re-ask&#160;resolved&#160;questions.&#160;Explore&#160;the&#160;codebase&#160;using&#160;the&#160;project&#x27;s&#160;domain&#160;glossary,&#160;respecting&#160;ADRs&#160;in&#160;the&#160;area.&#160;Run&#160;two&#160;checks&#160;against&#160;the&#160;codebase:&#160;(a)&#160;**redundancy**:&#160;search&#160;for&#160;an&#160;existing&#160;implementation&#160;of&#160;the&#160;requested&#160;behavior&#160;by&#160;domain&#160;concept&#160;(not&#160;just&#160;the&#160;request&#x27;s&#160;wording),&#160;and&#160;report&#160;where&#160;you&#160;looked.&#160;If&#160;found,&#160;it&#x27;s&#160;an&#160;already-implemented&#160;`wontfix`&#160;(step&#160;5).&#160;(b)&#160;**prior&#160;rejection**:&#160;read&#160;`.out-of-scope/*.md`&#160;and&#160;surface&#160;any&#160;that&#160;resembles&#160;this&#160;request.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>2.&#160;**Recommend.**&#160;Tell&#160;the&#160;maintainer&#160;your&#160;category&#160;and&#160;state&#160;recommendation&#160;with&#160;reasoning,&#160;plus&#160;a&#160;brief&#160;codebase&#160;summary&#160;relevant&#160;to&#160;the&#160;request&#160;(including&#160;whether&#160;it&#x27;s&#160;already&#160;implemented).&#160;Wait&#160;for&#160;direction.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>3.&#160;**Verify&#160;the&#160;claim.**&#160;Before&#160;any&#160;grilling,&#160;check&#160;that&#160;the&#160;claim&#160;holds&#160;up.&#160;For&#160;a&#160;bug,&#160;reproduce&#160;it&#160;from&#160;the&#160;reporter&#x27;s&#160;steps.&#160;For&#160;a&#160;PR,&#160;confirm&#160;the&#160;diff&#160;does&#160;what&#160;it&#160;claims:&#160;check&#160;it&#160;out,&#160;run&#160;the&#160;relevant&#160;tests&#160;or&#160;commands.&#160;Report&#160;what&#160;happened:&#160;confirmed&#160;(with&#160;code&#160;path),&#160;failed,&#160;or&#160;insufficient&#160;detail&#160;(a&#160;strong&#160;`needs-info`&#160;signal).&#160;A&#160;confirmed&#160;verification&#160;makes&#160;a&#160;much&#160;stronger&#160;agent&#160;brief.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L75"></a>75 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L76"></a>76 | <code>4.&#160;**Grill&#160;(if&#160;needed).**&#160;If&#160;the&#160;request&#160;needs&#160;fleshing&#160;out,&#160;call&#160;the&#160;Skill&#160;tool&#160;twice,&#160;for&#160;&quot;grilling&quot;&#160;and&#160;&quot;domain-modeling&quot;,&#160;and&#160;grill&#160;it&#160;into&#160;shape&#160;a&#160;round&#160;of&#160;questions&#160;at&#160;a&#160;time,&#160;sharpening&#160;domain&#160;terms&#160;and&#160;updating&#160;`GLOSSARY.md`/ADRs&#160;inline&#160;as&#160;decisions&#160;land.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>5.&#160;**Apply&#160;the&#160;outcome:**</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;-&#160;`ready-for-agent`:&#160;post&#160;an&#160;agent&#160;brief&#160;comment&#160;([AGENT-BRIEF.md](AGENT-BRIEF.md)).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;-&#160;`ready-for-human`:&#160;same&#160;structure&#160;as&#160;an&#160;agent&#160;brief,&#160;but&#160;note&#160;why&#160;it&#160;can&#x27;t&#160;be&#160;delegated&#160;(judgment&#160;calls,&#160;external&#160;access,&#160;design&#160;decisions,&#160;manual&#160;testing).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;-&#160;`needs-info`:&#160;post&#160;triage&#160;notes&#160;(template&#160;below).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;-&#160;For&#160;`wontfix`,&#160;close&#160;the&#160;issue,&#160;with&#160;the&#160;comment&#160;depending&#160;on&#160;*why*:</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;&#160;-&#160;**Already&#160;implemented**:&#160;the&#160;change&#160;already&#160;exists&#160;in&#160;the&#160;codebase.&#160;Point&#160;to&#160;where&#160;it&#160;lives;&#160;do&#160;**not**&#160;write&#160;to&#160;`.out-of-scope/`&#160;(that&#160;KB&#160;is&#160;for&#160;*rejected*&#160;requests,&#160;not&#160;built&#160;ones).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;-&#160;**Rejected&#160;(bug)**:&#160;give&#160;a&#160;polite&#160;explanation,&#160;then&#160;close.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;-&#160;**Rejected&#160;(enhancement)**:&#160;write&#160;to&#160;`.out-of-scope/`,&#160;link&#160;to&#160;it&#160;from&#160;a&#160;comment,&#160;then&#160;close&#160;([OUT-OF-SCOPE.md](OUT-OF-SCOPE.md)).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;-&#160;`needs-triage`:&#160;apply&#160;the&#160;role.&#160;Optional&#160;comment&#160;if&#160;there&#x27;s&#160;partial&#160;progress.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>##&#160;Quick&#160;state&#160;override</code> | Starts the section “Quick state override”. |
| <a id="L89"></a>89 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L90"></a>90 | <code>If&#160;the&#160;maintainer&#160;says&#160;&quot;move&#160;#42&#160;to&#160;ready-for-agent&quot;,&#160;trust&#160;them&#160;and&#160;apply&#160;the&#160;role&#160;directly.&#160;Confirm&#160;what&#160;you&#x27;re&#160;about&#160;to&#160;do&#160;(role&#160;changes,&#160;comment,&#160;close),&#160;then&#160;act.&#160;Skip&#160;grilling.&#160;If&#160;moving&#160;to&#160;`ready-for-agent`&#160;without&#160;a&#160;grilling&#160;session,&#160;ask&#160;whether&#160;they&#160;want&#160;to&#160;write&#160;an&#160;agent&#160;brief.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>##&#160;Needs-info&#160;template</code> | Starts the section “Needs-info template”. |
| <a id="L93"></a>93 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L94"></a>94 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L95"></a>95 | <code>##&#160;Triage&#160;Notes</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L96"></a>96 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L97"></a>97 | <code>**What&#160;we&#x27;ve&#160;established&#160;so&#160;far:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>-&#160;point&#160;1</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L100"></a>100 | <code>-&#160;point&#160;2</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>**What&#160;we&#160;still&#160;need&#160;from&#160;you&#160;(@reporter):**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L103"></a>103 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L104"></a>104 | <code>-&#160;question&#160;1</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L105"></a>105 | <code>-&#160;question&#160;2</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L106"></a>106 | <code>```</code> | Closes the literal example/code block. |
| <a id="L107"></a>107 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L108"></a>108 | <code>Capture&#160;everything&#160;resolved&#160;during&#160;grilling&#160;under&#160;&quot;established&#160;so&#160;far&quot;&#160;so&#160;the&#160;work&#160;isn&#x27;t&#160;lost.&#160;Questions&#160;must&#160;be&#160;specific&#160;and&#160;actionable,&#160;not&#160;&quot;please&#160;provide&#160;more&#160;info&quot;.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L109"></a>109 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L110"></a>110 | <code>##&#160;Resuming&#160;a&#160;previous&#160;session</code> | Starts the section “Resuming a previous session”. |
| <a id="L111"></a>111 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L112"></a>112 | <code>If&#160;prior&#160;triage&#160;notes&#160;exist&#160;on&#160;the&#160;issue&#160;or&#160;PR,&#160;read&#160;them,&#160;check&#160;whether&#160;the&#160;reporter&#160;has&#160;answered&#160;any&#160;outstanding&#160;questions,&#160;and&#160;present&#160;an&#160;updated&#160;picture&#160;before&#160;continuing.&#160;Don&#x27;t&#160;re-ask&#160;resolved&#160;questions.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
