# .agents/skills/teach/MISSION-FORMAT.md

[Original file](../../../../../../.agents/skills/teach/MISSION-FORMAT.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: MISSION.md Format. The companion lists its sections and direct file references.

Source SHA-256: `8cacbb3c0644d3ae0ea4965564797099401a6930a23f7cf462918576587f2418`. Size: 1,540 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/teach/SKILL.md](SKILL.md.md) — literal reference on line 14.

## Document sections

- MISSION.md Format
- Template
- Mission: {Topic}
- Why
- Success looks like
- Constraints
- Out of scope
- Rules

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;MISSION.md&#160;Format</code> | Starts the section “MISSION.md Format”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>`MISSION.md`&#160;lives&#160;at&#160;the&#160;workspace&#160;root.&#160;It&#160;captures&#160;the&#160;_reason_&#160;the&#160;user&#160;is&#160;learning&#160;this&#160;topic.&#160;Every&#160;teaching&#160;decision&#160;(what&#160;to&#160;teach&#160;next,&#160;which&#160;resources&#160;to&#160;surface,&#160;which&#160;exercises&#160;to&#160;design)&#160;should&#160;trace&#160;back&#160;to&#160;this&#160;document.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Template</code> | Starts the section “Template”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>```md</code> | Opens a literal example/code block. |
| <a id="L8"></a>8 | <code>#&#160;Mission:&#160;{Topic}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>##&#160;Why</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code>{1-3&#160;sentences.&#160;The&#160;concrete&#160;real-world&#160;goal&#160;the&#160;user&#160;is&#160;chasing.&#160;What&#160;changes&#160;in&#160;their&#160;life&#160;or&#160;work&#160;when&#160;they&#160;have&#160;this&#160;skill?&#160;Avoid&#160;abstract&#160;framings&#160;like&#160;&quot;to&#160;understand&#160;X&quot;;&#160;push&#160;for&#160;the&#160;underlying&#160;outcome.}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>##&#160;Success&#160;looks&#160;like</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>-&#160;{A&#160;specific,&#160;observable&#160;thing&#160;the&#160;user&#160;will&#160;be&#160;able&#160;to&#160;do}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code>-&#160;{Another&#160;specific&#160;thing}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L16"></a>16 | <code>-&#160;{…}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>##&#160;Constraints</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code>-&#160;{Time,&#160;budget,&#160;prior&#160;commitments,&#160;learning&#160;preferences,&#160;anything&#160;that&#160;bounds&#160;the&#160;approach}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>##&#160;Out&#160;of&#160;scope</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>-&#160;{Adjacent&#160;topics&#160;the&#160;user&#160;explicitly&#160;does&#160;not&#160;want&#160;to&#160;chase&#160;right&#160;now,&#160;protecting&#160;the&#160;zone&#160;of&#160;proximal&#160;development}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L23"></a>23 | <code>```</code> | Closes the literal example/code block. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>##&#160;Rules</code> | Starts the section “Rules”. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>-&#160;**One&#160;mission&#160;per&#160;workspace.**&#160;If&#160;the&#160;user&#160;wants&#160;to&#160;learn&#160;two&#160;unrelated&#160;things,&#160;that&#160;is&#160;two&#160;workspaces.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;**Concrete&#160;over&#160;abstract.**&#160;&quot;Run&#160;a&#160;half&#160;marathon&#160;by&#160;October&quot;&#160;beats&#160;&quot;get&#160;fitter.&quot;&#160;&quot;Ship&#160;a&#160;Rust&#160;CLI&#160;to&#160;my&#160;team&quot;&#160;beats&#160;&quot;learn&#160;Rust.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;**Push&#160;back&#160;on&#160;vagueness.**&#160;If&#160;the&#160;user&#160;cannot&#160;articulate&#160;why,&#160;interview&#160;them&#160;before&#160;writing&#160;anything.&#160;A&#160;bad&#160;mission&#160;is&#160;worse&#160;than&#160;no&#160;mission.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;**Revise&#160;when&#160;reality&#160;shifts.**&#160;Missions&#160;change.&#160;When&#160;the&#160;user&#x27;s&#160;goal&#160;moves,&#160;update&#160;this&#160;file:&#160;don&#x27;t&#160;leave&#160;a&#160;stale&#160;mission&#160;steering&#160;future&#160;sessions.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;**Keep&#160;it&#160;short.**&#160;If&#160;`MISSION.md`&#160;runs&#160;past&#160;a&#160;screen,&#160;it&#160;has&#160;stopped&#160;being&#160;a&#160;compass&#160;and&#160;started&#160;being&#160;a&#160;plan.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
