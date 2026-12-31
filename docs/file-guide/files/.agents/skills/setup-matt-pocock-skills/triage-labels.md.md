# .agents/skills/setup-matt-pocock-skills/triage-labels.md

[Original file](../../../../../../.agents/skills/setup-matt-pocock-skills/triage-labels.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Triage Labels. The companion lists its sections and direct file references.

Source SHA-256: `ae512af838c78b8750471c42cd2b20fa32319553e61d84c9a23d171b40ce14aa`. Size: 1,057 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](SKILL.md.md) — literal reference on line 115.
- [.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md](issue-tracker-local.md.md) — literal reference on line 10.

## Document sections

- Triage Labels

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Triage&#160;Labels</code> | Starts the section “Triage Labels”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>The&#160;skills&#160;speak&#160;in&#160;terms&#160;of&#160;five&#160;canonical&#160;triage&#160;roles.&#160;This&#160;file&#160;maps&#160;those&#160;roles&#160;to&#160;the&#160;actual&#160;label&#160;strings&#160;used&#160;in&#160;this&#160;repo&#x27;s&#160;issue&#160;tracker.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>&#124;&#160;Label&#160;in&#160;mattpocock/skills&#160;&#124;&#160;Label&#160;in&#160;our&#160;tracker&#160;&#124;&#160;Meaning&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L6"></a>6 | <code>&#124;&#160;--------------------------&#160;&#124;&#160;--------------------&#160;&#124;&#160;----------------------------------------&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L7"></a>7 | <code>&#124;&#160;`needs-triage`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;`needs-triage`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Maintainer&#160;needs&#160;to&#160;evaluate&#160;this&#160;issue&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L8"></a>8 | <code>&#124;&#160;`needs-info`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;`needs-info`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Waiting&#160;on&#160;reporter&#160;for&#160;more&#160;information&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L9"></a>9 | <code>&#124;&#160;`ready-for-agent`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;`ready-for-agent`&#160;&#160;&#160;&#160;&#124;&#160;Fully&#160;specified,&#160;ready&#160;for&#160;an&#160;AFK&#160;agent&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L10"></a>10 | <code>&#124;&#160;`ready-for-human`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;`ready-for-human`&#160;&#160;&#160;&#160;&#124;&#160;Requires&#160;human&#160;implementation&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L11"></a>11 | <code>&#124;&#160;`wontfix`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;`wontfix`&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Will&#160;not&#160;be&#160;actioned&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>When&#160;a&#160;skill&#160;mentions&#160;a&#160;role&#160;(e.g.&#160;&quot;apply&#160;the&#160;AFK-ready&#160;triage&#160;label&quot;),&#160;use&#160;the&#160;corresponding&#160;label&#160;string&#160;from&#160;this&#160;table.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Edit&#160;the&#160;&quot;Label&#160;in&#160;our&#160;tracker&quot;&#160;column&#160;to&#160;match&#160;whatever&#160;vocabulary&#160;you&#160;actually&#160;use.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
