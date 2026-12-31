# .agents/skills/improve-codebase-architecture/HTML-REPORT.md

[Original file](../../../../../../.agents/skills/improve-codebase-architecture/HTML-REPORT.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: HTML Report Format. The companion lists its sections and direct file references.

Source SHA-256: `deb066baae18bfb513f42895e3a805e3937720cb7966b4f41923055f69abc6b4`. Size: 6,638 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/improve-codebase-architecture/SKILL.md](SKILL.md.md) — literal reference on line 58.

## Document sections

- HTML Report Format
- Scaffold
- Header
- Candidate card
- Diagram patterns
- Mermaid graph (the workhorse for dependencies / call flow)
- Hand-built boxes-and-arrows (when Mermaid's layout fights you)
- Cross-section (good for layered shallowness)
- Mass diagram (good for "interface as wide as implementation")
- Call-graph collapse
- Style guidance
- Top recommendation section
- Tone

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;HTML&#160;Report&#160;Format</code> | Starts the section “HTML Report Format”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>The&#160;architectural&#160;review&#160;is&#160;rendered&#160;as&#160;a&#160;single&#160;self-contained&#160;HTML&#160;file&#160;in&#160;the&#160;OS&#160;temp&#160;directory.&#160;Tailwind&#160;and&#160;Mermaid&#160;both&#160;come&#160;from&#160;CDNs.&#160;Mermaid&#160;handles&#160;graph-shaped&#160;diagrams&#160;reliably;&#160;hand-built&#160;divs&#160;and&#160;inline&#160;SVG&#160;handle&#160;the&#160;more&#160;editorial&#160;visuals&#160;(mass&#160;diagrams,&#160;cross-sections).&#160;Mix&#160;the&#160;two:&#160;don&#x27;t&#160;lean&#160;on&#160;Mermaid&#160;for&#160;everything,&#160;it&#x27;ll&#160;start&#160;to&#160;look&#160;generic.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Scaffold</code> | Starts the section “Scaffold”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>```html</code> | Opens a literal example/code block. |
| <a id="L8"></a>8 | <code>&lt;!doctype&#160;html&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L9"></a>9 | <code>&lt;html&#160;lang=&quot;en&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L10"></a>10 | <code>&#160;&#160;&lt;head&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&lt;meta&#160;charset=&quot;utf-8&quot;&#160;/&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&lt;title&gt;Architecture&#160;review&#160;for&#160;{{repo&#160;name}}&lt;/title&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&lt;script&#160;src=&quot;https://cdn.tailwindcss.com&quot;&gt;&lt;/script&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&lt;script&#160;type=&quot;module&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;import&#160;mermaid&#160;from&#160;&quot;https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs&quot;;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;mermaid.initialize({&#160;startOnLoad:&#160;true,&#160;theme:&#160;&quot;neutral&quot;,&#160;securityLevel:&#160;&quot;loose&quot;&#160;});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&lt;/script&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&lt;style&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;/*&#160;small&#160;custom&#160;layer&#160;for&#160;things&#160;Tailwind&#160;doesn&#x27;t&#160;cover&#160;cleanly:</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;dashed&#160;seam&#160;lines,&#160;hand-drawn-feeling&#160;arrow&#160;heads,&#160;etc.&#160;*/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;.seam&#160;{&#160;stroke-dasharray:&#160;4&#160;4;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;.leak&#160;{&#160;stroke:&#160;#dc2626;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;.deep&#160;{&#160;background:&#160;linear-gradient(135deg,&#160;#0f172a,&#160;#1e293b);&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&lt;/style&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L25"></a>25 | <code>&#160;&#160;&lt;/head&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L26"></a>26 | <code>&#160;&#160;&lt;body&#160;class=&quot;bg-stone-50&#160;text-slate-900&#160;font-sans&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&lt;main&#160;class=&quot;max-w-5xl&#160;mx-auto&#160;px-6&#160;py-12&#160;space-y-12&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;header&gt;...&lt;/header&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;section&#160;id=&quot;candidates&quot;&#160;class=&quot;space-y-10&quot;&gt;...&lt;/section&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;section&#160;id=&quot;top-recommendation&quot;&gt;...&lt;/section&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&lt;/main&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code>&#160;&#160;&lt;/body&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L33"></a>33 | <code>&lt;/html&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>```</code> | Closes the literal example/code block. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>##&#160;Header</code> | Starts the section “Header”. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>Repo&#160;name,&#160;date,&#160;and&#160;a&#160;compact&#160;legend:&#160;solid&#160;box&#160;=&#160;module,&#160;dashed&#160;line&#160;=&#160;seam,&#160;red&#160;arrow&#160;=&#160;leakage,&#160;thick&#160;dark&#160;box&#160;=&#160;deep&#160;module.&#160;No&#160;introduction&#160;paragraph.&#160;Straight&#160;into&#160;the&#160;candidates.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>##&#160;Candidate&#160;card</code> | Starts the section “Candidate card”. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>The&#160;diagrams&#160;carry&#160;the&#160;weight.&#160;Prose&#160;is&#160;sparse,&#160;plain,&#160;and&#160;uses&#160;the&#160;glossary&#160;terms&#160;(from&#160;the&#160;`codebase-design`&#160;skill)&#160;without&#160;ceremony.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>Each&#160;candidate&#160;is&#160;one&#160;`&lt;article&gt;`:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>-&#160;**Title**:&#160;short,&#160;names&#160;the&#160;deepening&#160;(e.g.&#160;&quot;Collapse&#160;the&#160;Order&#160;intake&#160;pipeline&quot;).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code>-&#160;**Badge&#160;row**:&#160;recommendation&#160;strength&#160;(`Strong`&#160;=&#160;emerald,&#160;`Worth&#160;exploring`&#160;=&#160;amber,&#160;`Speculative`&#160;=&#160;slate),&#160;plus&#160;a&#160;tag&#160;for&#160;the&#160;dependency&#160;category&#160;(`in-process`,&#160;`local-substitutable`,&#160;`ports&#160;&amp;&#160;adapters`,&#160;`mock`).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code>-&#160;**Files**:&#160;monospaced&#160;list,&#160;`font-mono&#160;text-sm`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L49"></a>49 | <code>-&#160;**Before&#160;/&#160;After&#160;diagram**:&#160;the&#160;centrepiece.&#160;Two&#160;columns,&#160;side&#160;by&#160;side.&#160;See&#160;patterns&#160;below.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L50"></a>50 | <code>-&#160;**Problem**:&#160;one&#160;sentence.&#160;What&#160;hurts.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L51"></a>51 | <code>-&#160;**Solution**:&#160;one&#160;sentence.&#160;What&#160;changes.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L52"></a>52 | <code>-&#160;**Wins**:&#160;bullets,&#160;≤6&#160;words&#160;each.&#160;e.g.&#160;&quot;Tests&#160;hit&#160;one&#160;interface&quot;,&#160;&quot;Pricing&#160;logic&#160;stops&#160;leaking&quot;,&#160;&quot;Delete&#160;4&#160;shallow&#160;wrappers&quot;.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L53"></a>53 | <code>-&#160;**ADR&#160;callout**&#160;(if&#160;applicable):&#160;one&#160;line&#160;in&#160;an&#160;amber-tinted&#160;box.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>No&#160;paragraphs&#160;of&#160;explanation.&#160;If&#160;the&#160;diagram&#160;needs&#160;a&#160;paragraph&#160;to&#160;be&#160;understood,&#160;redraw&#160;the&#160;diagram.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L57"></a>57 | <code>##&#160;Diagram&#160;patterns</code> | Starts the section “Diagram patterns”. |
| <a id="L58"></a>58 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L59"></a>59 | <code>Pick&#160;the&#160;pattern&#160;that&#160;fits&#160;the&#160;candidate.&#160;Mix&#160;them.&#160;Don&#x27;t&#160;make&#160;every&#160;diagram&#160;look&#160;the&#160;same.&#160;Variety&#160;is&#160;part&#160;of&#160;the&#160;point.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L60"></a>60 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L61"></a>61 | <code>###&#160;Mermaid&#160;graph&#160;(the&#160;workhorse&#160;for&#160;dependencies&#160;/&#160;call&#160;flow)</code> | Starts the section “Mermaid graph (the workhorse for dependencies / call flow)”. |
| <a id="L62"></a>62 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L63"></a>63 | <code>Use&#160;a&#160;Mermaid&#160;`flowchart`&#160;or&#160;`graph`&#160;when&#160;the&#160;point&#160;is&#160;&quot;X&#160;calls&#160;Y&#160;calls&#160;Z,&#160;and&#160;look&#160;at&#160;the&#160;mess.&quot;&#160;Wrap&#160;it&#160;in&#160;a&#160;Tailwind-styled&#160;card&#160;so&#160;it&#160;doesn&#x27;t&#160;feel&#160;parachuted&#160;in.&#160;Style&#160;with&#160;classDef&#160;to&#160;colour&#160;leakage&#160;edges&#160;red&#160;and&#160;the&#160;deep&#160;module&#160;dark.&#160;Sequence&#160;diagrams&#160;work&#160;well&#160;for&#160;&quot;before:&#160;6&#160;round-trips;&#160;after:&#160;1.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L64"></a>64 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L65"></a>65 | <code>```html</code> | Opens a literal example/code block. |
| <a id="L66"></a>66 | <code>&lt;div&#160;class=&quot;rounded-lg&#160;border&#160;border-slate-200&#160;bg-white&#160;p-4&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L67"></a>67 | <code>&#160;&#160;&lt;pre&#160;class=&quot;mermaid&quot;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;flowchart&#160;LR</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;A[OrderHandler]&#160;--&gt;&#160;B[OrderValidator]</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;&#160;&#160;B&#160;--&gt;&#160;C[OrderRepo]</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;C&#160;-.leak.-&gt;&#160;D[PricingClient]</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;classDef&#160;leak&#160;stroke:#dc2626,stroke-width:2px;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;class&#160;C,D&#160;leak</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L74"></a>74 | <code>&#160;&#160;&lt;/pre&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L75"></a>75 | <code>&lt;/div&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L76"></a>76 | <code>```</code> | Closes the literal example/code block. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>###&#160;Hand-built&#160;boxes-and-arrows&#160;(when&#160;Mermaid&#x27;s&#160;layout&#160;fights&#160;you)</code> | Starts the section “Hand-built boxes-and-arrows (when Mermaid&#x27;s layout fights you)”. |
| <a id="L79"></a>79 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L80"></a>80 | <code>Modules&#160;as&#160;`&lt;div&gt;`s&#160;with&#160;borders&#160;and&#160;labels.&#160;Arrows&#160;as&#160;inline&#160;SVG&#160;`&lt;line&gt;`&#160;or&#160;`&lt;path&gt;`&#160;elements&#160;positioned&#160;absolutely&#160;over&#160;a&#160;relative&#160;container.&#160;Reach&#160;for&#160;this&#160;when&#160;you&#160;want&#160;the&#160;&quot;after&quot;&#160;diagram&#160;to&#160;feel&#160;like&#160;one&#160;thick-bordered&#160;deep&#160;module&#160;with&#160;greyed-out&#160;internals,&#160;since&#160;Mermaid&#160;won&#x27;t&#160;render&#160;that&#160;with&#160;the&#160;right&#160;weight.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L81"></a>81 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L82"></a>82 | <code>###&#160;Cross-section&#160;(good&#160;for&#160;layered&#160;shallowness)</code> | Starts the section “Cross-section (good for layered shallowness)”. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>Stack&#160;horizontal&#160;bands&#160;(`h-12&#160;border-l-4`)&#160;to&#160;show&#160;layers&#160;a&#160;call&#160;passes&#160;through.&#160;Before:&#160;6&#160;thin&#160;layers&#160;each&#160;doing&#160;nothing.&#160;After:&#160;1&#160;thick&#160;band&#160;labelled&#160;with&#160;the&#160;consolidated&#160;responsibility.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>###&#160;Mass&#160;diagram&#160;(good&#160;for&#160;&quot;interface&#160;as&#160;wide&#160;as&#160;implementation&quot;)</code> | Starts the section “Mass diagram (good for &quot;interface as wide as implementation&quot;)”. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>Two&#160;rectangles&#160;per&#160;module:&#160;one&#160;for&#160;interface&#160;surface&#160;area,&#160;one&#160;for&#160;implementation.&#160;Before:&#160;interface&#160;rectangle&#160;is&#160;nearly&#160;as&#160;tall&#160;as&#160;the&#160;implementation&#160;rectangle&#160;(shallow).&#160;After:&#160;interface&#160;rectangle&#160;is&#160;short,&#160;implementation&#160;rectangle&#160;is&#160;tall&#160;(deep).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L89"></a>89 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L90"></a>90 | <code>###&#160;Call-graph&#160;collapse</code> | Starts the section “Call-graph collapse”. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>Before:&#160;a&#160;tree&#160;of&#160;function&#160;calls&#160;rendered&#160;as&#160;nested&#160;boxes.&#160;After:&#160;the&#160;same&#160;tree&#160;collapsed&#160;into&#160;one&#160;box,&#160;with&#160;the&#160;now-internal&#160;calls&#160;shown&#160;faded&#160;inside&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L93"></a>93 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L94"></a>94 | <code>##&#160;Style&#160;guidance</code> | Starts the section “Style guidance”. |
| <a id="L95"></a>95 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L96"></a>96 | <code>-&#160;Lean&#160;editorial,&#160;not&#160;corporate-dashboard.&#160;Generous&#160;whitespace.&#160;Serif&#160;optional&#160;for&#160;headings&#160;(`font-serif`&#160;works&#160;well&#160;with&#160;stone/slate).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L97"></a>97 | <code>-&#160;Colour&#160;sparingly:&#160;one&#160;accent&#160;(emerald&#160;or&#160;indigo)&#160;plus&#160;red&#160;for&#160;leakage&#160;and&#160;amber&#160;for&#160;warnings.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L98"></a>98 | <code>-&#160;Keep&#160;diagrams&#160;~320px&#160;tall&#160;so&#160;before/after&#160;sits&#160;comfortably&#160;side&#160;by&#160;side&#160;without&#160;scrolling.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L99"></a>99 | <code>-&#160;Use&#160;`text-xs&#160;uppercase&#160;tracking-wider`&#160;for&#160;module&#160;labels&#160;inside&#160;diagrams,&#160;so&#160;they&#160;read&#160;as&#160;schematic,&#160;not&#160;as&#160;UI.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L100"></a>100 | <code>-&#160;The&#160;only&#160;scripts&#160;are&#160;the&#160;Tailwind&#160;CDN&#160;and&#160;the&#160;Mermaid&#160;ESM&#160;import.&#160;The&#160;report&#160;is&#160;otherwise&#160;static:&#160;no&#160;app&#160;code,&#160;no&#160;interactivity&#160;beyond&#160;Mermaid&#x27;s&#160;own&#160;rendering.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>##&#160;Top&#160;recommendation&#160;section</code> | Starts the section “Top recommendation section”. |
| <a id="L103"></a>103 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L104"></a>104 | <code>One&#160;larger&#160;card.&#160;Candidate&#160;name,&#160;one&#160;sentence&#160;on&#160;why,&#160;anchor&#160;link&#160;to&#160;its&#160;card.&#160;That&#x27;s&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L105"></a>105 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L106"></a>106 | <code>##&#160;Tone</code> | Starts the section “Tone”. |
| <a id="L107"></a>107 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L108"></a>108 | <code>Plain&#160;English,&#160;concise,&#160;but&#160;the&#160;architectural&#160;nouns&#160;and&#160;verbs&#160;come&#160;straight&#160;from&#160;the&#160;`codebase-design`&#160;skill.&#160;Concision&#160;is&#160;not&#160;an&#160;excuse&#160;to&#160;drift.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L109"></a>109 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L110"></a>110 | <code>**Use&#160;exactly:**&#160;module,&#160;interface,&#160;implementation,&#160;depth,&#160;deep,&#160;shallow,&#160;seam,&#160;adapter,&#160;leverage,&#160;locality.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L111"></a>111 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L112"></a>112 | <code>**Never&#160;substitute:**&#160;component,&#160;service,&#160;unit&#160;(for&#160;module)&#160;·&#160;API,&#160;signature&#160;(for&#160;interface)&#160;·&#160;boundary&#160;(for&#160;seam)&#160;·&#160;layer,&#160;wrapper&#160;(for&#160;module,&#160;when&#160;you&#160;mean&#160;module).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L113"></a>113 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L114"></a>114 | <code>**Phrasings&#160;that&#160;fit&#160;the&#160;style:**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L115"></a>115 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L116"></a>116 | <code>-&#160;&quot;Order&#160;intake&#160;module&#160;is&#160;shallow:&#160;interface&#160;nearly&#160;matches&#160;the&#160;implementation.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L117"></a>117 | <code>-&#160;&quot;Pricing&#160;leaks&#160;across&#160;the&#160;seam.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L118"></a>118 | <code>-&#160;&quot;Deepen:&#160;one&#160;interface,&#160;one&#160;place&#160;to&#160;test.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L119"></a>119 | <code>-&#160;&quot;Two&#160;adapters&#160;justify&#160;the&#160;seam:&#160;HTTP&#160;in&#160;prod,&#160;in-memory&#160;in&#160;tests.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L120"></a>120 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L121"></a>121 | <code>**Wins&#160;bullets**&#160;name&#160;the&#160;gain&#160;in&#160;glossary&#160;terms:&#160;*&quot;locality:&#160;bugs&#160;concentrate&#160;in&#160;one&#160;module&quot;*,&#160;*&quot;leverage:&#160;one&#160;interface,&#160;N&#160;call&#160;sites&quot;*,&#160;*&quot;interface&#160;shrinks;&#160;implementation&#160;absorbs&#160;the&#160;wrappers&quot;*.&#160;Don&#x27;t&#160;write&#160;*&quot;easier&#160;to&#160;maintain&quot;*&#160;or&#160;*&quot;cleaner&#160;code&quot;*,&#160;because&#160;those&#160;terms&#160;aren&#x27;t&#160;in&#160;the&#160;glossary&#160;and&#160;don&#x27;t&#160;earn&#160;their&#160;place.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L122"></a>122 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L123"></a>123 | <code>No&#160;hedging,&#160;no&#160;throat-clearing,&#160;no&#160;&quot;it&#x27;s&#160;worth&#160;noting&#160;that…&quot;.&#160;If&#160;a&#160;sentence&#160;could&#160;be&#160;a&#160;bullet,&#160;make&#160;it&#160;a&#160;bullet.&#160;If&#160;a&#160;bullet&#160;could&#160;be&#160;cut,&#160;cut&#160;it.&#160;If&#160;a&#160;term&#160;isn&#x27;t&#160;in&#160;the&#160;`codebase-design`&#160;glossary,&#160;reach&#160;for&#160;one&#160;that&#160;is&#160;before&#160;inventing&#160;a&#160;new&#160;one.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
