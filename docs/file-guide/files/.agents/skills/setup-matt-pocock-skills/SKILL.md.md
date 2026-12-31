# .agents/skills/setup-matt-pocock-skills/SKILL.md

[Original file](../../../../../../.agents/skills/setup-matt-pocock-skills/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Setup Matt Pocock's Skills. The companion lists its sections and direct file references.

Source SHA-256: `f127d9014f637ee69c6544477c81835fa675da82490e06aff6d3e6028092cacd`. Size: 7,535 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/setup-matt-pocock-skills/domain.md](domain.md.md) — literal reference on line 116.
- [.agents/skills/setup-matt-pocock-skills/issue-tracker-github.md](issue-tracker-github.md.md) — literal reference on line 112.
- [.agents/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md](issue-tracker-gitlab.md.md) — literal reference on line 113.
- [.agents/skills/setup-matt-pocock-skills/issue-tracker-local.md](issue-tracker-local.md.md) — literal reference on line 114.
- [.agents/skills/setup-matt-pocock-skills/triage-labels.md](triage-labels.md.md) — literal reference on line 115.
- [AGENTS.md](../../../AGENTS.md.md) — literal reference on line 24.
- [CLAUDE.md](../../../CLAUDE.md.md) — literal reference on line 24.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 13.
- [docs/agents/domain.md](../../../docs/agents/domain.md.md) — literal reference on line 25.
- [docs/agents/issue-tracker.md](../../../docs/agents/issue-tracker.md.md) — literal reference on line 49.
- [docs/agents/triage-labels.md](../../../docs/agents/triage-labels.md.md) — literal reference on line 70.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Setup Matt Pocock's Skills
- Process
- 1. Explore
- 2. Present findings and ask
- 3. Confirm and edit
- 4. Write
- Agent skills
- Issue tracker
- Triage labels
- Domain docs
- 5. Done

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;setup-matt-pocock-skills</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;&quot;Configure&#160;this&#160;repo&#160;for&#160;the&#160;engineering&#160;skills:&#160;set&#160;up&#160;its&#160;issue&#160;tracker,&#160;triage&#160;label&#160;vocabulary,&#160;and&#160;domain&#160;doc&#160;layout.&#160;Run&#160;once&#160;before&#160;first&#160;use&#160;of&#160;the&#160;other&#160;engineering&#160;skills.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>disable-model-invocation:&#160;true</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>#&#160;Setup&#160;Matt&#160;Pocock&#x27;s&#160;Skills</code> | Starts the section “Setup Matt Pocock&#x27;s Skills”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>Scaffold&#160;the&#160;per-repo&#160;configuration&#160;that&#160;the&#160;engineering&#160;skills&#160;assume:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>-&#160;**Issue&#160;tracker**:&#160;where&#160;issues&#160;live&#160;(GitHub&#160;by&#160;default;&#160;local&#160;markdown&#160;is&#160;also&#160;supported&#160;out&#160;of&#160;the&#160;box)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;**Triage&#160;labels**:&#160;the&#160;strings&#160;used&#160;for&#160;the&#160;five&#160;canonical&#160;triage&#160;roles</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>-&#160;**Domain&#160;docs**:&#160;where&#160;`GLOSSARY.md`&#160;and&#160;ADRs&#160;live,&#160;and&#160;the&#160;consumer&#160;rules&#160;for&#160;reading&#160;them</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>This&#160;is&#160;a&#160;prompt-driven&#160;skill,&#160;not&#160;a&#160;deterministic&#160;script.&#160;Explore,&#160;present&#160;what&#160;you&#160;found,&#160;confirm&#160;with&#160;the&#160;user,&#160;then&#160;write.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>###&#160;1.&#160;Explore</code> | Starts the section “1. Explore”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>Look&#160;at&#160;the&#160;current&#160;repo&#160;to&#160;understand&#160;its&#160;starting&#160;state.&#160;Read&#160;whatever&#160;exists;&#160;don&#x27;t&#160;assume:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>-&#160;`git&#160;remote&#160;-v`&#160;and&#160;`.git/config`:&#160;is&#160;this&#160;a&#160;GitHub&#160;repo?&#160;Which&#160;one?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;`AGENTS.md`&#160;and&#160;`CLAUDE.md`&#160;at&#160;the&#160;repo&#160;root:&#160;does&#160;either&#160;exist?&#160;Is&#160;there&#160;already&#160;an&#160;`##&#160;Agent&#160;skills`&#160;section&#160;in&#160;either?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;`GLOSSARY.md`&#160;and&#160;`GLOSSARY-MAP.md`&#160;at&#160;the&#160;repo&#160;root,&#160;and&#160;the&#160;legacy&#160;`CONTEXT.md`&#160;/&#160;`CONTEXT-MAP.md`.&#160;If&#160;a&#160;legacy&#160;file&#160;exists&#160;and&#160;is&#160;a&#160;glossary&#160;of&#160;domain&#160;terms&#160;(not,&#160;say,&#160;the&#160;agent&#160;context&#160;file&#160;`CLAUDE.md`&#160;links&#160;to),&#160;offer&#160;to&#160;`git&#160;mv`&#160;it&#160;to&#160;its&#160;`GLOSSARY`&#160;name&#160;and&#160;rewrite&#160;those&#160;names&#160;in&#160;`docs/agents/domain.md`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;`docs/adr/`&#160;and&#160;any&#160;`src/*/docs/adr/`&#160;directories</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>-&#160;`docs/agents/`:&#160;does&#160;this&#160;skill&#x27;s&#160;prior&#160;output&#160;already&#160;exist?</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;`.scratch/`:&#160;a&#160;sign&#160;that&#160;a&#160;local-markdown&#160;issue&#160;tracker&#160;convention&#160;is&#160;already&#160;in&#160;use</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;Is&#160;the&#160;`triage`&#160;skill&#160;installed?&#160;(a&#160;`triage`&#160;skill&#160;folder&#160;alongside&#160;this&#160;one,&#160;or&#160;`triage`&#160;in&#160;your&#160;available&#160;skills.)&#160;This&#160;decides&#160;whether&#160;Section&#160;B&#160;runs&#160;at&#160;all.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;[Bounded&#160;contexts](https://martinfowler.com/bliki/BoundedContext.html),&#160;in&#160;the&#160;DDD&#160;sense.&#160;Almost&#160;every&#160;repo&#160;has&#160;just&#160;one.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>###&#160;2.&#160;Present&#160;findings&#160;and&#160;ask</code> | Starts the section “2. Present findings and ask”. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>Summarise&#160;what&#x27;s&#160;present&#160;and&#160;what&#x27;s&#160;missing.&#160;Then&#160;take&#160;the&#160;sections&#160;in&#160;order.&#160;One&#160;section,&#160;one&#160;answer,&#160;then&#160;the&#160;next.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>Lead&#160;each&#160;section&#160;with&#160;the&#160;recommended&#160;answer&#160;so&#160;the&#160;user&#160;can&#160;accept&#160;it&#160;in&#160;a&#160;word.&#160;Give&#160;a&#160;one-line&#160;explainer&#160;only&#160;when&#160;the&#160;choice&#160;genuinely&#160;branches;&#160;skip&#160;the&#160;section&#160;entirely&#160;when&#160;exploration&#160;already&#160;settled&#160;it&#160;(Section&#160;B&#160;when&#160;`triage`&#160;isn&#x27;t&#160;installed,&#160;Section&#160;C&#160;when&#160;there&#x27;s&#160;only&#160;one&#160;bounded&#160;context).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>**Section&#160;A:&#160;Issue&#160;tracker.**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>&gt;&#160;Explainer:&#160;The&#160;&quot;issue&#160;tracker&quot;&#160;is&#160;where&#160;issues&#160;live&#160;for&#160;this&#160;repo.&#160;Skills&#160;like&#160;`to-tickets`,&#160;`triage`,&#160;and&#160;`to-spec`&#160;read&#160;from&#160;and&#160;write&#160;to&#160;it.&#160;They&#160;need&#160;to&#160;know&#160;whether&#160;to&#160;call&#160;`gh&#160;issue&#160;create`,&#160;write&#160;a&#160;markdown&#160;file&#160;under&#160;`.scratch/`,&#160;or&#160;follow&#160;some&#160;other&#160;workflow&#160;you&#160;describe.&#160;Pick&#160;the&#160;place&#160;you&#160;actually&#160;track&#160;work&#160;for&#160;this&#160;repo.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>Default&#160;posture:&#160;these&#160;skills&#160;were&#160;designed&#160;for&#160;GitHub.&#160;If&#160;a&#160;`git&#160;remote`&#160;points&#160;at&#160;GitHub,&#160;propose&#160;that.&#160;If&#160;a&#160;`git&#160;remote`&#160;points&#160;at&#160;GitLab&#160;(`gitlab.com`&#160;or&#160;a&#160;self-hosted&#160;host),&#160;propose&#160;GitLab.&#160;Otherwise&#160;(or&#160;if&#160;the&#160;user&#160;prefers),&#160;offer:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>-&#160;**GitHub**:&#160;issues&#160;live&#160;in&#160;the&#160;repo&#x27;s&#160;GitHub&#160;Issues&#160;(uses&#160;the&#160;`gh`&#160;CLI)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;**GitLab**:&#160;issues&#160;live&#160;in&#160;the&#160;repo&#x27;s&#160;GitLab&#160;Issues&#160;(uses&#160;the&#160;[`glab`](https://gitlab.com/gitlab-org/cli)&#160;CLI)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>-&#160;**Local&#160;markdown**:&#160;issues&#160;live&#160;as&#160;files&#160;under&#160;`.scratch/&lt;feature&gt;/`&#160;in&#160;this&#160;repo&#160;(good&#160;for&#160;solo&#160;projects&#160;or&#160;repos&#160;without&#160;a&#160;remote)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code>-&#160;**Other**&#160;(Jira,&#160;Linear,&#160;etc.):&#160;ask&#160;the&#160;user&#160;to&#160;describe&#160;the&#160;workflow&#160;in&#160;one&#160;paragraph;&#160;the&#160;skill&#160;will&#160;record&#160;it&#160;as&#160;freeform&#160;prose</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>Record&#160;the&#160;choice&#160;in&#160;`docs/agents/issue-tracker.md`.&#160;The&#160;GitHub&#160;and&#160;GitLab&#160;templates&#160;carry&#160;a&#160;&quot;PRs&#160;as&#160;a&#160;request&#160;surface&quot;&#160;flag,&#160;defaulted&#160;**off**.&#160;Leave&#160;it&#160;off:&#160;a&#160;user&#160;who&#160;wants&#160;external&#160;PRs&#160;in&#160;the&#160;triage&#160;queue&#160;can&#160;flip&#160;the&#160;flag&#160;in&#160;the&#160;file&#160;later.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>A&#160;GitHub&#160;or&#160;GitLab&#160;tracker&#160;needs&#160;a&#160;reachable&#160;repo.&#160;When&#160;the&#160;user&#160;picks&#160;one&#160;and&#160;no&#160;`git&#160;remote`&#160;points&#160;at&#160;that&#160;host,&#160;get&#160;the&#160;repo&#160;URL&#160;from&#160;them&#160;and&#160;wire&#160;it&#160;up&#160;(`git&#160;init`&#160;if&#160;needed,&#160;`git&#160;remote&#160;add&#160;origin&#160;&lt;url&gt;`)&#160;before&#160;going&#160;further.&#160;Done&#160;when&#160;`gh&#160;repo&#160;view`&#160;/&#160;`glab&#160;repo&#160;view`&#160;prints&#160;the&#160;project&#160;from&#160;inside&#160;this&#160;directory;&#160;if&#160;it&#160;can&#x27;t,&#160;stop&#160;and&#160;tell&#160;the&#160;user&#160;what&#x27;s&#160;missing.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L53"></a>53 | <code>**Section&#160;B:&#160;Triage&#160;label&#160;vocabulary.**&#160;Skip&#160;this&#160;section&#160;entirely&#160;if&#160;the&#160;`triage`&#160;skill&#160;isn&#x27;t&#160;installed&#160;(exploration&#160;told&#160;you),&#160;since&#160;an&#160;uninstalled&#160;skill&#160;needs&#160;no&#160;labels.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>If&#160;it&#160;is&#160;installed,&#160;ask&#160;exactly&#160;one&#160;question:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L57"></a>57 | <code>&gt;&#160;Do&#160;you&#160;want&#160;to&#160;keep&#160;the&#160;default&#160;triage&#160;labels?&#160;(recommended:&#160;**yes**)</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L58"></a>58 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L59"></a>59 | <code>The&#160;defaults&#160;are&#160;the&#160;five&#160;canonical&#160;roles,&#160;each&#160;label&#160;string&#160;equal&#160;to&#160;its&#160;name:&#160;`needs-triage`,&#160;`needs-info`,&#160;`ready-for-agent`,&#160;`ready-for-human`,&#160;`wontfix`.&#160;On&#160;**yes**,&#160;write&#160;them&#160;as-is.&#160;Only&#160;if&#160;the&#160;user&#160;says&#160;no,&#160;usually&#160;because&#160;their&#160;tracker&#160;already&#160;uses&#160;other&#160;names&#160;(e.g.&#160;`bug:triage`&#160;for&#160;`needs-triage`),&#160;collect&#160;the&#160;overrides&#160;so&#160;`triage`&#160;applies&#160;existing&#160;labels&#160;instead&#160;of&#160;creating&#160;duplicates.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L60"></a>60 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L61"></a>61 | <code>**Section&#160;C:&#160;Domain&#160;docs.**&#160;Default&#160;to&#160;**single-context**&#160;(one&#160;`GLOSSARY.md`&#160;+&#160;`docs/adr/`&#160;at&#160;the&#160;repo&#160;root).&#160;This&#160;fits&#160;almost&#160;every&#160;repo;&#160;write&#160;it&#160;without&#160;asking.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L62"></a>62 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L63"></a>63 | <code>Offer&#160;**multi-context**&#160;(a&#160;root&#160;`GLOSSARY-MAP.md`&#160;pointing&#160;to&#160;per-context&#160;`GLOSSARY.md`&#160;files)&#160;only&#160;when&#160;exploration&#160;found&#160;several&#160;bounded&#160;contexts.&#160;Then&#160;confirm&#160;which&#160;layout&#160;they&#160;want.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L64"></a>64 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L65"></a>65 | <code>###&#160;3.&#160;Confirm&#160;and&#160;edit</code> | Starts the section “3. Confirm and edit”. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>Show&#160;the&#160;user&#160;a&#160;draft&#160;of:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>-&#160;The&#160;`##&#160;Agent&#160;skills`&#160;block&#160;to&#160;add&#160;to&#160;whichever&#160;of&#160;`CLAUDE.md`&#160;/&#160;`AGENTS.md`&#160;is&#160;being&#160;edited&#160;(see&#160;step&#160;4&#160;for&#160;selection&#160;rules)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L70"></a>70 | <code>-&#160;The&#160;contents&#160;of&#160;`docs/agents/issue-tracker.md`,&#160;`docs/agents/domain.md`,&#160;and&#160;`docs/agents/triage-labels.md`&#160;(the&#160;last&#160;only&#160;when&#160;`triage`&#160;is&#160;installed)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>Let&#160;them&#160;edit&#160;before&#160;writing.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>###&#160;4.&#160;Write</code> | Starts the section “4. Write”. |
| <a id="L75"></a>75 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L76"></a>76 | <code>**Pick&#160;the&#160;file&#160;to&#160;edit:**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>-&#160;If&#160;`CLAUDE.md`&#160;exists,&#160;edit&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L79"></a>79 | <code>-&#160;Else&#160;if&#160;`AGENTS.md`&#160;exists,&#160;edit&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L80"></a>80 | <code>-&#160;If&#160;neither&#160;exists,&#160;ask&#160;the&#160;user&#160;which&#160;one&#160;to&#160;create;&#160;don&#x27;t&#160;pick&#160;for&#160;them.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L81"></a>81 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L82"></a>82 | <code>Never&#160;create&#160;`AGENTS.md`&#160;when&#160;`CLAUDE.md`&#160;already&#160;exists&#160;(or&#160;vice&#160;versa);&#160;always&#160;edit&#160;the&#160;one&#160;that&#x27;s&#160;already&#160;there.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>If&#160;an&#160;`##&#160;Agent&#160;skills`&#160;block&#160;already&#160;exists&#160;in&#160;the&#160;chosen&#160;file,&#160;update&#160;its&#160;contents&#160;in-place&#160;rather&#160;than&#160;appending&#160;a&#160;duplicate.&#160;Don&#x27;t&#160;overwrite&#160;user&#160;edits&#160;to&#160;the&#160;surrounding&#160;sections.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>The&#160;block:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>```markdown</code> | Opens a literal example/code block. |
| <a id="L89"></a>89 | <code>##&#160;Agent&#160;skills</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L90"></a>90 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L91"></a>91 | <code>###&#160;Issue&#160;tracker</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L92"></a>92 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L93"></a>93 | <code>[one-line&#160;summary&#160;of&#160;where&#160;issues&#160;are&#160;tracked].&#160;See&#160;`docs/agents/issue-tracker.md`.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L94"></a>94 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L95"></a>95 | <code>###&#160;Triage&#160;labels</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L96"></a>96 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L97"></a>97 | <code>[one-line&#160;summary&#160;of&#160;the&#160;label&#160;vocabulary].&#160;See&#160;`docs/agents/triage-labels.md`.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>###&#160;Domain&#160;docs</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L100"></a>100 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L101"></a>101 | <code>[one-line&#160;summary&#160;of&#160;layout:&#160;&quot;single-context&quot;&#160;or&#160;&quot;multi-context&quot;].&#160;See&#160;`docs/agents/domain.md`.</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L102"></a>102 | <code>```</code> | Closes the literal example/code block. |
| <a id="L103"></a>103 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L104"></a>104 | <code>On&#160;GitLab,&#160;end&#160;the&#160;`###&#160;Issue&#160;tracker`&#160;summary&#160;with:&#160;&quot;Write&#160;merge&#160;request&#160;(MR)&#160;descriptions&#160;with&#160;the&#160;`pr`&#160;skill.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L105"></a>105 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L106"></a>106 | <code>Include&#160;the&#160;`###&#160;Triage&#160;labels`&#160;sub-block,&#160;and&#160;write&#160;`docs/agents/triage-labels.md`,&#160;only&#160;when&#160;`triage`&#160;is&#160;installed&#160;and&#160;Section&#160;B&#160;ran.&#160;When&#160;it&#160;isn&#x27;t,&#160;both&#160;are&#160;omitted.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L107"></a>107 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L108"></a>108 | <code>When&#160;Section&#160;B&#160;ran&#160;on&#160;GitHub&#160;or&#160;GitLab,&#160;create&#160;each&#160;configured&#160;label&#160;the&#160;tracker&#160;lacks&#160;(`gh&#160;label&#160;create`&#160;/&#160;`glab&#160;label&#160;create`).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L109"></a>109 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L110"></a>110 | <code>Then&#160;write&#160;the&#160;docs&#160;files&#160;using&#160;the&#160;seed&#160;templates&#160;in&#160;this&#160;skill&#160;folder&#160;as&#160;a&#160;starting&#160;point:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L111"></a>111 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L112"></a>112 | <code>-&#160;[issue-tracker-github.md](./issue-tracker-github.md):&#160;GitHub&#160;issue&#160;tracker</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L113"></a>113 | <code>-&#160;[issue-tracker-gitlab.md](./issue-tracker-gitlab.md):&#160;GitLab&#160;issue&#160;tracker</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L114"></a>114 | <code>-&#160;[issue-tracker-local.md](./issue-tracker-local.md):&#160;local-markdown&#160;issue&#160;tracker</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L115"></a>115 | <code>-&#160;[triage-labels.md](./triage-labels.md):&#160;label&#160;mapping&#160;(only&#160;if&#160;`triage`&#160;is&#160;installed)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L116"></a>116 | <code>-&#160;[domain.md](./domain.md):&#160;domain&#160;doc&#160;consumer&#160;rules&#160;+&#160;layout</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L117"></a>117 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L118"></a>118 | <code>For&#160;&quot;other&quot;&#160;issue&#160;trackers,&#160;write&#160;`docs/agents/issue-tracker.md`&#160;from&#160;scratch&#160;using&#160;the&#160;user&#x27;s&#160;description.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L119"></a>119 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L120"></a>120 | <code>###&#160;5.&#160;Done</code> | Starts the section “5. Done”. |
| <a id="L121"></a>121 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L122"></a>122 | <code>Tell&#160;the&#160;user&#160;the&#160;setup&#160;is&#160;complete.&#160;Mention&#160;they&#160;can&#160;edit&#160;`docs/agents/*.md`&#160;directly&#160;later;&#160;re-running&#160;this&#160;skill&#160;is&#160;only&#160;necessary&#160;if&#160;they&#160;want&#160;to&#160;switch&#160;issue&#160;trackers&#160;or&#160;restart&#160;from&#160;scratch.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
