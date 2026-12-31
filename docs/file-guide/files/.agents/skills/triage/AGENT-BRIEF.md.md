# .agents/skills/triage/AGENT-BRIEF.md

[Original file](../../../../../../.agents/skills/triage/AGENT-BRIEF.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Writing Agent Briefs. The companion lists its sections and direct file references.

Source SHA-256: `7f5f87fed3033df1b06e083c480f3e847b1fbb0647746b8a4c6a50f9f26ef44f`. Size: 7,942 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/triage/SKILL.md](SKILL.md.md) — literal reference on line 93.

Incoming imports and literal references from other scanned files:

- [.agents/skills/triage/SKILL.md](SKILL.md.md) — literal reference on line 21.

## Document sections

- Writing Agent Briefs
- Principles
- Durability over precision
- Behavioral, not procedural
- Complete acceptance criteria
- Explicit scope boundaries
- Template
- Agent Brief
- Examples
- Good agent brief (bug)
- Agent Brief
- Good agent brief (enhancement)
- Agent Brief
- Good agent brief (PR)
- Agent Brief
- Bad agent brief
- Agent Brief

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Writing&#160;Agent&#160;Briefs</code> | Starts the section “Writing Agent Briefs”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>An&#160;agent&#160;brief&#160;is&#160;a&#160;structured&#160;comment&#160;posted&#160;on&#160;a&#160;GitHub&#160;issue&#160;or&#160;PR&#160;when&#160;it&#160;moves&#160;to&#160;`ready-for-agent`.&#160;It&#160;is&#160;the&#160;authoritative&#160;specification&#160;that&#160;an&#160;AFK&#160;agent&#160;will&#160;work&#160;from.&#160;The&#160;original&#160;body&#160;and&#160;discussion&#160;are&#160;context:&#160;the&#160;agent&#160;brief&#160;is&#160;the&#160;contract.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>The&#160;brief&#160;states&#160;**what&#160;the&#160;agent&#160;should&#160;do**,&#160;which&#160;stretches&#160;to&#160;both&#160;surfaces:&#160;for&#160;an&#160;issue,&#160;that&#x27;s&#160;building&#160;the&#160;change&#160;from&#160;nothing;&#160;for&#160;a&#160;PR,&#160;it&#x27;s&#160;what&#x27;s&#160;left&#160;to&#160;do&#160;*to&#160;the&#160;existing&#160;diff*:&#160;finish&#160;it,&#160;close&#160;gaps,&#160;address&#160;review&#160;points.&#160;Same&#160;principles&#160;either&#160;way;&#160;the&#160;PR&#160;example&#160;below&#160;shows&#160;the&#160;difference.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Principles</code> | Starts the section “Principles”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>###&#160;Durability&#160;over&#160;precision</code> | Starts the section “Durability over precision”. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>The&#160;issue&#160;may&#160;sit&#160;in&#160;`ready-for-agent`&#160;for&#160;days&#160;or&#160;weeks.&#160;The&#160;codebase&#160;will&#160;change&#160;in&#160;the&#160;meantime.&#160;Write&#160;the&#160;brief&#160;so&#160;it&#160;stays&#160;useful&#160;even&#160;as&#160;files&#160;are&#160;renamed,&#160;moved,&#160;or&#160;refactored.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>-&#160;**Do**&#160;describe&#160;interfaces,&#160;types,&#160;and&#160;behavioral&#160;contracts</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;**Do**&#160;name&#160;specific&#160;types,&#160;function&#160;signatures,&#160;or&#160;config&#160;shapes&#160;that&#160;the&#160;agent&#160;should&#160;look&#160;for&#160;or&#160;modify</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>-&#160;**Don&#x27;t**&#160;reference&#160;file&#160;paths:&#160;they&#160;go&#160;stale</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code>-&#160;**Don&#x27;t**&#160;reference&#160;line&#160;numbers</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L17"></a>17 | <code>-&#160;**Don&#x27;t**&#160;assume&#160;the&#160;current&#160;implementation&#160;structure&#160;will&#160;remain&#160;the&#160;same</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>###&#160;Behavioral,&#160;not&#160;procedural</code> | Starts the section “Behavioral, not procedural”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>Describe&#160;**what**&#160;the&#160;system&#160;should&#160;do,&#160;not&#160;**how**&#160;to&#160;implement&#160;it.&#160;The&#160;agent&#160;will&#160;explore&#160;the&#160;codebase&#160;fresh&#160;and&#160;make&#160;its&#160;own&#160;implementation&#160;decisions.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>-&#160;**Good:**&#160;&quot;The&#160;`SkillConfig`&#160;type&#160;should&#160;accept&#160;an&#160;optional&#160;`schedule`&#160;field&#160;of&#160;type&#160;`CronExpression`&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;**Bad:**&#160;&quot;Open&#160;src/types/skill.ts&#160;and&#160;add&#160;a&#160;schedule&#160;field&#160;on&#160;line&#160;42&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;**Good:**&#160;&quot;When&#160;a&#160;user&#160;runs&#160;`/triage`&#160;with&#160;no&#160;arguments,&#160;they&#160;should&#160;see&#160;a&#160;summary&#160;of&#160;issues&#160;needing&#160;attention&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;**Bad:**&#160;&quot;Add&#160;a&#160;switch&#160;statement&#160;in&#160;the&#160;main&#160;handler&#160;function&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>###&#160;Complete&#160;acceptance&#160;criteria</code> | Starts the section “Complete acceptance criteria”. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>The&#160;agent&#160;needs&#160;to&#160;know&#160;when&#160;it&#x27;s&#160;done.&#160;Every&#160;agent&#160;brief&#160;must&#160;have&#160;concrete,&#160;testable&#160;acceptance&#160;criteria.&#160;Each&#160;criterion&#160;should&#160;be&#160;independently&#160;verifiable.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>-&#160;**Good:**&#160;&quot;Running&#160;`gh&#160;issue&#160;list&#160;--label&#160;needs-triage`&#160;returns&#160;issues&#160;that&#160;have&#160;been&#160;through&#160;initial&#160;classification&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code>-&#160;**Bad:**&#160;&quot;Triage&#160;should&#160;work&#160;correctly&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>###&#160;Explicit&#160;scope&#160;boundaries</code> | Starts the section “Explicit scope boundaries”. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>State&#160;what&#160;is&#160;out&#160;of&#160;scope.&#160;This&#160;prevents&#160;the&#160;agent&#160;from&#160;gold-plating&#160;or&#160;making&#160;assumptions&#160;about&#160;adjacent&#160;features.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>##&#160;Template</code> | Starts the section “Template”. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L42"></a>42 | <code>##&#160;Agent&#160;Brief</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>**Category:**&#160;bug&#160;/&#160;enhancement</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L45"></a>45 | <code>**Summary:**&#160;one-line&#160;description&#160;of&#160;what&#160;needs&#160;to&#160;happen</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>**Current&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L48"></a>48 | <code>Describe&#160;what&#160;happens&#160;now.&#160;For&#160;bugs,&#160;this&#160;is&#160;the&#160;broken&#160;behavior.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L49"></a>49 | <code>For&#160;enhancements,&#160;this&#160;is&#160;the&#160;status&#160;quo&#160;the&#160;feature&#160;builds&#160;on.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>**Desired&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>Describe&#160;what&#160;should&#160;happen&#160;after&#160;the&#160;agent&#x27;s&#160;work&#160;is&#160;complete.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L53"></a>53 | <code>Be&#160;specific&#160;about&#160;edge&#160;cases&#160;and&#160;error&#160;conditions.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>**Key&#160;interfaces:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L56"></a>56 | <code>-&#160;`TypeName`:&#160;what&#160;needs&#160;to&#160;change&#160;and&#160;why</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L57"></a>57 | <code>-&#160;`functionName()`&#160;return&#160;type:&#160;what&#160;it&#160;currently&#160;returns&#160;vs&#160;what&#160;it&#160;should&#160;return</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L58"></a>58 | <code>-&#160;Config&#160;shape:&#160;any&#160;new&#160;configuration&#160;options&#160;needed</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>**Acceptance&#160;criteria:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L61"></a>61 | <code>-&#160;[&#160;]&#160;Specific,&#160;testable&#160;criterion&#160;1</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L62"></a>62 | <code>-&#160;[&#160;]&#160;Specific,&#160;testable&#160;criterion&#160;2</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L63"></a>63 | <code>-&#160;[&#160;]&#160;Specific,&#160;testable&#160;criterion&#160;3</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L64"></a>64 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L65"></a>65 | <code>**Out&#160;of&#160;scope:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L66"></a>66 | <code>-&#160;Thing&#160;that&#160;should&#160;NOT&#160;be&#160;changed&#160;or&#160;addressed&#160;in&#160;this&#160;issue</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L67"></a>67 | <code>-&#160;Adjacent&#160;feature&#160;that&#160;might&#160;seem&#160;related&#160;but&#160;is&#160;separate</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L68"></a>68 | <code>```</code> | Closes the literal example/code block. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>##&#160;Examples</code> | Starts the section “Examples”. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>###&#160;Good&#160;agent&#160;brief&#160;(bug)</code> | Starts the section “Good agent brief (bug)”. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L75"></a>75 | <code>##&#160;Agent&#160;Brief</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L76"></a>76 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L77"></a>77 | <code>**Category:**&#160;bug</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L78"></a>78 | <code>**Summary:**&#160;Skill&#160;description&#160;truncation&#160;drops&#160;mid-word,&#160;producing&#160;broken&#160;output</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L79"></a>79 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L80"></a>80 | <code>**Current&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L81"></a>81 | <code>When&#160;a&#160;skill&#160;description&#160;exceeds&#160;1024&#160;characters,&#160;it&#160;is&#160;truncated&#160;at&#160;exactly</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L82"></a>82 | <code>1024&#160;characters&#160;regardless&#160;of&#160;word&#160;boundaries.&#160;This&#160;produces&#160;descriptions</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L83"></a>83 | <code>that&#160;end&#160;mid-word&#160;(e.g.&#160;&quot;Use&#160;when&#160;the&#160;user&#160;wants&#160;to&#160;confi&quot;).</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L84"></a>84 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L85"></a>85 | <code>**Desired&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L86"></a>86 | <code>Truncation&#160;should&#160;break&#160;at&#160;the&#160;last&#160;word&#160;boundary&#160;before&#160;1024&#160;characters</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L87"></a>87 | <code>and&#160;append&#160;&quot;...&quot;&#160;to&#160;indicate&#160;truncation.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L88"></a>88 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L89"></a>89 | <code>**Key&#160;interfaces:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L90"></a>90 | <code>-&#160;The&#160;`SkillMetadata`&#160;type&#x27;s&#160;`description`&#160;field:&#160;no&#160;type&#160;change&#160;needed,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L91"></a>91 | <code>&#160;&#160;but&#160;the&#160;validation/processing&#160;logic&#160;that&#160;populates&#160;it&#160;needs&#160;to&#160;respect</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L92"></a>92 | <code>&#160;&#160;word&#160;boundaries</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L93"></a>93 | <code>-&#160;Any&#160;function&#160;that&#160;reads&#160;SKILL.md&#160;frontmatter&#160;and&#160;extracts&#160;the&#160;description</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L94"></a>94 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L95"></a>95 | <code>**Acceptance&#160;criteria:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L96"></a>96 | <code>-&#160;[&#160;]&#160;Descriptions&#160;under&#160;1024&#160;chars&#160;are&#160;unchanged</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L97"></a>97 | <code>-&#160;[&#160;]&#160;Descriptions&#160;over&#160;1024&#160;chars&#160;are&#160;truncated&#160;at&#160;the&#160;last&#160;word&#160;boundary</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L98"></a>98 | <code>&#160;&#160;&#160;&#160;&#160;&#160;before&#160;1024&#160;chars</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L99"></a>99 | <code>-&#160;[&#160;]&#160;Truncated&#160;descriptions&#160;end&#160;with&#160;&quot;...&quot;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L100"></a>100 | <code>-&#160;[&#160;]&#160;The&#160;total&#160;length&#160;including&#160;&quot;...&quot;&#160;does&#160;not&#160;exceed&#160;1024&#160;chars</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>**Out&#160;of&#160;scope:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L103"></a>103 | <code>-&#160;Changing&#160;the&#160;1024&#160;char&#160;limit&#160;itself</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L104"></a>104 | <code>-&#160;Multi-line&#160;description&#160;support</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L105"></a>105 | <code>```</code> | Closes the literal example/code block. |
| <a id="L106"></a>106 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L107"></a>107 | <code>###&#160;Good&#160;agent&#160;brief&#160;(enhancement)</code> | Starts the section “Good agent brief (enhancement)”. |
| <a id="L108"></a>108 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L109"></a>109 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L110"></a>110 | <code>##&#160;Agent&#160;Brief</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L111"></a>111 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L112"></a>112 | <code>**Category:**&#160;enhancement</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L113"></a>113 | <code>**Summary:**&#160;Add&#160;`.out-of-scope/`&#160;directory&#160;support&#160;for&#160;tracking&#160;rejected&#160;feature&#160;requests</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L114"></a>114 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L115"></a>115 | <code>**Current&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L116"></a>116 | <code>When&#160;a&#160;feature&#160;request&#160;is&#160;rejected,&#160;the&#160;issue&#160;is&#160;closed&#160;with&#160;a&#160;`wontfix`&#160;label</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L117"></a>117 | <code>and&#160;a&#160;comment.&#160;There&#160;is&#160;no&#160;persistent&#160;record&#160;of&#160;the&#160;decision&#160;or&#160;reasoning.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L118"></a>118 | <code>Future&#160;similar&#160;requests&#160;require&#160;the&#160;maintainer&#160;to&#160;recall&#160;or&#160;search&#160;for&#160;the</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L119"></a>119 | <code>prior&#160;discussion.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L120"></a>120 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L121"></a>121 | <code>**Desired&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L122"></a>122 | <code>Rejected&#160;feature&#160;requests&#160;should&#160;be&#160;documented&#160;in&#160;`.out-of-scope/&lt;concept&gt;.md`</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L123"></a>123 | <code>files&#160;that&#160;capture&#160;the&#160;decision,&#160;reasoning,&#160;and&#160;links&#160;to&#160;all&#160;issues&#160;that</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L124"></a>124 | <code>requested&#160;the&#160;feature.&#160;When&#160;triaging&#160;new&#160;issues,&#160;these&#160;files&#160;should&#160;be</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L125"></a>125 | <code>checked&#160;for&#160;matches.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L126"></a>126 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L127"></a>127 | <code>**Key&#160;interfaces:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L128"></a>128 | <code>-&#160;Markdown&#160;file&#160;format&#160;in&#160;`.out-of-scope/`:&#160;each&#160;file&#160;should&#160;have&#160;a</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L129"></a>129 | <code>&#160;&#160;`#&#160;Concept&#160;Name`&#160;heading,&#160;a&#160;`**Decision:**`&#160;line,&#160;a&#160;`**Reason:**`&#160;line,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L130"></a>130 | <code>&#160;&#160;and&#160;a&#160;`**Prior&#160;requests:**`&#160;list&#160;with&#160;issue&#160;links</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L131"></a>131 | <code>-&#160;The&#160;triage&#160;workflow&#160;should&#160;read&#160;all&#160;`.out-of-scope/*.md`&#160;files&#160;early</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L132"></a>132 | <code>&#160;&#160;and&#160;match&#160;incoming&#160;issues&#160;against&#160;them&#160;by&#160;concept&#160;similarity</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L133"></a>133 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L134"></a>134 | <code>**Acceptance&#160;criteria:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L135"></a>135 | <code>-&#160;[&#160;]&#160;Closing&#160;a&#160;feature&#160;as&#160;wontfix&#160;creates/updates&#160;a&#160;file&#160;in&#160;`.out-of-scope/`</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L136"></a>136 | <code>-&#160;[&#160;]&#160;The&#160;file&#160;includes&#160;the&#160;decision,&#160;reasoning,&#160;and&#160;link&#160;to&#160;the&#160;closed&#160;issue</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L137"></a>137 | <code>-&#160;[&#160;]&#160;If&#160;a&#160;matching&#160;`.out-of-scope/`&#160;file&#160;already&#160;exists,&#160;the&#160;new&#160;issue&#160;is</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L138"></a>138 | <code>&#160;&#160;&#160;&#160;&#160;&#160;appended&#160;to&#160;its&#160;&quot;Prior&#160;requests&quot;&#160;list&#160;rather&#160;than&#160;creating&#160;a&#160;duplicate</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L139"></a>139 | <code>-&#160;[&#160;]&#160;During&#160;triage,&#160;existing&#160;`.out-of-scope/`&#160;files&#160;are&#160;checked&#160;and&#160;surfaced</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L140"></a>140 | <code>&#160;&#160;&#160;&#160;&#160;&#160;when&#160;a&#160;new&#160;issue&#160;matches&#160;a&#160;prior&#160;rejection</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L141"></a>141 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L142"></a>142 | <code>**Out&#160;of&#160;scope:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L143"></a>143 | <code>-&#160;Automated&#160;matching&#160;(human&#160;confirms&#160;the&#160;match)</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L144"></a>144 | <code>-&#160;Reopening&#160;previously&#160;rejected&#160;features</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L145"></a>145 | <code>-&#160;Bug&#160;reports&#160;(only&#160;enhancement&#160;rejections&#160;go&#160;to&#160;`.out-of-scope/`)</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L146"></a>146 | <code>```</code> | Closes the literal example/code block. |
| <a id="L147"></a>147 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L148"></a>148 | <code>###&#160;Good&#160;agent&#160;brief&#160;(PR)</code> | Starts the section “Good agent brief (PR)”. |
| <a id="L149"></a>149 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L150"></a>150 | <code>For&#160;a&#160;PR,&#160;&quot;Current&#160;behavior&quot;&#160;describes&#160;the&#160;state&#160;of&#160;the&#160;diff,&#160;and&#160;the&#160;brief&#160;asks&#160;the&#160;agent&#160;to&#160;finish&#160;or&#160;fix&#160;it&#160;rather&#160;than&#160;build&#160;from&#160;scratch.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L151"></a>151 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L152"></a>152 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L153"></a>153 | <code>##&#160;Agent&#160;Brief</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L154"></a>154 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L155"></a>155 | <code>**Category:**&#160;enhancement</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L156"></a>156 | <code>**Summary:**&#160;Finish&#160;the&#160;contributor&#x27;s&#160;`--json`&#160;output&#160;flag&#160;for&#160;`triage&#160;list`</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L157"></a>157 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L158"></a>158 | <code>**Current&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L159"></a>159 | <code>The&#160;PR&#160;adds&#160;a&#160;`--json`&#160;flag&#160;that&#160;serializes&#160;the&#160;issue&#160;list&#160;to&#160;JSON.&#160;The&#160;happy</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L160"></a>160 | <code>path&#160;works&#160;and&#160;the&#160;diff&#160;matches&#160;the&#160;project&#x27;s&#160;command&#160;structure.&#160;Two&#160;gaps</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L161"></a>161 | <code>remain:&#160;errors&#160;are&#160;still&#160;printed&#160;as&#160;human&#160;text&#160;(not&#160;JSON),&#160;and&#160;the&#160;new&#160;flag&#160;has</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L162"></a>162 | <code>no&#160;test&#160;coverage.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L163"></a>163 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L164"></a>164 | <code>**Desired&#160;behavior:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L165"></a>165 | <code>With&#160;`--json`,&#160;all&#160;output&#160;(including&#160;errors)&#160;is&#160;well-formed&#160;JSON&#160;on&#160;stdout,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L166"></a>166 | <code>and&#160;the&#160;command&#x27;s&#160;exit&#160;codes&#160;are&#160;unchanged.&#160;The&#160;existing&#160;human-readable&#160;output</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L167"></a>167 | <code>is&#160;untouched&#160;when&#160;the&#160;flag&#160;is&#160;absent.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L168"></a>168 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L169"></a>169 | <code>**Key&#160;interfaces:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L170"></a>170 | <code>-&#160;The&#160;command&#x27;s&#160;error&#160;path&#160;should&#160;emit&#160;`{&#160;&quot;error&quot;:&#160;string&#160;}`&#160;under&#160;`--json`</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L171"></a>171 | <code>&#160;&#160;instead&#160;of&#160;the&#160;plain-text&#160;error</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L172"></a>172 | <code>-&#160;Reuse&#160;the&#160;existing&#160;serializer&#160;the&#160;PR&#160;already&#160;added;&#160;don&#x27;t&#160;introduce&#160;a&#160;second</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L173"></a>173 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L174"></a>174 | <code>**Acceptance&#160;criteria:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L175"></a>175 | <code>-&#160;[&#160;]&#160;`triage&#160;list&#160;--json`&#160;emits&#160;valid&#160;JSON&#160;for&#160;both&#160;success&#160;and&#160;error&#160;cases</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L176"></a>176 | <code>-&#160;[&#160;]&#160;Exit&#160;codes&#160;match&#160;the&#160;non-JSON&#160;command</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L177"></a>177 | <code>-&#160;[&#160;]&#160;A&#160;test&#160;covers&#160;the&#160;`--json`&#160;success&#160;output&#160;and&#160;one&#160;error&#160;case</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L178"></a>178 | <code>-&#160;[&#160;]&#160;Default&#160;(non-JSON)&#160;output&#160;is&#160;byte-for-byte&#160;unchanged</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L179"></a>179 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L180"></a>180 | <code>**Out&#160;of&#160;scope:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L181"></a>181 | <code>-&#160;Adding&#160;`--json`&#160;to&#160;any&#160;other&#160;command</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L182"></a>182 | <code>-&#160;Changing&#160;the&#160;JSON&#160;shape&#160;of&#160;the&#160;success&#160;payload&#160;the&#160;PR&#160;already&#160;defined</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L183"></a>183 | <code>```</code> | Closes the literal example/code block. |
| <a id="L184"></a>184 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L185"></a>185 | <code>###&#160;Bad&#160;agent&#160;brief</code> | Starts the section “Bad agent brief”. |
| <a id="L186"></a>186 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L187"></a>187 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L188"></a>188 | <code>##&#160;Agent&#160;Brief</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L189"></a>189 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L190"></a>190 | <code>**Summary:**&#160;Fix&#160;the&#160;triage&#160;bug</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L191"></a>191 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L192"></a>192 | <code>**What&#160;to&#160;do:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L193"></a>193 | <code>The&#160;triage&#160;thing&#160;is&#160;broken.&#160;Look&#160;at&#160;the&#160;main&#160;file&#160;and&#160;fix&#160;it.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L194"></a>194 | <code>The&#160;function&#160;around&#160;line&#160;150&#160;has&#160;the&#160;issue.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L195"></a>195 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L196"></a>196 | <code>**Files&#160;to&#160;change:**</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L197"></a>197 | <code>-&#160;src/triage/handler.ts&#160;(line&#160;150)</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L198"></a>198 | <code>-&#160;src/types.ts&#160;(line&#160;42)</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L199"></a>199 | <code>```</code> | Closes the literal example/code block. |
| <a id="L200"></a>200 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L201"></a>201 | <code>This&#160;is&#160;bad&#160;because:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L202"></a>202 | <code>-&#160;No&#160;category</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L203"></a>203 | <code>-&#160;Vague&#160;description&#160;(&quot;the&#160;triage&#160;thing&#160;is&#160;broken&quot;)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L204"></a>204 | <code>-&#160;References&#160;file&#160;paths&#160;and&#160;line&#160;numbers&#160;that&#160;will&#160;go&#160;stale</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L205"></a>205 | <code>-&#160;No&#160;acceptance&#160;criteria</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L206"></a>206 | <code>-&#160;No&#160;scope&#160;boundaries</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L207"></a>207 | <code>-&#160;No&#160;description&#160;of&#160;current&#160;vs&#160;desired&#160;behavior</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
