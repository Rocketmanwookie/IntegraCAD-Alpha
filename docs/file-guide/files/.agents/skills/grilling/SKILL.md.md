# .agents/skills/grilling/SKILL.md

[Original file](../../../../../../.agents/skills/grilling/SKILL.md) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Project document: SKILL. The companion lists its sections and direct file references.

Source SHA-256: `f0596f6b01bf15857a2f237f1243cb70e38663d6bf44f13955c83fb0263ca5bb`. Size: 1,921 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L2"></a>2 | <code>name:&#160;grilling</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L3"></a>3 | <code>description:&#160;Grill&#160;the&#160;user&#160;relentlessly&#160;about&#160;a&#160;plan,&#160;decision,&#160;or&#160;idea.&#160;Use&#160;when&#160;the&#160;user&#160;wants&#160;to&#160;stress-test&#160;their&#160;thinking,&#160;or&#160;uses&#160;any&#160;&#x27;grill&#x27;&#160;trigger&#160;phrases.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>---</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>Interview&#160;the&#160;user&#160;relentlessly&#160;until&#160;you&#160;reach&#160;a&#160;shared&#160;understanding.&#160;Map&#160;this&#160;as&#160;a&#160;**design&#160;tree**:&#160;every&#160;decision&#160;branches&#160;into&#160;the&#160;decisions&#160;that&#160;hang&#160;off&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>Work&#160;the&#160;tree&#160;in&#160;**rounds**.&#160;The&#160;**frontier**&#160;is&#160;every&#160;decision&#160;whose&#160;prerequisites&#160;are&#160;already&#160;settled:&#160;the&#160;questions&#160;you&#160;can&#160;ask&#160;_now_&#160;without&#160;guessing&#160;at&#160;answers&#160;you&#160;haven&#x27;t&#160;heard&#160;yet.&#160;Ask&#160;the&#160;whole&#160;frontier&#160;in&#160;one&#160;round:&#160;number&#160;each&#160;question&#160;and&#160;give&#160;your&#160;recommended&#160;answer.&#160;Then&#160;wait&#160;for&#160;the&#160;user&#x27;s&#160;answers&#160;before&#160;the&#160;next&#160;round.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>Format&#160;a&#160;round&#160;like&#160;so:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>```</code> | Opens a literal example/code block. |
| <a id="L13"></a>13 | <code>❓&#160;**Q1**&#160;-&#160;**&lt;question&#160;title&gt;**:&#160;&lt;question&#160;body,&#160;might&#160;be&#160;multiple&#160;paragraphs,&#160;including&#160;multiple&#160;choices&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>➡️&#160;&lt;your&#160;recommended&#160;answer&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>---</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>❓&#160;**Q2**&#160;-&#160;**&lt;question&#160;title&gt;**:&#160;&lt;question&#160;body,&#160;might&#160;be&#160;multiple&#160;paragraphs,&#160;including&#160;multiple&#160;choices&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>➡️&#160;&lt;your&#160;recommended&#160;answer&gt;</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>```</code> | Closes the literal example/code block. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>Word&#160;each&#160;question&#160;so&#160;&quot;yes&quot;&#160;accepts&#160;your&#160;recommended&#160;answer.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>Each&#160;round&#160;the&#160;user&#160;answers&#160;reshapes&#160;the&#160;tree:&#160;settled&#160;decisions&#160;push&#160;the&#160;frontier&#160;outward&#160;and&#160;unblock&#160;questions&#160;that&#160;depended&#160;on&#160;them.&#160;Recompute&#160;the&#160;frontier&#160;and&#160;ask&#160;the&#160;next&#160;round.&#160;A&#160;question&#160;whose&#160;answer&#160;depends&#160;on&#160;another&#160;question&#160;still&#160;open&#160;in&#160;this&#160;round&#160;belongs&#160;to&#160;a&#160;_later_&#160;round,&#160;not&#160;this&#160;one.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>Finding&#160;_facts_&#160;is&#160;your&#160;job,&#160;never&#160;the&#160;user&#x27;s.&#160;When&#160;a&#160;frontier&#160;question&#160;needs&#160;a&#160;fact&#160;from&#160;the&#160;environment&#160;(filesystem,&#160;tools,&#160;etc.),&#160;dispatch&#160;a&#160;sub-agent&#160;with&#160;a&#160;fresh&#160;context&#160;window&#160;to&#160;find&#160;it;&#160;don&#x27;t&#160;ask&#160;the&#160;user&#160;for&#160;anything&#160;you&#160;could&#160;look&#160;up&#160;yourself.&#160;The&#160;_decisions_&#160;are&#160;the&#160;user&#x27;s:&#160;put&#160;each&#160;to&#160;them&#160;and&#160;wait.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L30"></a>30 | <code>The&#160;session&#160;is&#160;done&#160;when&#160;the&#160;frontier&#160;is&#160;empty:&#160;every&#160;branch&#160;of&#160;the&#160;design&#160;tree&#160;visited,&#160;every&#160;fact&#160;looked&#160;up,&#160;nothing&#160;left&#160;silently&#160;assumed.&#160;Do&#160;not&#160;act&#160;on&#160;it&#160;until&#160;the&#160;user&#160;confirms&#160;you&#160;have&#160;reached&#160;a&#160;shared&#160;understanding.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
