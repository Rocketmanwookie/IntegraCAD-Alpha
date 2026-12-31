# .agents/skills/tdd/tests.md

[Original file](../../../../../../.agents/skills/tdd/tests.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Good and Bad Tests. The companion lists its sections and direct file references.

Source SHA-256: `859f9e592c188fda4fc7277dd180e4ce9c7a2e13f6efe1f6f29eccc9d28c106a`. Size: 2,214 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/tdd/SKILL.md](SKILL.md.md) — literal reference on line 16.

## Document sections

- Good and Bad Tests
- Good Tests
- Bad Tests

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Good&#160;and&#160;Bad&#160;Tests</code> | Starts the section “Good and Bad Tests”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>##&#160;Good&#160;Tests</code> | Starts the section “Good Tests”. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>**Integration-style**:&#160;Test&#160;through&#160;real&#160;interfaces,&#160;not&#160;mocks&#160;of&#160;internal&#160;parts.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L8"></a>8 | <code>//&#160;GOOD:&#160;Tests&#160;observable&#160;behavior</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L9"></a>9 | <code>test(&quot;user&#160;can&#160;checkout&#160;with&#160;valid&#160;cart&quot;,&#160;async&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L10"></a>10 | <code>&#160;&#160;const&#160;cart&#160;=&#160;createCart();</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code>&#160;&#160;cart.add(product);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L12"></a>12 | <code>&#160;&#160;const&#160;result&#160;=&#160;await&#160;checkout(cart,&#160;paymentMethod);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>&#160;&#160;expect(result.status).toBe(&quot;confirmed&quot;);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code>```</code> | Closes the literal example/code block. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>Characteristics:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>-&#160;Tests&#160;behavior&#160;users/callers&#160;care&#160;about</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code>-&#160;Uses&#160;public&#160;API&#160;only</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>-&#160;Survives&#160;internal&#160;refactors</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;Describes&#160;WHAT,&#160;not&#160;HOW</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;One&#160;logical&#160;assertion&#160;per&#160;test</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>##&#160;Bad&#160;Tests</code> | Starts the section “Bad Tests”. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>**Implementation-detail&#160;tests**:&#160;Coupled&#160;to&#160;internal&#160;structure.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L29"></a>29 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L30"></a>30 | <code>//&#160;BAD:&#160;Tests&#160;implementation&#160;details</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>test(&quot;checkout&#160;calls&#160;paymentService.process&quot;,&#160;async&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code>&#160;&#160;const&#160;mockPayment&#160;=&#160;jest.mock(paymentService);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L33"></a>33 | <code>&#160;&#160;await&#160;checkout(cart,&#160;payment);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>&#160;&#160;expect(mockPayment.process).toHaveBeenCalledWith(cart.total);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L35"></a>35 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L36"></a>36 | <code>```</code> | Closes the literal example/code block. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>Red&#160;flags:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>-&#160;Mocking&#160;internal&#160;collaborators</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code>-&#160;Testing&#160;private&#160;methods</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;Asserting&#160;on&#160;call&#160;counts/order</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;Test&#160;breaks&#160;when&#160;refactoring&#160;without&#160;behavior&#160;change</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;Test&#160;name&#160;describes&#160;HOW&#160;not&#160;WHAT</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;Verifying&#160;through&#160;external&#160;means&#160;instead&#160;of&#160;interface</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L48"></a>48 | <code>//&#160;BAD:&#160;Bypasses&#160;interface&#160;to&#160;verify</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L49"></a>49 | <code>test(&quot;createUser&#160;saves&#160;to&#160;database&quot;,&#160;async&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L50"></a>50 | <code>&#160;&#160;await&#160;createUser({&#160;name:&#160;&quot;Alice&quot;&#160;});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L51"></a>51 | <code>&#160;&#160;const&#160;row&#160;=&#160;await&#160;db.query(&quot;SELECT&#160;*&#160;FROM&#160;users&#160;WHERE&#160;name&#160;=&#160;?&quot;,&#160;[&quot;Alice&quot;]);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>&#160;&#160;expect(row).toBeDefined();</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L53"></a>53 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>//&#160;GOOD:&#160;Verifies&#160;through&#160;interface</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L56"></a>56 | <code>test(&quot;createUser&#160;makes&#160;user&#160;retrievable&quot;,&#160;async&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L57"></a>57 | <code>&#160;&#160;const&#160;user&#160;=&#160;await&#160;createUser({&#160;name:&#160;&quot;Alice&quot;&#160;});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L58"></a>58 | <code>&#160;&#160;const&#160;retrieved&#160;=&#160;await&#160;getUser(user.id);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L59"></a>59 | <code>&#160;&#160;expect(retrieved.name).toBe(&quot;Alice&quot;);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L60"></a>60 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L61"></a>61 | <code>```</code> | Closes the literal example/code block. |
| <a id="L62"></a>62 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L63"></a>63 | <code>**Tautological&#160;tests**:&#160;Expected&#160;value&#160;restates&#160;the&#160;implementation,&#160;so&#160;the&#160;test&#160;passes&#160;by&#160;construction.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L64"></a>64 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L65"></a>65 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L66"></a>66 | <code>//&#160;BAD:&#160;Expected&#160;value&#160;is&#160;recomputed&#160;the&#160;way&#160;the&#160;code&#160;computes&#160;it</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L67"></a>67 | <code>test(&quot;calculateTotal&#160;sums&#160;line&#160;items&quot;,&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L68"></a>68 | <code>&#160;&#160;const&#160;items&#160;=&#160;[{&#160;price:&#160;10&#160;},&#160;{&#160;price:&#160;5&#160;}];</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L69"></a>69 | <code>&#160;&#160;const&#160;expected&#160;=&#160;items.reduce((sum,&#160;i)&#160;=&gt;&#160;sum&#160;+&#160;i.price,&#160;0);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L70"></a>70 | <code>&#160;&#160;expect(calculateTotal(items)).toBe(expected);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L71"></a>71 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>//&#160;GOOD:&#160;Expected&#160;value&#160;is&#160;an&#160;independent,&#160;known&#160;literal</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L74"></a>74 | <code>test(&quot;calculateTotal&#160;sums&#160;line&#160;items&quot;,&#160;()&#160;=&gt;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L75"></a>75 | <code>&#160;&#160;expect(calculateTotal([{&#160;price:&#160;10&#160;},&#160;{&#160;price:&#160;5&#160;}])).toBe(15);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L76"></a>76 | <code>});</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L77"></a>77 | <code>```</code> | Closes the literal example/code block. |
