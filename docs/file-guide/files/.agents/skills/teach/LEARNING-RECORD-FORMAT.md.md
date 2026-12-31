# .agents/skills/teach/LEARNING-RECORD-FORMAT.md

[Original file](../../../../../../.agents/skills/teach/LEARNING-RECORD-FORMAT.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Learning Record Format. The companion lists its sections and direct file references.

Source SHA-256: `30873a44cb8cb5475617b166b0c9dbdc0bdb146289c6f273d9b3338ed5bacddf`. Size: 2,653 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/teach/SKILL.md](SKILL.md.md) — literal reference on line 17.

## Document sections

- Learning Record Format
- Template
- {Short title of what was learned or established}
- Optional sections
- Numbering
- When to write a learning record
- What does _not_ qualify
- Supersession

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Learning&#160;Record&#160;Format</code> | Starts the section “Learning Record Format”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Learning&#160;records&#160;live&#160;in&#160;`./learning-records/`&#160;and&#160;use&#160;sequential&#160;numbering:&#160;`0001-slug.md`,&#160;`0002-slug.md`,&#160;etc.&#160;Create&#160;the&#160;directory&#160;lazily:&#160;only&#160;when&#160;the&#160;first&#160;record&#160;is&#160;written.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>They&#160;are&#160;the&#160;teaching&#160;equivalent&#160;of&#160;ADRs:&#160;they&#160;capture&#160;non-obvious&#160;lessons,&#160;key&#160;insights,&#160;and&#160;stated&#160;prior&#160;knowledge&#160;that&#160;will&#160;steer&#160;future&#160;sessions.&#160;They&#160;are&#160;used&#160;to&#160;calculate&#160;the&#160;zone&#160;of&#160;proximal&#160;development.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Template</code> | Starts the section “Template”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>```md</code> | Opens a literal example/code block. |
| <a id="L10"></a>10 | <code>#&#160;{Short&#160;title&#160;of&#160;what&#160;was&#160;learned&#160;or&#160;established}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>{1-3&#160;sentences:&#160;what&#160;was&#160;learned&#160;(or&#160;what&#160;prior&#160;knowledge&#160;was&#160;established),&#160;and&#160;why&#160;it&#160;matters&#160;for&#160;future&#160;sessions.}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>```</code> | Closes the literal example/code block. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>That&#160;is&#160;the&#160;whole&#160;format.&#160;A&#160;learning&#160;record&#160;can&#160;be&#160;a&#160;single&#160;paragraph.&#160;The&#160;value&#160;is&#160;recording&#160;_that_&#160;this&#160;is&#160;now&#160;known&#160;and&#160;_why_&#160;it&#160;changes&#160;what&#160;to&#160;teach&#160;next,&#160;not&#160;in&#160;filling&#160;out&#160;sections.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Optional&#160;sections</code> | Starts the section “Optional sections”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Only&#160;include&#160;these&#160;when&#160;they&#160;add&#160;genuine&#160;value.&#160;Most&#160;records&#160;won&#x27;t&#160;need&#160;them.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>-&#160;**Status**&#160;frontmatter&#160;(`active&#160;&#124;&#160;superseded&#160;by&#160;LR-NNNN`):&#160;useful&#160;when&#160;an&#160;earlier&#160;understanding&#160;turns&#160;out&#160;to&#160;be&#160;wrong&#160;and&#160;is&#160;replaced.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;**Evidence**:&#160;how&#160;the&#160;user&#160;demonstrated&#160;the&#160;understanding&#160;(a&#160;question&#160;answered,&#160;an&#160;exercise&#160;completed,&#160;prior&#160;experience&#160;cited).&#160;Useful&#160;when&#160;the&#160;claim&#160;might&#160;be&#160;revisited.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;**Implications**:&#160;what&#160;this&#160;unlocks&#160;or&#160;rules&#160;out&#160;for&#160;future&#160;sessions.&#160;Worth&#160;recording&#160;when&#160;non-obvious.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>##&#160;Numbering</code> | Starts the section “Numbering”. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>Scan&#160;`./learning-records/`&#160;for&#160;the&#160;highest&#160;existing&#160;number&#160;and&#160;increment&#160;by&#160;one.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>##&#160;When&#160;to&#160;write&#160;a&#160;learning&#160;record</code> | Starts the section “When to write a learning record”. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>Write&#160;one&#160;when&#160;any&#160;of&#160;these&#160;is&#160;true:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>1.&#160;**The&#160;user&#160;demonstrated&#160;genuine&#160;understanding&#160;of&#160;something&#160;non-trivial**:&#160;not&#160;just&#160;exposure,&#160;but&#160;evidence&#160;they&#160;can&#160;use&#160;the&#160;concept&#160;correctly.&#160;This&#160;sets&#160;a&#160;new&#160;floor&#160;for&#160;what&#160;to&#160;teach&#160;next.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code>2.&#160;**The&#160;user&#160;disclosed&#160;prior&#160;knowledge**:&#160;&quot;I&#160;already&#160;know&#160;X.&quot;&#160;Record&#160;it&#160;so&#160;future&#160;sessions&#160;don&#x27;t&#160;re-teach&#160;it.&#160;Also&#160;record&#160;the&#160;_depth_&#160;claimed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>3.&#160;**A&#160;misconception&#160;was&#160;corrected**:&#160;the&#160;user&#160;previously&#160;believed&#160;something&#160;wrong&#160;and&#160;now&#160;sees&#160;why.&#160;These&#160;are&#160;high-value:&#160;they&#160;predict&#160;future&#160;stumbling&#160;blocks&#160;for&#160;related&#160;topics.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>4.&#160;**The&#160;mission&#160;shifted&#160;in&#160;response&#160;to&#160;learning**:&#160;the&#160;user&#160;discovered&#160;they&#160;cared&#160;about&#160;something&#160;different&#160;than&#160;they&#160;thought.&#160;Cross-link&#160;to&#160;[[MISSION.md]]&#160;and&#160;update&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>###&#160;What&#160;does&#160;_not_&#160;qualify</code> | Starts the section “What does _not_ qualify”. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>-&#160;Material&#160;that&#160;was&#160;merely&#160;covered.&#160;Coverage&#160;is&#160;not&#160;learning.&#160;Wait&#160;for&#160;evidence.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code>-&#160;Session-by-session&#160;activity&#160;logs.&#160;Learning&#160;records&#160;are&#160;not&#160;a&#160;journal:&#160;they&#160;are&#160;decision-grade&#160;insights.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>##&#160;Supersession</code> | Starts the section “Supersession”. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>When&#160;a&#160;later&#160;record&#160;contradicts&#160;an&#160;earlier&#160;one&#160;(the&#160;user&#x27;s&#160;understanding&#160;deepened&#160;or&#160;corrected),&#160;mark&#160;the&#160;old&#160;record&#160;`Status:&#160;superseded&#160;by&#160;LR-NNNN`&#160;rather&#160;than&#160;deleting&#160;it.&#160;The&#160;history&#160;of&#160;how&#160;understanding&#160;evolved&#160;is&#160;itself&#160;useful&#160;signal.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
