# .agents/skills/tdd/SKILL.md

[Original file](../../../../../../.agents/skills/tdd/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Test-Driven Development. The companion lists its sections and direct file references.

Source SHA-256: `b180fc844c93498d5b159496f6b6a8c70c91fcf758119b3a1d3137d67c3c55de`. Size: 3,926 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/tdd/mocking.md](mocking.md.md) — literal reference on line 16.
- [.agents/skills/tdd/tests.md](tests.md.md) — literal reference on line 16.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 10.

Incoming imports and literal references from other scanned files:

- [tests/test_packaging.py](../../../tests/test_packaging.py.md) — literal reference on line 77.

## Document sections

- Test-Driven Development
- What a good test is
- Seams: where tests go
- Anti-patterns
- Rules of the loop

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;tdd</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Test-driven&#160;development.&#160;Use&#160;when&#160;the&#160;user&#160;wants&#160;to&#160;build&#160;features&#160;or&#160;fix&#160;bugs&#160;test-first,&#160;mentions&#160;&quot;red-green-refactor&quot;,&#160;or&#160;wants&#160;integration&#160;tests.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Test-Driven&#160;Development</code> | Starts the section “Test-Driven Development”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>TDD&#160;is&#160;the&#160;red&#160;→&#160;green&#160;loop.&#160;This&#160;skill&#160;is&#160;the&#160;reference&#160;that&#160;makes&#160;that&#160;loop&#160;produce&#160;tests&#160;worth&#160;keeping:&#160;what&#160;a&#160;good&#160;test&#160;is,&#160;where&#160;tests&#160;go,&#160;the&#160;anti-patterns,&#160;and&#160;the&#160;rules&#160;of&#160;the&#160;loop.&#160;Every&#160;section&#160;applies&#160;on&#160;every&#160;cycle:&#160;consult&#160;them&#160;before&#160;and&#160;during&#160;the&#160;loop,&#160;not&#160;after.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>When&#160;exploring&#160;the&#160;codebase,&#160;read&#160;`GLOSSARY.md`&#160;(if&#160;it&#160;exists)&#160;so&#160;test&#160;names&#160;and&#160;interface&#160;vocabulary&#160;match&#160;the&#160;project&#x27;s&#160;domain&#160;language,&#160;and&#160;respect&#160;ADRs&#160;in&#160;the&#160;area&#160;you&#x27;re&#160;touching.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>##&#160;What&#160;a&#160;good&#160;test&#160;is</code> | Starts the section “What a good test is”. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>Tests&#160;verify&#160;behavior&#160;through&#160;public&#160;interfaces,&#160;not&#160;implementation&#160;details.&#160;Code&#160;can&#160;change&#160;entirely;&#160;tests&#160;shouldn&#x27;t.&#160;A&#160;good&#160;test&#160;reads&#160;like&#160;a&#160;specification:&#160;&quot;user&#160;can&#160;checkout&#160;with&#160;valid&#160;cart&quot;&#160;tells&#160;you&#160;exactly&#160;what&#160;capability&#160;exists,&#160;and&#160;it&#160;survives&#160;refactors&#160;because&#160;it&#160;doesn&#x27;t&#160;care&#160;about&#160;internal&#160;structure.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>See&#160;[tests.md](tests.md)&#160;for&#160;examples&#160;and&#160;[mocking.md](mocking.md)&#160;for&#160;mocking&#160;guidelines.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>##&#160;Seams:&#160;where&#160;tests&#160;go</code> | Starts the section “Seams: where tests go”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>A&#160;**seam**&#160;is&#160;the&#160;public&#160;boundary&#160;you&#160;test&#160;at:&#160;the&#160;interface&#160;where&#160;you&#160;observe&#160;behavior&#160;without&#160;reaching&#160;inside.&#160;Tests&#160;live&#160;at&#160;seams,&#160;never&#160;against&#160;internals.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>**Test&#160;only&#160;at&#160;pre-agreed&#160;seams.**&#160;Before&#160;writing&#160;any&#160;test,&#160;write&#160;down&#160;the&#160;seams&#160;under&#160;test&#160;and&#160;confirm&#160;them&#160;with&#160;the&#160;user.&#160;No&#160;test&#160;is&#160;written&#160;at&#160;an&#160;unconfirmed&#160;seam.&#160;You&#160;can&#x27;t&#160;test&#160;everything,&#160;so&#160;agreeing&#160;the&#160;seams&#160;up&#160;front&#160;is&#160;how&#160;testing&#160;effort&#160;lands&#160;on&#160;the&#160;critical&#160;paths&#160;and&#160;complex&#160;logic&#160;instead&#160;of&#160;every&#160;edge&#160;case.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>Ask:&#160;&quot;What&#x27;s&#160;the&#160;public&#160;interface,&#160;and&#160;which&#160;seams&#160;should&#160;we&#160;test?&quot;&#160;Give&#160;each&#160;proposed&#160;seam&#160;a&#160;one-line&#160;note&#160;on&#160;what&#160;it&#160;catches&#160;and&#160;what&#160;it&#160;misses.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>When&#160;the&#160;shape&#160;of&#160;that&#160;interface&#160;is&#160;itself&#160;in&#160;question&#160;(how&#160;deep&#160;the&#160;module&#160;is,&#160;where&#160;the&#160;seam&#160;belongs,&#160;what&#160;the&#160;interface&#160;should&#160;expose),&#160;call&#160;the&#160;Skill&#160;tool&#160;with&#160;&quot;codebase-design&quot;&#160;for&#160;the&#160;vocabulary.&#160;It&#160;is&#160;the&#160;shared&#160;source&#160;of&#160;the&#160;module,&#160;interface,&#160;depth,&#160;seam,&#160;adapter,&#160;leverage&#160;and&#160;locality&#160;terms,&#160;and&#160;it&#160;is&#160;a&#160;reference&#160;to&#160;consult,&#160;not&#160;a&#160;session&#160;to&#160;run.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>##&#160;Anti-patterns</code> | Starts the section “Anti-patterns”. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>-&#160;**Implementation-coupled**:&#160;mocks&#160;internal&#160;collaborators,&#160;tests&#160;private&#160;methods,&#160;or&#160;verifies&#160;through&#160;a&#160;side&#160;channel&#160;(querying&#160;the&#160;database&#160;instead&#160;of&#160;using&#160;the&#160;interface).&#160;The&#160;tell:&#160;the&#160;test&#160;breaks&#160;when&#160;you&#160;refactor&#160;but&#160;behavior&#160;hasn&#x27;t&#160;changed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;**Tautological**:&#160;the&#160;assertion&#160;recomputes&#160;the&#160;expected&#160;value&#160;the&#160;way&#160;the&#160;code&#160;does&#160;(`expect(add(a,&#160;b)).toBe(a&#160;+&#160;b)`,&#160;a&#160;snapshot&#160;derived&#160;by&#160;hand&#160;the&#160;same&#160;way,&#160;a&#160;constant&#160;asserted&#160;equal&#160;to&#160;itself),&#160;so&#160;it&#160;passes&#160;by&#160;construction&#160;and&#160;can&#160;never&#160;disagree&#160;with&#160;the&#160;code.&#160;Expected&#160;values&#160;must&#160;come&#160;from&#160;an&#160;independent&#160;source&#160;of&#160;truth:&#160;a&#160;known-good&#160;literal,&#160;a&#160;worked&#160;example,&#160;the&#160;spec.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code>-&#160;**Mock&#160;drift**:&#160;a&#160;boundary&#160;mock&#160;returns,&#160;raises&#160;or&#160;writes&#160;something&#160;the&#160;real&#160;dependency&#160;never&#160;would,&#160;so&#160;the&#160;test&#160;passes&#160;against&#160;behaviour&#160;that&#160;doesn&#x27;t&#160;exist.&#160;Take&#160;the&#160;mock&#x27;s&#160;behaviour&#160;from&#160;an&#160;independent&#160;source&#160;of&#160;truth&#160;too:&#160;a&#160;recorded&#160;response,&#160;the&#160;dependency&#x27;s&#160;docs&#160;or&#160;types,&#160;a&#160;contract&#160;test.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L33"></a>33 | <code>-&#160;**Horizontal&#160;slicing**:&#160;writing&#160;all&#160;tests&#160;first,&#160;then&#160;all&#160;implementation.&#160;Bulk&#160;tests&#160;verify&#160;_imagined_&#160;behavior:&#160;you&#160;test&#160;the&#160;_shape_&#160;of&#160;things&#160;rather&#160;than&#160;user-facing&#160;behavior,&#160;the&#160;tests&#160;go&#160;insensitive&#160;to&#160;real&#160;changes,&#160;and&#160;you&#160;commit&#160;to&#160;test&#160;structure&#160;before&#160;understanding&#160;the&#160;implementation.&#160;Work&#160;in&#160;**vertical&#160;slices**&#160;instead:&#160;one&#160;test&#160;→&#160;one&#160;implementation&#160;→&#160;repeat,&#160;each&#160;test&#160;a&#160;**tracer&#160;bullet**&#160;that&#160;responds&#160;to&#160;what&#160;the&#160;last&#160;cycle&#160;taught&#160;you.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>##&#160;Rules&#160;of&#160;the&#160;loop</code> | Starts the section “Rules of the loop”. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>-&#160;**Red&#160;before&#160;green.**&#160;Write&#160;the&#160;failing&#160;test&#160;first,&#160;then&#160;only&#160;enough&#160;code&#160;to&#160;pass&#160;it.&#160;Don&#x27;t&#160;anticipate&#160;future&#160;tests&#160;or&#160;add&#160;speculative&#160;features.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>-&#160;**One&#160;slice&#160;at&#160;a&#160;time.**&#160;One&#160;seam,&#160;one&#160;test,&#160;one&#160;minimal&#160;implementation&#160;per&#160;cycle.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>-&#160;**Refactoring&#160;is&#160;not&#160;part&#160;of&#160;the&#160;loop.**&#160;It&#160;belongs&#160;to&#160;the&#160;review&#160;stage&#160;(see&#160;the&#160;`code-review`&#160;skill),&#160;not&#160;the&#160;red&#160;→&#160;green&#160;implementation&#160;cycle.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
