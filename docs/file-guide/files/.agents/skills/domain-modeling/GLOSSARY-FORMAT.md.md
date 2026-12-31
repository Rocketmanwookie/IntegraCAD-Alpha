# .agents/skills/domain-modeling/GLOSSARY-FORMAT.md

[Original file](../../../../../../.agents/skills/domain-modeling/GLOSSARY-FORMAT.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: GLOSSARY.md Format. The companion lists its sections and direct file references.

Source SHA-256: `479bb4d9cae0ef5cca8fa23ffb5ed5b1b93b41490878315551ceb0c727146cb6`. Size: 2,504 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 1.

Incoming imports and literal references from other scanned files:

- [.agents/skills/domain-modeling/SKILL.md](SKILL.md.md) — literal reference on line 62.

## Document sections

- GLOSSARY.md Format
- Structure
- {Context Name}
- Language
- Rules
- Single vs multi-context repos
- Glossary Map
- Contexts
- Relationships

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;GLOSSARY.md&#160;Format</code> | Starts the section “GLOSSARY.md Format”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>##&#160;Structure</code> | Starts the section “Structure”. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>```md</code> | Opens a literal example/code block. |
| <a id="L6"></a>6 | <code>#&#160;{Context&#160;Name}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>{One&#160;or&#160;two&#160;sentence&#160;description&#160;of&#160;what&#160;this&#160;context&#160;is&#160;and&#160;why&#160;it&#160;exists.}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>##&#160;Language</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>**Order**:</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>{A&#160;one&#160;or&#160;two&#160;sentence&#160;description&#160;of&#160;the&#160;term}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>_Avoid_:&#160;Purchase,&#160;transaction</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>**Invoice**:</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code>A&#160;request&#160;for&#160;payment&#160;for&#160;an&#160;**Order**,&#160;sent&#160;to&#160;its&#160;**Customer**&#160;after&#160;delivery.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L18"></a>18 | <code>_Avoid_:&#160;Bill,&#160;payment&#160;request</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>**Customer**:</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L21"></a>21 | <code>A&#160;person&#160;or&#160;organization&#160;that&#160;places&#160;an&#160;**Order**.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>_Avoid_:&#160;Client,&#160;buyer,&#160;account</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L23"></a>23 | <code>```</code> | Closes the literal example/code block. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>##&#160;Rules</code> | Starts the section “Rules”. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>-&#160;**Be&#160;opinionated.**&#160;When&#160;multiple&#160;words&#160;exist&#160;for&#160;the&#160;same&#160;concept,&#160;pick&#160;the&#160;best&#160;one&#160;and&#160;list&#160;the&#160;others&#160;under&#160;`_Avoid_`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;**Keep&#160;definitions&#160;tight.**&#160;One&#160;or&#160;two&#160;sentences&#160;max.&#160;Define&#160;what&#160;it&#160;IS,&#160;not&#160;what&#160;it&#160;does.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;**Bold&#160;other&#160;glossary&#160;terms&#160;inside&#160;a&#160;definition.**&#160;When&#160;a&#160;definition&#160;mentions&#160;another&#160;term,&#160;write&#160;it&#160;as&#160;`**Order**`,&#160;and&#160;let&#160;the&#160;sentence&#160;around&#160;it&#160;say&#160;how&#160;the&#160;two&#160;relate.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;**Only&#160;include&#160;terms&#160;specific&#160;to&#160;this&#160;project&#x27;s&#160;context.**&#160;General&#160;programming&#160;concepts&#160;(timeouts,&#160;error&#160;types,&#160;utility&#160;patterns)&#160;don&#x27;t&#160;belong&#160;even&#160;if&#160;the&#160;project&#160;uses&#160;them&#160;extensively.&#160;Before&#160;adding&#160;a&#160;term,&#160;ask:&#160;is&#160;this&#160;a&#160;concept&#160;unique&#160;to&#160;this&#160;context,&#160;or&#160;a&#160;general&#160;programming&#160;concept?&#160;Only&#160;the&#160;former&#160;belongs.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;**Group&#160;terms&#160;under&#160;subheadings**&#160;when&#160;natural&#160;clusters&#160;emerge.&#160;If&#160;all&#160;terms&#160;belong&#160;to&#160;a&#160;single&#160;cohesive&#160;area,&#160;a&#160;flat&#160;list&#160;is&#160;fine.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>##&#160;Single&#160;vs&#160;multi-context&#160;repos</code> | Starts the section “Single vs multi-context repos”. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>**Single&#160;context&#160;(most&#160;repos):**&#160;One&#160;`GLOSSARY.md`&#160;at&#160;the&#160;repo&#160;root.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>**Multiple&#160;contexts:**&#160;A&#160;`GLOSSARY-MAP.md`&#160;at&#160;the&#160;repo&#160;root&#160;lists&#160;the&#160;contexts,&#160;where&#160;they&#160;live,&#160;and&#160;how&#160;they&#160;relate&#160;to&#160;each&#160;other:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>```md</code> | Opens a literal example/code block. |
| <a id="L40"></a>40 | <code>#&#160;Glossary&#160;Map</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>##&#160;Contexts</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>-&#160;[Ordering](./src/ordering/GLOSSARY.md):&#160;receives&#160;and&#160;tracks&#160;customer&#160;orders</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L45"></a>45 | <code>-&#160;[Billing](./src/billing/GLOSSARY.md):&#160;generates&#160;invoices&#160;and&#160;processes&#160;payments</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L46"></a>46 | <code>-&#160;[Fulfillment](./src/fulfillment/GLOSSARY.md):&#160;manages&#160;warehouse&#160;picking&#160;and&#160;shipping</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>##&#160;Relationships</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>-&#160;**Ordering&#160;→&#160;Fulfillment**:&#160;Ordering&#160;emits&#160;`OrderPlaced`&#160;events;&#160;Fulfillment&#160;consumes&#160;them&#160;to&#160;start&#160;picking</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L51"></a>51 | <code>-&#160;**Fulfillment&#160;→&#160;Billing**:&#160;Fulfillment&#160;emits&#160;`ShipmentDispatched`&#160;events;&#160;Billing&#160;consumes&#160;them&#160;to&#160;generate&#160;invoices</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>-&#160;**Ordering&#160;↔&#160;Billing**:&#160;Shared&#160;types&#160;for&#160;`CustomerId`&#160;and&#160;`Money`</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L53"></a>53 | <code>```</code> | Closes the literal example/code block. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>The&#160;skill&#160;infers&#160;which&#160;structure&#160;applies:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L57"></a>57 | <code>-&#160;If&#160;`GLOSSARY-MAP.md`&#160;exists,&#160;read&#160;it&#160;to&#160;find&#160;contexts</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L58"></a>58 | <code>-&#160;If&#160;only&#160;a&#160;root&#160;`GLOSSARY.md`&#160;exists,&#160;single&#160;context</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L59"></a>59 | <code>-&#160;If&#160;neither&#160;exists,&#160;create&#160;a&#160;root&#160;`GLOSSARY.md`&#160;lazily&#160;when&#160;the&#160;first&#160;term&#160;is&#160;resolved</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L60"></a>60 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L61"></a>61 | <code>When&#160;multiple&#160;contexts&#160;exist,&#160;infer&#160;which&#160;one&#160;the&#160;current&#160;topic&#160;relates&#160;to.&#160;If&#160;unclear,&#160;ask.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
