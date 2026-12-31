# .agents/skills/wizard/SKILL.md

[Original file](../../../../../../.agents/skills/wizard/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Wizard. The companion lists its sections and direct file references.

Source SHA-256: `bdf31d48211ea559878f95a4f344aeabf8d85897488ba564382bab0b000daac1`. Size: 4,123 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/wizard/template.sh](template.sh.md) — literal reference on line 10.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Wizard
- Process
- 1. Scope the procedure
- 2. Map each stage's journey
- 3. Author the wizard
- 4. Verify and hand off

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;wizard</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Generate&#160;an&#160;interactive&#160;bash&#160;wizard&#160;that&#160;walks&#160;a&#160;human&#160;through&#160;steps&#160;only&#160;they&#160;can&#160;perform.&#160;Use&#160;when&#160;provisioning&#160;infrastructure,&#160;setting&#160;up&#160;credentials&#160;or&#160;CI&#160;secrets,&#160;walking&#160;an&#160;unfamiliar&#160;third-party&#160;dashboard,&#160;or&#160;running&#160;a&#160;one-off&#160;migration&#160;or&#160;cutover.&#160;Don&#x27;t&#160;invoke&#160;this&#160;for&#160;steps&#160;the&#160;agent&#160;can&#160;perform&#160;itself.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Wizard</code> | Starts the section “Wizard”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>A&#160;**wizard**&#160;is&#160;a&#160;bash&#160;script&#160;that&#160;walks&#160;a&#160;human,&#160;step&#160;by&#160;step,&#160;through&#160;a&#160;manual&#160;procedure&#160;that&#x27;s&#160;tedious&#160;to&#160;do&#160;by&#160;hand&#160;and&#160;tedious&#160;to&#160;re-explain&#160;to&#160;an&#160;AI&#160;every&#160;time.&#160;It&#160;opens&#160;each&#160;URL,&#160;says&#160;exactly&#160;what&#160;to&#160;click&#160;and&#160;copy,&#160;captures&#160;the&#160;values,&#160;writes&#160;them&#160;where&#160;they&#160;belong&#160;(`.env`,&#160;GitHub&#160;secrets),&#160;confirms&#160;at&#160;every&#160;stage,&#160;and&#160;shows&#160;how&#160;many&#160;stages&#160;are&#160;left.&#160;It&#160;might&#160;configure&#160;third-party&#160;services,&#160;run&#160;a&#160;one-off&#160;migration,&#160;or&#160;move&#160;the&#160;project&#160;from&#160;one&#160;state&#160;to&#160;another.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>The&#160;delightful&#160;UX&#160;is&#160;already&#160;solved&#160;by&#160;[template.sh](template.sh):&#160;stage-by-stage&#160;progress,&#160;confirmation&#160;gates,&#160;cross-platform&#160;URL&#160;opening&#160;(including&#160;WSL),&#160;hidden&#160;secret&#160;entry,&#160;idempotent&#160;`.env`&#160;upserts,&#160;`gh&#160;secret`/`gh&#160;variable`&#160;writes,&#160;and&#160;a&#160;closing&#160;summary.&#160;**Your&#160;job&#160;is&#160;only&#160;to&#160;scope&#160;the&#160;procedure&#160;and&#160;author&#160;its&#160;stages.**&#160;The&#160;library&#160;above&#160;the&#160;`STAGES`&#160;marker&#160;is&#160;identical&#160;in&#160;every&#160;wizard;&#160;that&#160;consistency&#160;is&#160;the&#160;point:&#160;never&#160;hand-edit&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>A&#160;wizard&#160;is&#160;ephemeral&#160;by&#160;default:&#160;built&#160;for&#160;one&#160;run,&#160;saved&#160;to&#160;a&#160;scratch&#160;or&#160;`scripts/`&#160;path,&#160;deleted&#160;when&#160;the&#160;job&#x27;s&#160;done.&#160;Commit&#160;it&#160;only&#160;when&#160;the&#160;user&#160;wants&#160;a&#160;repeatable&#160;setup&#160;path&#160;that&#160;should&#160;live&#160;in&#160;the&#160;repo.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>###&#160;1.&#160;Scope&#160;the&#160;procedure</code> | Starts the section “1. Scope the procedure”. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>Work&#160;out&#160;every&#160;manual&#160;step&#160;the&#160;human&#160;must&#160;take&#160;and&#160;every&#160;value&#160;that&#160;gets&#160;captured&#160;along&#160;the&#160;way.&#160;Read&#160;the&#160;repo&#160;first,&#160;don&#x27;t&#160;ask&#160;cold:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>-&#160;For&#160;setup:&#160;`.env`,&#160;`.env.example`,&#160;`.env.*`,&#160;`README`,&#160;`docker-compose*`,&#160;framework&#160;config,&#160;and&#160;`.github/workflows/*`&#160;(every&#160;`secrets.*`&#160;/&#160;`vars.*`&#160;reference&#160;is&#160;a&#160;value&#160;the&#160;wizard&#160;must&#160;produce).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>-&#160;For&#160;a&#160;migration&#160;or&#160;transition:&#160;the&#160;current&#160;state,&#160;the&#160;target&#160;state,&#160;and&#160;the&#160;irreversible&#160;actions&#160;between&#160;them.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>Then&#160;show&#160;the&#160;user&#160;the&#160;ordered&#160;list&#160;of&#160;stages&#160;and&#160;the&#160;values&#160;each&#160;produces,&#160;and&#160;confirm:&#160;they&#160;may&#160;add,&#160;drop,&#160;or&#160;reorder.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>**Done&#160;when:**&#160;every&#160;stage&#160;is&#160;named&#160;in&#160;order,&#160;and&#160;for&#160;each&#160;captured&#160;value&#160;you&#160;know&#160;(a)&#160;where&#160;the&#160;human&#160;gets&#160;it,&#160;(b)&#160;where&#160;it&#x27;s&#160;written&#160;(`.env`,&#160;a&#160;GitHub&#160;secret,&#160;both,&#160;or&#160;nowhere;&#160;some&#160;stages&#160;are&#160;pure&#160;actions),&#160;and&#160;(c)&#160;whether&#160;it&#x27;s&#160;secret&#160;(hidden&#160;entry)&#160;or&#160;public.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>###&#160;2.&#160;Map&#160;each&#160;stage&#x27;s&#160;journey</code> | Starts the section “2. Map each stage&#x27;s journey”. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>For&#160;each&#160;stage,&#160;write&#160;the&#160;precise&#160;path&#160;a&#160;human&#160;follows:&#160;which&#160;URL&#160;to&#160;open,&#160;what&#160;to&#160;do&#160;there,&#160;where&#160;a&#160;value&#160;is&#160;shown,&#160;which&#160;variable&#160;it&#160;fills:&#160;e.g.&#160;&quot;Dashboard&#160;→&#160;Developers&#160;→&#160;API&#160;keys&#160;→&#160;Reveal&#160;test&#160;key&#160;→&#160;copy&quot;.&#160;Where&#160;you&#160;don&#x27;t&#160;actually&#160;know&#160;the&#160;current&#160;UI&#160;or&#160;the&#160;exact&#160;command,&#160;say&#160;so&#160;and&#160;ask&#160;the&#160;user&#160;or&#160;check&#160;the&#160;docs:&#160;never&#160;invent&#160;steps&#160;that&#160;may&#160;not&#160;exist.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>**Done&#160;when:**&#160;every&#160;stage&#160;traces&#160;to&#160;concrete&#160;instructions&#160;a&#160;stranger&#160;could&#160;follow.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>###&#160;3.&#160;Author&#160;the&#160;wizard</code> | Starts the section “3. Author the wizard”. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>Copy&#160;`template.sh`&#160;to&#160;the&#160;target&#160;path.&#160;Replace&#160;the&#160;example&#160;stage&#160;with&#160;one&#160;`stage`&#160;per&#160;step,&#160;in&#160;dependency&#160;order.&#160;Use&#160;the&#160;library&#160;helpers:&#160;`stage`,&#160;`say`/`step`,&#160;`open_url`,&#160;`ask`/`ask_secret`,&#160;`write_env`,&#160;`set_secret`/`set_var`,&#160;`pause`/`confirm`.&#160;Set&#160;`TOTAL_STAGES`&#160;to&#160;the&#160;number&#160;of&#160;stages&#160;you&#160;wrote.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>Hold&#160;the&#160;bar&#160;the&#160;template&#160;sets:&#160;open&#160;the&#160;URL&#160;before&#160;asking&#160;for&#160;its&#160;value,&#160;use&#160;`ask_secret`&#160;for&#160;anything&#160;secret,&#160;`write_env`&#160;every&#160;persisted&#160;value,&#160;`set_secret`&#160;only&#160;the&#160;values&#160;CI&#160;actually&#160;needs,&#160;and&#160;`confirm`&#160;before&#160;any&#160;irreversible&#160;action.&#160;Each&#160;`stage`&#160;clears&#160;the&#160;screen&#160;so&#160;only&#160;the&#160;current&#160;step&#160;is&#160;visible:&#160;keep&#160;a&#160;stage&#160;to&#160;one&#160;focused&#160;task&#160;so&#160;nothing&#160;the&#160;human&#160;needs&#160;scrolls&#160;away.&#160;Don&#x27;t&#160;touch&#160;the&#160;library&#160;above&#160;the&#160;marker.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>###&#160;4.&#160;Verify&#160;and&#160;hand&#160;off</code> | Starts the section “4. Verify and hand off”. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>-&#160;`bash&#160;-n&#160;&lt;script&gt;`;&#160;run&#160;`shellcheck`&#160;if&#160;available.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;`chmod&#160;+x&#160;&lt;script&gt;`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;Don&#x27;t&#160;run&#160;it&#160;end-to-end&#160;yourself:&#160;it&#160;opens&#160;browsers&#160;and&#160;blocks&#160;on&#160;human&#160;input.&#160;Trace&#160;it&#160;statically&#160;instead:&#160;every&#160;value&#160;from&#160;step&#160;1&#160;is&#160;captured&#160;and&#160;lands&#160;where&#160;step&#160;1&#160;said,&#160;and&#160;every&#160;`set_secret`&#160;name&#160;exactly&#160;matches&#160;a&#160;`secrets.*`&#160;reference&#160;in&#160;CI.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;Tell&#160;the&#160;user&#160;how&#160;to&#160;run&#160;it.&#160;If&#160;it&#x27;s&#160;a&#160;repeatable&#160;setup&#160;path,&#160;commit&#160;it&#160;and&#160;link&#160;it&#160;from&#160;the&#160;README&#160;so&#160;the&#160;next&#160;person&#160;runs&#160;the&#160;script&#160;instead&#160;of&#160;asking&#160;an&#160;AI.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
