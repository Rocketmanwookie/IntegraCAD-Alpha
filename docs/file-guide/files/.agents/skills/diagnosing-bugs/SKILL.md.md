# .agents/skills/diagnosing-bugs/SKILL.md

[Original file](../../../../../../.agents/skills/diagnosing-bugs/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Diagnosing Bugs. The companion lists its sections and direct file references.

Source SHA-256: `849198df88cdb65fd0d97236604c1fca7ff2f22d2f705f9724a800d0266b118d`. Size: 8,664 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh](scripts/hitl-loop.template.sh.md) — literal reference on line 35.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 10.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Diagnosing Bugs
- Redact
- Phase 1: Build a feedback loop
- Ways to construct one, in roughly this order
- Tighten the loop
- Non-deterministic bugs
- When you genuinely cannot build a loop
- Completion criterion: a tight loop that goes red
- Phase 2: Reproduce + minimise
- Minimise
- Phase 3: Hypothesise
- Phase 4: Instrument
- Phase 5: Fix + regression test
- Phase 6: Cleanup

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;diagnosing-bugs</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Diagnosis&#160;loop&#160;for&#160;hard&#160;bugs&#160;and&#160;performance&#160;regressions.&#160;Use&#160;when&#160;the&#160;user&#160;says&#160;&quot;diagnose&quot;/&quot;debug&#160;this&quot;,&#160;or&#160;reports&#160;something&#160;broken/throwing/failing/slow.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Diagnosing&#160;Bugs</code> | Starts the section “Diagnosing Bugs”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>A&#160;discipline&#160;for&#160;hard&#160;bugs.&#160;Skip&#160;phases&#160;only&#160;when&#160;explicitly&#160;justified.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>When&#160;exploring&#160;the&#160;codebase,&#160;read&#160;`GLOSSARY.md`&#160;(if&#160;it&#160;exists)&#160;to&#160;get&#160;a&#160;clear&#160;mental&#160;model&#160;of&#160;the&#160;relevant&#160;modules,&#160;and&#160;check&#160;ADRs&#160;in&#160;the&#160;area&#160;you&#x27;re&#160;touching.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>##&#160;Redact</code> | Starts the section “Redact”. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>This&#160;skill&#160;has&#160;you&#160;show&#160;commands,&#160;outputs&#160;and&#160;captured&#160;artifacts.&#160;**Redact&#160;every&#160;secret&#160;first**:&#160;write&#160;`&lt;REDACTED&gt;`&#160;in&#160;its&#160;place.&#160;Build&#160;loops&#160;against&#160;env&#160;vars,&#160;so&#160;the&#160;credential&#160;stays&#160;in&#160;the&#160;environment&#160;rather&#160;than&#160;in&#160;what&#160;you&#160;show.&#160;Captured&#160;artifacts&#160;carry&#160;auth&#160;headers:&#160;quote&#160;only&#160;the&#160;lines&#160;that&#160;carry&#160;the&#160;signal.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>If&#160;the&#160;redacted&#160;output&#160;is&#160;not&#160;enough&#160;to&#160;diagnose&#160;the&#160;bug,&#160;say&#160;so&#160;and&#160;ask&#160;the&#160;user.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>##&#160;Phase&#160;1:&#160;Build&#160;a&#160;feedback&#160;loop</code> | Starts the section “Phase 1: Build a feedback loop”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>**This&#160;is&#160;the&#160;skill.**&#160;Everything&#160;else&#160;is&#160;mechanical.&#160;If&#160;you&#160;have&#160;a&#160;**tight**&#160;pass/fail&#160;signal&#160;for&#160;the&#160;bug&#160;(one&#160;that&#160;goes&#160;red&#160;on&#160;_this_&#160;bug),&#160;you&#160;will&#160;find&#160;the&#160;cause;&#160;bisection,&#160;hypothesis-testing,&#160;and&#160;instrumentation&#160;all&#160;just&#160;consume&#160;it.&#160;If&#160;you&#160;don&#x27;t&#160;have&#160;one,&#160;no&#160;amount&#160;of&#160;staring&#160;at&#160;code&#160;will&#160;save&#160;you.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>Spend&#160;disproportionate&#160;effort&#160;here.&#160;**Be&#160;aggressive.&#160;Be&#160;creative.&#160;Refuse&#160;to&#160;give&#160;up.**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>###&#160;Ways&#160;to&#160;construct&#160;one,&#160;in&#160;roughly&#160;this&#160;order</code> | Starts the section “Ways to construct one, in roughly this order”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>1.&#160;**Failing&#160;test**&#160;at&#160;whatever&#160;seam&#160;reaches&#160;the&#160;bug:&#160;unit,&#160;integration,&#160;e2e.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>2.&#160;**Curl&#160;/&#160;HTTP&#160;script**&#160;against&#160;a&#160;running&#160;dev&#160;server.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>3.&#160;**CLI&#160;invocation**&#160;with&#160;a&#160;fixture&#160;input,&#160;diffing&#160;stdout&#160;against&#160;a&#160;known-good&#160;snapshot.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>4.&#160;**Headless&#160;browser&#160;script**&#160;(Playwright&#160;/&#160;Puppeteer)&#160;that&#160;drives&#160;the&#160;UI&#160;and&#160;asserts&#160;on&#160;DOM/console/network.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>5.&#160;**Replay&#160;a&#160;captured&#160;trace.**&#160;Save&#160;a&#160;real&#160;network&#160;request&#160;/&#160;payload&#160;/&#160;event&#160;log&#160;to&#160;disk;&#160;replay&#160;it&#160;through&#160;the&#160;code&#160;path&#160;in&#160;isolation.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>6.&#160;**Throwaway&#160;harness.**&#160;Spin&#160;up&#160;a&#160;minimal&#160;subset&#160;of&#160;the&#160;system&#160;(one&#160;service,&#160;mocked&#160;deps)&#160;that&#160;exercises&#160;the&#160;bug&#160;code&#160;path&#160;with&#160;a&#160;single&#160;function&#160;call.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>7.&#160;**Property&#160;/&#160;fuzz&#160;loop.**&#160;If&#160;the&#160;bug&#160;is&#160;&quot;sometimes&#160;wrong&#160;output&quot;,&#160;run&#160;1000&#160;random&#160;inputs&#160;and&#160;look&#160;for&#160;the&#160;failure&#160;mode.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code>8.&#160;**Bisection&#160;harness.**&#160;If&#160;the&#160;bug&#160;appeared&#160;between&#160;two&#160;known&#160;states&#160;(commit,&#160;dataset,&#160;version),&#160;automate&#160;&quot;boot&#160;at&#160;state&#160;X,&#160;check,&#160;repeat&quot;&#160;so&#160;you&#160;can&#160;`git&#160;bisect&#160;run`&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code>9.&#160;**Differential&#160;loop.**&#160;Run&#160;the&#160;same&#160;input&#160;through&#160;old-version&#160;vs&#160;new-version&#160;(or&#160;two&#160;configs)&#160;and&#160;diff&#160;outputs.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>10.&#160;**HITL&#160;bash&#160;script.**&#160;Last&#160;resort.&#160;If&#160;a&#160;human&#160;must&#160;click,&#160;drive&#160;_them_&#160;with&#160;`scripts/hitl-loop.template.sh`&#160;so&#160;the&#160;loop&#160;is&#160;still&#160;structured.&#160;Captured&#160;output&#160;feeds&#160;back&#160;to&#160;you.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>Build&#160;the&#160;right&#160;feedback&#160;loop,&#160;and&#160;the&#160;bug&#160;is&#160;90%&#160;fixed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>###&#160;Tighten&#160;the&#160;loop</code> | Starts the section “Tighten the loop”. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>Treat&#160;the&#160;loop&#160;as&#160;a&#160;product.&#160;Once&#160;you&#160;have&#160;_a_&#160;loop,&#160;**tighten**&#160;it:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>-&#160;Can&#160;I&#160;make&#160;it&#160;faster?&#160;(Cache&#160;setup,&#160;skip&#160;unrelated&#160;init,&#160;narrow&#160;the&#160;test&#160;scope.)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;Can&#160;I&#160;make&#160;the&#160;signal&#160;sharper?&#160;(Assert&#160;on&#160;the&#160;specific&#160;symptom,&#160;not&#160;&quot;didn&#x27;t&#160;crash&quot;.)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;Can&#160;I&#160;make&#160;it&#160;more&#160;deterministic?&#160;(Pin&#160;time,&#160;seed&#160;RNG,&#160;isolate&#160;filesystem,&#160;freeze&#160;network.)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>A&#160;30-second&#160;flaky&#160;loop&#160;is&#160;barely&#160;better&#160;than&#160;no&#160;loop;&#160;a&#160;2-second&#160;deterministic&#160;one&#160;is&#160;tight,&#160;a&#160;debugging&#160;superpower.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>###&#160;Non-deterministic&#160;bugs</code> | Starts the section “Non-deterministic bugs”. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>The&#160;goal&#160;is&#160;not&#160;a&#160;clean&#160;repro&#160;but&#160;a&#160;**higher&#160;reproduction&#160;rate**.&#160;Loop&#160;the&#160;trigger&#160;100×,&#160;parallelise,&#160;add&#160;stress,&#160;narrow&#160;timing&#160;windows,&#160;inject&#160;sleeps.&#160;A&#160;50%-flake&#160;bug&#160;is&#160;debuggable;&#160;1%&#160;is&#160;not,&#160;so&#160;keep&#160;raising&#160;the&#160;rate&#160;until&#160;it&#x27;s&#160;debuggable.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L53"></a>53 | <code>###&#160;When&#160;you&#160;genuinely&#160;cannot&#160;build&#160;a&#160;loop</code> | Starts the section “When you genuinely cannot build a loop”. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>Stop&#160;and&#160;say&#160;so&#160;explicitly.&#160;List&#160;what&#160;you&#160;tried.&#160;Ask&#160;the&#160;user&#160;for:&#160;(a)&#160;access&#160;to&#160;whatever&#160;environment&#160;reproduces&#160;it,&#160;(b)&#160;a&#160;redacted&#160;captured&#160;artifact&#160;(HAR&#160;file,&#160;log&#160;dump,&#160;core&#160;dump,&#160;screen&#160;recording&#160;with&#160;timestamps),&#160;or&#160;(c)&#160;permission&#160;to&#160;add&#160;temporary&#160;production&#160;instrumentation.&#160;Do&#160;**not**&#160;proceed&#160;to&#160;hypothesise&#160;without&#160;a&#160;loop.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L57"></a>57 | <code>###&#160;Completion&#160;criterion:&#160;a&#160;tight&#160;loop&#160;that&#160;goes&#160;red</code> | Starts the section “Completion criterion: a tight loop that goes red”. |
| <a id="L58"></a>58 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L59"></a>59 | <code>Phase&#160;1&#160;is&#160;done&#160;when&#160;the&#160;loop&#160;is&#160;**tight**&#160;and&#160;**red-capable**:&#160;you&#160;can&#160;name&#160;**one&#160;command**&#160;(a&#160;script&#160;path,&#160;a&#160;test&#160;invocation,&#160;a&#160;curl)&#160;that&#160;you&#160;have&#160;**already&#160;run&#160;at&#160;least&#160;once**&#160;(show&#160;the&#160;invocation&#160;and&#160;its&#160;output,&#160;redacted),&#160;and&#160;that&#160;is:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L60"></a>60 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L61"></a>61 | <code>-&#160;[&#160;]&#160;**Red-capable**:&#160;it&#160;drives&#160;the&#160;actual&#160;bug&#160;code&#160;path&#160;and&#160;asserts&#160;the&#160;**user&#x27;s&#160;exact&#160;symptom**,&#160;so&#160;it&#160;can&#160;go&#160;red&#160;on&#160;this&#160;bug&#160;and&#160;green&#160;once&#160;fixed.&#160;Not&#160;&quot;runs&#160;without&#160;erroring&quot;;&#160;it&#160;must&#160;be&#160;able&#160;to&#160;_catch&#160;this&#160;specific&#160;bug_.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L62"></a>62 | <code>-&#160;[&#160;]&#160;**Deterministic**:&#160;same&#160;verdict&#160;every&#160;run&#160;(flaky&#160;bugs:&#160;a&#160;pinned,&#160;high&#160;reproduction&#160;rate,&#160;per&#160;above).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L63"></a>63 | <code>-&#160;[&#160;]&#160;**Fast**:&#160;seconds,&#160;not&#160;minutes.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L64"></a>64 | <code>-&#160;[&#160;]&#160;**Agent-runnable**:&#160;you&#160;can&#160;run&#160;it&#160;unattended;&#160;a&#160;human&#160;in&#160;the&#160;loop&#160;only&#160;via&#160;`scripts/hitl-loop.template.sh`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L65"></a>65 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L66"></a>66 | <code>If&#160;you&#160;catch&#160;yourself&#160;reading&#160;code&#160;to&#160;build&#160;a&#160;theory&#160;before&#160;this&#160;command&#160;exists,&#160;**stop:&#160;jumping&#160;straight&#160;to&#160;a&#160;hypothesis&#160;is&#160;the&#160;exact&#160;failure&#160;this&#160;skill&#160;prevents.**&#160;No&#160;red-capable&#160;command,&#160;no&#160;Phase&#160;2.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L67"></a>67 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L68"></a>68 | <code>##&#160;Phase&#160;2:&#160;Reproduce&#160;+&#160;minimise</code> | Starts the section “Phase 2: Reproduce + minimise”. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>Run&#160;the&#160;loop.&#160;Watch&#160;it&#160;go&#160;red&#160;as&#160;the&#160;bug&#160;appears.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>Confirm:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>-&#160;[&#160;]&#160;The&#160;loop&#160;produces&#160;the&#160;failure&#160;mode&#160;the&#160;**user**&#160;described,&#160;not&#160;a&#160;different&#160;failure&#160;that&#160;happens&#160;to&#160;be&#160;nearby.&#160;Wrong&#160;bug&#160;=&#160;wrong&#160;fix.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L75"></a>75 | <code>-&#160;[&#160;]&#160;The&#160;failure&#160;is&#160;reproducible&#160;across&#160;multiple&#160;runs&#160;(or,&#160;for&#160;non-deterministic&#160;bugs,&#160;reproducible&#160;at&#160;a&#160;high&#160;enough&#160;rate&#160;to&#160;debug&#160;against).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L76"></a>76 | <code>-&#160;[&#160;]&#160;You&#160;have&#160;captured&#160;the&#160;exact&#160;symptom&#160;(error&#160;message,&#160;wrong&#160;output,&#160;slow&#160;timing)&#160;so&#160;later&#160;phases&#160;can&#160;verify&#160;the&#160;fix&#160;actually&#160;addresses&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>###&#160;Minimise</code> | Starts the section “Minimise”. |
| <a id="L79"></a>79 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L80"></a>80 | <code>Once&#160;it&#x27;s&#160;red,&#160;shrink&#160;the&#160;repro&#160;to&#160;the&#160;**smallest&#160;scenario&#160;that&#160;still&#160;goes&#160;red**.&#160;Cut&#160;inputs,&#160;callers,&#160;config,&#160;data,&#160;and&#160;steps&#160;**one&#160;at&#160;a&#160;time**,&#160;re-running&#160;the&#160;loop&#160;after&#160;each&#160;cut,&#160;and&#160;keep&#160;only&#160;what&#x27;s&#160;load-bearing&#160;for&#160;the&#160;failure.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L81"></a>81 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L82"></a>82 | <code>Why&#160;bother:&#160;a&#160;minimal&#160;repro&#160;shrinks&#160;the&#160;hypothesis&#160;space&#160;in&#160;Phase&#160;3&#160;(fewer&#160;moving&#160;parts&#160;left&#160;to&#160;suspect)&#160;and&#160;becomes&#160;the&#160;clean&#160;regression&#160;test&#160;in&#160;Phase&#160;5.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>Done&#160;when&#160;**every&#160;remaining&#160;element&#160;is&#160;load-bearing**:&#160;removing&#160;any&#160;one&#160;of&#160;them&#160;makes&#160;the&#160;loop&#160;go&#160;green.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>Do&#160;not&#160;proceed&#160;until&#160;you&#160;have&#160;reproduced&#160;**and**&#160;minimised.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L87"></a>87 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L88"></a>88 | <code>##&#160;Phase&#160;3:&#160;Hypothesise</code> | Starts the section “Phase 3: Hypothesise”. |
| <a id="L89"></a>89 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L90"></a>90 | <code>Generate&#160;**3–5&#160;ranked&#160;hypotheses**&#160;before&#160;testing&#160;any&#160;of&#160;them.&#160;Single-hypothesis&#160;generation&#160;anchors&#160;on&#160;the&#160;first&#160;plausible&#160;idea.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>Each&#160;hypothesis&#160;must&#160;be&#160;**falsifiable**:&#160;state&#160;the&#160;prediction&#160;it&#160;makes.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L93"></a>93 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L94"></a>94 | <code>&gt;&#160;Format:&#160;&quot;If&#160;&lt;X&gt;&#160;is&#160;the&#160;cause,&#160;then&#160;&lt;changing&#160;Y&gt;&#160;will&#160;make&#160;the&#160;bug&#160;disappear&#160;/&#160;&lt;changing&#160;Z&gt;&#160;will&#160;make&#160;it&#160;worse.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L95"></a>95 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L96"></a>96 | <code>If&#160;you&#160;cannot&#160;state&#160;the&#160;prediction,&#160;the&#160;hypothesis&#160;is&#160;a&#160;vibe:&#160;discard&#160;or&#160;sharpen&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L97"></a>97 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L98"></a>98 | <code>**Show&#160;the&#160;ranked&#160;list&#160;to&#160;the&#160;user&#160;before&#160;testing.**&#160;They&#160;often&#160;have&#160;domain&#160;knowledge&#160;that&#160;re-ranks&#160;instantly&#160;(&quot;we&#160;just&#160;deployed&#160;a&#160;change&#160;to&#160;#3&quot;),&#160;or&#160;know&#160;hypotheses&#160;they&#x27;ve&#160;already&#160;ruled&#160;out.&#160;Cheap&#160;checkpoint,&#160;big&#160;time&#160;saver.&#160;Don&#x27;t&#160;block&#160;on&#160;it;&#160;proceed&#160;with&#160;your&#160;ranking&#160;if&#160;the&#160;user&#160;is&#160;AFK.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L99"></a>99 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L100"></a>100 | <code>##&#160;Phase&#160;4:&#160;Instrument</code> | Starts the section “Phase 4: Instrument”. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>Each&#160;probe&#160;must&#160;map&#160;to&#160;a&#160;specific&#160;prediction&#160;from&#160;Phase&#160;3.&#160;**Change&#160;one&#160;variable&#160;at&#160;a&#160;time.**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L103"></a>103 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L104"></a>104 | <code>Tool&#160;preference:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L105"></a>105 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L106"></a>106 | <code>1.&#160;**Debugger&#160;/&#160;REPL&#160;inspection**&#160;if&#160;the&#160;env&#160;supports&#160;it.&#160;One&#160;breakpoint&#160;beats&#160;ten&#160;logs.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L107"></a>107 | <code>2.&#160;**Targeted&#160;logs**&#160;at&#160;the&#160;boundaries&#160;that&#160;distinguish&#160;hypotheses.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L108"></a>108 | <code>3.&#160;Never&#160;&quot;log&#160;everything&#160;and&#160;grep&quot;.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L109"></a>109 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L110"></a>110 | <code>**Tag&#160;every&#160;debug&#160;log**&#160;with&#160;a&#160;unique&#160;prefix,&#160;e.g.&#160;`[DEBUG-a4f2]`.&#160;Cleanup&#160;at&#160;the&#160;end&#160;becomes&#160;a&#160;single&#160;grep.&#160;Untagged&#160;logs&#160;survive;&#160;tagged&#160;logs&#160;die.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L111"></a>111 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L112"></a>112 | <code>**Perf&#160;branch.**&#160;For&#160;performance&#160;regressions,&#160;logs&#160;are&#160;usually&#160;wrong.&#160;Instead:&#160;establish&#160;a&#160;baseline&#160;measurement&#160;(timing&#160;harness,&#160;`performance.now()`,&#160;profiler,&#160;query&#160;plan),&#160;then&#160;bisect.&#160;Measure&#160;first,&#160;fix&#160;second.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L113"></a>113 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L114"></a>114 | <code>##&#160;Phase&#160;5:&#160;Fix&#160;+&#160;regression&#160;test</code> | Starts the section “Phase 5: Fix + regression test”. |
| <a id="L115"></a>115 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L116"></a>116 | <code>Write&#160;the&#160;regression&#160;test&#160;**before&#160;the&#160;fix**,&#160;but&#160;only&#160;if&#160;there&#160;is&#160;a&#160;**correct&#160;seam**&#160;for&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L117"></a>117 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L118"></a>118 | <code>A&#160;correct&#160;seam&#160;is&#160;one&#160;where&#160;the&#160;test&#160;exercises&#160;the&#160;**real&#160;bug&#160;pattern**&#160;as&#160;it&#160;occurs&#160;at&#160;the&#160;call&#160;site.&#160;If&#160;the&#160;only&#160;available&#160;seam&#160;is&#160;too&#160;shallow&#160;(single-caller&#160;test&#160;when&#160;the&#160;bug&#160;needs&#160;multiple&#160;callers,&#160;unit&#160;test&#160;that&#160;can&#x27;t&#160;replicate&#160;the&#160;chain&#160;that&#160;triggered&#160;the&#160;bug),&#160;a&#160;regression&#160;test&#160;there&#160;gives&#160;false&#160;confidence.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L119"></a>119 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L120"></a>120 | <code>**If&#160;no&#160;correct&#160;seam&#160;exists,&#160;that&#160;itself&#160;is&#160;the&#160;finding.**&#160;Note&#160;it.&#160;The&#160;codebase&#160;architecture&#160;is&#160;preventing&#160;the&#160;bug&#160;from&#160;being&#160;locked&#160;down.&#160;Flag&#160;this&#160;for&#160;the&#160;next&#160;phase.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L121"></a>121 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L122"></a>122 | <code>If&#160;a&#160;correct&#160;seam&#160;exists:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L123"></a>123 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L124"></a>124 | <code>1.&#160;Turn&#160;the&#160;minimised&#160;repro&#160;into&#160;a&#160;failing&#160;test&#160;at&#160;that&#160;seam.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L125"></a>125 | <code>2.&#160;Watch&#160;it&#160;fail.&#160;If&#160;you&#160;forced&#160;the&#160;red&#160;by&#160;mutating&#160;code&#160;or&#160;a&#160;fixture,&#160;`diff`&#160;against&#160;a&#160;pristine&#160;copy&#160;to&#160;prove&#160;the&#160;mutation&#160;landed&#160;before&#160;you&#160;trust&#160;it.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L126"></a>126 | <code>3.&#160;Apply&#160;the&#160;fix.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L127"></a>127 | <code>4.&#160;Watch&#160;it&#160;pass.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L128"></a>128 | <code>5.&#160;Re-run&#160;the&#160;Phase&#160;1&#160;feedback&#160;loop&#160;against&#160;the&#160;original&#160;(un-minimised)&#160;scenario.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L129"></a>129 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L130"></a>130 | <code>##&#160;Phase&#160;6:&#160;Cleanup</code> | Starts the section “Phase 6: Cleanup”. |
| <a id="L131"></a>131 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L132"></a>132 | <code>Required&#160;before&#160;declaring&#160;done:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L133"></a>133 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L134"></a>134 | <code>-&#160;[&#160;]&#160;Original&#160;repro&#160;no&#160;longer&#160;reproduces&#160;(re-run&#160;the&#160;Phase&#160;1&#160;loop)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L135"></a>135 | <code>-&#160;[&#160;]&#160;Regression&#160;test&#160;passes&#160;(or&#160;absence&#160;of&#160;seam&#160;is&#160;documented)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L136"></a>136 | <code>-&#160;[&#160;]&#160;All&#160;`[DEBUG-...]`&#160;instrumentation&#160;removed&#160;(`grep`&#160;the&#160;prefix)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L137"></a>137 | <code>-&#160;[&#160;]&#160;Throwaway&#160;prototypes&#160;deleted&#160;(or&#160;moved&#160;to&#160;a&#160;clearly-marked&#160;debug&#160;location)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L138"></a>138 | <code>-&#160;[&#160;]&#160;The&#160;hypothesis&#160;that&#160;turned&#160;out&#160;correct&#160;is&#160;stated&#160;in&#160;the&#160;commit&#160;/&#160;PR&#160;message,&#160;so&#160;the&#160;next&#160;debugger&#160;learns</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
