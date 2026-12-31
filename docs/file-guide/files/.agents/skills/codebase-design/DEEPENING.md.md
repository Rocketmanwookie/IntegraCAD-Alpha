# .agents/skills/codebase-design/DEEPENING.md

[Original file](../../../../../../.agents/skills/codebase-design/DEEPENING.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Deepening. The companion lists its sections and direct file references.

Source SHA-256: `f3dd099ce99289bd213914d8ee3e2429b78309c3957ca4583f7659551b1d53c1`. Size: 2,553 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/codebase-design/SKILL.md](SKILL.md.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

- [.agents/skills/codebase-design/DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md.md) — literal reference on line 14.
- [.agents/skills/codebase-design/SKILL.md](SKILL.md.md) — literal reference on line 113.

## Document sections

- Deepening
- Dependency categories
- 1. In-process
- 2. Local-substitutable
- 3. Remote but owned (Ports & Adapters)
- 4. True external (Mock)
- Seam discipline
- Testing strategy: replace, don't layer

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Deepening</code> | Starts the section “Deepening”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>How&#160;to&#160;deepen&#160;a&#160;cluster&#160;of&#160;shallow&#160;modules&#160;safely,&#160;given&#160;its&#160;dependencies.&#160;Assumes&#160;the&#160;vocabulary&#160;in&#160;[SKILL.md](SKILL.md):&#160;**module**,&#160;**interface**,&#160;**seam**,&#160;**adapter**.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Dependency&#160;categories</code> | Starts the section “Dependency categories”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>When&#160;assessing&#160;a&#160;candidate&#160;for&#160;deepening,&#160;classify&#160;its&#160;dependencies.&#160;The&#160;category&#160;determines&#160;how&#160;the&#160;deepened&#160;module&#160;is&#160;tested&#160;across&#160;its&#160;seam.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>###&#160;1.&#160;In-process</code> | Starts the section “1. In-process”. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>Pure&#160;computation,&#160;in-memory&#160;state,&#160;no&#160;I/O.&#160;Always&#160;deepenable:&#160;merge&#160;the&#160;modules&#160;and&#160;test&#160;through&#160;the&#160;new&#160;interface&#160;directly.&#160;No&#160;adapter&#160;needed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>###&#160;2.&#160;Local-substitutable</code> | Starts the section “2. Local-substitutable”. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Dependencies&#160;that&#160;have&#160;local&#160;test&#160;stand-ins&#160;(PGLite&#160;for&#160;Postgres,&#160;in-memory&#160;filesystem).&#160;Deepenable&#160;if&#160;the&#160;stand-in&#160;exists.&#160;The&#160;deepened&#160;module&#160;is&#160;tested&#160;with&#160;the&#160;stand-in&#160;running&#160;in&#160;the&#160;test&#160;suite.&#160;The&#160;seam&#160;is&#160;internal;&#160;no&#160;port&#160;at&#160;the&#160;module&#x27;s&#160;external&#160;interface.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>###&#160;3.&#160;Remote&#160;but&#160;owned&#160;(Ports&#160;&amp;&#160;Adapters)</code> | Starts the section “3. Remote but owned (Ports &amp; Adapters)”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Your&#160;own&#160;services&#160;across&#160;a&#160;network&#160;boundary&#160;(microservices,&#160;internal&#160;APIs).&#160;Define&#160;a&#160;**port**&#160;(interface)&#160;at&#160;the&#160;seam.&#160;The&#160;deep&#160;module&#160;owns&#160;the&#160;logic;&#160;the&#160;transport&#160;is&#160;injected&#160;as&#160;an&#160;**adapter**.&#160;Tests&#160;use&#160;an&#160;in-memory&#160;adapter.&#160;Production&#160;uses&#160;an&#160;HTTP/gRPC/queue&#160;adapter.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>Recommendation&#160;shape:&#160;*&quot;Define&#160;a&#160;port&#160;at&#160;the&#160;seam,&#160;implement&#160;an&#160;HTTP&#160;adapter&#160;for&#160;production&#160;and&#160;an&#160;in-memory&#160;adapter&#160;for&#160;testing,&#160;so&#160;the&#160;logic&#160;sits&#160;in&#160;one&#160;deep&#160;module&#160;even&#160;though&#160;it&#x27;s&#160;deployed&#160;across&#160;a&#160;network.&quot;*</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>###&#160;4.&#160;True&#160;external&#160;(Mock)</code> | Starts the section “4. True external (Mock)”. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>Third-party&#160;services&#160;(Stripe,&#160;Twilio,&#160;etc.)&#160;you&#160;don&#x27;t&#160;control.&#160;The&#160;deepened&#160;module&#160;takes&#160;the&#160;external&#160;dependency&#160;as&#160;an&#160;injected&#160;port;&#160;tests&#160;provide&#160;a&#160;mock&#160;adapter.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>##&#160;Seam&#160;discipline</code> | Starts the section “Seam discipline”. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>-&#160;**One&#160;adapter&#160;means&#160;a&#160;hypothetical&#160;seam.&#160;Two&#160;adapters&#160;means&#160;a&#160;real&#160;one.**&#160;Don&#x27;t&#160;introduce&#160;a&#160;port&#160;unless&#160;at&#160;least&#160;two&#160;adapters&#160;are&#160;justified&#160;(typically&#160;production&#160;+&#160;test).&#160;A&#160;single-adapter&#160;seam&#160;is&#160;just&#160;indirection.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;**Internal&#160;seams&#160;vs&#160;external&#160;seams.**&#160;A&#160;deep&#160;module&#160;can&#160;have&#160;internal&#160;seams&#160;(private&#160;to&#160;its&#160;implementation,&#160;used&#160;by&#160;its&#160;own&#160;tests)&#160;as&#160;well&#160;as&#160;the&#160;external&#160;seam&#160;at&#160;its&#160;interface.&#160;Don&#x27;t&#160;expose&#160;internal&#160;seams&#160;through&#160;the&#160;interface&#160;just&#160;because&#160;tests&#160;use&#160;them.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>##&#160;Testing&#160;strategy:&#160;replace,&#160;don&#x27;t&#160;layer</code> | Starts the section “Testing strategy: replace, don&#x27;t layer”. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>-&#160;Old&#160;unit&#160;tests&#160;on&#160;shallow&#160;modules&#160;become&#160;waste&#160;once&#160;tests&#160;at&#160;the&#160;deepened&#160;module&#x27;s&#160;interface&#160;exist;&#160;delete&#160;them.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>-&#160;Write&#160;new&#160;tests&#160;at&#160;the&#160;deepened&#160;module&#x27;s&#160;interface.&#160;The&#160;**interface&#160;is&#160;the&#160;test&#160;surface**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>-&#160;Tests&#160;assert&#160;on&#160;observable&#160;outcomes&#160;through&#160;the&#160;interface,&#160;not&#160;internal&#160;state.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>-&#160;Tests&#160;should&#160;survive&#160;internal&#160;refactors,&#160;since&#160;they&#160;describe&#160;behaviour,&#160;not&#160;implementation.&#160;If&#160;a&#160;test&#160;has&#160;to&#160;change&#160;when&#160;the&#160;implementation&#160;changes,&#160;it&#x27;s&#160;testing&#160;past&#160;the&#160;interface.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
