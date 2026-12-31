# .agents/skills/prototype/UI.md

[Original file](../../../../../../.agents/skills/prototype/UI.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: UI Prototype. The companion lists its sections and direct file references.

Source SHA-256: `723211e878acbc7b6ff09755263f3295cde724ba902ff0064da41eed51d45ad3`. Size: 6,913 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/prototype/LOGIC.md](LOGIC.md.md) — literal reference on line 5.
- [.agents/skills/prototype/SKILL.md](SKILL.md.md) — literal reference on line 100.

Incoming imports and literal references from other scanned files:

- [.agents/skills/prototype/LOGIC.md](LOGIC.md.md) — literal reference on line 14.
- [.agents/skills/prototype/SKILL.md](SKILL.md.md) — literal reference on line 15.

## Document sections

- UI Prototype
- When this is the right shape
- Two sub-shapes: strongly prefer sub-shape A
- Sub-shape A: adjustment to an existing page (preferred)
- Sub-shape B: a new page (last resort)
- Process
- 1. State the question and pick N
- 2. Generate radically different variants
- 3. Wire them together
- 4. Build the floating switcher
- 5. Hand it over
- 6. Capture the answer and clean up
- Anti-patterns

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;UI&#160;Prototype</code> | Starts the section “UI Prototype”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Generate&#160;**several&#160;radically&#160;different&#160;UI&#160;variations**&#160;on&#160;a&#160;single&#160;route,&#160;switchable&#160;from&#160;a&#160;floating&#160;bottom&#160;bar.&#160;The&#160;user&#160;flips&#160;between&#160;variants&#160;in&#160;the&#160;browser,&#160;picks&#160;one&#160;(or&#160;steals&#160;bits&#160;from&#160;each),&#160;then&#160;throws&#160;the&#160;rest&#160;away.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>If&#160;the&#160;question&#160;is&#160;about&#160;logic/state&#160;rather&#160;than&#160;what&#160;something&#160;looks&#160;like,&#160;this&#160;is&#160;the&#160;wrong&#160;branch.&#160;Use&#160;[LOGIC.md](LOGIC.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;When&#160;this&#160;is&#160;the&#160;right&#160;shape</code> | Starts the section “When this is the right shape”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;&quot;What&#160;should&#160;this&#160;page&#160;look&#160;like?&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;&quot;I&#160;want&#160;to&#160;see&#160;a&#160;few&#160;options&#160;for&#160;this&#160;dashboard&#160;before&#160;committing.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>-&#160;&quot;Try&#160;a&#160;different&#160;layout&#160;for&#160;the&#160;settings&#160;screen.&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>-&#160;Any&#160;time&#160;the&#160;user&#160;would&#160;otherwise&#160;spend&#160;a&#160;day&#160;picking&#160;between&#160;three&#160;vague&#160;mockups&#160;in&#160;their&#160;head.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>##&#160;Two&#160;sub-shapes:&#160;strongly&#160;prefer&#160;sub-shape&#160;A</code> | Starts the section “Two sub-shapes: strongly prefer sub-shape A”. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>A&#160;UI&#160;prototype&#160;is&#160;much&#160;easier&#160;to&#160;judge&#160;when&#160;it&#x27;s&#160;**butting&#160;up&#160;against&#160;the&#160;rest&#160;of&#160;the&#160;app**:&#160;real&#160;header,&#160;real&#160;sidebar,&#160;real&#160;data,&#160;real&#160;density.&#160;A&#160;throwaway&#160;route&#160;on&#160;its&#160;own&#160;is&#160;a&#160;vacuum:&#160;every&#160;variant&#160;looks&#160;fine&#160;in&#160;isolation.&#160;Default&#160;to&#160;sub-shape&#160;A&#160;whenever&#160;there&#x27;s&#160;a&#160;plausible&#160;existing&#160;page&#160;to&#160;host&#160;the&#160;variants.&#160;Only&#160;reach&#160;for&#160;sub-shape&#160;B&#160;if&#160;the&#160;prototype&#160;genuinely&#160;has&#160;no&#160;nearby&#160;home.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>###&#160;Sub-shape&#160;A:&#160;adjustment&#160;to&#160;an&#160;existing&#160;page&#160;(preferred)</code> | Starts the section “Sub-shape A: adjustment to an existing page (preferred)”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>The&#160;route&#160;already&#160;exists.&#160;Variants&#160;are&#160;rendered&#160;**on&#160;the&#160;same&#160;route**,&#160;gated&#160;by&#160;a&#160;`?variant=`&#160;URL&#160;search&#160;param.&#160;The&#160;existing&#160;data&#160;fetching,&#160;params,&#160;and&#160;auth&#160;all&#160;stay.&#160;Only&#160;the&#160;rendering&#160;swaps.&#160;This&#160;is&#160;the&#160;default;&#160;pick&#160;it&#160;unless&#160;there&#x27;s&#160;a&#160;specific&#160;reason&#160;not&#160;to.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>If&#160;the&#160;prototype&#160;is&#160;for&#160;something&#160;that&#160;doesn&#x27;t&#160;yet&#160;have&#160;a&#160;page&#160;but&#160;*would&#160;naturally&#160;live&#160;inside&#160;one*&#160;(a&#160;new&#160;section&#160;of&#160;the&#160;dashboard,&#160;a&#160;new&#160;card&#160;on&#160;the&#160;settings&#160;screen,&#160;a&#160;new&#160;step&#160;in&#160;an&#160;existing&#160;flow),&#160;it&#x27;s&#160;still&#160;sub-shape&#160;A.&#160;Mount&#160;the&#160;variants&#160;inside&#160;the&#160;host&#160;page.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>###&#160;Sub-shape&#160;B:&#160;a&#160;new&#160;page&#160;(last&#160;resort)</code> | Starts the section “Sub-shape B: a new page (last resort)”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>Only&#160;use&#160;this&#160;when&#160;the&#160;thing&#160;being&#160;prototyped&#160;genuinely&#160;has&#160;no&#160;existing&#160;page&#160;to&#160;live&#160;inside&#160;(e.g.&#160;an&#160;entirely&#160;new&#160;top-level&#160;surface,&#160;or&#160;a&#160;flow&#160;that&#160;can&#x27;t&#160;be&#160;embedded&#160;anywhere&#160;sensible).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>Create&#160;a&#160;**throwaway&#160;route**&#160;following&#160;whatever&#160;routing&#160;convention&#160;the&#160;project&#160;already&#160;uses.&#160;Don&#x27;t&#160;invent&#160;a&#160;new&#160;top-level&#160;structure.&#160;Name&#160;it&#160;so&#160;it&#x27;s&#160;obviously&#160;a&#160;prototype&#160;(e.g.&#160;include&#160;the&#160;word&#160;`prototype`&#160;in&#160;the&#160;path&#160;or&#160;filename).&#160;Same&#160;`?variant=`&#160;pattern.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>Before&#160;committing&#160;to&#160;sub-shape&#160;B,&#160;sanity-check:&#160;is&#160;there&#160;really&#160;no&#160;existing&#160;page&#160;this&#160;could&#160;be&#160;embedded&#160;in?&#160;An&#160;empty&#160;route&#160;hides&#160;design&#160;problems&#160;that&#160;a&#160;populated&#160;one&#160;would&#160;expose.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>In&#160;both&#160;sub-shapes&#160;the&#160;floating&#160;bottom&#160;bar&#160;is&#160;identical.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>##&#160;Process</code> | Starts the section “Process”. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>###&#160;1.&#160;State&#160;the&#160;question&#160;and&#160;pick&#160;N</code> | Starts the section “1. State the question and pick N”. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>Default&#160;to&#160;**3&#160;variants**.&#160;More&#160;than&#160;5&#160;stops&#160;being&#160;radically&#160;different&#160;and&#160;starts&#160;being&#160;noise,&#160;so&#160;cap&#160;there.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>Write&#160;down&#160;the&#160;plan&#160;in&#160;one&#160;line,&#160;in&#160;the&#160;prototype&#x27;s&#160;location&#160;or&#160;a&#160;top-of-file&#160;comment:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>&gt;&#160;&quot;Three&#160;variants&#160;of&#160;the&#160;settings&#160;page,&#160;switchable&#160;via&#160;`?variant=`,&#160;on&#160;the&#160;existing&#160;`/settings`&#160;route.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>This&#160;works&#160;whether&#160;the&#160;user&#160;is&#160;here&#160;to&#160;push&#160;back&#160;or&#160;not.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>###&#160;2.&#160;Generate&#160;radically&#160;different&#160;variants</code> | Starts the section “2. Generate radically different variants”. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>Draft&#160;each&#160;variant.&#160;Hold&#160;each&#160;one&#160;to:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>-&#160;The&#160;page&#x27;s&#160;purpose&#160;and&#160;the&#160;data&#160;it&#160;has&#160;access&#160;to.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L51"></a>51 | <code>-&#160;The&#160;project&#x27;s&#160;component&#160;library&#160;/&#160;styling&#160;system&#160;(TailwindCSS,&#160;shadcn,&#160;MUI,&#160;plain&#160;CSS,&#160;whatever).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L52"></a>52 | <code>-&#160;A&#160;clear&#160;exported&#160;component&#160;name,&#160;e.g.&#160;`VariantA`,&#160;`VariantB`,&#160;`VariantC`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L53"></a>53 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L54"></a>54 | <code>Variants&#160;must&#160;be&#160;**structurally&#160;different**:&#160;different&#160;layout,&#160;different&#160;information&#160;hierarchy,&#160;different&#160;primary&#160;affordance,&#160;not&#160;just&#160;different&#160;colours.&#160;Three&#160;slightly-tweaked&#160;card&#160;grids&#160;isn&#x27;t&#160;a&#160;UI&#160;prototype,&#160;it&#x27;s&#160;wallpaper.&#160;If&#160;two&#160;drafts&#160;come&#160;out&#160;too&#160;similar,&#160;redo&#160;one&#160;with&#160;explicit&#160;&quot;do&#160;not&#160;use&#160;a&#160;card&#160;grid&quot;&#160;guidance.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>###&#160;3.&#160;Wire&#160;them&#160;together</code> | Starts the section “3. Wire them together”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>Create&#160;a&#160;single&#160;switcher&#160;component&#160;on&#160;the&#160;route:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>```tsx</code> | Opens a literal example/code block. |
| <a id="L61"></a>61 | <code>//&#160;pseudo-code,&#160;adapt&#160;to&#160;the&#160;project&#x27;s&#160;framework</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L62"></a>62 | <code>const&#160;variant&#160;=&#160;searchParams.get(&#x27;variant&#x27;)&#160;??&#160;&#x27;A&#x27;;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L63"></a>63 | <code>return&#160;(</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L64"></a>64 | <code>&#160;&#160;&lt;&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;{variant&#160;===&#160;&#x27;A&#x27;&#160;&amp;&amp;&#160;&lt;VariantA&#160;{...data}&#160;/&gt;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;{variant&#160;===&#160;&#x27;B&#x27;&#160;&amp;&amp;&#160;&lt;VariantB&#160;{...data}&#160;/&gt;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;{variant&#160;===&#160;&#x27;C&#x27;&#160;&amp;&amp;&#160;&lt;VariantC&#160;{...data}&#160;/&gt;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&lt;PrototypeSwitcher&#160;variants={[&#x27;A&#x27;,&#x27;B&#x27;,&#x27;C&#x27;]}&#160;current={variant}&#160;/&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L69"></a>69 | <code>&#160;&#160;&lt;/&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L70"></a>70 | <code>);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L71"></a>71 | <code>```</code> | Closes the literal example/code block. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>For&#160;sub-shape&#160;A&#160;(existing&#160;page):&#160;keep&#160;all&#160;the&#160;existing&#160;data&#160;fetching&#160;above&#160;the&#160;switcher;&#160;only&#160;the&#160;rendered&#160;subtree&#160;changes&#160;per&#160;variant.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>For&#160;sub-shape&#160;B&#160;(new&#160;page):&#160;the&#160;throwaway&#160;route&#160;under&#160;`/prototype/&lt;name&gt;`&#160;mounts&#160;the&#160;same&#160;switcher.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L76"></a>76 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L77"></a>77 | <code>###&#160;4.&#160;Build&#160;the&#160;floating&#160;switcher</code> | Starts the section “4. Build the floating switcher”. |
| <a id="L78"></a>78 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L79"></a>79 | <code>A&#160;small&#160;fixed-position&#160;bar&#160;at&#160;the&#160;bottom-centre&#160;of&#160;the&#160;screen&#160;with&#160;three&#160;pieces:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L80"></a>80 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L81"></a>81 | <code>-&#160;**Left&#160;arrow**:&#160;cycles&#160;to&#160;the&#160;previous&#160;variant&#160;(wraps&#160;around).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L82"></a>82 | <code>-&#160;**Variant&#160;label**:&#160;shows&#160;the&#160;current&#160;variant&#160;key&#160;and,&#160;if&#160;the&#160;variant&#160;exports&#160;a&#160;name,&#160;that&#160;name&#160;too.&#160;e.g.&#160;`B&#160;(Sidebar&#160;layout)`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L83"></a>83 | <code>-&#160;**Right&#160;arrow**:&#160;cycles&#160;forward&#160;(wraps&#160;around).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L84"></a>84 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L85"></a>85 | <code>Behaviour:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L86"></a>86 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L87"></a>87 | <code>-&#160;Clicking&#160;an&#160;arrow&#160;updates&#160;the&#160;URL&#160;search&#160;param&#160;(use&#160;the&#160;framework&#x27;s&#160;router,&#160;e.g.&#160;`router.replace`&#160;on&#160;Next,&#160;`navigate`&#160;on&#160;React&#160;Router,&#160;etc)&#160;so&#160;the&#160;variant&#160;is&#160;shareable&#160;and&#160;reload-stable.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L88"></a>88 | <code>-&#160;Keyboard:&#160;`←`&#160;and&#160;`→`&#160;arrow&#160;keys&#160;also&#160;cycle.&#160;Don&#x27;t&#160;intercept&#160;arrow&#160;keys&#160;when&#160;an&#160;`&lt;input&gt;`,&#160;`&lt;textarea&gt;`,&#160;or&#160;`[contenteditable]`&#160;is&#160;focused.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L89"></a>89 | <code>-&#160;Visually&#160;distinct&#160;from&#160;the&#160;page&#160;(e.g.&#160;high-contrast&#160;pill,&#160;subtle&#160;shadow)&#160;so&#160;it&#x27;s&#160;obviously&#160;not&#160;part&#160;of&#160;the&#160;design&#160;being&#160;evaluated.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L90"></a>90 | <code>-&#160;Hidden&#160;in&#160;production&#160;builds:&#160;gate&#160;on&#160;`process.env.NODE_ENV&#160;!==&#160;&#x27;production&#x27;`&#160;or&#160;an&#160;equivalent&#160;check,&#160;so&#160;a&#160;stray&#160;prototype&#160;merge&#160;can&#x27;t&#160;ship&#160;the&#160;bar&#160;to&#160;users.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>Put&#160;the&#160;switcher&#160;in&#160;a&#160;single&#160;shared&#160;component&#160;so&#160;both&#160;sub-shapes&#160;can&#160;reuse&#160;it.&#160;Locate&#160;it&#160;wherever&#160;shared&#160;UI&#160;lives&#160;in&#160;the&#160;project.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L93"></a>93 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L94"></a>94 | <code>###&#160;5.&#160;Hand&#160;it&#160;over</code> | Starts the section “5. Hand it over”. |
| <a id="L95"></a>95 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L96"></a>96 | <code>Surface&#160;the&#160;URL&#160;(and&#160;the&#160;`?variant=`&#160;keys).&#160;The&#160;user&#160;will&#160;flip&#160;through&#160;whenever&#160;they&#160;get&#160;to&#160;it.&#160;The&#160;interesting&#160;feedback&#160;is&#160;usually&#160;**&quot;I&#160;want&#160;the&#160;header&#160;from&#160;B&#160;with&#160;the&#160;sidebar&#160;from&#160;C&quot;**,&#160;which&#160;is&#160;the&#160;actual&#160;design&#160;they&#160;want.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L97"></a>97 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L98"></a>98 | <code>###&#160;6.&#160;Capture&#160;the&#160;answer&#160;and&#160;clean&#160;up</code> | Starts the section “6. Capture the answer and clean up”. |
| <a id="L99"></a>99 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L100"></a>100 | <code>Once&#160;a&#160;variant&#160;has&#160;won,&#160;capture&#160;the&#160;answer&#160;(which&#160;variant&#160;and&#160;why),&#160;then&#160;capture&#160;the&#160;prototype&#160;the&#160;way&#160;the&#160;[SKILL](SKILL.md)&#160;describes.&#160;Fold&#160;the&#160;winner&#160;into&#160;the&#160;real&#160;code&#160;and&#160;move&#160;the&#160;rest&#160;onto&#160;the&#160;throwaway&#160;branch,&#160;not&#160;into&#160;main:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>-&#160;**Sub-shape&#160;A**:&#160;fold&#160;the&#160;winner&#160;into&#160;the&#160;existing&#160;page;&#160;drop&#160;the&#160;losing&#160;variants&#160;and&#160;the&#160;switcher&#160;from&#160;main.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L103"></a>103 | <code>-&#160;**Sub-shape&#160;B**:&#160;promote&#160;the&#160;winning&#160;variant&#160;to&#160;a&#160;real&#160;route;&#160;drop&#160;the&#160;throwaway&#160;route&#160;and&#160;the&#160;switcher&#160;from&#160;main.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L104"></a>104 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L105"></a>105 | <code>The&#160;full&#160;set&#160;of&#160;variants&#160;is&#160;the&#160;primary&#160;source,&#160;so&#160;it&#160;lands&#160;on&#160;the&#160;throwaway&#160;branch,&#160;not&#160;the&#160;bin,&#160;since&#160;variant&#160;components&#160;and&#160;the&#160;switcher&#160;left&#160;in&#160;the&#160;main&#160;branch&#160;rot&#160;fast&#160;and&#160;confuse&#160;the&#160;next&#160;reader.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L106"></a>106 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L107"></a>107 | <code>##&#160;Anti-patterns</code> | Starts the section “Anti-patterns”. |
| <a id="L108"></a>108 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L109"></a>109 | <code>-&#160;**Variants&#160;that&#160;differ&#160;only&#160;in&#160;colour&#160;or&#160;copy.**&#160;That&#x27;s&#160;a&#160;tweak,&#160;not&#160;a&#160;prototype.&#160;Real&#160;variants&#160;disagree&#160;about&#160;structure.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L110"></a>110 | <code>-&#160;**Sharing&#160;too&#160;much&#160;code&#160;between&#160;variants.**&#160;A&#160;shared&#160;`&lt;Header&gt;`&#160;is&#160;fine;&#160;a&#160;shared&#160;`&lt;Layout&gt;`&#160;defeats&#160;the&#160;point.&#160;Each&#160;variant&#160;should&#160;be&#160;free&#160;to&#160;throw&#160;out&#160;the&#160;layout.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L111"></a>111 | <code>-&#160;**Wiring&#160;variants&#160;to&#160;real&#160;mutations.**&#160;Read-only&#160;prototypes&#160;are&#160;fine.&#160;If&#160;a&#160;variant&#160;needs&#160;to&#160;mutate,&#160;point&#160;it&#160;at&#160;a&#160;stub:&#160;the&#160;question&#160;is&#160;&quot;what&#160;should&#160;this&#160;look&#160;like&quot;,&#160;not&#160;&quot;does&#160;the&#160;backend&#160;work&quot;.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L112"></a>112 | <code>-&#160;**Promoting&#160;the&#160;prototype&#160;directly&#160;to&#160;production.**&#160;The&#160;variant&#160;code&#160;was&#160;written&#160;under&#160;prototype&#160;constraints&#160;(no&#160;tests,&#160;minimal&#160;error&#160;handling).&#160;Rewrite&#160;it&#160;properly&#160;when&#160;you&#160;fold&#160;it&#160;in.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
