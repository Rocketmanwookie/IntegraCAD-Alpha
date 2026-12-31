# .agents/skills/domain-modeling/SKILL.md

[Original file](../../../../../../.agents/skills/domain-modeling/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Domain Modeling. The companion lists its sections and direct file references.

Source SHA-256: `d0ad21ef16c6d77ef309b24916c4a0fa38f54fed61b9ec07d31e6f26ac967092`. Size: 3,426 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [.agents/skills/domain-modeling/ADR-FORMAT.md](ADR-FORMAT.md.md) — literal reference on line 74.
- [.agents/skills/domain-modeling/GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md.md) — literal reference on line 62.
- [GLOSSARY.md](../../../GLOSSARY.md.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Domain Modeling
- File structure
- During the session
- Challenge against the glossary
- Sharpen fuzzy language
- Discuss concrete scenarios
- Cross-reference with code
- Update GLOSSARY.md inline
- Offer ADRs sparingly

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;domain-modeling</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Build&#160;and&#160;sharpen&#160;a&#160;project&#x27;s&#160;domain&#160;model.&#160;Use&#160;when&#160;discussing&#160;codebase&#160;terminology,&#160;writing&#160;or&#160;editing&#160;a&#160;GLOSSARY.md,&#160;or&#160;recording&#160;or&#160;editing&#160;an&#160;ADR.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>#&#160;Domain&#160;Modeling</code> | Starts the section “Domain Modeling”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>Actively&#160;build&#160;and&#160;sharpen&#160;the&#160;project&#x27;s&#160;domain&#160;model&#160;as&#160;you&#160;design.&#160;This&#160;is&#160;the&#160;*active*&#160;discipline:&#160;challenging&#160;terms,&#160;inventing&#160;edge-case&#160;scenarios,&#160;and&#160;writing&#160;the&#160;glossary&#160;and&#160;decisions&#160;down&#160;the&#160;moment&#160;they&#160;crystallise.&#160;(Merely&#160;*reading*&#160;`GLOSSARY.md`&#160;for&#160;vocabulary&#160;is&#160;not&#160;this&#160;skill:&#160;that&#x27;s&#160;a&#160;one-line&#160;habit&#160;any&#160;skill&#160;can&#160;do.&#160;This&#160;skill&#160;is&#160;for&#160;when&#160;you&#x27;re&#160;changing&#160;the&#160;model,&#160;not&#160;just&#160;consuming&#160;it.)</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>##&#160;File&#160;structure</code> | Starts the section “File structure”. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>Most&#160;repos&#160;have&#160;a&#160;single&#160;[bounded&#160;context](https://martinfowler.com/bliki/BoundedContext.html),&#160;in&#160;the&#160;DDD&#160;sense:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L14"></a>14 | <code>```</code> | Opens a literal example/code block. |
| <a id="L15"></a>15 | <code>/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L16"></a>16 | <code>├──&#160;GLOSSARY.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code>├──&#160;docs/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L18"></a>18 | <code>│&#160;&#160;&#160;└──&#160;adr/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;├──&#160;0001-event-sourced-orders.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;└──&#160;0002-postgres-for-write-model.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L21"></a>21 | <code>└──&#160;src/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>```</code> | Closes the literal example/code block. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>If&#160;a&#160;`GLOSSARY-MAP.md`&#160;exists&#160;at&#160;the&#160;root,&#160;the&#160;repo&#160;has&#160;multiple&#160;contexts.&#160;The&#160;map&#160;points&#160;to&#160;where&#160;each&#160;one&#160;lives:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>```</code> | Opens a literal example/code block. |
| <a id="L27"></a>27 | <code>/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L28"></a>28 | <code>├──&#160;GLOSSARY-MAP.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L29"></a>29 | <code>├──&#160;docs/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L30"></a>30 | <code>│&#160;&#160;&#160;└──&#160;adr/&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;←&#160;system-wide&#160;decisions</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>├──&#160;src/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code>│&#160;&#160;&#160;├──&#160;ordering/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L33"></a>33 | <code>│&#160;&#160;&#160;│&#160;&#160;&#160;├──&#160;GLOSSARY.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>│&#160;&#160;&#160;│&#160;&#160;&#160;└──&#160;docs/adr/&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;←&#160;context-specific&#160;decisions</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L35"></a>35 | <code>│&#160;&#160;&#160;└──&#160;billing/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L36"></a>36 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;├──&#160;GLOSSARY.md</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L37"></a>37 | <code>│&#160;&#160;&#160;&#160;&#160;&#160;&#160;└──&#160;docs/adr/</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L38"></a>38 | <code>```</code> | Closes the literal example/code block. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>Create&#160;files&#160;lazily:&#160;only&#160;when&#160;you&#160;have&#160;something&#160;to&#160;write.&#160;If&#160;no&#160;`GLOSSARY.md`&#160;exists,&#160;create&#160;one&#160;when&#160;the&#160;first&#160;term&#160;is&#160;resolved.&#160;If&#160;no&#160;`docs/adr/`&#160;exists,&#160;create&#160;it&#160;when&#160;the&#160;first&#160;ADR&#160;is&#160;needed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>##&#160;During&#160;the&#160;session</code> | Starts the section “During the session”. |
| <a id="L43"></a>43 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L44"></a>44 | <code>###&#160;Challenge&#160;against&#160;the&#160;glossary</code> | Starts the section “Challenge against the glossary”. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>When&#160;the&#160;user&#160;uses&#160;a&#160;term&#160;that&#160;conflicts&#160;with&#160;the&#160;existing&#160;language&#160;in&#160;`GLOSSARY.md`,&#160;call&#160;it&#160;out&#160;immediately.&#160;&quot;Your&#160;glossary&#160;defines&#160;&#x27;cancellation&#x27;&#160;as&#160;X,&#160;but&#160;you&#160;seem&#160;to&#160;mean&#160;Y.&#160;Which&#160;is&#160;it?&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>###&#160;Sharpen&#160;fuzzy&#160;language</code> | Starts the section “Sharpen fuzzy language”. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>When&#160;the&#160;user&#160;uses&#160;vague&#160;or&#160;overloaded&#160;terms,&#160;propose&#160;a&#160;precise&#160;canonical&#160;term.&#160;&quot;You&#x27;re&#160;saying&#160;&#x27;account&#x27;:&#160;do&#160;you&#160;mean&#160;the&#160;Customer&#160;or&#160;the&#160;User?&#160;Those&#160;are&#160;different&#160;things.&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L52"></a>52 | <code>###&#160;Discuss&#160;concrete&#160;scenarios</code> | Starts the section “Discuss concrete scenarios”. |
| <a id="L53"></a>53 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L54"></a>54 | <code>When&#160;domain&#160;relationships&#160;are&#160;being&#160;discussed,&#160;stress-test&#160;them&#160;with&#160;specific&#160;scenarios.&#160;Invent&#160;scenarios&#160;that&#160;probe&#160;edge&#160;cases&#160;and&#160;force&#160;the&#160;user&#160;to&#160;be&#160;precise&#160;about&#160;the&#160;boundaries&#160;between&#160;concepts.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>###&#160;Cross-reference&#160;with&#160;code</code> | Starts the section “Cross-reference with code”. |
| <a id="L57"></a>57 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L58"></a>58 | <code>When&#160;the&#160;user&#160;states&#160;how&#160;something&#160;works,&#160;check&#160;whether&#160;the&#160;code&#160;agrees.&#160;If&#160;you&#160;find&#160;a&#160;contradiction,&#160;surface&#160;it:&#160;&quot;Your&#160;code&#160;cancels&#160;entire&#160;Orders,&#160;but&#160;you&#160;just&#160;said&#160;partial&#160;cancellation&#160;is&#160;possible.&#160;Which&#160;is&#160;right?&quot;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>###&#160;Update&#160;GLOSSARY.md&#160;inline</code> | Starts the section “Update GLOSSARY.md inline”. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>When&#160;a&#160;term&#160;is&#160;resolved,&#160;update&#160;`GLOSSARY.md`&#160;right&#160;there.&#160;Don&#x27;t&#160;batch&#160;these&#160;up:&#160;capture&#160;them&#160;as&#160;they&#160;happen.&#160;Use&#160;the&#160;format&#160;in&#160;[GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>`GLOSSARY.md`&#160;should&#160;be&#160;totally&#160;devoid&#160;of&#160;implementation&#160;details.&#160;Do&#160;not&#160;treat&#160;`GLOSSARY.md`&#160;as&#160;a&#160;spec,&#160;a&#160;scratch&#160;pad,&#160;or&#160;a&#160;repository&#160;for&#160;implementation&#160;decisions.&#160;It&#160;is&#160;a&#160;glossary&#160;and&#160;nothing&#160;else.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L65"></a>65 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L66"></a>66 | <code>###&#160;Offer&#160;ADRs&#160;sparingly</code> | Starts the section “Offer ADRs sparingly”. |
| <a id="L67"></a>67 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L68"></a>68 | <code>Only&#160;offer&#160;to&#160;create&#160;an&#160;ADR&#160;when&#160;all&#160;three&#160;are&#160;true:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>1.&#160;**Hard&#160;to&#160;reverse**:&#160;the&#160;cost&#160;of&#160;changing&#160;your&#160;mind&#160;later&#160;is&#160;meaningful</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L71"></a>71 | <code>2.&#160;**Surprising&#160;without&#160;context**:&#160;a&#160;future&#160;reader&#160;will&#160;wonder&#160;&quot;why&#160;did&#160;they&#160;do&#160;it&#160;this&#160;way?&quot;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L72"></a>72 | <code>3.&#160;**The&#160;result&#160;of&#160;a&#160;real&#160;trade-off**:&#160;there&#160;were&#160;genuine&#160;alternatives&#160;and&#160;you&#160;picked&#160;one&#160;for&#160;specific&#160;reasons</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L73"></a>73 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L74"></a>74 | <code>If&#160;any&#160;of&#160;the&#160;three&#160;is&#160;missing,&#160;skip&#160;the&#160;ADR.&#160;Use&#160;the&#160;format&#160;in&#160;[ADR-FORMAT.md](./ADR-FORMAT.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
