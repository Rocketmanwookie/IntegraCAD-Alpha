# docs/agents/issue-tracker.md

[Original file](../../../../agents/issue-tracker.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Agent workflow instructions: Issue tracker: GitHub. The companion lists its sections and direct file references.

Source SHA-256: `3b6232e6a69ea936996fc1addb305228de2e0cbb50d61e61f8bbc07d7dbc4e7a`. Size: 4,889 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](../../.agents/skills/setup-matt-pocock-skills/SKILL.md.md) — literal reference on line 49.
- [AGENTS.md](../../AGENTS.md.md) — literal reference on line 16.
- [CLAUDE.md](../../CLAUDE.md.md) — literal reference on line 16.
- [docs/plans/README.md](../plans/README.md.md) — literal reference on line 8.

## Document sections

- Issue tracker: GitHub
- Conventions
- Pull requests as a request surface
- Skill routing
- Wayfinding operations

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Issue&#160;tracker:&#160;GitHub</code> | Starts the section “Issue tracker: GitHub”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Issues&#160;and&#160;specs&#160;for&#160;IntegraCAD&#160;Alpha&#160;live&#160;in&#160;GitHub&#160;Issues.&#160;Use&#160;the&#160;`gh`&#160;CLI&#160;for&#160;tracker&#160;operations&#160;from&#160;this&#160;repository.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Conventions</code> | Starts the section “Conventions”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;Create:&#160;`gh&#160;issue&#160;create&#160;--title&#160;&quot;...&quot;&#160;--body&#160;&quot;...&quot;`.&#160;Use&#160;a&#160;heredoc&#160;for&#160;multi-line&#160;bodies.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;Read:&#160;`gh&#160;issue&#160;view&#160;&lt;number&gt;&#160;--json&#160;number,title,body,labels,comments`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>-&#160;List:&#160;`gh&#160;issue&#160;list&#160;--state&#160;open&#160;--json&#160;number,title,body,labels,comments&#160;--jq&#160;&#x27;[.[]&#160;&#124;&#160;{number,&#160;title,&#160;body,&#160;labels:&#160;[.labels[].name],&#160;comments:&#160;[.comments[].body]}]&#x27;`,&#160;with&#160;the&#160;needed&#160;`--label`&#160;and&#160;`--state`&#160;filters.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;Sub-issues:&#160;`gh&#160;issue&#160;create&#160;--parent&#160;&lt;parent&gt;&#160;...`&#160;or&#160;`gh&#160;issue&#160;edit&#160;&lt;parent&gt;&#160;--add-sub-issue&#160;&lt;child&gt;`&#160;(`gh`&#160;2.94+).&#160;Older&#160;`gh`:&#160;`gh&#160;api&#160;--method&#160;POST&#160;repos/&lt;owner&gt;/&lt;repo&gt;/issues/&lt;parent&gt;/sub_issues&#160;-F&#160;sub_issue_id=&lt;child-db-id&gt;`&#160;(database&#160;ID,&#160;as&#160;in&#160;Blocking&#160;below).&#160;Without&#160;sub-issues,&#160;put&#160;`Part&#160;of&#160;#&lt;parent&gt;`&#160;at&#160;the&#160;top&#160;of&#160;the&#160;child&#160;body.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;Blocking:&#160;use&#160;GitHub&#x27;s&#160;native&#160;issue&#160;dependencies&#160;(the&#160;canonical,&#160;UI-visible&#160;representation)&#160;with&#160;`gh&#160;issue&#160;create&#160;--blocked-by&#160;&lt;n&gt;,&lt;n&gt;&#160;...`&#160;or&#160;`gh&#160;issue&#160;edit&#160;&lt;child&gt;&#160;--add-blocked-by&#160;&lt;blocker&gt;`&#160;(`gh`&#160;2.94+).&#160;Older&#160;`gh`:&#160;`gh&#160;api&#160;--method&#160;POST&#160;repos/&lt;owner&gt;/&lt;repo&gt;/issues/&lt;child&gt;/dependencies/blocked_by&#160;-F&#160;issue_id=&lt;blocker-db-id&gt;`,&#160;where&#160;`&lt;blocker-db-id&gt;`&#160;is&#160;the&#160;numeric&#160;database&#160;ID&#160;from&#160;`gh&#160;api&#160;repos/&lt;owner&gt;/&lt;repo&gt;/issues/&lt;n&gt;&#160;--jq&#160;.id`&#160;(not&#160;the&#160;`#number`&#160;or&#160;`node_id`).&#160;If&#160;dependencies&#160;are&#160;unavailable,&#160;put&#160;`Blocked&#160;by:&#160;#&lt;n&gt;,&#160;#&lt;n&gt;`&#160;at&#160;the&#160;top&#160;of&#160;the&#160;child&#160;body.&#160;A&#160;ticket&#160;is&#160;unblocked&#160;when&#160;every&#160;blocker&#160;is&#160;closed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;Count&#160;open&#160;blockers:&#160;`gh&#160;api&#160;repos/&lt;owner&gt;/&lt;repo&gt;/issues/&lt;n&gt;&#160;--jq&#160;.issue_dependencies_summary.blocked_by`&#160;(0&#160;means&#160;startable).&#160;`gh&#160;issue&#160;view&#160;&lt;n&gt;&#160;--json&#160;blockedBy`&#160;also&#160;lists&#160;closed&#160;blockers,&#160;so&#160;filter&#160;it:&#160;`--jq&#160;&#x27;[.blockedBy.nodes[]&#160;&#124;&#160;select(.state&#160;==&#160;&quot;OPEN&quot;)]&#160;&#124;&#160;length&#x27;`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>-&#160;Comment:&#160;`gh&#160;issue&#160;comment&#160;&lt;number&gt;&#160;--body&#160;&quot;...&quot;`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;Apply/remove&#160;labels:&#160;`gh&#160;issue&#160;edit&#160;&lt;number&gt;&#160;--add-label&#160;&quot;...&quot;`&#160;/&#160;`--remove-label&#160;&quot;...&quot;`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code>-&#160;Close:&#160;explain&#160;with&#160;`gh&#160;issue&#160;comment&#160;&lt;number&gt;&#160;--body&#160;&quot;...&quot;`,&#160;then&#160;run&#160;`gh&#160;issue&#160;close&#160;&lt;number&gt;`.&#160;On&#160;an&#160;already-closed&#160;issue,&#160;`gh&#160;issue&#160;close&#160;--comment`&#160;drops&#160;the&#160;comment&#160;and&#160;still&#160;exits&#160;0.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Infer&#160;the&#160;repository&#160;from&#160;`git&#160;remote&#160;-v`;&#160;`gh`&#160;detects&#160;it&#160;from&#160;this&#160;clone.&#160;Create&#160;issues&#160;only&#160;in&#160;`Rocketmanwookie/IntegraCAD-Alpha`,&#160;not&#160;in&#160;`mattpocock/skills`.&#160;Before&#160;the&#160;first&#160;issue&#160;creation&#160;in&#160;a&#160;session,&#160;verify&#160;the&#160;target&#160;with&#160;`gh&#160;repo&#160;view&#160;--json&#160;nameWithOwner`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;Pull&#160;requests&#160;as&#160;a&#160;request&#160;surface</code> | Starts the section “Pull requests as a request surface”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>**PRs&#160;as&#160;a&#160;request&#160;surface:&#160;no.**&#160;External&#160;pull&#160;requests&#160;are&#160;not&#160;part&#160;of&#160;the&#160;triage&#160;queue.&#160;If&#160;that&#160;policy&#160;changes,&#160;set&#160;this&#160;to&#160;`yes`;&#160;`/triage`&#160;reads&#160;this&#160;flag&#160;and&#160;then&#160;runs&#160;PRs&#160;through&#160;the&#160;same&#160;labels&#160;and&#160;states&#160;as&#160;issues:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>-&#160;Read&#160;a&#160;PR:&#160;`gh&#160;pr&#160;view&#160;&lt;number&gt;`,&#160;then&#160;`gh&#160;pr&#160;view&#160;&lt;number&gt;&#160;--comments`&#160;(off&#160;a&#160;TTY,&#160;`--comments`&#160;prints&#160;only&#160;the&#160;comments,&#160;not&#160;the&#160;body),&#160;and&#160;`gh&#160;pr&#160;diff&#160;&lt;number&gt;`&#160;for&#160;the&#160;diff.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;List&#160;external&#160;PRs&#160;for&#160;triage:&#160;`gh&#160;api&#160;--paginate&#160;&#x27;repos/{owner}/{repo}/pulls?state=open&#x27;&#160;--jq&#160;&#x27;.[]&#160;&#124;&#160;select(.author_association&#160;&#124;&#160;IN(&quot;OWNER&quot;,&quot;MEMBER&quot;,&quot;COLLABORATOR&quot;)&#160;&#124;&#160;not)&#160;&#124;&#160;{number,&#160;title,&#160;author:&#160;.user.login,&#160;author_association,&#160;labels:&#160;[.labels[].name]}&#x27;`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;Comment&#160;/&#160;label&#160;/&#160;close:&#160;`gh&#160;pr&#160;comment`,&#160;`gh&#160;pr&#160;edit&#160;--add-label`/`--remove-label`,&#160;`gh&#160;pr&#160;close`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>GitHub&#160;shares&#160;one&#160;number&#160;space&#160;across&#160;issues&#160;and&#160;PRs,&#160;so&#160;a&#160;bare&#160;`#42`&#160;may&#160;be&#160;either:&#160;resolve&#160;with&#160;`gh&#160;pr&#160;view&#160;42`&#160;and&#160;fall&#160;back&#160;to&#160;`gh&#160;issue&#160;view&#160;42`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>##&#160;Skill&#160;routing</code> | Starts the section “Skill routing”. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>-&#160;When&#160;a&#160;skill&#160;says&#160;to&#160;publish&#160;to&#160;the&#160;issue&#160;tracker,&#160;create&#160;a&#160;GitHub&#160;issue&#160;in&#160;this&#160;repository.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>-&#160;When&#160;a&#160;skill&#160;says&#160;to&#160;fetch&#160;a&#160;ticket,&#160;read&#160;the&#160;issue&#160;with&#160;`gh&#160;issue&#160;view`&#160;and&#160;include&#160;its&#160;comments.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>##&#160;Wayfinding&#160;operations</code> | Starts the section “Wayfinding operations”. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>Used&#160;by&#160;`/wayfinder`.&#160;The&#160;map&#160;is&#160;a&#160;single&#160;issue&#160;with&#160;child&#160;issues&#160;as&#160;tickets.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>-&#160;Map:&#160;one&#160;issue&#160;labelled&#160;`wayfinder:map`,&#160;holding&#160;the&#160;Notes&#160;/&#160;Decisions-so-far&#160;/&#160;Fog&#160;body.&#160;`gh&#160;issue&#160;create&#160;--label&#160;wayfinder:map`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>-&#160;Child&#160;ticket:&#160;an&#160;issue&#160;linked&#160;to&#160;the&#160;map&#160;as&#160;a&#160;sub-issue&#160;(see&#160;Sub-issues).&#160;If&#160;sub-issues&#160;are&#160;unavailable,&#160;use&#160;a&#160;task&#160;list&#160;in&#160;the&#160;map&#160;body&#160;and&#160;`Part&#160;of&#160;#&lt;map&gt;`&#160;at&#160;the&#160;top&#160;of&#160;each&#160;child.&#160;Labels:&#160;`wayfinder:&lt;type&gt;`&#160;(`research`,&#160;`prototype`,&#160;`grilling`,&#160;`task`).&#160;Once&#160;claimed,&#160;the&#160;ticket&#160;is&#160;assigned&#160;to&#160;the&#160;driving&#160;developer.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code>-&#160;Blocking:&#160;see&#160;Blocking&#160;under&#160;Conventions.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code>-&#160;Frontier&#160;query:&#160;list&#160;the&#160;map&#x27;s&#160;open&#160;sub-issues&#160;with&#160;no&#160;assignee&#160;and&#160;no&#160;open&#160;blocker,&#160;in&#160;map&#160;order;&#160;the&#160;first&#160;wins.&#160;`gh&#160;api&#160;--paginate&#160;repos/{owner}/{repo}/issues/&lt;map&gt;/sub_issues&#160;--jq&#160;&#x27;.[]&#160;&#124;&#160;select(.state&#160;==&#160;&quot;open&quot;&#160;and&#160;(.assignees&#160;&#124;&#160;length)&#160;==&#160;0&#160;and&#160;.issue_dependencies_summary.blocked_by&#160;==&#160;0)&#160;&#124;&#160;&quot;#\(.number)&#160;\(.title)&quot;&#x27;`.&#160;Without&#160;sub-issues,&#160;read&#160;the&#160;children&#160;from&#160;the&#160;map&#x27;s&#160;task&#160;list&#160;and&#160;drop&#160;any&#160;with&#160;an&#160;assignee&#160;or&#160;an&#160;open&#160;issue&#160;in&#160;its&#160;`Blocked&#160;by`&#160;line.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;Claim:&#160;`gh&#160;issue&#160;edit&#160;&lt;n&gt;&#160;--add-assignee&#160;@me`,&#160;the&#160;session&#x27;s&#160;first&#160;write.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;Resolve:&#160;comment&#160;with&#160;the&#160;result&#160;(`gh&#160;issue&#160;comment&#160;&lt;n&gt;&#160;--body&#160;&quot;&lt;answer&gt;&quot;`),&#160;close&#160;the&#160;issue,&#160;then&#160;append&#160;a&#160;context&#160;pointer&#160;(gist&#160;+&#160;link)&#160;to&#160;the&#160;map&#x27;s&#160;Decisions-so-far.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
