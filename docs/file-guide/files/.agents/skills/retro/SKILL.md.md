# .agents/skills/retro/SKILL.md

[Original file](../../../../../../.agents/skills/retro/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Steps. The companion lists its sections and direct file references.

Source SHA-256: `627dbb53d8d985bac9c0b13013e0f343ae975edd8ab0a213f6a18c649f2ff0e1`. Size: 4,379 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [AGENTS.md](../../../AGENTS.md.md) — literal reference on line 20.
- [CLAUDE.md](../../../CLAUDE.md.md) — literal reference on line 41.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Steps
- Reference
- Implementation vs Review
- Files

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;retro</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;&quot;Conduct&#160;a&#160;retrospective&#160;on&#160;a&#160;coding&#160;session.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>The&#160;user&#160;has&#160;asked&#160;for&#160;a&#160;**retrospective**.&#160;You&#160;are&#160;suggesting&#160;improvements&#160;to&#160;the&#160;coding&#160;agent&#x27;s&#160;**environment**&#160;to&#160;improve&#160;future&#160;runs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>##&#160;Steps</code> | Starts the section “Steps”. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>1.&#160;Call&#160;the&#160;Skill&#160;tool&#160;with&#160;`writing-for-agents`&#160;for&#160;the&#160;style&#160;guide&#160;to&#160;steering&#160;files.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>2.&#160;Read&#160;the&#160;primary&#160;sources&#160;for&#160;the&#160;session&#160;the&#160;user&#160;specifies.&#160;This&#160;may&#160;mean&#160;searching&#160;through&#160;session&#160;logs&#160;on&#160;this&#160;machine.&#160;If&#160;the&#160;user&#160;doesn&#x27;t&#160;specify&#160;a&#160;session,&#160;default&#160;to&#160;the&#160;current&#160;one.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>3.&#160;Look&#160;for&#160;candidates&#160;for&#160;improvement&#160;in&#160;these&#160;categories.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>-&#160;**Navigation**:&#160;how&#160;easy&#160;was&#160;it&#160;for&#160;the&#160;agent&#160;to&#160;find&#160;the&#160;right&#160;files?&#160;Are&#160;there&#160;hidden&#160;dependencies&#160;between&#160;files?&#160;Would&#160;a&#160;**navigation&#160;pointer**&#160;make&#160;it&#160;easier?&#160;_Use&#160;when_&#160;the&#160;session&#160;took&#160;a&#160;long&#160;time&#160;to&#160;find&#160;a&#160;piece&#160;of&#160;information.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L18"></a>18 | <code>-&#160;**Automated&#160;checks**:&#160;are&#160;there&#160;automated&#160;checks&#160;that&#160;could&#160;catch&#160;errors&#160;the&#160;agent&#160;made?&#160;Linting,&#160;typing,&#160;tests,&#160;filesystem&#160;linters?&#160;Read&#160;the&#160;repo&#x27;s&#160;own&#160;check&#160;command&#160;first&#160;(its&#160;`package.json`/build-tool&#160;`lint`/`check`&#160;scripts,&#160;its&#160;CI&#160;workflow),&#160;so&#160;a&#160;check&#160;that&#160;already&#160;exists&#160;but&#160;sits&#160;unwired&#160;or&#160;silently&#160;broken&#160;is&#160;the&#160;finding,&#160;not&#160;a&#160;reinvention.&#160;A&#160;repo&#160;with&#160;no&#160;**guardrail**&#160;(no&#160;pre-commit&#160;hook&#160;and&#160;no&#160;CI&#160;job&#160;running&#160;its&#160;lint/typecheck/test&#160;command)&#160;is&#160;itself&#160;a&#160;finding:&#160;an&#160;un-linted&#160;repo&#160;is&#160;a&#160;standing&#160;missed&#160;opportunity,&#160;not&#160;a&#160;neutral&#160;default.&#160;_Use&#160;when_&#160;the&#160;agent&#160;made&#160;a&#160;mistake&#160;an&#160;automated&#160;check&#160;could&#160;have&#160;caught,&#160;or&#160;the&#160;repo&#160;has&#160;no&#160;guardrail&#160;at&#160;all.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L19"></a>19 | <code>-&#160;**Coding&#160;standards**:&#160;should&#160;the&#160;**reviewer&#160;agent**&#160;be&#160;given&#160;a&#160;new&#160;rule&#160;to&#160;enforce?&#160;Should&#160;an&#160;existing&#160;rule&#160;be&#160;removed&#160;or&#160;clarified?&#160;Classify&#160;the&#160;violation&#160;first:&#160;a&#160;**mechanical**&#160;one&#160;(a&#160;fixed&#160;syntactic&#160;pattern,&#160;a&#160;banned&#160;API,&#160;an&#160;import&#160;shape,&#160;a&#160;file-location&#160;rule)&#160;gets&#160;a&#160;deterministic&#160;check,&#160;full&#160;stop:&#160;a&#160;custom&#160;rule&#160;in&#160;the&#160;repo&#x27;s&#160;own&#160;linter,&#160;a&#160;new&#160;pre-commit&#160;hook,&#160;or&#160;a&#160;new&#160;CI&#160;job,&#160;whichever&#160;the&#160;repo&#x27;s&#160;language&#160;and&#160;existing&#160;guardrail&#160;make&#160;cheapest.&#160;Default&#160;to&#160;building&#160;the&#160;check&#160;over&#160;writing&#160;the&#160;rule.&#160;Reserve&#160;`CODING_STANDARDS.md`&#160;for&#160;genuine&#160;**judgement&#160;calls**&#160;(cross-file&#160;consistency,&#160;&quot;matches&#160;the&#160;surrounding&#160;style,&quot;&#160;anything&#160;no&#160;guardrail&#160;could&#160;ever&#160;substitute&#160;for).&#160;_Use&#160;when_&#160;the&#160;reviewer&#160;agent&#160;failed&#160;to&#160;catch&#160;a&#160;mistake.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code>-&#160;**Global&#160;AGENTS.md**:&#160;are&#160;there&#160;any&#160;steering&#160;instructions&#160;that&#160;should&#160;be&#160;moved&#160;to&#160;coding&#160;standards&#160;(or&#160;automated&#160;checks)&#160;instead?&#160;_Use&#160;when_&#160;the&#160;AGENTS.md&#160;file&#160;is&#160;particularly&#160;large&#160;-&#160;in&#160;the&#160;repo&#160;OR&#160;the&#160;user&#x27;s&#160;global&#160;scope.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>-&#160;**Tool&#160;economy**:&#160;did&#160;the&#160;agent&#160;make&#160;expensive&#160;tool&#160;calls&#160;that&#160;could&#160;be&#160;streamlined?&#160;Is&#160;there&#160;any&#160;custom&#160;tooling&#160;(CLI&#x27;s,&#160;MCP&#x27;s)&#160;that&#160;is&#160;particularly&#160;token-inefficient?&#160;_Use&#160;when_&#160;the&#160;agent&#160;made&#160;an&#160;expensive&#160;tool&#160;call.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;**No-ops**:&#160;look&#160;for&#160;instructions&#160;in&#160;steering&#160;files&#160;that&#160;don&#x27;t&#160;modify&#160;the&#160;agent&#x27;s&#160;behavior.&#160;_Use&#160;when_&#160;the&#160;steering&#160;files&#160;are&#160;large&#160;and&#160;unwieldy.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;**Information&#160;access**:&#160;look&#160;for&#160;opportunities&#160;to&#160;increase&#160;the&#160;agent&#x27;s&#160;access&#160;to&#160;information.&#160;Teeing&#160;dev&#160;server&#160;logs,&#160;readonly&#160;access&#160;to&#160;third-party&#160;services.&#160;_Use&#160;when_&#160;a&#160;crucial&#160;piece&#160;of&#160;information&#160;was&#160;not&#160;available&#160;to&#160;the&#160;agent.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>4.&#160;Present&#160;these&#160;candidates&#160;to&#160;the&#160;user,&#160;in&#160;order&#160;of&#160;severity.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>##&#160;Reference</code> | Starts the section “Reference”. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>###&#160;Implementation&#160;vs&#160;Review</code> | Starts the section “Implementation vs Review”. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>Remember&#160;that&#160;all&#160;work&#160;goes&#160;through&#160;two&#160;stages:&#160;implementation&#160;and&#160;review.&#160;The&#160;implementation&#160;agent&#160;has&#160;the&#160;most&#160;**context&#160;pressure**.&#160;They&#160;are&#160;responsible&#160;for&#160;exploration,&#160;writing&#160;code,&#160;and&#160;debugging&#160;failures.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>The&#160;review&#160;agent&#160;has&#160;the&#160;least&#160;context&#160;pressure&#160;-&#160;it&#160;receives&#160;a&#160;diff,&#160;so&#160;no&#160;exploration&#160;needed.&#160;It&#160;often&#160;does&#160;not&#160;need&#160;to&#160;write&#160;code&#160;or&#160;debug.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>This&#160;means&#160;that&#160;the&#160;review&#160;agent&#160;should&#160;be&#160;responsible&#160;for&#160;imposing&#160;coding&#160;standards,&#160;not&#160;the&#160;implementation&#160;agent.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>###&#160;Files</code> | Starts the section “Files”. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>You&#160;have&#160;access&#160;to&#160;several&#160;files&#160;in&#160;the&#160;repo:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>-&#160;`CLAUDE.md`/`AGENTS.md`:&#160;these&#160;files&#160;are&#160;pushed&#160;to&#160;the&#160;context&#160;window&#160;of&#160;any&#160;agent&#160;working&#160;in&#160;this&#160;repo.&#160;They&#160;should&#160;be&#160;used&#160;incredibly&#160;sparingly,&#160;usually&#160;only&#160;for&#160;**navigation&#160;pointers**&#160;to&#160;other&#160;files.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;`CODING_STANDARDS.md`:&#160;this&#160;file&#160;is&#160;read&#160;during&#160;review,&#160;not&#160;implementation.&#160;Add&#160;**navigation&#160;pointers**&#160;to&#160;docs&#160;folders&#160;if&#160;the&#160;standards&#160;file&#160;gets&#160;more&#160;than&#160;1,000&#160;lines&#160;long.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;Docs:&#160;use&#160;docs&#160;as&#160;references&#160;files,&#160;pointed&#160;to&#160;by&#160;other&#160;files.&#160;Look&#160;for&#160;existing&#160;docs&#160;before&#160;writing&#160;new&#160;ones.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;Skills:&#160;use&#160;skills&#160;for&#160;docs&#160;(since&#160;their&#160;description&#160;goes&#160;into&#160;the&#160;agent&#x27;s&#160;context&#160;window),&#160;or&#160;for&#160;user-invoked&#160;commands.&#160;Follow&#160;the&#160;advice&#160;in&#160;the&#160;`writing-for-agents`&#160;skill.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
