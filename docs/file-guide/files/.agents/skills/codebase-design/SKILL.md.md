# .agents/skills/codebase-design/SKILL.md

[Original file](../../../../../../.agents/skills/codebase-design/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Codebase Design. The companion lists its sections and direct file references.

Source SHA-256: `2c20617f87ec8af6a434859f381b2f061a69b530444e74eb39e78bb016a6d1e2`. Size: 6,446 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/codebase-design/DEEPENING.md](DEEPENING.md.md) — literal reference on line 113.
- [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md.md) — literal reference on line 114.

Incoming imports and literal references from other scanned files:

- [.agents/skills/codebase-design/DEEPENING.md](DEEPENING.md.md) — literal reference on line 3.
- [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md.md) — literal reference on line 5.

## Document sections

- Codebase Design
- Glossary
- Deep vs shallow
- Principles
- Designing for testability
- Relationships
- Rejected framings
- Going deeper

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;codebase-design</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Shared&#160;vocabulary&#160;for&#160;designing&#160;deep&#160;modules.&#160;Use&#160;when&#160;the&#160;user&#160;wants&#160;to&#160;design&#160;or&#160;improve&#160;a&#160;module&#x27;s&#160;interface,&#160;find&#160;deepening&#160;opportunities,&#160;decide&#160;where&#160;a&#160;seam&#160;goes,&#160;make&#160;code&#160;more&#160;testable&#160;or&#160;AI-navigable,&#160;or&#160;when&#160;another&#160;skill&#160;needs&#160;the&#160;deep-module&#160;vocabulary.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Codebase&#160;Design</code> | Starts the section “Codebase Design”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>Design&#160;**deep&#160;modules**:&#160;a&#160;lot&#160;of&#160;behaviour&#160;behind&#160;a&#160;small&#160;interface,&#160;placed&#160;at&#160;a&#160;clean&#160;seam,&#160;testable&#160;through&#160;that&#160;interface.&#160;Use&#160;this&#160;language&#160;and&#160;these&#160;principles&#160;wherever&#160;code&#160;is&#160;being&#160;designed&#160;or&#160;restructured.&#160;The&#160;aim&#160;is&#160;leverage&#160;for&#160;callers,&#160;locality&#160;for&#160;maintainers,&#160;and&#160;testability&#160;for&#160;everyone.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>##&#160;Glossary</code> | Starts the section “Glossary”. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>Use&#160;these&#160;terms&#160;exactly:&#160;don&#x27;t&#160;substitute&#160;&quot;component,&quot;&#160;&quot;service,&quot;&#160;&quot;API,&quot;&#160;or&#160;&quot;boundary.&quot;&#160;Consistent&#160;language&#160;is&#160;the&#160;whole&#160;point.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>**Module**:&#160;anything&#160;with&#160;an&#160;interface&#160;and&#160;an&#160;implementation.&#160;Deliberately&#160;scale-agnostic:&#160;a&#160;function,&#160;class,&#160;package,&#160;or&#160;tier-spanning&#160;slice.&#160;_Avoid_:&#160;unit,&#160;component,&#160;service.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>**Interface**:&#160;everything&#160;a&#160;caller&#160;must&#160;know&#160;to&#160;use&#160;the&#160;module&#160;correctly:&#160;the&#160;type&#160;signature,&#160;but&#160;also&#160;invariants,&#160;ordering&#160;constraints,&#160;error&#160;modes,&#160;required&#160;configuration,&#160;and&#160;performance&#160;characteristics.&#160;_Avoid_:&#160;API,&#160;signature&#160;(too&#160;narrow,&#160;they&#160;refer&#160;only&#160;to&#160;the&#160;type-level&#160;surface).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>**Implementation**:&#160;what&#x27;s&#160;inside&#160;a&#160;module,&#160;its&#160;body&#160;of&#160;code.&#160;Distinct&#160;from&#160;**Adapter**:&#160;a&#160;thing&#160;can&#160;be&#160;a&#160;small&#160;adapter&#160;with&#160;a&#160;large&#160;implementation&#160;(a&#160;Postgres&#160;repo)&#160;or&#160;a&#160;large&#160;adapter&#160;with&#160;a&#160;small&#160;implementation&#160;(an&#160;in-memory&#160;fake).&#160;Reach&#160;for&#160;&quot;adapter&quot;&#160;when&#160;the&#160;seam&#160;is&#160;the&#160;topic;&#160;&quot;implementation&quot;&#160;otherwise.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>**Depth**:&#160;leverage&#160;at&#160;the&#160;interface.&#160;The&#160;amount&#160;of&#160;behaviour&#160;a&#160;caller&#160;(or&#160;test)&#160;can&#160;exercise&#160;per&#160;unit&#160;of&#160;interface&#160;they&#160;have&#160;to&#160;learn.&#160;A&#160;module&#160;is&#160;**deep**&#160;when&#160;a&#160;large&#160;amount&#160;of&#160;behaviour&#160;sits&#160;behind&#160;a&#160;small&#160;interface,&#160;**shallow**&#160;when&#160;the&#160;interface&#160;is&#160;nearly&#160;as&#160;complex&#160;as&#160;the&#160;implementation.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>**Seam**&#160;_(Michael&#160;Feathers)_:&#160;a&#160;place&#160;where&#160;you&#160;can&#160;alter&#160;behaviour&#160;without&#160;editing&#160;in&#160;that&#160;place;&#160;the&#160;*location*&#160;at&#160;which&#160;a&#160;module&#x27;s&#160;interface&#160;lives.&#160;Where&#160;to&#160;put&#160;the&#160;seam&#160;is&#160;its&#160;own&#160;design&#160;decision,&#160;distinct&#160;from&#160;what&#160;goes&#160;behind&#160;it.&#160;_Avoid_:&#160;boundary&#160;(overloaded&#160;with&#160;DDD&#x27;s&#160;bounded&#160;context).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>**Adapter**:&#160;a&#160;concrete&#160;thing&#160;that&#160;satisfies&#160;an&#160;interface&#160;at&#160;a&#160;seam.&#160;Describes&#160;*role*&#160;(what&#160;slot&#160;it&#160;fills),&#160;not&#160;substance&#160;(what&#x27;s&#160;inside).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>**Leverage**:&#160;what&#160;callers&#160;get&#160;from&#160;depth.&#160;More&#160;capability&#160;per&#160;unit&#160;of&#160;interface&#160;they&#160;learn.&#160;One&#160;implementation&#160;pays&#160;back&#160;across&#160;N&#160;call&#160;sites&#160;and&#160;M&#160;tests.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>**Locality**:&#160;what&#160;maintainers&#160;get&#160;from&#160;depth.&#160;Change,&#160;bugs,&#160;knowledge,&#160;and&#160;verification&#160;concentrate&#160;in&#160;one&#160;place&#160;rather&#160;than&#160;spreading&#160;across&#160;callers.&#160;Fix&#160;once,&#160;fixed&#160;everywhere.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>##&#160;Deep&#160;vs&#160;shallow</code> | Starts the section “Deep vs shallow”. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>**Deep&#160;module**&#160;=&#160;small&#160;interface&#160;+&#160;lots&#160;of&#160;implementation:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>```</code> | Opens a literal example/code block. |
| <a id="L35"></a>35 | <code>┌─────────────────────┐</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L36"></a>36 | <code>│&#160;&#160;&#160;Small&#160;Interface&#160;&#160;&#160;│&#160;&#160;←&#160;Few&#160;methods,&#160;simple&#160;params</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L37"></a>37 | <code>├─────────────────────┤</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L38"></a>38 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;│</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L39"></a>39 | <code>│&#160;&#160;Deep&#160;Implementation│&#160;&#160;←&#160;Complex&#160;logic&#160;hidden</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L40"></a>40 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;│</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L41"></a>41 | <code>└─────────────────────┘</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L42"></a>42 | <code>```</code> | Closes the literal example/code block. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>**Shallow&#160;module**&#160;=&#160;large&#160;interface&#160;+&#160;little&#160;implementation&#160;(avoid):</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>```</code> | Opens a literal example/code block. |
| <a id="L47"></a>47 | <code>┌─────────────────────────────────┐</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L48"></a>48 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;Large&#160;Interface&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;│&#160;&#160;←&#160;Many&#160;methods,&#160;complex&#160;params</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L49"></a>49 | <code>├─────────────────────────────────┤</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L50"></a>50 | <code>│&#160;&#160;Thin&#160;Implementation&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;│&#160;&#160;←&#160;Just&#160;passes&#160;through</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L51"></a>51 | <code>└─────────────────────────────────┘</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>```</code> | Closes the literal example/code block. |
| <a id="L53"></a>53 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L54"></a>54 | <code>When&#160;designing&#160;an&#160;interface,&#160;ask:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>-&#160;Can&#160;I&#160;reduce&#160;the&#160;number&#160;of&#160;methods?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L57"></a>57 | <code>-&#160;Can&#160;I&#160;simplify&#160;the&#160;parameters?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L58"></a>58 | <code>-&#160;Can&#160;I&#160;hide&#160;more&#160;complexity&#160;inside?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>##&#160;Principles</code> | Starts the section “Principles”. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>-&#160;**Depth&#160;is&#160;a&#160;property&#160;of&#160;the&#160;interface,&#160;not&#160;the&#160;implementation.**&#160;A&#160;deep&#160;module&#160;can&#160;be&#160;internally&#160;composed&#160;of&#160;small,&#160;mockable,&#160;swappable&#160;parts;&#160;they&#160;just&#160;aren&#x27;t&#160;part&#160;of&#160;the&#160;interface.&#160;A&#160;module&#160;can&#160;have&#160;**internal&#160;seams**&#160;(private&#160;to&#160;its&#160;implementation,&#160;used&#160;by&#160;its&#160;own&#160;tests)&#160;as&#160;well&#160;as&#160;the&#160;**external&#160;seam**&#160;at&#160;its&#160;interface.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L63"></a>63 | <code>-&#160;**The&#160;deletion&#160;test.**&#160;Imagine&#160;deleting&#160;the&#160;module.&#160;If&#160;complexity&#160;vanishes,&#160;it&#160;was&#160;a&#160;pass-through.&#160;If&#160;complexity&#160;reappears&#160;across&#160;N&#160;callers,&#160;it&#160;was&#160;earning&#160;its&#160;keep.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L64"></a>64 | <code>-&#160;**The&#160;interface&#160;is&#160;the&#160;test&#160;surface.**&#160;Callers&#160;and&#160;tests&#160;cross&#160;the&#160;same&#160;seam.&#160;If&#160;you&#160;want&#160;to&#160;test&#160;*past*&#160;the&#160;interface,&#160;the&#160;module&#160;is&#160;probably&#160;the&#160;wrong&#160;shape.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L65"></a>65 | <code>-&#160;**One&#160;adapter&#160;means&#160;a&#160;hypothetical&#160;seam.&#160;Two&#160;adapters&#160;means&#160;a&#160;real&#160;one.**&#160;Don&#x27;t&#160;introduce&#160;a&#160;seam&#160;unless&#160;something&#160;actually&#160;varies&#160;across&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>##&#160;Designing&#160;for&#160;testability</code> | Starts the section “Designing for testability”. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>Good&#160;interfaces&#160;make&#160;testing&#160;natural:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L71"></a>71 | <code>1.&#160;**Accept&#160;dependencies,&#160;don&#x27;t&#160;create&#160;them.**</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;```typescript</code> | Opens a literal example/code block. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;//&#160;Testable</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;function&#160;processOrder(order,&#160;paymentGateway)&#160;{}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L76"></a>76 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;//&#160;Hard&#160;to&#160;test</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;function&#160;processOrder(order)&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;&#160;const&#160;gateway&#160;=&#160;new&#160;StripeGateway();</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;```</code> | Closes the literal example/code block. |
| <a id="L82"></a>82 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L83"></a>83 | <code>2.&#160;**Return&#160;results,&#160;don&#x27;t&#160;produce&#160;side&#160;effects.**</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L84"></a>84 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;```typescript</code> | Opens a literal example/code block. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;//&#160;Testable</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L87"></a>87 | <code>&#160;&#160;&#160;function&#160;calculateDiscount(cart):&#160;Discount&#160;{}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L88"></a>88 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L89"></a>89 | <code>&#160;&#160;&#160;//&#160;Hard&#160;to&#160;test</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L90"></a>90 | <code>&#160;&#160;&#160;function&#160;applyDiscount(cart):&#160;void&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L91"></a>91 | <code>&#160;&#160;&#160;&#160;&#160;cart.total&#160;-=&#160;discount;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L92"></a>92 | <code>&#160;&#160;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L93"></a>93 | <code>&#160;&#160;&#160;```</code> | Closes the literal example/code block. |
| <a id="L94"></a>94 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L95"></a>95 | <code>3.&#160;**Small&#160;surface&#160;area.**&#160;Fewer&#160;methods&#160;=&#160;fewer&#160;tests&#160;needed.&#160;Fewer&#160;params&#160;=&#160;simpler&#160;test&#160;setup.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L96"></a>96 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L97"></a>97 | <code>##&#160;Relationships</code> | Starts the section “Relationships”. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>-&#160;A&#160;**Module**&#160;has&#160;exactly&#160;one&#160;**Interface**&#160;(the&#160;surface&#160;it&#160;presents&#160;to&#160;callers&#160;and&#160;tests).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L100"></a>100 | <code>-&#160;**Depth**&#160;is&#160;a&#160;property&#160;of&#160;a&#160;**Module**,&#160;measured&#160;against&#160;its&#160;**Interface**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L101"></a>101 | <code>-&#160;A&#160;**Seam**&#160;is&#160;where&#160;a&#160;**Module**&#x27;s&#160;**Interface**&#160;lives.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L102"></a>102 | <code>-&#160;An&#160;**Adapter**&#160;sits&#160;at&#160;a&#160;**Seam**&#160;and&#160;satisfies&#160;the&#160;**Interface**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L103"></a>103 | <code>-&#160;**Depth**&#160;produces&#160;**Leverage**&#160;for&#160;callers&#160;and&#160;**Locality**&#160;for&#160;maintainers.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L104"></a>104 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L105"></a>105 | <code>##&#160;Rejected&#160;framings</code> | Starts the section “Rejected framings”. |
| <a id="L106"></a>106 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L107"></a>107 | <code>-&#160;**Depth&#160;as&#160;ratio&#160;of&#160;implementation-lines&#160;to&#160;interface-lines**&#160;(Ousterhout):&#160;rewards&#160;padding&#160;the&#160;implementation.&#160;We&#160;use&#160;depth-as-leverage&#160;instead.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L108"></a>108 | <code>-&#160;**&quot;Interface&quot;&#160;as&#160;the&#160;TypeScript&#160;`interface`&#160;keyword&#160;or&#160;a&#160;class&#x27;s&#160;public&#160;methods**:&#160;too&#160;narrow:&#160;interface&#160;here&#160;includes&#160;every&#160;fact&#160;a&#160;caller&#160;must&#160;know.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L109"></a>109 | <code>-&#160;**&quot;Boundary&quot;**:&#160;overloaded&#160;with&#160;DDD&#x27;s&#160;bounded&#160;context.&#160;Say&#160;**seam**&#160;or&#160;**interface**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L110"></a>110 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L111"></a>111 | <code>##&#160;Going&#160;deeper</code> | Starts the section “Going deeper”. |
| <a id="L112"></a>112 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L113"></a>113 | <code>-&#160;**Deepening&#160;a&#160;cluster&#160;given&#160;its&#160;dependencies**,&#160;see&#160;[DEEPENING.md](DEEPENING.md):&#160;dependency&#160;categories,&#160;seam&#160;discipline,&#160;and&#160;replace-don&#x27;t-layer&#160;testing.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L114"></a>114 | <code>-&#160;**Exploring&#160;alternative&#160;interfaces**,&#160;see&#160;[DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md):&#160;spin&#160;up&#160;parallel&#160;sub-agents&#160;to&#160;design&#160;the&#160;interface&#160;several&#160;radically&#160;different&#160;ways,&#160;then&#160;compare&#160;on&#160;depth,&#160;locality,&#160;and&#160;seam&#160;placement.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
