# .agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh

[Original file](../../../../../../../.agents/skills/diagnosing-bugs/scripts/hitl-loop.template.sh) · [All files](../../../../../FILE_GUIDE.md)

## What it is and what it does

Repository text/configuration file; its original content and line explanations follow.

Source SHA-256: `35103539fc36873eea36074769ad454f9379d6fc8b2dc0e26ce987fd3bfe5503`. Size: 1,316 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/diagnosing-bugs/SKILL.md](../SKILL.md.md) — literal reference on line 35.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#!/usr/bin/env&#160;bash</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L2"></a>2 | <code>#&#160;Human-in-the-loop&#160;reproduction&#160;loop.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L3"></a>3 | <code>#&#160;Copy&#160;this&#160;file,&#160;edit&#160;the&#160;steps&#160;below,&#160;and&#160;run&#160;it.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L4"></a>4 | <code>#&#160;The&#160;agent&#160;runs&#160;the&#160;script;&#160;the&#160;user&#160;follows&#160;prompts&#160;in&#160;their&#160;terminal.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L5"></a>5 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L6"></a>6 | <code>#&#160;Usage:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L7"></a>7 | <code>#&#160;&#160;&#160;bash&#160;hitl-loop.template.sh</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L8"></a>8 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L9"></a>9 | <code>#&#160;Two&#160;helpers:</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L10"></a>10 | <code>#&#160;&#160;&#160;step&#160;&quot;&lt;instruction&gt;&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;→&#160;show&#160;instruction,&#160;wait&#160;for&#160;Enter</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L11"></a>11 | <code>#&#160;&#160;&#160;capture&#160;VAR&#160;&quot;&lt;question&gt;&quot;&#160;&#160;&#160;&#160;&#160;&#160;→&#160;show&#160;question,&#160;read&#160;response&#160;into&#160;VAR</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L12"></a>12 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L13"></a>13 | <code>#&#160;At&#160;the&#160;end,&#160;captured&#160;values&#160;are&#160;printed&#160;as&#160;KEY=VALUE&#160;for&#160;the&#160;agent&#160;to&#160;parse.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L14"></a>14 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L15"></a>15 | <code>#&#160;`capture`&#160;prints&#160;its&#160;value&#160;back&#160;to&#160;the&#160;terminal,&#160;where&#160;the&#160;agent&#160;reads&#160;it,</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L16"></a>16 | <code>#&#160;so&#160;capture&#160;observations,&#160;and&#160;leave&#160;signing&#160;in&#160;to&#160;the&#160;user&#160;as&#160;a&#160;`step`.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>set&#160;-euo&#160;pipefail</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>step()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L21"></a>21 | <code>&#160;&#160;printf&#160;&#x27;\n&gt;&gt;&gt;&#160;%s\n&#x27;&#160;&quot;$1&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L22"></a>22 | <code>&#160;&#160;read&#160;-r&#160;-p&#160;&quot;&#160;&#160;&#160;&#160;[Enter&#160;when&#160;done]&#160;&quot;&#160;_</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L23"></a>23 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>capture()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L26"></a>26 | <code>&#160;&#160;local&#160;var=&quot;$1&quot;&#160;question=&quot;$2&quot;&#160;answer</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L27"></a>27 | <code>&#160;&#160;printf&#160;&#x27;\n&gt;&gt;&gt;&#160;%s\n&#x27;&#160;&quot;$question&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L28"></a>28 | <code>&#160;&#160;read&#160;-r&#160;-p&#160;&quot;&#160;&#160;&#160;&#160;&gt;&#160;&quot;&#160;answer</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L29"></a>29 | <code>&#160;&#160;printf&#160;-v&#160;&quot;$var&quot;&#160;&#x27;%s&#x27;&#160;&quot;$answer&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L30"></a>30 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>#&#160;---&#160;edit&#160;below&#160;---------------------------------------------------------</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>step&#160;&quot;Open&#160;the&#160;app&#160;at&#160;http://localhost:3000&#160;and&#160;sign&#160;in.&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>capture&#160;ERRORED&#160;&quot;Click&#160;the&#160;&#x27;Export&#x27;&#160;button.&#160;Did&#160;it&#160;throw&#160;an&#160;error?&#160;(y/n)&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>capture&#160;ERROR_MSG&#160;&quot;Paste&#160;the&#160;error&#160;message&#160;(or&#160;&#x27;none&#x27;):&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>#&#160;---&#160;edit&#160;above&#160;---------------------------------------------------------</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>printf&#160;&#x27;\n---&#160;Captured&#160;---\n&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L43"></a>43 | <code>printf&#160;&#x27;ERRORED=%s\n&#x27;&#160;&quot;$ERRORED&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L44"></a>44 | <code>printf&#160;&#x27;ERROR_MSG=%s\n&#x27;&#160;&quot;$ERROR_MSG&quot;</code> | Literal repository text; its content is preserved in the source column. |
