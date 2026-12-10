# AGENTS.md

[Original file](../../../AGENTS.md) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Routes coding assistants to the project issue-tracker, triage-label, and domain-document rules.

Source SHA-256: `a0a76bd5a7c85e34d57b7be667001278f5de3b3f382de5035a28ceea12ba392f`. Size: 849 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [GLOSSARY.md](GLOSSARY.md.md) — literal reference on line 13.
- [docs/QUICK_START.md](docs/QUICK_START.md.md) — literal reference on line 17.
- [docs/agents/domain.md](docs/agents/domain.md.md) — literal reference on line 13.
- [docs/agents/issue-tracker.md](docs/agents/issue-tracker.md.md) — literal reference on line 5.
- [docs/agents/triage-labels.md](docs/agents/triage-labels.md.md) — literal reference on line 9.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 17.
- [scripts/run_qt_tests.py](scripts/run_qt_tests.py.md) — literal reference on line 17.

Incoming imports and literal references from other scanned files:

- [logs/2026-11-23.md](logs/2026-11-23.md.md) — literal reference on line 3.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 32.

## Document sections

- Agent skills
- Issue tracker
- Triage labels
- Domain docs
- Verification

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>##&#160;Agent&#160;skills</code> | Starts the section “Agent skills”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>###&#160;Issue&#160;tracker</code> | Starts the section “Issue tracker”. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>Issues&#160;and&#160;specs&#160;are&#160;tracked&#160;in&#160;GitHub&#160;Issues&#160;via&#160;the&#160;`gh`&#160;CLI.&#160;See&#160;`docs/agents/issue-tracker.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>###&#160;Triage&#160;labels</code> | Starts the section “Triage labels”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>Use&#160;the&#160;default&#160;five-role&#160;vocabulary&#160;(`needs-triage`,&#160;`needs-info`,&#160;`ready-for-agent`,&#160;`ready-for-human`,&#160;`wontfix`).&#160;See&#160;`docs/agents/triage-labels.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>###&#160;Domain&#160;docs</code> | Starts the section “Domain docs”. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>Use&#160;the&#160;single-context&#160;`GLOSSARY.md`&#160;+&#160;`docs/adr/`&#160;layout.&#160;For&#160;shared&#160;engineering&#160;vocabulary,&#160;also&#160;consult&#160;`/home/egrantjr/.agents/GLOSSARY.md`;&#160;prefer&#160;the&#160;repo&#160;glossary&#160;for&#160;project&#160;terms.&#160;See&#160;`docs/agents/domain.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>##&#160;Verification</code> | Starts the section “Verification”. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>The&#160;plain&#160;unittest&#160;suite&#160;skips&#160;the&#160;Actual&#160;I/O&#160;dialog&#160;tests&#160;without&#160;PySide6;&#160;run&#160;`scripts/run_qt_tests.py`&#160;under&#160;FreeCAD&#160;as&#160;described&#160;in&#160;`docs/QUICK_START.md`&#160;before&#160;claiming&#160;they&#160;pass.&#160;Regenerate&#160;the&#160;file&#160;guide&#160;with&#160;`python&#160;scripts/explain_repository.py`&#160;after&#160;changing&#160;tracked&#160;files.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
