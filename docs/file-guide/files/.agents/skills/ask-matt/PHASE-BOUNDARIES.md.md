# .agents/skills/ask-matt/PHASE-BOUNDARIES.md

[Original file](../../../../../../.agents/skills/ask-matt/PHASE-BOUNDARIES.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Phase boundaries. The companion lists its sections and direct file references.

Source SHA-256: `a8aa20158609ef39e2b308b6ba0660c91066838d07a867202e63a7744a88a3ed`. Size: 4,249 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/ask-matt/SKILL.md](SKILL.md.md) — literal reference on line 79.

## Document sections

- Phase boundaries
- The five options
- The tree
- Primary and secondary sources
- These are judgement calls

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Phase&#160;boundaries</code> | Starts the section “Phase boundaries”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>A&#160;**phase**&#160;is&#160;a&#160;chunk&#160;of&#160;work&#160;inside&#160;a&#160;session:&#160;the&#160;grilling,&#160;the&#160;implementation,&#160;the&#160;QA.&#160;The&#160;definition&#160;is&#160;fuzzy&#160;on&#160;purpose:&#160;a&#160;phase&#160;ends&#160;when&#160;you&#160;think&#160;*&quot;ok,&#160;we&#x27;re&#160;done&#160;with&#160;that&quot;*.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>The&#160;**phase&#160;boundary**&#160;is&#160;the&#160;gap&#160;between&#160;two&#160;phases,&#160;and&#160;it&#160;is&#160;the&#160;only&#160;place&#160;this&#160;decision&#160;belongs.&#160;Mid-phase&#160;there&#160;is&#160;no&#160;decision&#160;to&#160;make:&#160;continue,&#160;or&#160;split&#160;the&#160;work&#160;that&#x27;s&#160;left&#160;into&#160;subagents.&#160;Compacting&#160;mid-phase&#160;makes&#160;the&#160;agent&#160;lose&#160;the&#160;thread.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;The&#160;five&#160;options</code> | Starts the section “The five options”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>&#124;&#160;Option&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;What&#160;it&#160;does&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L10"></a>10 | <code>&#124;&#160;------------&#160;&#124;&#160;---------------------------------------------------------------&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L11"></a>11 | <code>&#124;&#160;**Continue**&#160;&#124;&#160;Stay&#160;in&#160;the&#160;session.&#160;No&#160;context&#160;switch&#160;at&#160;all.&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L12"></a>12 | <code>&#124;&#160;**`/clear`**&#160;&#124;&#160;Empty&#160;the&#160;context&#160;window&#160;and&#160;start&#160;from&#160;nothing.&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L13"></a>13 | <code>&#124;&#160;**`/handoff`**&#160;&#124;&#160;Write&#160;a&#160;portable&#160;markdown&#160;file&#160;and&#160;seed&#160;a&#160;session&#160;anywhere&#160;with&#160;it.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L14"></a>14 | <code>&#124;&#160;**Subagent**&#160;&#124;&#160;Send&#160;the&#160;task&#160;to&#160;its&#160;own&#160;context&#160;window&#160;and&#160;get&#160;a&#160;report&#160;back.&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L15"></a>15 | <code>&#124;&#160;**`/compact`**&#160;&#124;&#160;Compress&#160;this&#160;context&#160;and&#160;seed&#160;a&#160;fresh&#160;session&#160;with&#160;the&#160;summary.&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;The&#160;tree</code> | Starts the section “The tree”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Work&#160;top&#160;to&#160;bottom&#160;at&#160;the&#160;boundary.&#160;The&#160;first&#160;**yes**&#160;wins.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>**1.&#160;Can&#160;you&#160;continue&#160;in&#160;this&#160;session?**&#160;Two&#160;things&#160;make&#160;the&#160;answer&#160;yes:&#160;the&#160;next&#160;phase&#160;needs&#160;this&#160;phase&#160;as&#160;a&#160;**primary&#160;source**,&#160;or&#160;you&#160;have&#160;enough&#160;[smart&#160;zone](https://www.aihero.dev/ai-coding-dictionary/smart-zone)&#160;left&#160;(~150k&#160;tokens)&#160;for&#160;the&#160;next&#160;phase&#160;to&#160;fit.&#160;Grilling&#160;→&#160;implementation&#160;is&#160;the&#160;standard&#160;yes:&#160;the&#160;implementation&#160;wants&#160;the&#160;reasoning&#160;verbatim,&#160;not&#160;a&#160;summary&#160;of&#160;it.&#160;Continue&#160;costs&#160;nothing&#160;and&#160;loses&#160;nothing,&#160;so&#160;rule&#160;it&#160;out&#160;before&#160;anything&#160;else.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>**2.&#160;Is&#160;the&#160;context&#160;irrelevant&#160;to&#160;what&#160;comes&#160;next?**&#160;Is&#160;everything&#160;in&#160;this&#160;session&#160;(the&#160;exploration,&#160;the&#160;decisions,&#160;the&#160;dead&#160;ends)&#160;disposable?&#160;If&#160;so,&#160;**`/clear`**.&#160;It&#160;is&#160;the&#160;cheapest&#160;move&#160;on&#160;the&#160;board:&#160;it&#160;takes&#160;no&#160;time&#160;and&#160;hands&#160;back&#160;the&#160;whole&#160;window.&#160;`/clear`&#160;also&#160;isn&#x27;t&#160;terminal:&#160;the&#160;old&#160;session&#160;stays&#160;resumable.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>The&#160;cost&#160;of&#160;getting&#160;this&#160;wrong&#160;is&#160;one-way.&#160;Clear&#160;a&#160;*relevant*&#160;context&#160;and&#160;you&#160;lose&#160;the&#160;**why**&#160;behind&#160;what&#160;you&#160;built,&#160;and&#160;no&#160;amount&#160;of&#160;reading&#160;the&#160;diff&#160;back&#160;gets&#160;it&#160;returned.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>**3.&#160;Do&#160;you&#160;need&#160;to&#160;hand&#160;off?**&#160;`/handoff`&#160;is&#160;narrow.&#160;You&#160;need&#160;it&#160;only&#160;when&#160;you&#160;are:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>-&#160;swapping&#160;to&#160;a&#160;**new&#160;harness**&#160;(Claude&#160;→&#160;Codex),</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;moving&#160;to&#160;a&#160;**new&#160;directory**&#160;or&#160;repo,</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;sending&#160;the&#160;work&#160;to&#160;a&#160;**colleague**,</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>-&#160;or&#160;forking&#160;a&#160;side&#160;task&#160;you&#160;found&#160;**mid-phase**&#160;without&#160;derailing&#160;what&#160;you&#x27;re&#160;doing.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>That&#160;list&#160;is&#160;the&#160;whole&#160;clause.&#160;What&#160;`/handoff`&#160;buys&#160;is&#160;**portability**:&#160;a&#160;file&#160;that&#160;travels.&#160;If&#160;nothing&#160;is&#160;travelling,&#160;you&#160;don&#x27;t&#160;need&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>**4.&#160;Can&#160;the&#160;task&#160;be&#160;done&#160;AFK?**&#160;Is&#160;it&#160;scoped&#160;tightly&#160;enough&#160;to&#160;run&#160;with&#160;you&#160;away&#160;from&#160;the&#160;keyboard,&#160;no&#160;steering?&#160;Then&#160;send&#160;it&#160;to&#160;a&#160;**subagent**&#160;and&#160;leave&#160;this&#160;session&#160;untouched.&#160;Automated&#160;review&#160;is&#160;the&#160;standard&#160;case:&#160;the&#160;agent&#160;reads&#160;the&#160;diff&#160;and&#160;reports,&#160;and&#160;you&#160;aren&#x27;t&#160;needed&#160;while&#160;it&#160;does.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>**5.&#160;Otherwise,&#160;`/compact`.**&#160;Relevant&#160;context,&#160;same&#160;harness,&#160;same&#160;directory,&#160;and&#160;you&#160;need&#160;to&#160;stay&#160;in&#160;the&#160;loop:&#160;this&#160;is&#160;where&#160;the&#160;tree&#160;lands,&#160;and&#160;it&#160;lands&#160;here&#160;often.&#160;Pass&#160;it&#160;an&#160;instruction&#160;(`/compact&#160;we&#x27;re&#160;going&#160;to&#160;QA&#160;this&#160;area`)&#160;so&#160;the&#160;summary&#160;keeps&#160;what&#160;the&#160;next&#160;phase&#160;needs.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>`/compact`&#160;is&#160;the&#160;**default,&#160;not&#160;the&#160;first&#160;reach**.&#160;It&#160;sits&#160;at&#160;the&#160;bottom&#160;because&#160;the&#160;four&#160;questions&#160;above&#160;it&#160;are&#160;all&#160;cheaper&#160;or&#160;more&#160;precise.&#160;The&#160;failure&#160;mode&#160;when&#160;people&#160;start&#160;here&#160;is&#160;a&#160;fresh&#160;session&#160;that&#160;is&#160;confidently&#160;wrong&#160;about&#160;a&#160;decision&#160;the&#160;summary&#160;flattened.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>##&#160;Primary&#160;and&#160;secondary&#160;sources</code> | Starts the section “Primary and secondary sources”. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>Every&#160;move&#160;except&#160;**Continue**&#160;turns&#160;a&#160;**primary&#160;source**&#160;into&#160;a&#160;**secondary&#160;source**:&#160;the&#160;session&#160;as&#160;it&#160;happened,&#160;replaced&#160;by&#160;a&#160;summary&#160;of&#160;it.&#160;The&#160;trade&#160;is&#160;always&#160;the&#160;same&#160;shape:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>&#124;&#160;Source&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Information&#160;&#124;&#160;Noise&#160;&#124;&#160;Room&#160;to&#160;move&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L47"></a>47 | <code>&#124;&#160;---------------------------------&#160;&#124;&#160;-----------&#160;&#124;&#160;-----&#160;&#124;&#160;------------&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L48"></a>48 | <code>&#124;&#160;Primary&#160;(Continue)&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Full&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Lots&#160;&#160;&#124;&#160;Little&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L49"></a>49 | <code>&#124;&#160;Secondary&#160;(`/compact`,&#160;`/handoff`)&#160;&#124;&#160;Lossy&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;&#160;Less&#160;&#160;&#124;&#160;Lots&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>This&#160;is&#160;why&#160;question&#160;1&#160;comes&#160;first.&#160;You&#160;only&#160;pay&#160;the&#160;lossiness&#160;when&#160;staying&#160;costs&#160;more&#160;than&#160;it&#160;saves.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L53"></a>53 | <code>##&#160;These&#160;are&#160;judgement&#160;calls</code> | Starts the section “These are judgement calls”. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>The&#160;questions&#160;are&#160;not&#160;objective:&#160;each&#160;has&#160;taste&#160;in&#160;it,&#160;and&#160;the&#160;same&#160;boundary&#160;can&#160;go&#160;two&#160;ways&#160;on&#160;two&#160;days.&#160;The&#160;value&#160;is&#160;in&#160;asking&#160;them&#160;**in&#160;order**,&#160;at&#160;the&#160;boundary&#160;rather&#160;than&#160;in&#160;the&#160;middle&#160;of&#160;the&#160;work.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
