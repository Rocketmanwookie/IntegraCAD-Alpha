# .agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md

[Original file](../../../../../../.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Issue tracker: GitLab. The companion lists its sections and direct file references.

Source SHA-256: `d488d0f902b46549c6ac6818f065c6f4de910a80dfa77aaf8a87c5e3ab43cb29`. Size: 3,992 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/setup-matt-pocock-skills/SKILL.md](SKILL.md.md) — literal reference on line 113.

## Document sections

- Issue tracker: GitLab
- Conventions
- Merge requests as a triage surface
- When a skill says "publish to the issue tracker"
- When a skill says "fetch the relevant ticket"
- Wayfinding operations

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Issue&#160;tracker:&#160;GitLab</code> | Starts the section “Issue tracker: GitLab”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Issues&#160;and&#160;specs&#160;for&#160;this&#160;repo&#160;live&#160;as&#160;GitLab&#160;issues.&#160;Use&#160;the&#160;[`glab`](https://gitlab.com/gitlab-org/cli)&#160;CLI&#160;for&#160;all&#160;operations.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Conventions</code> | Starts the section “Conventions”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;**Create&#160;an&#160;issue**:&#160;`glab&#160;issue&#160;create&#160;--title&#160;&quot;...&quot;&#160;--description&#160;&quot;...&quot;`.&#160;Use&#160;a&#160;heredoc&#160;for&#160;multi-line&#160;descriptions.&#160;Pass&#160;`--description&#160;-`&#160;to&#160;open&#160;an&#160;editor.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;**Read&#160;an&#160;issue**:&#160;`glab&#160;issue&#160;view&#160;&lt;number&gt;&#160;--comments`.&#160;Use&#160;`-F&#160;json`&#160;for&#160;machine-readable&#160;output.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>-&#160;**List&#160;issues**:&#160;`glab&#160;issue&#160;list&#160;-O&#160;json`&#160;with&#160;appropriate&#160;`--label`&#160;filters.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;**Comment&#160;on&#160;an&#160;issue**:&#160;`glab&#160;issue&#160;note&#160;&lt;number&gt;&#160;--message&#160;&quot;...&quot;`.&#160;GitLab&#160;calls&#160;comments&#160;&quot;notes&quot;.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;**Apply&#160;/&#160;remove&#160;labels**:&#160;`glab&#160;issue&#160;update&#160;&lt;number&gt;&#160;--label&#160;&quot;...&quot;`&#160;/&#160;`--unlabel&#160;&quot;...&quot;`.&#160;Multiple&#160;labels&#160;can&#160;be&#160;comma-separated&#160;or&#160;by&#160;repeating&#160;the&#160;flag.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;**Close**:&#160;`glab&#160;issue&#160;close&#160;&lt;number&gt;`.&#160;`glab&#160;issue&#160;close`&#160;does&#160;not&#160;accept&#160;a&#160;closing&#160;comment,&#160;so&#160;post&#160;the&#160;explanation&#160;first&#160;with&#160;`glab&#160;issue&#160;note&#160;&lt;number&gt;&#160;--message&#160;&quot;...&quot;`,&#160;then&#160;close.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>-&#160;**Merge&#160;requests**:&#160;GitLab&#160;calls&#160;PRs&#160;&quot;merge&#160;requests&quot;.&#160;Use&#160;`glab&#160;mr&#160;create`,&#160;`glab&#160;mr&#160;view`,&#160;`glab&#160;mr&#160;note`,&#160;etc.,&#160;the&#160;same&#160;shape&#160;as&#160;`gh&#160;pr&#160;...`&#160;with&#160;`mr`&#160;in&#160;place&#160;of&#160;`pr`&#160;and&#160;`note`/`--message`&#160;in&#160;place&#160;of&#160;`comment`/`--body`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Infer&#160;the&#160;repo&#160;from&#160;`git&#160;remote&#160;-v`;&#160;`glab`&#160;does&#160;this&#160;automatically&#160;when&#160;run&#160;inside&#160;a&#160;clone.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Merge&#160;requests&#160;as&#160;a&#160;triage&#160;surface</code> | Starts the section “Merge requests as a triage surface”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>**MRs&#160;as&#160;a&#160;request&#160;surface:&#160;no.**&#160;_(Set&#160;to&#160;`yes`&#160;if&#160;this&#160;repo&#160;treats&#160;external&#160;merge&#160;requests&#160;as&#160;feature&#160;requests;&#160;`/triage`&#160;reads&#160;this&#160;flag.)_</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>When&#160;set&#160;to&#160;`yes`,&#160;MRs&#160;run&#160;through&#160;the&#160;same&#160;labels&#160;and&#160;states&#160;as&#160;issues,&#160;using&#160;the&#160;`glab&#160;mr`&#160;equivalents:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>-&#160;**Read&#160;an&#160;MR**:&#160;`glab&#160;mr&#160;view&#160;&lt;number&gt;&#160;--comments`&#160;and&#160;`glab&#160;mr&#160;diff&#160;&lt;number&gt;`&#160;for&#160;the&#160;diff.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;**List&#160;external&#160;MRs&#160;for&#160;triage**:&#160;`glab&#160;mr&#160;list&#160;-O&#160;json`,&#160;then&#160;keep&#160;only&#160;MRs&#160;whose&#160;author&#160;is&#160;not&#160;a&#160;project&#160;member/owner&#160;(a&#160;contributor&#x27;s&#160;MR,&#160;not&#160;a&#160;maintainer&#x27;s&#160;in-flight&#160;work).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;**Comment&#160;/&#160;label&#160;/&#160;close**:&#160;`glab&#160;mr&#160;note`,&#160;`glab&#160;mr&#160;update&#160;--label`/`--unlabel`,&#160;`glab&#160;mr&#160;close`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>Unlike&#160;GitHub,&#160;GitLab&#160;numbers&#160;issues&#160;and&#160;MRs&#160;separately,&#160;so&#160;`#42`&#160;is&#160;unambiguous&#160;once&#160;you&#160;know&#160;which&#160;surface&#160;the&#160;maintainer&#160;means.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>##&#160;When&#160;a&#160;skill&#160;says&#160;&quot;publish&#160;to&#160;the&#160;issue&#160;tracker&quot;</code> | Starts the section “When a skill says &quot;publish to the issue tracker&quot;”. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>Create&#160;a&#160;GitLab&#160;issue.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>##&#160;When&#160;a&#160;skill&#160;says&#160;&quot;fetch&#160;the&#160;relevant&#160;ticket&quot;</code> | Starts the section “When a skill says &quot;fetch the relevant ticket&quot;”. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>Run&#160;`glab&#160;issue&#160;view&#160;&lt;number&gt;&#160;--comments`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>##&#160;Wayfinding&#160;operations</code> | Starts the section “Wayfinding operations”. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>Used&#160;by&#160;`/wayfinder`.&#160;The&#160;**map**&#160;is&#160;a&#160;single&#160;issue&#160;with&#160;**child**&#160;issues&#160;as&#160;tickets.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>-&#160;**Map**:&#160;a&#160;single&#160;issue&#160;labelled&#160;`wayfinder:map`,&#160;holding&#160;the&#160;Notes&#160;/&#160;Decisions-so-far&#160;/&#160;Fog&#160;body.&#160;`glab&#160;issue&#160;create&#160;--label&#160;wayfinder:map`.&#160;(On&#160;GitLab&#160;tiers&#160;with&#160;native&#160;epics,&#160;an&#160;epic&#160;may&#160;hold&#160;the&#160;map&#160;instead;&#160;a&#160;labelled&#160;issue&#160;works&#160;everywhere.)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;**Child&#160;ticket**:&#160;an&#160;issue&#160;carrying&#160;`Part&#160;of&#160;#&lt;map&gt;`&#160;at&#160;the&#160;top&#160;of&#160;its&#160;description,&#160;linked&#160;to&#160;the&#160;map&#160;(`glab&#160;issue&#160;create&#160;--linked-issues&#160;&lt;map&gt;&#160;--link-type&#160;relates_to`),&#160;and&#160;labels&#160;`wayfinder:&lt;type&gt;`&#160;(`research`/`prototype`/`grilling`/`task`).&#160;Once&#160;claimed,&#160;the&#160;ticket&#160;is&#160;assigned&#160;to&#160;the&#160;driving&#160;dev.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;**Blocking**:&#160;GitLab&#x27;s&#160;**native&#160;blocking&#160;link**,&#160;the&#160;canonical,&#160;UI-visible&#160;representation.&#160;Add&#160;it&#160;with&#160;the&#160;`/blocked_by&#160;#&lt;n&gt;`&#160;quick&#160;action,&#160;posted&#160;as&#160;a&#160;note&#160;(`glab&#160;issue&#160;note&#160;&lt;child&gt;&#160;--message&#160;&quot;/blocked_by&#160;#&lt;blocker&gt;&quot;`).&#160;Native&#160;blocking&#160;links&#160;are&#160;a&#160;Premium/Ultimate&#160;feature;&#160;on&#160;the&#160;free&#160;tier&#160;(or&#160;where&#160;unavailable)&#160;fall&#160;back&#160;to&#160;a&#160;`Blocked&#160;by:&#160;#&lt;n&gt;,&#160;#&lt;n&gt;`&#160;line&#160;at&#160;the&#160;top&#160;of&#160;the&#160;description.&#160;A&#160;ticket&#160;is&#160;unblocked&#160;when&#160;every&#160;blocker&#160;is&#160;closed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;**Frontier&#160;query**:&#160;list&#160;the&#160;map&#x27;s&#160;children&#160;with&#160;`glab&#160;api&#160;projects/:id/issues/&lt;map&gt;/links`,&#160;keeping&#160;open&#160;issues&#160;that&#160;carry&#160;a&#160;`wayfinder:&lt;type&gt;`&#160;label;&#160;drop&#160;any&#160;with&#160;an&#160;open&#160;blocker:&#160;a&#160;native&#160;`blocked_by`&#160;link&#160;to&#160;an&#160;open&#160;issue&#160;(`glab&#160;api&#160;projects/:id/issues/&lt;child-iid&gt;/links`),&#160;or&#160;an&#160;open&#160;issue&#160;in&#160;the&#160;`Blocked&#160;by`&#160;line,&#160;or&#160;an&#160;assignee;&#160;first&#160;in&#160;map&#160;order&#160;wins.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;**Claim**:&#160;`glab&#160;issue&#160;update&#160;&lt;n&gt;&#160;--assignee&#160;@me`,&#160;the&#160;session&#x27;s&#160;first&#160;write.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>-&#160;**Resolve**:&#160;`glab&#160;issue&#160;note&#160;&lt;n&gt;&#160;--message&#160;&quot;&lt;answer&gt;&quot;`,&#160;then&#160;`glab&#160;issue&#160;close&#160;&lt;n&gt;`,&#160;then&#160;add&#160;a&#160;context&#160;pointer&#160;(gist&#160;+&#160;link)&#160;under&#160;the&#160;map&#x27;s&#160;`##&#160;Decisions&#160;so&#160;far`&#160;heading.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
