# .agents/skills/wizard/template.sh

[Original file](../../../../../../.agents/skills/wizard/template.sh) · [All files](../../../../FILE_GUIDE.md)

## What it is and what it does

Repository text/configuration file; its original content and line explanations follow.

Source SHA-256: `50acbae873cab02ded55e61be817275b83fad4e7f562b2aea49719fe2920dd64`. Size: 10,144 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [.agents/skills/wizard/SKILL.md](SKILL.md.md) — literal reference on line 10.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#!/usr/bin/env&#160;bash</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L2"></a>2 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L3"></a>3 | <code>#&#160;A&#160;wizard&#160;walks&#160;a&#160;human&#160;through&#160;a&#160;manual&#160;procedure,&#160;step&#160;by&#160;step.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L4"></a>4 | <code>#&#160;Generated&#160;by&#160;the&#160;/wizard&#160;skill.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L5"></a>5 | <code>#</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L6"></a>6 | <code>#&#160;Everything&#160;above&#160;the&#160;&quot;STAGES&quot;&#160;marker&#160;is&#160;the&#160;wizard&#160;library:&#160;do&#160;not&#160;hand-edit</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L7"></a>7 | <code>#&#160;it.&#160;Author&#160;the&#160;per-step&#160;stages&#160;below&#160;the&#160;marker.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>set&#160;-euo&#160;pipefail</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>#&#160;──────────────────────────────────────────────────────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L12"></a>12 | <code>#&#160;Wizard&#160;library:&#160;delightful,&#160;consistent&#160;UX,&#160;identical&#160;across&#160;every&#160;wizard.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L13"></a>13 | <code>#&#160;──────────────────────────────────────────────────────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>if&#160;[[&#160;-t&#160;1&#160;]]&#160;&amp;&amp;&#160;command&#160;-v&#160;tput&#160;&gt;/dev/null&#160;2&gt;&amp;1&#160;&amp;&amp;&#160;[[&#160;&quot;$(tput&#160;colors&#160;2&gt;/dev/null&#160;&#124;&#124;&#160;echo&#160;0)&quot;&#160;-ge&#160;8&#160;]];&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L16"></a>16 | <code>&#160;&#160;BOLD=$(tput&#160;bold&#160;&#124;&#124;&#160;true);&#160;DIM=$(tput&#160;dim&#160;&#124;&#124;&#160;printf&#160;&#x27;\033[2m&#x27;);&#160;RESET=$(tput&#160;sgr0&#160;&#124;&#124;&#160;true)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L17"></a>17 | <code>&#160;&#160;BLUE=$(tput&#160;setaf&#160;4&#160;&#124;&#124;&#160;true);&#160;GREEN=$(tput&#160;setaf&#160;2&#160;&#124;&#124;&#160;true);&#160;YELLOW=$(tput&#160;setaf&#160;3&#160;&#124;&#124;&#160;true)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L18"></a>18 | <code>else</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L19"></a>19 | <code>&#160;&#160;BOLD=&quot;&quot;;&#160;DIM=&quot;&quot;;&#160;RESET=&quot;&quot;;&#160;BLUE=&quot;&quot;;&#160;GREEN=&quot;&quot;;&#160;YELLOW=&quot;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L20"></a>20 | <code>fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>#&#160;Author&#160;sets&#160;this&#160;at&#160;the&#160;top&#160;of&#160;the&#160;stages&#160;section.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L23"></a>23 | <code>TOTAL_STAGES=0</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>_STAGE_INDEX=0</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L26"></a>26 | <code>ENV_FILE=&quot;${ENV_FILE:-.env}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L27"></a>27 | <code>WRITTEN_ENV=()&#160;&#160;&#160;&#160;#&#160;KEYs&#160;written&#160;to&#160;ENV_FILE&#160;this&#160;run</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L28"></a>28 | <code>WRITTEN_SECRET=()&#160;#&#160;secret&#160;NAMEs&#160;set&#160;this&#160;run</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L29"></a>29 | <code>SKIPPED=()&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;things&#160;we&#160;couldn&#x27;t&#160;do&#160;(e.g.&#160;gh&#160;missing)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L30"></a>30 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L31"></a>31 | <code>#&#160;_clear&#160;wipes&#160;the&#160;terminal&#160;so&#160;only&#160;the&#160;current&#160;step&#160;is&#160;on&#160;screen.&#160;No-op&#160;when</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L32"></a>32 | <code>#&#160;output&#160;isn&#x27;t&#160;a&#160;terminal,&#160;so&#160;piped&#160;logs&#160;stay&#160;readable.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L33"></a>33 | <code>_clear()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L34"></a>34 | <code>&#160;&#160;[[&#160;-t&#160;1&#160;]]&#160;&#124;&#124;&#160;return&#160;0</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L35"></a>35 | <code>&#160;&#160;if&#160;command&#160;-v&#160;tput&#160;&gt;/dev/null&#160;2&gt;&amp;1&#160;&amp;&amp;&#160;tput&#160;clear&#160;2&gt;/dev/null;&#160;then&#160;return&#160;0;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L36"></a>36 | <code>&#160;&#160;printf&#160;&#x27;\033[2J\033[3J\033[H&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L37"></a>37 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>#&#160;banner&#160;&quot;Title&quot;&#160;shows&#160;the&#160;opening&#160;frame:&#160;what&#160;this&#160;wizard&#160;does.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L40"></a>40 | <code>banner()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L41"></a>41 | <code>&#160;&#160;_clear</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L42"></a>42 | <code>&#160;&#160;printf&#160;&#x27;\n%s%s&#160;&#160;%s%s\n&#x27;&#160;&quot;$BOLD&quot;&#160;&quot;$BLUE&quot;&#160;&quot;$1&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L43"></a>43 | <code>&#160;&#160;printf&#160;&#x27;%s&#160;&#160;%s&#160;stages%s\n\n&#x27;&#160;&quot;$DIM&quot;&#160;&quot;$TOTAL_STAGES&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L44"></a>44 | <code>&#160;&#160;printf&#160;&#x27;%s&#160;&#160;You&#160;drive&#160;the&#160;browser;&#160;this&#160;wizard&#160;tells&#160;you&#160;exactly&#160;what&#160;to&#160;do&#160;and\n&#x27;&#160;&quot;$DIM&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L45"></a>45 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;captures&#160;the&#160;values&#160;you&#160;copy&#160;back.&#160;Stop&#160;any&#160;time&#160;with&#160;Ctrl-C&#160;and&#160;re-run\n&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L46"></a>46 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;later,&#160;since&#160;it&#160;remembers&#160;values&#160;already&#160;saved.%s\n&#x27;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L47"></a>47 | <code>&#160;&#160;pause&#160;&quot;Ready&#160;to&#160;start?&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L48"></a>48 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>#&#160;stage&#160;&quot;Name&quot;&#160;clears&#160;the&#160;screen,&#160;then&#160;announces&#160;a&#160;stage&#160;and&#160;shows&#160;progress.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L51"></a>51 | <code>#&#160;Clearing&#160;keeps&#160;only&#160;the&#160;current&#160;step&#160;on&#160;screen.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L52"></a>52 | <code>stage()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L53"></a>53 | <code>&#160;&#160;_clear</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L54"></a>54 | <code>&#160;&#160;_STAGE_INDEX=$((_STAGE_INDEX&#160;+&#160;1))</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L55"></a>55 | <code>&#160;&#160;printf&#160;&#x27;\n%s%s▸&#160;Stage&#160;%s/%s&#160;·&#160;%s%s\n&#x27;&#160;\</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&quot;$BOLD&quot;&#160;&quot;$BLUE&quot;&#160;&quot;$_STAGE_INDEX&quot;&#160;&quot;$TOTAL_STAGES&quot;&#160;&quot;$1&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L57"></a>57 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L58"></a>58 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L59"></a>59 | <code>#&#160;say&#160;&quot;...&quot;&#160;prints&#160;a&#160;plain&#160;instruction&#160;line.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L60"></a>60 | <code>say()&#160;&#160;{&#160;printf&#160;&#x27;&#160;&#160;%s\n&#x27;&#160;&quot;$1&quot;;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L61"></a>61 | <code>#&#160;step&#160;&quot;...&quot;&#160;is&#160;a&#160;numbered-feeling&#160;action&#160;the&#160;human&#160;takes&#160;in&#160;the&#160;browser.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L62"></a>62 | <code>step()&#160;{&#160;printf&#160;&#x27;&#160;&#160;%s•%s&#160;%s\n&#x27;&#160;&quot;$BLUE&quot;&#160;&quot;$RESET&quot;&#160;&quot;$1&quot;;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L63"></a>63 | <code>note()&#160;{&#160;printf&#160;&#x27;&#160;&#160;%s%s%s\n&#x27;&#160;&quot;$DIM&quot;&#160;&quot;$1&quot;&#160;&quot;$RESET&quot;;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L64"></a>64 | <code>warn()&#160;{&#160;printf&#160;&#x27;&#160;&#160;%s⚠&#160;%s%s\n&#x27;&#160;&quot;$YELLOW&quot;&#160;&quot;$1&quot;&#160;&quot;$RESET&quot;;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L65"></a>65 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L66"></a>66 | <code>#&#160;open_url&#160;URL&#160;opens&#160;it&#160;in&#160;the&#160;human&#x27;s&#160;browser,&#160;cross-platform&#160;incl.&#160;WSL.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L67"></a>67 | <code>open_url()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L68"></a>68 | <code>&#160;&#160;local&#160;url=&quot;$1&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L69"></a>69 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;%s↗&#160;opening%s&#160;%s\n&#x27;&#160;&quot;$GREEN&quot;&#160;&quot;$RESET&quot;&#160;&quot;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L70"></a>70 | <code>&#160;&#160;{&#160;if&#160;&#160;&#160;command&#160;-v&#160;wslview&#160;&#160;&#160;&#160;&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then&#160;wslview&#160;&quot;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;elif&#160;command&#160;-v&#160;explorer.exe&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then&#160;explorer.exe&#160;&quot;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;elif&#160;command&#160;-v&#160;xdg-open&#160;&#160;&#160;&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then&#160;xdg-open&#160;&quot;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;elif&#160;command&#160;-v&#160;open&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then&#160;open&#160;&quot;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;else&#160;false;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L75"></a>75 | <code>&#160;&#160;}&#160;&gt;/dev/null&#160;2&gt;&amp;1&#160;&#124;&#124;&#160;warn&#160;&quot;couldn&#x27;t&#160;open&#160;a&#160;browser,&#160;so&#160;visit&#160;it&#160;manually:&#160;$url&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L76"></a>76 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L77"></a>77 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L78"></a>78 | <code>#&#160;pause&#160;&quot;msg&quot;&#160;waits&#160;for&#160;the&#160;human&#160;to&#160;confirm&#160;they&#x27;ve&#160;done&#160;the&#160;manual&#160;part.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L79"></a>79 | <code>pause()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L80"></a>80 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;%s%s%s&#160;&#x27;&#160;&quot;$DIM&quot;&#160;&quot;${1:-Press&#160;Enter&#160;to&#160;continue}&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L81"></a>81 | <code>&#160;&#160;read&#160;-r&#160;_&#160;&#124;&#124;&#160;true</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L82"></a>82 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>#&#160;confirm&#160;&quot;question&quot;&#160;is&#160;a&#160;y/N&#160;gate;&#160;returns&#160;success&#160;on&#160;yes.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L85"></a>85 | <code>confirm()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L86"></a>86 | <code>&#160;&#160;local&#160;reply=&quot;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L87"></a>87 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;%s?&#160;%s&#160;[y/N]&#160;&#x27;&#160;&quot;$YELLOW&quot;&#160;&quot;$1&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L88"></a>88 | <code>&#160;&#160;read&#160;-r&#160;reply&#160;&#124;&#124;&#160;true</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L89"></a>89 | <code>&#160;&#160;[[&#160;&quot;$reply&quot;&#160;=~&#160;^[Yy]&#160;]]</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L90"></a>90 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>#&#160;_existing&#160;KEY:&#160;current&#160;value&#160;of&#160;KEY&#160;in&#160;ENV_FILE,&#160;if&#160;any,&#160;with&#160;write_env&#x27;s&#160;single</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L93"></a>93 | <code>#&#160;quotes&#160;or&#160;a&#160;plain&#160;dotenv&#160;double-quoted&#160;value&#160;undone.&#160;Returns&#160;1&#160;when&#160;KEY&#160;isn&#x27;t</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L94"></a>94 | <code>#&#160;saved,&#160;and&#160;2&#160;when&#160;it&#x27;s&#160;saved&#160;but&#160;can&#x27;t&#160;be&#160;decoded,&#160;so&#160;the&#160;caller&#160;asks&#160;again.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L95"></a>95 | <code>_existing()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L96"></a>96 | <code>&#160;&#160;[[&#160;-f&#160;&quot;$ENV_FILE&quot;&#160;]]&#160;&#124;&#124;&#160;return&#160;1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L97"></a>97 | <code>&#160;&#160;local&#160;line&#160;value&#160;sq=&quot;&#x27;\\&#x27;&#x27;&quot;;&#160;line=$(grep&#160;-E&#160;&quot;^${1}=&quot;&#160;&quot;$ENV_FILE&quot;&#160;&#124;&#160;tail&#160;-n1)&#160;&#124;&#124;&#160;return&#160;1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L98"></a>98 | <code>&#160;&#160;value=&quot;${line#*=}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L99"></a>99 | <code>&#160;&#160;if&#160;[[&#160;&quot;$value&quot;&#160;==&#160;\&#x27;*\&#x27;&#160;]];&#160;then&#160;value=&quot;${value:1:${#value}-2}&quot;;&#160;value=&quot;${value//&quot;$sq&quot;/\&#x27;}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L100"></a>100 | <code>&#160;&#160;elif&#160;[[&#160;&quot;$value&quot;&#160;==&#160;\&quot;*\&quot;&#160;]];&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L101"></a>101 | <code>&#160;&#160;&#160;&#160;value=&quot;${value:1:${#value}-2}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L102"></a>102 | <code>&#160;&#160;&#160;&#160;[[&#160;&quot;$value&quot;&#160;==&#160;*[\\\$\&quot;]*&#160;]]&#160;&amp;&amp;&#160;return&#160;2&#160;&#160;&#160;#&#160;escapes,&#160;$&#160;or&#160;&quot;:&#160;can&#x27;t&#160;decode&#160;safely;&#160;ask&#160;again</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L103"></a>103 | <code>&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L104"></a>104 | <code>&#160;&#160;printf&#160;&#x27;%s&#x27;&#160;&quot;$value&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L105"></a>105 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L106"></a>106 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L107"></a>107 | <code>#&#160;ask&#160;KEY&#160;&quot;Prompt&quot;&#160;reads&#160;a&#160;value&#160;into&#160;$KEY.&#160;Offers&#160;the&#160;existing&#160;.env&#160;value&#160;as</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L108"></a>108 | <code>#&#160;a&#160;default&#160;on&#160;re-runs&#160;(Enter&#160;keeps&#160;it).&#160;Visible&#160;input&#160;(non-secret),&#160;edited</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L109"></a>109 | <code>#&#160;with&#160;Readline.&#160;Fails&#160;at&#160;EOF&#160;with&#160;no&#160;input.&#160;A&#160;saved&#160;value&#160;it&#160;can&#x27;t&#160;decode&#160;must</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L110"></a>110 | <code>#&#160;be&#160;typed&#160;again:&#160;a&#160;bare&#160;Enter&#160;re-prompts.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L111"></a>111 | <code>ask()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L112"></a>112 | <code>&#160;&#160;local&#160;key=&quot;$1&quot;&#160;prompt=&quot;$2&quot;&#160;current&#160;input&#160;s=$&#x27;\001&#x27;&#160;e=$&#x27;\002&#x27;&#160;p&#160;rc=0&#160;existing_rc=0</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L113"></a>113 | <code>&#160;&#160;current=$(_existing&#160;&quot;$key&quot;)&#160;&#124;&#124;&#160;existing_rc=$?</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L114"></a>114 | <code>&#160;&#160;#&#160;Readline&#160;needs&#160;the&#160;colour&#160;codes&#160;wrapped&#160;in&#160;\001..\002&#160;to&#160;place&#160;the&#160;cursor.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L115"></a>115 | <code>&#160;&#160;p=&quot;&#160;&#160;$s$BOLD$e$prompt$s$RESET$e&#160;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L116"></a>116 | <code>&#160;&#160;[[&#160;-n&#160;&quot;$current&quot;&#160;]]&#160;&amp;&amp;&#160;p+=&quot;$s$DIM$e[Enter&#160;keeps&#160;current]$s$RESET$e&#160;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L117"></a>117 | <code>&#160;&#160;while&#160;:;&#160;do</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L118"></a>118 | <code>&#160;&#160;&#160;&#160;input=&quot;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L119"></a>119 | <code>&#160;&#160;&#160;&#160;read&#160;-e&#160;-r&#160;-p&#160;&quot;$p&quot;&#160;input&#160;&#124;&#124;&#160;rc=1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L120"></a>120 | <code>&#160;&#160;&#160;&#160;((&#160;existing_rc&#160;==&#160;2&#160;&amp;&amp;&#160;!rc&#160;))&#160;&amp;&amp;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;]]&#160;&#124;&#124;&#160;break</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L121"></a>121 | <code>&#160;&#160;&#160;&#160;warn&#160;&quot;couldn&#x27;t&#160;read&#160;the&#160;saved&#160;$key&#160;in&#160;$ENV_FILE,&#160;so&#160;enter&#160;it&#160;again&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L122"></a>122 | <code>&#160;&#160;done</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L123"></a>123 | <code>&#160;&#160;if&#160;((&#160;rc&#160;))&#160;&amp;&amp;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;]];&#160;then&#160;return&#160;1;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L124"></a>124 | <code>&#160;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;&amp;&amp;&#160;-n&#160;&quot;$current&quot;&#160;]]&#160;&amp;&amp;&#160;input=&quot;$current&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L125"></a>125 | <code>&#160;&#160;printf&#160;-v&#160;&quot;$key&quot;&#160;&#x27;%s&#x27;&#160;&quot;$input&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L126"></a>126 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L127"></a>127 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L128"></a>128 | <code>#&#160;ask_secret&#160;KEY&#160;&quot;Prompt&quot;&#160;is&#160;like&#160;ask,&#160;but&#160;input&#160;is&#160;hidden.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L129"></a>129 | <code>ask_secret()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L130"></a>130 | <code>&#160;&#160;local&#160;key=&quot;$1&quot;&#160;prompt=&quot;$2&quot;&#160;current&#160;input&#160;rc=0&#160;existing_rc=0</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L131"></a>131 | <code>&#160;&#160;current=$(_existing&#160;&quot;$key&quot;)&#160;&#124;&#124;&#160;existing_rc=$?</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L132"></a>132 | <code>&#160;&#160;while&#160;:;&#160;do</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L133"></a>133 | <code>&#160;&#160;&#160;&#160;if&#160;[[&#160;-n&#160;&quot;$current&quot;&#160;]];&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L134"></a>134 | <code>&#160;&#160;&#160;&#160;&#160;&#160;printf&#160;&#x27;&#160;&#160;%s%s%s&#160;%s[Enter&#160;keeps&#160;current]%s&#160;&#x27;&#160;&quot;$BOLD&quot;&#160;&quot;$prompt&quot;&#160;&quot;$RESET&quot;&#160;&quot;$DIM&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L135"></a>135 | <code>&#160;&#160;&#160;&#160;else</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L136"></a>136 | <code>&#160;&#160;&#160;&#160;&#160;&#160;printf&#160;&#x27;&#160;&#160;%s%s%s&#160;&#x27;&#160;&quot;$BOLD&quot;&#160;&quot;$prompt&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L137"></a>137 | <code>&#160;&#160;&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L138"></a>138 | <code>&#160;&#160;&#160;&#160;input=&quot;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L139"></a>139 | <code>&#160;&#160;&#160;&#160;read&#160;-rs&#160;input&#160;&#124;&#124;&#160;rc=1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L140"></a>140 | <code>&#160;&#160;&#160;&#160;printf&#160;&#x27;\n&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L141"></a>141 | <code>&#160;&#160;&#160;&#160;((&#160;existing_rc&#160;==&#160;2&#160;&amp;&amp;&#160;!rc&#160;))&#160;&amp;&amp;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;]]&#160;&#124;&#124;&#160;break</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L142"></a>142 | <code>&#160;&#160;&#160;&#160;warn&#160;&quot;couldn&#x27;t&#160;read&#160;the&#160;saved&#160;$key&#160;in&#160;$ENV_FILE,&#160;so&#160;enter&#160;it&#160;again&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L143"></a>143 | <code>&#160;&#160;done</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L144"></a>144 | <code>&#160;&#160;if&#160;((&#160;rc&#160;))&#160;&amp;&amp;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;]];&#160;then&#160;return&#160;1;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L145"></a>145 | <code>&#160;&#160;[[&#160;-z&#160;&quot;$input&quot;&#160;&amp;&amp;&#160;-n&#160;&quot;$current&quot;&#160;]]&#160;&amp;&amp;&#160;input=&quot;$current&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L146"></a>146 | <code>&#160;&#160;printf&#160;-v&#160;&quot;$key&quot;&#160;&#x27;%s&#x27;&#160;&quot;$input&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L147"></a>147 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L148"></a>148 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L149"></a>149 | <code>#&#160;write_env&#160;KEY&#160;VALUE&#160;upserts&#160;KEY=&#x27;VALUE&#x27;&#160;into&#160;ENV_FILE&#160;(replaces&#160;any&#160;existing</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L150"></a>150 | <code>#&#160;line)&#160;and&#160;sets&#160;$KEY.&#160;Idempotent.&#160;Creates&#160;ENV_FILE&#160;at&#160;mode&#160;0600;&#160;writes&#160;through</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L151"></a>151 | <code>#&#160;a&#160;symlink&#160;and&#160;keeps&#160;an&#160;existing&#160;file&#x27;s&#160;mode.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L152"></a>152 | <code>write_env()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L153"></a>153 | <code>&#160;&#160;local&#160;key=&quot;$1&quot;&#160;value=&quot;$2&quot;&#160;tmp&#160;sq=&quot;&#x27;\\&#x27;&#x27;&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L154"></a>154 | <code>&#160;&#160;[[&#160;-e&#160;&quot;$ENV_FILE&quot;&#160;]]&#160;&#124;&#124;&#160;(umask&#160;077&#160;&amp;&amp;&#160;:&#160;&gt;&#160;&quot;$ENV_FILE&quot;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L155"></a>155 | <code>&#160;&#160;tmp=$(mktemp)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L156"></a>156 | <code>&#160;&#160;grep&#160;-vE&#160;&quot;^${key}=&quot;&#160;&quot;$ENV_FILE&quot;&#160;&gt;&#160;&quot;$tmp&quot;&#160;&#124;&#124;&#160;true</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L157"></a>157 | <code>&#160;&#160;printf&#160;&quot;%s=&#x27;%s&#x27;\n&quot;&#160;&quot;$key&quot;&#160;&quot;${value//\&#x27;/$sq}&quot;&#160;&gt;&gt;&#160;&quot;$tmp&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L158"></a>158 | <code>&#160;&#160;cat&#160;&quot;$tmp&quot;&#160;&gt;&#160;&quot;$ENV_FILE&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L159"></a>159 | <code>&#160;&#160;rm&#160;-f&#160;&quot;$tmp&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L160"></a>160 | <code>&#160;&#160;printf&#160;-v&#160;&quot;$key&quot;&#160;&#x27;%s&#x27;&#160;&quot;$value&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L161"></a>161 | <code>&#160;&#160;WRITTEN_ENV+=(&quot;$key&quot;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L162"></a>162 | <code>&#160;&#160;printf&#160;&#x27;&#160;&#160;%s✓&#160;wrote%s&#160;%s&#160;→&#160;%s\n&#x27;&#160;&quot;$GREEN&quot;&#160;&quot;$RESET&quot;&#160;&quot;$key&quot;&#160;&quot;$ENV_FILE&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L163"></a>163 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L164"></a>164 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L165"></a>165 | <code>#&#160;set_secret&#160;NAME&#160;VALUE&#160;sets&#160;a&#160;GitHub&#160;Actions&#160;repo&#160;secret&#160;via&#160;gh.&#160;Falls&#160;back</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L166"></a>166 | <code>#&#160;to&#160;a&#160;warning&#160;(and&#160;records&#160;it)&#160;if&#160;gh&#160;is&#160;unavailable&#160;or&#160;unauthenticated.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L167"></a>167 | <code>set_secret()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L168"></a>168 | <code>&#160;&#160;local&#160;name=&quot;$1&quot;&#160;value=&quot;$2&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L169"></a>169 | <code>&#160;&#160;if&#160;command&#160;-v&#160;gh&#160;&gt;/dev/null&#160;2&gt;&amp;1&#160;&amp;&amp;&#160;gh&#160;auth&#160;status&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L170"></a>170 | <code>&#160;&#160;&#160;&#160;if&#160;printf&#160;&#x27;%s&#x27;&#160;&quot;$value&quot;&#160;&#124;&#160;gh&#160;secret&#160;set&#160;&quot;$name&quot;&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L171"></a>171 | <code>&#160;&#160;&#160;&#160;&#160;&#160;WRITTEN_SECRET+=(&quot;$name&quot;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L172"></a>172 | <code>&#160;&#160;&#160;&#160;&#160;&#160;printf&#160;&#x27;&#160;&#160;%s✓&#160;set%s&#160;GitHub&#160;secret&#160;%s\n&#x27;&#160;&quot;$GREEN&quot;&#160;&quot;$RESET&quot;&#160;&quot;$name&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L173"></a>173 | <code>&#160;&#160;&#160;&#160;&#160;&#160;return</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L174"></a>174 | <code>&#160;&#160;&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L175"></a>175 | <code>&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L176"></a>176 | <code>&#160;&#160;SKIPPED+=(&quot;GitHub&#160;secret&#160;$name&#160;(set&#160;it&#160;manually:&#160;gh&#160;secret&#160;set&#160;$name)&quot;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L177"></a>177 | <code>&#160;&#160;warn&#160;&quot;skipped&#160;GitHub&#160;secret&#160;$name:&#160;gh&#160;not&#160;ready;&#160;set&#160;it&#160;later&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L178"></a>178 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L179"></a>179 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L180"></a>180 | <code>#&#160;set_var&#160;NAME&#160;VALUE&#160;sets&#160;a&#160;GitHub&#160;Actions&#160;repo&#160;variable&#160;(non-secret).</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L181"></a>181 | <code>set_var()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L182"></a>182 | <code>&#160;&#160;local&#160;name=&quot;$1&quot;&#160;value=&quot;$2&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L183"></a>183 | <code>&#160;&#160;if&#160;command&#160;-v&#160;gh&#160;&gt;/dev/null&#160;2&gt;&amp;1&#160;&amp;&amp;&#160;gh&#160;auth&#160;status&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L184"></a>184 | <code>&#160;&#160;&#160;&#160;if&#160;gh&#160;variable&#160;set&#160;&quot;$name&quot;&#160;--body&#160;&quot;$value&quot;&#160;&gt;/dev/null&#160;2&gt;&amp;1;&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L185"></a>185 | <code>&#160;&#160;&#160;&#160;&#160;&#160;printf&#160;&#x27;&#160;&#160;%s✓&#160;set%s&#160;GitHub&#160;variable&#160;%s\n&#x27;&#160;&quot;$GREEN&quot;&#160;&quot;$RESET&quot;&#160;&quot;$name&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L186"></a>186 | <code>&#160;&#160;&#160;&#160;&#160;&#160;return</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L187"></a>187 | <code>&#160;&#160;&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L188"></a>188 | <code>&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L189"></a>189 | <code>&#160;&#160;SKIPPED+=(&quot;GitHub&#160;variable&#160;$name&quot;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L190"></a>190 | <code>&#160;&#160;warn&#160;&quot;skipped&#160;GitHub&#160;variable&#160;$name,&#160;gh&#160;not&#160;ready;&#160;set&#160;it&#160;later&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L191"></a>191 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L192"></a>192 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L193"></a>193 | <code>#&#160;finish&#160;clears,&#160;then&#160;shows&#160;a&#160;closing&#160;summary&#160;of&#160;everything&#160;configured.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L194"></a>194 | <code>finish()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L195"></a>195 | <code>&#160;&#160;_clear</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L196"></a>196 | <code>&#160;&#160;printf&#160;&#x27;\n%s%s&#160;&#160;✓&#160;Setup&#160;complete%s\n&#x27;&#160;&quot;$BOLD&quot;&#160;&quot;$GREEN&quot;&#160;&quot;$RESET&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L197"></a>197 | <code>&#160;&#160;((&#160;${#WRITTEN_ENV[@]}&#160;))&#160;&#160;&#160;&#160;&amp;&amp;&#160;note&#160;&quot;wrote&#160;${#WRITTEN_ENV[@]}&#160;value(s)&#160;to&#160;$ENV_FILE:&#160;${WRITTEN_ENV[*]}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L198"></a>198 | <code>&#160;&#160;((&#160;${#WRITTEN_SECRET[@]}&#160;))&#160;&amp;&amp;&#160;note&#160;&quot;set&#160;${#WRITTEN_SECRET[@]}&#160;GitHub&#160;secret(s):&#160;${WRITTEN_SECRET[*]}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L199"></a>199 | <code>&#160;&#160;if&#160;((&#160;${#SKIPPED[@]}&#160;));&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L200"></a>200 | <code>&#160;&#160;&#160;&#160;printf&#160;&#x27;\n&#x27;;&#160;warn&#160;&quot;still&#160;to&#160;do&#160;by&#160;hand:&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L201"></a>201 | <code>&#160;&#160;&#160;&#160;for&#160;s&#160;in&#160;&quot;${SKIPPED[@]}&quot;;&#160;do&#160;note&#160;&quot;&#160;&#160;-&#160;$s&quot;;&#160;done</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L202"></a>202 | <code>&#160;&#160;fi</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L203"></a>203 | <code>&#160;&#160;printf&#160;&#x27;\n&#x27;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L204"></a>204 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L205"></a>205 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L206"></a>206 | <code>#&#160;──────────────────────────────────────────────────────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L207"></a>207 | <code>#&#160;STAGES:&#160;author&#160;this&#160;section.&#160;One&#160;stage()&#160;per&#160;step&#160;the&#160;human&#160;takes.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L208"></a>208 | <code>#&#160;Replace&#160;the&#160;example&#160;below.&#160;Set&#160;TOTAL_STAGES&#160;to&#160;match&#160;the&#160;stages&#160;you&#160;write.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L209"></a>209 | <code>#&#160;Keep&#160;every&#160;stage&#160;inside&#160;run_wizard&#160;and&#160;the&#160;last&#160;line&#160;as&#160;is:&#160;bash&#160;then&#160;parses</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L210"></a>210 | <code>#&#160;the&#160;whole&#160;file&#160;before&#160;the&#160;first&#160;prompt,&#160;so&#160;an&#160;edit&#160;mid-run&#160;can&#x27;t&#160;break&#160;it.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L211"></a>211 | <code>#&#160;──────────────────────────────────────────────────────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L212"></a>212 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L213"></a>213 | <code>run_wizard()&#160;{</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L214"></a>214 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L215"></a>215 | <code>TOTAL_STAGES=1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L216"></a>216 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L217"></a>217 | <code>banner&#160;&quot;Stripe&#160;setup&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L218"></a>218 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L219"></a>219 | <code>#&#160;──&#160;Example&#160;stage:&#160;replace&#160;with&#160;your&#160;real&#160;steps&#160;───────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L220"></a>220 | <code>stage&#160;&quot;Stripe:&#160;API&#160;keys&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L221"></a>221 | <code>say&#160;&quot;We&#x27;ll&#160;grab&#160;your&#160;Stripe&#160;test&#160;keys&#160;and&#160;store&#160;them&#160;for&#160;local&#160;dev&#160;+&#160;CI.&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L222"></a>222 | <code>open_url&#160;&quot;https://dashboard.stripe.com/test/apikeys&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L223"></a>223 | <code>step&#160;&quot;On&#160;the&#160;API&#160;keys&#160;page,&#160;copy&#160;the&#160;Publishable&#160;key&#160;(starts&#160;pk_test_).&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L224"></a>224 | <code>ask&#160;STRIPE_PUBLISHABLE_KEY&#160;&quot;Paste&#160;the&#160;publishable&#160;key:&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L225"></a>225 | <code>step&#160;&quot;Click&#160;&#x27;Reveal&#160;test&#160;key&#x27;&#160;on&#160;the&#160;Secret&#160;key&#160;row,&#160;then&#160;copy&#160;it.&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L226"></a>226 | <code>ask_secret&#160;STRIPE_SECRET_KEY&#160;&quot;Paste&#160;the&#160;secret&#160;key:&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L227"></a>227 | <code>write_env&#160;STRIPE_PUBLISHABLE_KEY&#160;&quot;$STRIPE_PUBLISHABLE_KEY&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L228"></a>228 | <code>write_env&#160;STRIPE_SECRET_KEY&#160;&quot;$STRIPE_SECRET_KEY&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L229"></a>229 | <code>set_secret&#160;STRIPE_SECRET_KEY&#160;&quot;$STRIPE_SECRET_KEY&quot;&#160;&#160;&#160;#&#160;CI&#160;needs&#160;this&#160;one</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L230"></a>230 | <code>#&#160;──────────────────────────────────────────────────────────────────────────</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L231"></a>231 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L232"></a>232 | <code>finish</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L233"></a>233 | <code>}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L234"></a>234 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L235"></a>235 | <code>run_wizard&#160;&quot;$@&quot;;&#160;exit</code> | Literal repository text; its content is preserved in the source column. |
