# AGENTS.md

[Original file](../../../AGENTS.md) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Routes coding assistants to the project issue-tracker, triage-label, and domain-document rules.

Source SHA-256: `7d53741aa65ff13d60166985e7fecacc86e7de45c92224fd59d6edcb494a26a6`. Size: 1,575 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [GLOSSARY.md](GLOSSARY.md.md) — literal reference on line 24.
- [docs/QUICK_START.md](docs/QUICK_START.md.md) — literal reference on line 28.
- [docs/agents/domain.md](docs/agents/domain.md.md) — literal reference on line 24.
- [docs/agents/issue-tracker.md](docs/agents/issue-tracker.md.md) — literal reference on line 16.
- [docs/agents/triage-labels.md](docs/agents/triage-labels.md.md) — literal reference on line 20.
- [scripts/package_workbench.py](scripts/package_workbench.py.md) — literal reference on line 10.

Incoming imports and literal references from other scanned files:

- [.agents/skills/ask-matt/SKILL.md](.agents/skills/ask-matt/SKILL.md.md) — literal reference on line 93.
- [.agents/skills/retro/SKILL.md](.agents/skills/retro/SKILL.md.md) — literal reference on line 20.
- [.agents/skills/setup-matt-pocock-skills/SKILL.md](.agents/skills/setup-matt-pocock-skills/SKILL.md.md) — literal reference on line 24.
- [.agents/skills/writing-for-agents/SKILL.md](.agents/skills/writing-for-agents/SKILL.md.md) — literal reference on line 3.
- [docs/RESTART_HANDOFF.md](docs/RESTART_HANDOFF.md.md) — literal reference on line 126.
- [logs/2026-11-23.md](logs/2026-11-23.md.md) — literal reference on line 3.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 32.

## Document sections

- IntegraCAD Alpha
- Commands & boundaries
- Agent skills
- Issue tracker
- Triage labels
- Domain docs
- Verification

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;IntegraCAD&#160;Alpha</code> | Starts the section “IntegraCAD Alpha”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Traceable&#160;industrial&#160;controls-engineering&#160;domain&#160;(`integracad/`),&#160;FreeCAD&#160;1.1.4&#160;workbench&#160;(`freecad/IntegraCADAlpha/`),&#160;and&#160;optional&#160;collaboration&#160;service&#160;(`integracad_server/`).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Commands&#160;&amp;&#160;boundaries</code> | Starts the section “Commands &amp; boundaries”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;**Test&#160;suite**:&#160;`PYTHONDONTWRITEBYTECODE=1&#160;python3&#160;-W&#160;error::ResourceWarning&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests`</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;**Domain&#160;purity**:&#160;`integracad/`&#160;and&#160;`integracad_server/`&#160;are&#160;pure&#160;Python&#160;stdlib&#160;and&#160;must&#160;never&#160;import&#160;`FreeCAD`,&#160;`FreeCADGui`,&#160;or&#160;`PySide`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>-&#160;**Source-governed&#160;engineering**:&#160;never&#160;invent&#160;standards&#160;tables,&#160;conductor/protection&#160;ratings,&#160;vendor&#160;terminal&#160;coordinates,&#160;or&#160;compliance&#160;claims&#160;without&#160;explicit&#160;sourced&#160;evidence.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;**Addon&#160;packaging**:&#160;`python3&#160;scripts/package_workbench.py&#160;&lt;output.zip&gt;`&#160;requires&#160;a&#160;clean&#160;git&#160;working&#160;tree&#160;with&#160;no&#160;symlinks&#160;or&#160;runtime&#160;`.sqlite`/`.fcstd`/`.pdf`/`.env`&#160;files&#160;tracked.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>##&#160;Agent&#160;skills</code> | Starts the section “Agent skills”. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>###&#160;Issue&#160;tracker</code> | Starts the section “Issue tracker”. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>Issues&#160;and&#160;specs&#160;are&#160;tracked&#160;in&#160;GitHub&#160;Issues&#160;via&#160;the&#160;`gh`&#160;CLI.&#160;See&#160;`docs/agents/issue-tracker.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>###&#160;Triage&#160;labels</code> | Starts the section “Triage labels”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>Use&#160;the&#160;default&#160;five-role&#160;vocabulary&#160;(`needs-triage`,&#160;`needs-info`,&#160;`ready-for-agent`,&#160;`ready-for-human`,&#160;`wontfix`).&#160;See&#160;`docs/agents/triage-labels.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>###&#160;Domain&#160;docs</code> | Starts the section “Domain docs”. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>Use&#160;the&#160;single-context&#160;`GLOSSARY.md`&#160;+&#160;`docs/adr/`&#160;layout.&#160;For&#160;shared&#160;engineering&#160;vocabulary,&#160;also&#160;consult&#160;`/home/egrantjr/.agents/GLOSSARY.md`;&#160;prefer&#160;the&#160;repo&#160;glossary&#160;for&#160;project&#160;terms.&#160;See&#160;`docs/agents/domain.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>##&#160;Verification</code> | Starts the section “Verification”. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>The&#160;plain&#160;unittest&#160;suite&#160;skips&#160;the&#160;Actual&#160;I/O&#160;dialog&#160;tests&#160;without&#160;PySide6;&#160;see&#160;`docs/QUICK_START.md`&#160;(Verification)&#160;for&#160;the&#160;FreeCAD&#160;runner&#160;and&#160;the&#160;file-guide&#160;hook.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
