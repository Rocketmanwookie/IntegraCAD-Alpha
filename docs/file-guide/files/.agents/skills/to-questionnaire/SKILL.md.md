# .agents/skills/to-questionnaire/SKILL.md

[Original file](../../../../../../.agents/skills/to-questionnaire/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Document structure. The companion lists its sections and direct file references.

Source SHA-256: `b5eb929842ee0e93d867c5e906d183d350f2f2d149eaeaa86967d94d8eda1d3b`. Size: 2,904 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Document structure
- <Questionnaire title>
- Context
- How to answer
- <Theme heading>
- What load is the system expected to handle at launch?
- Anything else?

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;to-questionnaire</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Turn&#160;a&#160;decision&#160;you&#160;can&#x27;t&#160;fully&#160;answer&#160;into&#160;a&#160;questionnaire&#160;for&#160;someone&#160;else&#160;to&#160;fill&#160;in.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>Turn&#160;something&#160;the&#160;user&#160;can&#x27;t&#160;answer&#160;alone&#160;into&#160;a&#160;**questionnaire**:&#160;a&#160;Markdown&#160;document&#160;they&#160;hand&#160;to&#160;one&#160;person&#160;to&#160;fill&#160;in&#160;async,&#160;or&#160;fill&#160;out&#160;together&#160;over&#160;a&#160;meeting.&#160;The&#160;recipient&#160;holds&#160;knowledge&#160;the&#160;user&#160;lacks;&#160;the&#160;questionnaire&#160;pulls&#160;it&#160;out&#160;of&#160;them.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>**Grill&#160;the&#160;send,&#160;not&#160;the&#160;subject.**&#160;Interview&#160;the&#160;user&#160;only&#160;about&#160;the&#160;_send_,&#160;which&#160;they&#160;can&#160;always&#160;answer:&#160;who&#160;it&#160;goes&#160;to,&#160;and&#160;what&#160;they&#160;need&#160;back.&#160;The&#160;questions&#160;in&#160;the&#160;document&#160;then&#160;target&#160;the&#160;**gap**&#160;between&#160;what&#160;the&#160;recipient&#160;knows&#160;and&#160;what&#160;the&#160;user&#160;needs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>1.&#160;**Who&#160;is&#160;it&#160;going&#160;to?**&#160;Ask,&#160;in&#160;one&#160;exchange,&#160;the&#160;recipient&#x27;s&#160;role,&#160;expertise,&#160;and&#160;relationship&#160;to&#160;the&#160;user.&#160;This&#160;fixes&#160;the&#160;questionnaire&#x27;s&#160;tone&#160;and&#160;how&#160;much&#160;context&#160;it&#160;must&#160;carry.&#160;Done&#160;when&#160;you&#160;know&#160;who&#160;the&#160;recipient&#160;is&#160;and&#160;what&#160;they&#160;know&#160;that&#160;the&#160;user&#160;doesn&#x27;t.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>2.&#160;**What&#160;do&#160;you&#160;need&#160;back?**&#160;Ask,&#160;in&#160;one&#160;exchange,&#160;the&#160;specific&#160;decisions&#160;or&#160;facts&#160;the&#160;user&#160;can&#x27;t&#160;resolve&#160;alone&#160;and&#160;needs&#160;from&#160;this&#160;person.&#160;Done&#160;when&#160;you&#160;have&#160;a&#160;concrete&#160;list&#160;of&#160;what&#160;the&#160;user&#160;must&#160;walk&#160;away&#160;able&#160;to&#160;do&#160;or&#160;decide.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>3.&#160;**Write&#160;the&#160;questionnaire.**&#160;Draft&#160;questions&#160;aimed&#160;at&#160;the&#160;gap&#160;from&#160;steps&#160;1–2,&#160;following&#160;the&#160;Document&#160;structure&#160;below.&#160;Write&#160;it&#160;to&#160;`to-questionnaire-&lt;slug&gt;.md`&#160;in&#160;the&#160;current&#160;directory&#160;(slug&#160;from&#160;the&#160;topic)&#160;and&#160;report&#160;the&#160;path.&#160;Done&#160;when&#160;the&#160;file&#160;exists&#160;and&#160;every&#160;item&#160;the&#160;user&#160;named&#160;in&#160;step&#160;2&#160;is&#160;covered&#160;by&#160;a&#160;question.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>##&#160;Document&#160;structure</code> | Starts the section “Document structure”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>Frame&#160;the&#160;document&#160;as&#160;a&#160;**discovery&#160;questionnaire**:&#160;the&#160;user&#160;lacks&#160;context,&#160;the&#160;recipient&#160;holds&#160;it.&#160;Order&#160;questions&#160;most-important-first,&#160;since&#160;async&#160;means&#160;you&#160;may&#160;only&#160;get&#160;one&#160;pass,&#160;and&#160;group&#160;them&#160;under&#160;`##`&#160;headings&#160;by&#160;theme&#160;once&#160;there&#160;are&#160;more&#160;than&#160;a&#160;handful.&#160;Write&#160;it&#160;using&#160;the&#160;template&#160;below.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>&lt;questionnaire-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>#&#160;&lt;Questionnaire&#160;title&gt;</code> | Starts the section “&lt;Questionnaire title&gt;”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>**Purpose:**&#160;why&#160;this&#160;questionnaire&#160;exists&#160;and&#160;the&#160;decision&#160;riding&#160;on&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>**From:**&#160;&lt;the&#160;user&gt;,&#160;**To:**&#160;&lt;the&#160;recipient&gt;,&#160;**How&#160;your&#160;answers&#160;will&#160;be&#160;used:**&#160;&lt;where&#160;they&#160;go&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>##&#160;Context</code> | Starts the section “Context”. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>One&#160;paragraph&#160;orienting&#160;a&#160;recipient&#160;who&#160;wasn&#x27;t&#160;in&#160;the&#160;user&#x27;s&#160;head.&#160;Enough&#160;to&#160;answer&#160;well,&#160;not&#160;a&#160;page.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>##&#160;How&#160;to&#160;answer</code> | Starts the section “How to answer”. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>Deadline&#160;and&#160;rough&#160;effort.&#160;Partial&#160;answers&#160;and&#160;&quot;I&#160;don&#x27;t&#160;know&quot;&#160;are&#160;useful:&#160;flag&#160;anything&#160;you&#x27;re&#160;unsure&#160;of&#160;rather&#160;than&#160;skipping&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>##&#160;&lt;Theme&#160;heading&gt;</code> | Starts the section “&lt;Theme heading&gt;”. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>One&#160;`##`&#160;section&#160;per&#160;theme.&#160;Under&#160;each,&#160;its&#160;questions,&#160;most-important-first.&#160;Every&#160;question&#160;is&#160;one&#160;idea,&#160;never&#160;compound,&#160;with&#160;an&#160;answer&#160;stub&#160;directly&#160;beneath,&#160;and&#160;a&#160;one-line&#160;_why&#160;this&#160;matters_&#160;only&#160;where&#160;the&#160;question&#160;could&#160;be&#160;misread&#160;or&#160;invite&#160;a&#160;throwaway&#160;answer.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>&lt;question-example&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code>###&#160;What&#160;load&#160;is&#160;the&#160;system&#160;expected&#160;to&#160;handle&#160;at&#160;launch?</code> | Starts the section “What load is the system expected to handle at launch?”. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>_Why&#160;this&#160;matters:&#160;it&#160;decides&#160;whether&#160;we&#160;provision&#160;for&#160;burst&#160;traffic&#160;now&#160;or&#160;defer&#160;it._</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L48"></a>48 | <code>&lt;/question-example&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>##&#160;Anything&#160;else?</code> | Starts the section “Anything else?”. |
| <a id="L51"></a>51 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L52"></a>52 | <code>A&#160;closing&#160;catch-all:&#160;anything&#160;we&#160;didn&#x27;t&#160;ask&#160;that&#160;we&#160;should&#160;know?</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L53"></a>53 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L54"></a>54 | <code>&lt;/questionnaire-template&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
