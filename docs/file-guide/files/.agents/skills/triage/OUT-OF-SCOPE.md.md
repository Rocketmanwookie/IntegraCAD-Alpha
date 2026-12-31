# .agents/skills/triage/OUT-OF-SCOPE.md

[Original file](../../../../../../.agents/skills/triage/OUT-OF-SCOPE.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Out-of-Scope Knowledge Base. The companion lists its sections and direct file references.

Source SHA-256: `1fbf9b432130c6380aa65813b55553cfda150309b27c595e183f8e335b8a190d`. Size: 4,667 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/triage/SKILL.md](SKILL.md.md) — literal reference on line 22.

## Document sections

- Out-of-Scope Knowledge Base
- Directory structure
- File format
- Dark Mode
- Why this is out of scope
- Prior requests
- Naming the file
- Writing the reason
- When to check `.out-of-scope/`
- When to write to `.out-of-scope/`
- Updating or removing out-of-scope files

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Out-of-Scope&#160;Knowledge&#160;Base</code> | Starts the section “Out-of-Scope Knowledge Base”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>The&#160;`.out-of-scope/`&#160;directory&#160;in&#160;a&#160;repo&#160;stores&#160;persistent&#160;records&#160;of&#160;rejected&#160;feature&#160;requests.&#160;It&#160;serves&#160;two&#160;purposes:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>1.&#160;**Institutional&#160;memory**:&#160;why&#160;a&#160;feature&#160;was&#160;rejected,&#160;so&#160;the&#160;reasoning&#160;isn&#x27;t&#160;lost&#160;when&#160;the&#160;issue&#160;is&#160;closed</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code>2.&#160;**Deduplication**:&#160;when&#160;a&#160;new&#160;issue&#160;comes&#160;in&#160;that&#160;matches&#160;a&#160;prior&#160;rejection,&#160;the&#160;skill&#160;can&#160;surface&#160;the&#160;previous&#160;decision&#160;instead&#160;of&#160;re-litigating&#160;it</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>##&#160;Directory&#160;structure</code> | Starts the section “Directory structure”. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>```</code> | Opens a literal example/code block. |
| <a id="L11"></a>11 | <code>.out-of-scope/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L12"></a>12 | <code>├──&#160;dark-mode.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>├──&#160;plugin-system.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>└──&#160;graphql-api.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code>```</code> | Closes the literal example/code block. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>One&#160;file&#160;per&#160;**concept**,&#160;not&#160;per&#160;issue.&#160;Multiple&#160;issues&#160;requesting&#160;the&#160;same&#160;thing&#160;are&#160;grouped&#160;under&#160;one&#160;file.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;File&#160;format</code> | Starts the section “File format”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>The&#160;file&#160;should&#160;be&#160;written&#160;in&#160;a&#160;relaxed,&#160;readable&#160;style,&#160;more&#160;like&#160;a&#160;short&#160;design&#160;document&#160;than&#160;a&#160;database&#160;entry.&#160;Use&#160;paragraphs,&#160;code&#160;samples,&#160;and&#160;examples&#160;to&#160;make&#160;the&#160;reasoning&#160;clear&#160;and&#160;useful&#160;to&#160;someone&#160;encountering&#160;it&#160;for&#160;the&#160;first&#160;time.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L24"></a>24 | <code>#&#160;Dark&#160;Mode</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>This&#160;project&#160;does&#160;not&#160;support&#160;dark&#160;mode&#160;or&#160;user-facing&#160;theming.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>##&#160;Why&#160;this&#160;is&#160;out&#160;of&#160;scope</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>The&#160;rendering&#160;pipeline&#160;assumes&#160;a&#160;single&#160;color&#160;palette&#160;defined&#160;in</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>`ThemeConfig`.&#160;Supporting&#160;multiple&#160;themes&#160;would&#160;require:</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>-&#160;A&#160;theme&#160;context&#160;provider&#160;wrapping&#160;the&#160;entire&#160;component&#160;tree</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>-&#160;Per-component&#160;theme-aware&#160;style&#160;resolution</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L35"></a>35 | <code>-&#160;A&#160;persistence&#160;layer&#160;for&#160;user&#160;theme&#160;preferences</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>This&#160;is&#160;a&#160;significant&#160;architectural&#160;change&#160;that&#160;doesn&#x27;t&#160;align&#160;with&#160;the</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L38"></a>38 | <code>project&#x27;s&#160;focus&#160;on&#160;content&#160;authoring.&#160;Theming&#160;is&#160;a&#160;concern&#160;for&#160;downstream</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L39"></a>39 | <code>consumers&#160;who&#160;embed&#160;or&#160;redistribute&#160;the&#160;output.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>```ts</code> | Closes the literal example/code block. |
| <a id="L42"></a>42 | <code>//&#160;The&#160;current&#160;ThemeConfig&#160;interface&#160;is&#160;not&#160;designed&#160;for&#160;runtime&#160;switching:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code>interface&#160;ThemeConfig&#160;{</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L44"></a>44 | <code>&#160;&#160;colors:&#160;ColorPalette;&#160;//&#160;single&#160;palette,&#160;resolved&#160;at&#160;build&#160;time</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code>&#160;&#160;fonts:&#160;FontStack;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code>}</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L47"></a>47 | <code>```</code> | Opens a literal example/code block. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>##&#160;Prior&#160;requests</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>-&#160;#42:&#160;&quot;Add&#160;dark&#160;mode&#160;support&quot;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>-&#160;#87:&#160;&quot;Night&#160;theme&#160;for&#160;accessibility&quot;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L53"></a>53 | <code>-&#160;#134:&#160;&quot;Dark&#160;theme&#160;option&quot;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L54"></a>54 | <code>```</code> | Closes the literal example/code block. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>###&#160;Naming&#160;the&#160;file</code> | Starts the section “Naming the file”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>Use&#160;a&#160;short,&#160;descriptive&#160;kebab-case&#160;name&#160;for&#160;the&#160;concept:&#160;`dark-mode.md`,&#160;`plugin-system.md`,&#160;`graphql-api.md`.&#160;The&#160;name&#160;should&#160;be&#160;recognizable&#160;enough&#160;that&#160;someone&#160;browsing&#160;the&#160;directory&#160;understands&#160;what&#160;was&#160;rejected&#160;without&#160;opening&#160;the&#160;file.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>###&#160;Writing&#160;the&#160;reason</code> | Starts the section “Writing the reason”. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>The&#160;reason&#160;should&#160;be&#160;substantive:&#160;not&#160;&quot;we&#160;don&#x27;t&#160;want&#160;this&quot;&#160;but&#160;why.&#160;Good&#160;reasons&#160;reference:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>-&#160;Project&#160;scope&#160;or&#160;philosophy&#160;(&quot;This&#160;project&#160;focuses&#160;on&#160;X;&#160;theming&#160;is&#160;a&#160;downstream&#160;concern&quot;)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L65"></a>65 | <code>-&#160;Technical&#160;constraints&#160;(&quot;Supporting&#160;this&#160;would&#160;require&#160;Y,&#160;which&#160;conflicts&#160;with&#160;our&#160;Z&#160;architecture&quot;)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L66"></a>66 | <code>-&#160;Strategic&#160;decisions&#160;(&quot;We&#160;chose&#160;to&#160;use&#160;A&#160;instead&#160;of&#160;B&#160;because...&quot;)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L67"></a>67 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L68"></a>68 | <code>The&#160;reason&#160;should&#160;be&#160;durable.&#160;Avoid&#160;referencing&#160;temporary&#160;circumstances&#160;(&quot;we&#x27;re&#160;too&#160;busy&#160;right&#160;now&quot;);&#160;those&#160;aren&#x27;t&#160;real&#160;rejections,&#160;they&#x27;re&#160;deferrals.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>##&#160;When&#160;to&#160;check&#160;`.out-of-scope/`</code> | Starts the section “When to check `.out-of-scope/`”. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>During&#160;triage&#160;(Step&#160;1:&#160;Gather&#160;context),&#160;read&#160;all&#160;files&#160;in&#160;`.out-of-scope/`.&#160;When&#160;evaluating&#160;a&#160;new&#160;issue:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>-&#160;Check&#160;if&#160;the&#160;request&#160;matches&#160;an&#160;existing&#160;out-of-scope&#160;concept</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L75"></a>75 | <code>-&#160;Matching&#160;is&#160;by&#160;concept&#160;similarity,&#160;not&#160;keyword:&#160;&quot;night&#160;theme&quot;&#160;matches&#160;`dark-mode.md`</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L76"></a>76 | <code>-&#160;If&#160;there&#x27;s&#160;a&#160;match,&#160;surface&#160;it&#160;to&#160;the&#160;maintainer:&#160;&quot;This&#160;is&#160;similar&#160;to&#160;`.out-of-scope/dark-mode.md`.&#160;We&#160;rejected&#160;this&#160;before&#160;because&#160;[reason].&#160;Do&#160;you&#160;still&#160;feel&#160;the&#160;same&#160;way?&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>The&#160;maintainer&#160;may:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L79"></a>79 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L80"></a>80 | <code>-&#160;**Confirm**:&#160;the&#160;new&#160;issue&#160;gets&#160;added&#160;to&#160;the&#160;existing&#160;file&#x27;s&#160;&quot;Prior&#160;requests&quot;&#160;list,&#160;then&#160;closed</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L81"></a>81 | <code>-&#160;**Reconsider**:&#160;the&#160;out-of-scope&#160;file&#160;gets&#160;deleted&#160;or&#160;updated,&#160;and&#160;the&#160;issue&#160;proceeds&#160;through&#160;normal&#160;triage</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L82"></a>82 | <code>-&#160;**Disagree**:&#160;the&#160;issues&#160;are&#160;related&#160;but&#160;distinct,&#160;proceed&#160;with&#160;normal&#160;triage</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>##&#160;When&#160;to&#160;write&#160;to&#160;`.out-of-scope/`</code> | Starts the section “When to write to `.out-of-scope/`”. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>Only&#160;when&#160;an&#160;**enhancement**&#160;(not&#160;a&#160;bug)&#160;is&#160;*rejected*&#160;as&#160;`wontfix`.&#160;This&#160;applies&#160;to&#160;enhancement&#160;PRs&#160;exactly&#160;as&#160;it&#160;does&#160;to&#160;issues:&#160;a&#160;rejected&#160;PR&#160;is&#160;recorded&#160;here&#160;so&#160;the&#160;same&#160;request&#160;doesn&#x27;t&#160;return&#160;as&#160;fresh&#160;code.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>Do&#160;**not**&#160;write&#160;here&#160;when&#160;something&#160;is&#160;closed&#160;as&#160;`wontfix`&#160;because&#160;it&#x27;s&#160;**already&#160;implemented**.&#160;That&#x27;s&#160;a&#160;built&#160;feature,&#160;not&#160;a&#160;rejected&#160;one;&#160;recording&#160;it&#160;would&#160;poison&#160;the&#160;dedup&#160;checks&#160;with&#160;false&#160;rejections.&#160;Instead,&#160;the&#160;closing&#160;comment&#160;points&#160;to&#160;where&#160;the&#160;feature&#160;already&#160;lives.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L89"></a>89 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L90"></a>90 | <code>The&#160;flow:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>1.&#160;Maintainer&#160;decides&#160;a&#160;feature&#160;request&#160;is&#160;out&#160;of&#160;scope</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L93"></a>93 | <code>2.&#160;Check&#160;if&#160;a&#160;matching&#160;`.out-of-scope/`&#160;file&#160;already&#160;exists</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L94"></a>94 | <code>3.&#160;If&#160;yes:&#160;append&#160;the&#160;new&#160;issue&#160;to&#160;the&#160;&quot;Prior&#160;requests&quot;&#160;list</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L95"></a>95 | <code>4.&#160;If&#160;no:&#160;create&#160;a&#160;new&#160;file&#160;with&#160;the&#160;concept&#160;name,&#160;decision,&#160;reason,&#160;and&#160;first&#160;prior&#160;request</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L96"></a>96 | <code>5.&#160;Post&#160;a&#160;comment&#160;on&#160;the&#160;issue&#160;explaining&#160;the&#160;decision&#160;and&#160;mentioning&#160;the&#160;`.out-of-scope/`&#160;file</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L97"></a>97 | <code>6.&#160;Close&#160;the&#160;issue&#160;with&#160;the&#160;`wontfix`&#160;label</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>##&#160;Updating&#160;or&#160;removing&#160;out-of-scope&#160;files</code> | Starts the section “Updating or removing out-of-scope files”. |
| <a id="L100"></a>100 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L101"></a>101 | <code>If&#160;the&#160;maintainer&#160;changes&#160;their&#160;mind&#160;about&#160;a&#160;previously&#160;rejected&#160;concept:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L102"></a>102 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L103"></a>103 | <code>-&#160;Delete&#160;the&#160;`.out-of-scope/`&#160;file</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L104"></a>104 | <code>-&#160;The&#160;skill&#160;does&#160;not&#160;need&#160;to&#160;reopen&#160;old&#160;issues;&#160;they&#x27;re&#160;historical&#160;records</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L105"></a>105 | <code>-&#160;The&#160;new&#160;issue&#160;that&#160;triggered&#160;the&#160;reconsideration&#160;proceeds&#160;through&#160;normal&#160;triage</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
