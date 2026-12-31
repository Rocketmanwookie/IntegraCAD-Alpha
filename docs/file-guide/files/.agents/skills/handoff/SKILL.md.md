# .agents/skills/handoff/SKILL.md

[Original file](../../../../../../.agents/skills/handoff/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: SKILL. The companion lists its sections and direct file references.

Source SHA-256: `b6976f8159ee2d55c4810f955bbf6e16183c80ffcaff6f9627c0d7b6fa96fb05`. Size: 1,136 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;handoff</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Compact&#160;the&#160;current&#160;conversation&#160;into&#160;a&#160;handoff&#160;document&#160;for&#160;another&#160;agent&#160;to&#160;pick&#160;up.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>argument-hint:&#160;&quot;What&#160;will&#160;the&#160;next&#160;session&#160;be&#160;used&#160;for?&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>Write&#160;a&#160;handoff&#160;document&#160;summarising&#160;the&#160;current&#160;conversation&#160;so&#160;a&#160;fresh&#160;agent&#160;can&#160;continue&#160;the&#160;work.&#160;Save&#160;to&#160;the&#160;temporary&#160;directory&#160;of&#160;the&#160;user&#x27;s&#160;OS&#160;(`$TMPDIR`,&#160;else&#160;`/tmp`;&#160;`%TEMP%`&#160;on&#160;Windows)&#160;-&#160;not&#160;the&#160;current&#160;workspace.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>Start&#160;the&#160;document&#160;with&#160;the&#160;date&#160;and&#160;time&#160;you&#160;wrote&#160;it,&#160;and&#160;tell&#160;the&#160;next&#160;agent&#160;that&#160;every&#160;claim&#160;was&#160;true&#160;then&#160;but&#160;may&#160;have&#160;moved&#160;on:&#160;check&#160;any&#160;state&#160;(branches,&#160;PRs,&#160;issues)&#160;before&#160;acting&#160;on&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>Include&#160;a&#160;&quot;suggested&#160;skills&quot;&#160;section&#160;in&#160;the&#160;document,&#160;naming&#160;which&#160;skills&#160;the&#160;next&#160;agent&#160;should&#160;call&#160;the&#160;Skill&#160;tool&#160;for.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>Do&#160;not&#160;duplicate&#160;content&#160;already&#160;captured&#160;in&#160;other&#160;artifacts&#160;(specs,&#160;plans,&#160;ADRs,&#160;issues,&#160;commits,&#160;diffs).&#160;Reference&#160;them&#160;by&#160;path&#160;or&#160;URL&#160;instead.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>Redact&#160;any&#160;sensitive&#160;information,&#160;such&#160;as&#160;API&#160;keys,&#160;passwords,&#160;or&#160;personally&#160;identifiable&#160;information.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>If&#160;the&#160;user&#160;passed&#160;arguments,&#160;treat&#160;them&#160;as&#160;a&#160;description&#160;of&#160;what&#160;the&#160;next&#160;session&#160;will&#160;focus&#160;on&#160;and&#160;tailor&#160;the&#160;doc&#160;accordingly.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
