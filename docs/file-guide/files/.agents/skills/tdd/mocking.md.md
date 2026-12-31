# .agents/skills/tdd/mocking.md

[Original file](../../../../../../.agents/skills/tdd/mocking.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: When to Mock. The companion lists its sections and direct file references.

Source SHA-256: `3ceb807fdf4a47d6a93d4d9a891e5ba6d362a6247bd08adc451feebfc17361ef`. Size: 1,481 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/tdd/SKILL.md](SKILL.md.md) — literal reference on line 16.

## Document sections

- When to Mock
- Designing for Mockability

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;When&#160;to&#160;Mock</code> | Starts the section “When to Mock”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Mock&#160;at&#160;**system&#160;boundaries**&#160;only:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>-&#160;External&#160;APIs&#160;(payment,&#160;email,&#160;etc.)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code>-&#160;Databases&#160;(sometimes&#160;-&#160;prefer&#160;test&#160;DB)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L7"></a>7 | <code>-&#160;Time/randomness</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;File&#160;system&#160;(sometimes)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>Don&#x27;t&#160;mock:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>-&#160;Your&#160;own&#160;classes/modules</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>-&#160;Internal&#160;collaborators</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;Anything&#160;you&#160;control</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>##&#160;Designing&#160;for&#160;Mockability</code> | Starts the section “Designing for Mockability”. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>At&#160;system&#160;boundaries,&#160;design&#160;interfaces&#160;that&#160;are&#160;easy&#160;to&#160;mock:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>**1.&#160;Use&#160;dependency&#160;injection**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>Pass&#160;external&#160;dependencies&#160;in&#160;rather&#160;than&#160;creating&#160;them&#160;internally:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L25"></a>25 | <code>//&#160;Easy&#160;to&#160;mock</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L26"></a>26 | <code>function&#160;processPayment(order,&#160;paymentClient)&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L27"></a>27 | <code>&#160;&#160;return&#160;paymentClient.charge(order.total);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L28"></a>28 | <code>}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>//&#160;Hard&#160;to&#160;mock</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>function&#160;processPayment(order)&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code>&#160;&#160;const&#160;client&#160;=&#160;new&#160;StripeClient(process.env.STRIPE_KEY);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L33"></a>33 | <code>&#160;&#160;return&#160;client.charge(order.total);</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L35"></a>35 | <code>```</code> | Closes the literal example/code block. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>**2.&#160;Prefer&#160;SDK-style&#160;interfaces&#160;over&#160;generic&#160;fetchers**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>Create&#160;specific&#160;functions&#160;for&#160;each&#160;external&#160;operation&#160;instead&#160;of&#160;one&#160;generic&#160;function&#160;with&#160;conditional&#160;logic:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>```typescript</code> | Opens a literal example/code block. |
| <a id="L42"></a>42 | <code>//&#160;GOOD:&#160;Each&#160;function&#160;is&#160;independently&#160;mockable</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L43"></a>43 | <code>const&#160;api&#160;=&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L44"></a>44 | <code>&#160;&#160;getUser:&#160;(id)&#160;=&gt;&#160;fetch(`/users/${id}`),</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L45"></a>45 | <code>&#160;&#160;getOrders:&#160;(userId)&#160;=&gt;&#160;fetch(`/users/${userId}/orders`),</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L46"></a>46 | <code>&#160;&#160;createOrder:&#160;(data)&#160;=&gt;&#160;fetch(&#x27;/orders&#x27;,&#160;{&#160;method:&#160;&#x27;POST&#x27;,&#160;body:&#160;data&#160;}),</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L47"></a>47 | <code>};</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>//&#160;BAD:&#160;Mocking&#160;requires&#160;conditional&#160;logic&#160;inside&#160;the&#160;mock</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L50"></a>50 | <code>const&#160;api&#160;=&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L51"></a>51 | <code>&#160;&#160;fetch:&#160;(endpoint,&#160;options)&#160;=&gt;&#160;fetch(endpoint,&#160;options),</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L52"></a>52 | <code>};</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L53"></a>53 | <code>```</code> | Closes the literal example/code block. |
| <a id="L54"></a>54 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L55"></a>55 | <code>The&#160;SDK&#160;approach&#160;means:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code>-&#160;Each&#160;mock&#160;returns&#160;one&#160;specific&#160;shape</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L57"></a>57 | <code>-&#160;No&#160;conditional&#160;logic&#160;in&#160;test&#160;setup</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L58"></a>58 | <code>-&#160;Easier&#160;to&#160;see&#160;which&#160;endpoints&#160;a&#160;test&#160;exercises</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L59"></a>59 | <code>-&#160;Type&#160;safety&#160;per&#160;endpoint</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
