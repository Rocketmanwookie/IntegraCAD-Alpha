# .agents/skills/implement-spec/SKILL.md

[Original file](../../../../../../.agents/skills/implement-spec/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Steps. The companion lists its sections and direct file references.

Source SHA-256: `345e208863ad4a5404e0a323b2db3b1d974993e1e9f1c49b3044e835a75d3db0`. Size: 2,985 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Steps

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;implement-spec</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;&quot;Implement&#160;the&#160;result&#160;of&#160;/to-spec&#160;and&#160;/to-tickets&#160;in&#160;code.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>You&#160;have&#160;been&#160;provided&#160;a&#160;spec.&#160;This&#160;spec&#160;should&#160;have&#160;tickets&#160;associated&#160;with&#160;it,&#160;describing&#160;how&#160;to&#160;implement&#160;the&#160;spec.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>The&#160;issue&#160;tracker&#160;should&#160;have&#160;been&#160;provided&#160;to&#160;you.&#160;If&#160;not,&#160;tell&#160;the&#160;user&#160;to&#160;run&#160;`/setup-matt-pocock-skills`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>The&#160;goal&#160;is&#160;the&#160;entire&#160;spec&#160;implemented&#160;on&#160;a&#160;single&#160;**integration&#160;branch**,&#160;with&#160;every&#160;ticket&#160;resolved&#160;the&#160;way&#160;the&#160;issue&#160;tracker&#160;closes&#160;work.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>The&#160;tickets&#160;are&#160;not&#160;a&#160;list&#160;of&#160;steps.&#160;They&#160;are&#160;a&#160;**task&#160;graph**&#160;with&#160;blocking&#160;relationships&#160;between&#160;them.&#160;This&#160;means&#160;there&#160;is&#160;always&#160;a&#160;**frontier**&#160;of&#160;tickets&#160;which&#160;are&#160;ready&#160;to&#160;be&#160;grabbed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Delegate&#160;all&#160;hands-on&#160;work,&#160;including&#160;debugging,&#160;to&#160;subagents,&#160;each&#160;started&#160;with&#160;a&#160;fresh&#160;context&#160;window.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Communication&#160;to&#160;and&#160;from&#160;subagents&#160;should&#160;be&#160;sparse.&#160;Communicate&#160;primarily&#160;through&#160;**context&#160;pointers**:&#160;to&#160;the&#160;spec,&#160;tickets,&#160;research&#160;notes,&#160;and&#160;previous&#160;commits.&#160;Don&#x27;t&#160;duplicate&#160;information&#160;already&#160;available&#160;via&#160;pointers.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>**Implementer&#160;subagents**&#160;should&#160;be&#160;run&#160;in&#160;the&#160;background&#160;where&#160;possible&#160;for&#160;maximum&#160;concurrency.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>##&#160;Steps</code> | Starts the section “Steps”. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>1.&#160;Read&#160;the&#160;spec&#160;and&#160;tickets&#160;to&#160;understand&#160;the&#160;task&#160;graph.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>2.&#160;(optional)&#160;Use&#160;an&#160;**exploration&#160;subagent**&#160;to&#160;conduct&#160;any&#160;exploration&#160;required&#160;by&#160;the&#160;tickets&#160;-&#160;relevant&#160;codebase&#160;files&#160;or&#160;external&#160;documentation.&#160;Ensure&#160;the&#160;exploration&#160;subagent&#160;can&#160;save&#160;files&#160;-&#160;it&#160;should&#160;save&#160;its&#160;markdown&#160;notes&#160;in&#160;a&#160;directory&#160;outside&#160;the&#160;repo,&#160;accessible&#160;by&#160;all&#160;future&#160;subagents.&#160;This&#160;lets&#160;**implementer&#160;subagents**&#160;focus&#160;on&#160;implementation&#160;rather&#160;than&#160;exploration.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>3.&#160;Create&#160;the&#160;integration&#160;branch.&#160;If&#160;the&#160;issue&#160;tracker&#160;closes&#160;work&#160;through&#160;PRs,&#160;or&#160;the&#160;user&#160;asks&#160;for&#160;one,&#160;open&#160;a&#160;draft&#160;PR&#160;after&#160;the&#160;first&#160;merge&#160;in&#160;step&#160;5&#160;(a&#160;branch&#160;with&#160;no&#160;commits&#160;ahead&#160;of&#160;main&#160;can&#x27;t&#160;open&#160;one),&#160;marked&#160;as&#160;closing&#160;the&#160;spec&#160;and&#160;tickets.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>4.&#160;Use&#160;a&#160;fresh&#160;**implementer&#160;subagent**&#160;for&#160;each&#160;ticket,&#160;each&#160;in&#160;its&#160;own&#160;worktree&#160;on&#160;its&#160;own&#160;branch.&#160;Each&#160;implementer&#160;subagent:</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;-&#160;confirms&#160;its&#160;worktree&#160;is&#160;based&#160;on&#160;the&#160;integration&#160;branch&#160;before&#160;starting,&#160;and&#160;resets&#160;onto&#160;it&#160;if&#160;not;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;-&#160;calls&#160;the&#160;Skill&#160;tool&#160;with&#160;`tdd`&#160;to&#160;build&#160;the&#160;ticket;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;-&#160;merges&#160;the&#160;integration&#160;branch&#160;tip&#160;into&#160;its&#160;own&#160;branch&#160;before&#160;reporting&#160;done</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>5.&#160;Once&#160;an&#160;**implementer&#160;subagent**&#160;completes,&#160;merge&#160;its&#160;work&#160;to&#160;the&#160;integration&#160;branch&#160;with&#160;a&#160;**merger&#160;subagent**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>6.&#160;If&#160;this&#160;changes&#160;the&#160;**frontier**&#160;of&#160;available&#160;tickets,&#160;kick&#160;off&#160;more&#160;**implementer&#160;subagents**&#160;to&#160;work&#160;on&#160;the&#160;new&#160;tickets.&#160;This&#160;allows&#160;for&#160;maximum&#160;concurrency.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>7.&#160;Once&#160;all&#160;tickets&#160;are&#160;complete,&#160;call&#160;the&#160;Skill&#160;tool&#160;with&#160;`code-review`&#160;on&#160;the&#160;integration&#160;branch.&#160;Fix&#160;all&#160;issues&#160;raised&#160;by&#160;the&#160;code&#160;review&#160;in&#160;a&#160;single&#160;fresh&#160;**implementer&#160;subagent**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>8.&#160;If&#160;a&#160;draft&#160;PR&#160;exists,&#160;rewrite&#160;its&#160;body&#160;(keeping&#160;the&#160;closing&#160;references),&#160;comment&#160;the&#160;code&#160;review&#x27;s&#160;reports&#160;on&#160;it&#160;and&#160;mark&#160;it&#160;ready&#160;for&#160;review.&#160;Otherwise,&#160;resolve&#160;each&#160;ticket&#160;the&#160;way&#160;the&#160;issue&#160;tracker&#160;closes&#160;work,&#160;and&#160;report&#160;the&#160;integration&#160;branch.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>9.&#160;Clean&#160;up&#160;all&#160;**implementer&#160;subagent**&#160;worktrees.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
