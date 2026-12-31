# docs/agents/triage-labels.md

[Original file](../../../../agents/triage-labels.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Agent workflow instructions: Triage labels. The companion lists its sections and direct file references.

Source SHA-256: `00f9bd9cba7207a99433cd135c7d986c45c879d9ac9e70392ef261eb48b248f0`. Size: 550 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](../../.agents/skills/setup-matt-pocock-skills/SKILL.md.md) — literal reference on line 70.
- [AGENTS.md](../../AGENTS.md.md) — literal reference on line 20.
- [CLAUDE.md](../../CLAUDE.md.md) — literal reference on line 20.

## Document sections

- Triage labels

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Triage&#160;labels</code> | Starts the section “Triage labels”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Use&#160;these&#160;five&#160;labels&#160;for&#160;the&#160;canonical&#160;triage&#160;roles:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>&#124;&#160;Role&#160;&#124;&#160;GitHub&#160;label&#160;&#124;&#160;Meaning&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L6"></a>6 | <code>&#124;&#160;---&#160;&#124;&#160;---&#160;&#124;&#160;---&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L7"></a>7 | <code>&#124;&#160;`needs-triage`&#160;&#124;&#160;`needs-triage`&#160;&#124;&#160;Maintainer&#160;evaluation&#160;is&#160;needed&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L8"></a>8 | <code>&#124;&#160;`needs-info`&#160;&#124;&#160;`needs-info`&#160;&#124;&#160;Waiting&#160;for&#160;more&#160;information&#160;from&#160;the&#160;reporter&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L9"></a>9 | <code>&#124;&#160;`ready-for-agent`&#160;&#124;&#160;`ready-for-agent`&#160;&#124;&#160;Specified&#160;enough&#160;for&#160;an&#160;agent&#160;to&#160;work&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L10"></a>10 | <code>&#124;&#160;`ready-for-human`&#160;&#124;&#160;`ready-for-human`&#160;&#124;&#160;Requires&#160;human&#160;implementation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L11"></a>11 | <code>&#124;&#160;`wontfix`&#160;&#124;&#160;`wontfix`&#160;&#124;&#160;Will&#160;not&#160;be&#160;actioned&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>When&#160;a&#160;skill&#160;names&#160;a&#160;triage&#160;role,&#160;apply&#160;the&#160;matching&#160;GitHub&#160;label.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
