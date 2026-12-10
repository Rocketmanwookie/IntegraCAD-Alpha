# docs/superpowers/specs/2026-12-05-configurator-workflow-design.md

[Original file](../../../../../superpowers/specs/2026-12-05-configurator-workflow-design.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Product/design specification: Connect the hardware workflow to the Configurator. The companion lists its sections and direct file references.

Source SHA-256: `a11c4d11d2bbdfe6429b50842254ba7232e39c0b61dbc5fec9988071f53a1355`. Size: 4,365 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/superpowers/plans/2026-12-05-configurator-workflow.md](../plans/2026-12-05-configurator-workflow.md.md) — literal reference on line 6.

## Document sections

- Connect the hardware workflow to the Configurator
- Intent
- Approaches
- Proposed behavior
- Module interface and seam
- Scope and limits
- Verification

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Connect&#160;the&#160;hardware&#160;workflow&#160;to&#160;the&#160;Configurator</code> | Starts the section “Connect the hardware workflow to the Configurator”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Status:&#160;approved&#160;by&#160;the&#160;user&#160;instruction&#160;“make&#160;changes”;&#160;implemented&#160;with&#160;Python&#160;workflow&#160;regression&#160;coverage.&#160;Native&#160;FreeCAD&#160;acceptance&#160;remains&#160;pending.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Intent</code> | Starts the section “Intent”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>The&#160;hardware&#160;browser&#x27;s&#160;Configure&#160;from&#160;I/O&#160;action&#160;currently&#160;invokes</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code>`engineering.configure_hardware`,&#160;bypassing&#160;the&#160;broader&#160;Configurator.&#160;Route&#160;that</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code>workflow&#160;through&#160;`configurator.run_s7_1200_configurator`&#160;so&#160;designers&#160;see&#160;Actual</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code>I/O,&#160;Controlled&#160;Loads,&#160;separate&#160;power&#160;budgets,&#160;panel&#160;subsystem&#160;coverage,&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code>standards&#160;findings&#160;together&#160;before&#160;deciding&#160;whether&#160;to&#160;place&#160;PLC&#160;hardware.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>##&#160;Approaches</code> | Starts the section “Approaches”. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Recommended:&#160;reuse&#160;the&#160;existing&#160;Configurator&#160;interface&#160;directly.&#160;Its&#160;implementation</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code>already&#160;coordinates&#160;the&#160;in-process&#160;calculations&#160;and&#160;guardrails;&#160;the&#160;FreeCAD</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code>caller&#160;supplies&#160;records&#160;and&#160;catalog&#160;data,&#160;displays&#160;the&#160;result,&#160;and&#160;handles&#160;placement.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Alternatives:&#160;duplicating&#160;orchestration&#160;in&#160;the&#160;GUI&#160;would&#160;reduce&#160;locality;&#160;a&#160;new</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code>pass-through&#160;module&#160;would&#160;add&#160;interface&#160;cost&#160;without&#160;hiding&#160;additional&#160;complexity.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code>The&#160;recommendation&#160;was&#160;approved&#160;by&#160;the&#160;user&#160;instruction&#160;“make&#160;changes”.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>##&#160;Proposed&#160;behavior</code> | Starts the section “Proposed behavior”. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>-&#160;Keep&#160;the&#160;current&#160;hardware-browser&#160;entry&#160;point&#160;and&#160;manual&#160;catalog&#160;browsing.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;Pass&#160;one&#160;snapshot&#160;of&#160;project&#160;records&#160;and&#160;the&#160;loaded&#160;catalog&#160;to&#160;the&#160;Configurator.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>&#160;&#160;Preserve&#160;project&#160;spare&#160;settings&#160;and&#160;the&#160;Configurator&#x27;s&#160;minimum&#160;20%&#160;spare&#160;rule.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code>-&#160;Display&#160;the&#160;complete&#160;Configurator&#160;result,&#160;including&#160;unresolved&#160;findings&#160;and</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>&#160;&#160;project&#160;design&#160;constraints,&#160;before&#160;offering&#160;any&#160;placement&#160;action.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code>-&#160;If&#160;no&#160;PLC&#160;station&#160;is&#160;selected,&#160;return&#160;after&#160;displaying&#160;the&#160;result.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;If&#160;a&#160;station&#160;is&#160;selected,&#160;offer&#160;proposal-only&#160;or&#160;explicit&#160;placement&#160;even&#160;when</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>&#160;&#160;the&#160;overall&#160;proposal&#160;is&#160;blocked.&#160;On&#160;choosing&#160;placement&#160;for&#160;a&#160;blocked&#160;proposal,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code>&#160;&#160;show&#160;a&#160;warning&#160;that&#160;the&#160;configuration&#160;does&#160;not&#160;meet&#160;the&#160;specifications,&#160;listing</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code>&#160;&#160;unresolved&#160;findings,&#160;before&#160;rail&#160;selection&#160;or&#160;mutation.&#160;Keep&#160;the&#160;blocked&#160;status</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code>&#160;&#160;and&#160;review&#160;state&#160;unchanged.&#160;This&#160;supersedes&#160;the&#160;initial&#160;placement&#160;prohibition</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L36"></a>36 | <code>&#160;&#160;following&#160;explicit&#160;user&#160;correction.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L37"></a>37 | <code>-&#160;Read&#160;selected&#160;CPU/modules</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>&#160;&#160;and&#160;selection&#160;basis&#160;from&#160;the&#160;nested&#160;`plc_station`&#160;result.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code>-&#160;Preserve&#160;sourced&#160;library&#160;matching,&#160;exact&#160;available&#160;geometry,&#160;geometry-free</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code>&#160;&#160;fallback&#160;records,&#160;DIN&#160;Rail&#160;Ownership,&#160;station&#160;identities,&#160;review&#160;state,&#160;and&#160;the</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code>&#160;&#160;existing&#160;reversible&#160;CAD/database&#160;transaction.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code>-&#160;Keep&#160;proposed&#160;I/O&#160;from&#160;Controlled&#160;Loads&#160;visible&#160;for&#160;review;&#160;do&#160;not&#160;create&#160;Actual</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>&#160;&#160;I/O&#160;records&#160;automatically.&#160;Missing&#160;panel&#160;roles&#160;remain&#160;findings&#160;with&#160;the&#160;status</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L44"></a>44 | <code>&#160;&#160;semantics&#160;currently&#160;defined&#160;by&#160;the&#160;Configurator.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>##&#160;Module&#160;interface&#160;and&#160;seam</code> | Starts the section “Module interface and seam”. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>The&#160;Configurator&#160;remains&#160;an&#160;in-process&#160;module&#160;accepting&#160;records,&#160;a&#160;catalog,&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code>configuration,&#160;and&#160;returning&#160;a&#160;proposal.&#160;It&#160;owns&#160;calculation&#160;and&#160;guardrail</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L50"></a>50 | <code>orchestration.&#160;No&#160;new&#160;adapter&#160;is&#160;justified&#160;for&#160;these&#160;pure&#160;computations.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L52"></a>52 | <code>The&#160;FreeCAD&#160;caller&#160;owns&#160;user&#160;interaction&#160;and&#160;CAD&#160;mutation.&#160;It&#160;must&#160;check&#160;the</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L53"></a>53 | <code>overall&#160;proposal&#160;status&#160;to&#160;warn&#160;before&#160;placing&#160;`plc_station.selected`;&#160;placement</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L54"></a>54 | <code>does&#160;not&#160;mean&#160;the&#160;full&#160;proposal&#160;meets&#160;specifications.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>Do&#160;not&#160;infer&#160;a&#160;generation&#160;restriction&#160;from&#160;the&#160;bundled&#160;catalog.&#160;Retain&#160;the</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L57"></a>57 | <code>Configurator&#x27;s&#160;generation&#160;segregation&#160;behavior&#160;and&#160;expose&#160;any&#160;discovered&#160;gaps</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L58"></a>58 | <code>as&#160;separate&#160;work&#160;rather&#160;than&#160;silently&#160;expanding&#160;this&#160;integration&#160;change.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>##&#160;Scope&#160;and&#160;limits</code> | Starts the section “Scope and limits”. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>This&#160;change&#160;connects&#160;existing&#160;behavior.&#160;It&#160;does&#160;not&#160;expand&#160;manufacturer&#160;data,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L63"></a>63 | <code>invent&#160;ratings,&#160;change&#160;engineering&#160;rules,&#160;place&#160;branch-protection&#160;or&#160;panel</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L64"></a>64 | <code>accessory&#160;proposals&#160;automatically,&#160;or&#160;redesign&#160;calculation&#160;persistence.&#160;Passing</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L65"></a>65 | <code>software&#160;checks&#160;continues&#160;to&#160;mean&#160;a&#160;proposal&#160;for&#160;qualified&#160;engineer&#160;review.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>##&#160;Verification</code> | Starts the section “Verification”. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>Test&#160;through&#160;the&#160;callable&#160;workflow&#160;using&#160;controlled&#160;user-interaction&#160;and&#160;FreeCAD</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code>stand-ins:&#160;the&#160;full&#160;proposal&#160;reaches&#160;the&#160;display;&#160;a&#160;blocked&#160;proposal&#160;with&#160;a</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L71"></a>71 | <code>selected&#160;station&#160;warns&#160;before&#160;reaching&#160;placement;&#160;cancellation&#160;causes&#160;no&#160;mutation;&#160;an</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L72"></a>72 | <code>unblocked&#160;selected&#160;station&#160;preserves&#160;CPU/module&#160;identities&#160;and&#160;review&#160;metadata.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L73"></a>73 | <code>Exercise&#160;a&#160;real&#160;Configurator&#160;blocker&#160;through&#160;this&#160;workflow&#160;so&#160;tests&#160;detect&#160;a</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L74"></a>74 | <code>future&#160;return&#160;to&#160;the&#160;lower-level&#160;selector.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L75"></a>75 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L76"></a>76 | <code>Run&#160;relevant&#160;Configurator&#160;and&#160;hardware&#160;tests,&#160;then&#160;the&#160;documented&#160;Python&#160;suite.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L77"></a>77 | <code>Update&#160;the&#160;toolbar&#160;workflow&#160;documentation.&#160;Native&#160;FreeCAD&#160;acceptance&#160;must&#160;check</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L78"></a>78 | <code>the&#160;result&#160;display,&#160;cancel,&#160;warning&#160;before&#160;blocked-proposal&#160;placement,&#160;and&#160;successful&#160;transaction&#160;behavior;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L79"></a>79 | <code>report&#160;explicitly&#160;if&#160;that&#160;runtime&#160;verification&#160;cannot&#160;be&#160;performed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
