# docs/RESTART_HANDOFF.md

[Original file](../../../RESTART_HANDOFF.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Restart handoff — 2026-12-10. The companion lists its sections and direct file references.

Source SHA-256: `094aea9bad2e3581d7b6610677bffe66000a3cd202e9653f962a553ea14c6d1b`. Size: 7,014 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [AGENTS.md](../AGENTS.md.md) — literal reference on line 126.
- [GLOSSARY.md](../GLOSSARY.md.md) — literal reference on line 128.
- [docs/BACKLOG.md](BACKLOG.md.md) — literal reference on line 89.
- [docs/FILE_CLEANUP_AUDIT.md](FILE_CLEANUP_AUDIT.md.md) — literal reference on line 37.
- [docs/agent_inventory/REMAINING_ITEMS.md](agent_inventory/REMAINING_ITEMS.md.md) — literal reference on line 91.
- [logs/2026-11-23.md](../logs/2026-11-23.md.md) — literal reference on line 90.
- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 38.
- [scripts/templates/file_mindmap.html](../scripts/templates/file_mindmap.html.md) — literal reference on line 39.
- [tests/test_repository_guide.py](../tests/test_repository_guide.py.md) — literal reference on line 40.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Restart handoff — 2026-12-10
- Resume here
- What the owner requested and what was created
- Cleanup findings to carry forward
- Earlier HUD troubleshooting
- Working rules

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Restart&#160;handoff&#160;—&#160;2026-12-10</code> | Starts the section “Restart handoff — 2026-12-10”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>The&#160;owner&#160;is&#160;restarting&#160;the&#160;computer&#160;and&#160;asked&#160;to&#160;preserve&#160;this&#160;conversation’s</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>working&#160;context.&#160;This&#160;file&#160;is&#160;a&#160;task&#160;handoff,&#160;not&#160;a&#160;verbatim&#160;chat&#160;transcript.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>##&#160;Resume&#160;here</code> | Starts the section “Resume here”. |
| <a id="L7"></a>7 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L8"></a>8 | <code>Project:&#160;`/home/egrantjr/Work/IntegraCAD-Alpha`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>At&#160;the&#160;restart&#160;check,&#160;the&#160;branch&#160;was&#160;**main**,&#160;HEAD&#160;was&#160;**b584221**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code>(`Merge&#160;pull&#160;request&#160;#27&#160;from&#160;Rocketmanwookie/test/techdraw-overflow-8`),</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code>and&#160;`git&#160;status&#160;--short`&#160;was&#160;empty.&#160;The&#160;guide&#160;and&#160;audit&#160;files&#160;below&#160;were</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>present.&#160;The&#160;current&#160;generated&#160;guide&#160;reports&#160;**250&#160;project&#160;files**,&#160;**238</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code>text&#160;files**,&#160;and&#160;**24,567&#160;text&#160;lines**.&#160;Recent&#160;guide-history&#160;commits&#160;include</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code>`b52c573`&#160;and&#160;`d6d6ce1`&#160;(merge&#160;synchronization&#160;and&#160;regeneration),&#160;indicating</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code>later&#160;work&#160;beyond&#160;the&#160;original&#160;documentation&#160;pass.&#160;This&#160;supersedes&#160;the&#160;older&#160;conversation’s&#160;branch/status&#160;references:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code>the&#160;documentation&#160;was&#160;originally&#160;created&#160;on&#160;`integration/actual-io-points`,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code>but&#160;the&#160;current&#160;checkout&#160;has&#160;since&#160;advanced.&#160;Recheck&#160;Git&#160;before&#160;new&#160;work.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>The&#160;immediate&#160;user&#160;request&#160;is&#160;to&#160;save&#160;context&#160;for&#160;restarting.&#160;No&#160;new&#160;code</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code>implementation,&#160;deletion,&#160;migration,&#160;commit,&#160;or&#160;push&#160;is&#160;requested&#160;by&#160;that&#160;action.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>##&#160;What&#160;the&#160;owner&#160;requested&#160;and&#160;what&#160;was&#160;created</code> | Starts the section “What the owner requested and what was created”. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>The&#160;owner&#160;wanted:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>1.&#160;A&#160;file&#160;explaining&#160;every&#160;project&#160;file,&#160;what&#160;it&#160;does,&#160;and&#160;its&#160;connections.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>2.&#160;A&#160;matching&#160;companion&#160;for&#160;each&#160;file&#160;explaining&#160;the&#160;code&#160;line&#160;by&#160;line.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>3.&#160;A&#160;search&#160;for&#160;unnecessary&#160;files.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>4.&#160;A&#160;visual&#160;file&#160;mind&#160;map&#160;and&#160;a&#160;check&#160;for&#160;files&#160;located&#160;in&#160;the&#160;wrong&#160;place.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>Delivered&#160;entry&#160;points:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>-&#160;[Every-file&#160;guide](file-guide/FILE_GUIDE.md).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L35"></a>35 | <code>-&#160;[How&#160;to&#160;read&#160;and&#160;regenerate&#160;the&#160;guide](file-guide/README.md).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>-&#160;[Interactive&#160;file&#160;mind&#160;map](file-guide/MINDMAP.html),&#160;opened&#160;in&#160;a&#160;browser.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>-&#160;[Cleanup&#160;and&#160;location&#160;audit](FILE_CLEANUP_AUDIT.md).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>-&#160;Generator:&#160;`scripts/explain_repository.py`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>-&#160;Map&#160;template:&#160;`scripts/templates/file_mindmap.html`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code>-&#160;Generator&#160;regression&#160;checks:&#160;`tests/test_repository_guide.py`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L42"></a>42 | <code>Companions&#160;mirror&#160;repository&#160;paths&#160;under&#160;`docs/file-guide/files/`,&#160;keeping</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L43"></a>43 | <code>the&#160;original&#160;basename&#160;plus&#160;`.md`,&#160;such&#160;as</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L44"></a>44 | <code>`docs/file-guide/files/integracad/project.py.md`.&#160;The&#160;manifest&#160;records&#160;source</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L45"></a>45 | <code>hashes,&#160;sizes,&#160;line&#160;counts,&#160;and&#160;outgoing&#160;references.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>The&#160;original&#160;completed&#160;pass&#160;covered&#160;**235&#160;source/project&#160;files**,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L48"></a>48 | <code>**24,414&#160;physical&#160;text&#160;lines**,&#160;and&#160;**four&#160;binary&#160;PNG&#160;images**.&#160;The&#160;original</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code>verification&#160;checked&#160;all&#160;source&#160;hashes,&#160;physical-line&#160;row&#160;coverage,&#160;generated</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L50"></a>50 | <code>Markdown&#160;links,&#160;JavaScript&#160;syntax,&#160;and&#160;deterministic&#160;generator&#160;output.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L51"></a>51 | <code>Headless&#160;Chromium&#160;exercised&#160;search,&#160;file&#160;selection,&#160;expansion/collapse,&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code>reference&#160;lists;&#160;its&#160;rendered&#160;screenshot&#160;was&#160;inspected.&#160;The&#160;suite&#160;at&#160;that</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L53"></a>53 | <code>checkpoint&#160;ran&#160;**279&#160;tests**,&#160;with&#160;**14&#160;skipped**&#160;and&#160;no&#160;failures.&#160;These&#160;are</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L54"></a>54 | <code>historical&#160;results,&#160;not&#160;a&#160;claim&#160;that&#160;today’s&#160;larger&#160;checkout&#160;was&#160;retested.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L56"></a>56 | <code>The&#160;explanations&#160;are&#160;generated&#160;reading&#160;aids&#160;using&#160;Python&#160;syntax,&#160;existing</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L57"></a>57 | <code>docstrings,&#160;and&#160;hand-written&#160;file&#160;responsibilities.&#160;Connections&#160;use&#160;imports,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L58"></a>58 | <code>literal&#160;file/module&#160;references,&#160;and&#160;an&#160;inspected&#160;toolbar&#160;icon-name&#160;rule.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L59"></a>59 | <code>They&#160;are&#160;not&#160;a&#160;complete&#160;runtime&#160;call&#160;graph.&#160;The&#160;generator&#160;excludes&#160;its&#160;own</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L60"></a>60 | <code>output&#160;folder,&#160;Git&#160;internals,&#160;and&#160;ignored&#160;runtime/cache/build&#160;files.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>Regenerate&#160;and&#160;verify&#160;after&#160;source&#160;changes:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>```sh</code> | Opens a literal example/code block. |
| <a id="L65"></a>65 | <code>PYTHONDONTWRITEBYTECODE=1&#160;python3&#160;scripts/explain_repository.py</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L66"></a>66 | <code>PYTHONDONTWRITEBYTECODE=1&#160;python3&#160;scripts/explain_repository.py&#160;--check</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L67"></a>67 | <code>```</code> | Closes the literal example/code block. |
| <a id="L68"></a>68 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L69"></a>69 | <code>This&#160;handoff&#160;itself&#160;is&#160;a&#160;newly&#160;added&#160;source&#160;document&#160;and&#160;will&#160;join&#160;the&#160;guide</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L70"></a>70 | <code>inventory&#160;on&#160;the&#160;next&#160;regeneration.&#160;No&#160;regeneration&#160;was&#160;needed&#160;just&#160;to&#160;save</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L71"></a>71 | <code>the&#160;restart&#160;context.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L72"></a>72 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L73"></a>73 | <code>##&#160;Cleanup&#160;findings&#160;to&#160;carry&#160;forward</code> | Starts the section “Cleanup findings to carry forward”. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>No&#160;deletion&#160;or&#160;file&#160;move&#160;was&#160;performed&#160;during&#160;the&#160;documentation&#160;pass.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L76"></a>76 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L77"></a>77 | <code>-&#160;Strongest&#160;original&#160;candidate:&#160;the&#160;old</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L78"></a>78 | <code>&#160;&#160;`freecad/IntegraCADAlpha/signal_intake_dialog.py`;&#160;the&#160;inspected&#160;command</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L79"></a>79 | <code>&#160;&#160;paths&#160;used&#160;`actual_io_dialog.py`&#160;and&#160;no&#160;application/test&#160;import&#160;of&#160;the&#160;old</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L80"></a>80 | <code>&#160;&#160;editor&#160;was&#160;found.&#160;Confirm&#160;current&#160;references&#160;and&#160;outside&#160;consumers&#160;before</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L81"></a>81 | <code>&#160;&#160;removing&#160;it;&#160;preserve&#160;legacy-record&#160;migration&#160;support.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L82"></a>82 | <code>-&#160;`integracad_drawings_debug.FCMacro`&#160;overlaps&#160;lifecycle&#160;acceptance&#160;fixtures</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L83"></a>83 | <code>&#160;&#160;but&#160;retains&#160;unique&#160;TechDraw&#160;diagnostics;&#160;it&#160;was&#160;recommended&#160;to&#160;keep&#160;until</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L84"></a>84 | <code>&#160;&#160;those&#160;diagnostics&#160;have&#160;a&#160;documented&#160;replacement.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L85"></a>85 | <code>-&#160;The&#160;preferences&#160;emblem&#160;may&#160;be&#160;resolved&#160;by&#160;a&#160;FreeCAD&#160;naming&#160;convention;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L86"></a>86 | <code>&#160;&#160;lack&#160;of&#160;literal&#160;imports&#160;is&#160;insufficient&#160;evidence&#160;to&#160;delete&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L87"></a>87 | <code>-&#160;Historical&#160;agent&#160;profiles&#160;and&#160;evidence&#160;retain&#160;provenance.&#160;They&#160;are&#160;not</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L88"></a>88 | <code>&#160;&#160;automatically&#160;unnecessary&#160;because&#160;they&#160;do&#160;not&#160;run&#160;in&#160;the&#160;application.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L89"></a>89 | <code>-&#160;Potential&#160;location&#160;mismatches:&#160;broader&#160;owner&#160;priorities&#160;in&#160;`docs/BACKLOG.md`,</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L90"></a>90 | <code>&#160;&#160;the&#160;old&#160;repo-local&#160;`logs/2026-11-23.md`,&#160;and&#160;current-looking&#160;status&#160;material</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L91"></a>91 | <code>&#160;&#160;inside&#160;`docs/agent_inventory/REMAINING_ITEMS.md`.&#160;Audit&#160;first;&#160;preserve&#160;links</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L92"></a>92 | <code>&#160;&#160;and&#160;migration&#160;history&#160;before&#160;a&#160;separately&#160;authorized&#160;move.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L93"></a>93 | <code>-&#160;No&#160;byte-identical&#160;duplicates&#160;were&#160;found&#160;among&#160;the&#160;original&#160;231&#160;tracked</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L94"></a>94 | <code>&#160;&#160;files.&#160;Ignored&#160;bytecode&#160;caches&#160;are&#160;regenerable;&#160;ignored&#160;tool&#160;state&#160;was&#160;not</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L95"></a>95 | <code>&#160;&#160;classified&#160;as&#160;disposable.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L96"></a>96 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L97"></a>97 | <code>##&#160;Earlier&#160;HUD&#160;troubleshooting</code> | Starts the section “Earlier HUD troubleshooting”. |
| <a id="L98"></a>98 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L99"></a>99 | <code>The&#160;owner&#160;asked&#160;to&#160;launch&#160;Codex&#160;HUD.&#160;The&#160;HUD&#160;checkout&#160;is</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L100"></a>100 | <code>`/home/egrantjr/Work/codex-hud`.&#160;Attempting&#160;to&#160;attach&#160;to&#160;this&#160;conversation’s</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L101"></a>101 | <code>then-observed&#160;thread&#160;ID&#160;(`01a257f1-c4ae-7740-a81f-f9b48755d582`)&#160;exited&#160;with</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L102"></a>102 | <code>`Selected&#160;thread&#160;is&#160;not&#160;loaded`.&#160;It&#160;was&#160;reachable&#160;as&#160;a&#160;chat&#160;but&#160;absent&#160;from</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L103"></a>103 | <code>the&#160;local&#160;daemon’s&#160;loaded-session&#160;list.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L104"></a>104 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L105"></a>105 | <code>Launching&#160;the&#160;project&#160;with&#160;`hud.launcher&#160;--inside`&#160;opened&#160;Codex&#160;and&#160;HUD&#160;panes</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L106"></a>106 | <code>in&#160;IntegraCAD-Alpha,&#160;but&#160;the&#160;HUD&#160;presented&#160;older&#160;sessions&#160;before&#160;the&#160;new</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L107"></a>107 | <code>conversation&#160;was&#160;available.&#160;A&#160;selected&#160;screenshot&#160;confirmed&#160;this.&#160;Do&#160;not</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L108"></a>108 | <code>claim&#160;that&#160;merely&#160;opening&#160;a&#160;new&#160;project&#160;terminal&#160;binds&#160;the&#160;HUD&#160;to&#160;its&#160;new</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L109"></a>109 | <code>conversation.&#160;No&#160;launcher&#160;fix&#160;was&#160;implemented&#160;or&#160;successful&#160;attachment</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L110"></a>110 | <code>verified&#160;in&#160;this&#160;conversation.&#160;Old&#160;terminal&#160;sessions&#160;may&#160;not&#160;survive&#160;reboot.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L111"></a>111 | <code>Reinspect&#160;current&#160;launcher&#160;behavior&#160;and&#160;daemon&#160;state&#160;before&#160;restarting&#160;it.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L112"></a>112 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L113"></a>113 | <code>The&#160;owner&#160;asked&#160;how&#160;to&#160;set&#160;Review&#160;phase:&#160;HUD&#160;`p`&#160;opens&#160;the&#160;phase&#160;picker,&#160;but</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L114"></a>114 | <code>the&#160;selected&#160;Session&#160;must&#160;first&#160;be&#160;the&#160;correct&#160;project&#160;conversation.&#160;The</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L115"></a>115 | <code>owner&#160;later&#160;asked&#160;for&#160;code&#160;review,&#160;then&#160;replaced&#160;that&#160;immediate&#160;work&#160;with&#160;the</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L116"></a>116 | <code>documentation&#160;requests&#160;above;&#160;no&#160;two-axis&#160;code&#160;review&#160;was&#160;completed&#160;here.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L117"></a>117 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L118"></a>118 | <code>The&#160;owner&#160;also&#160;wanted&#160;a&#160;file&#160;picker&#160;to&#160;share&#160;a&#160;path.&#160;Tkinter&#160;was&#160;available;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L119"></a>119 | <code>a&#160;native&#160;`askopenfilename`&#160;picker&#160;returned</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L120"></a>120 | <code>`/home/egrantjr/Pictures/Screenshots/screenshot-2026-12-08_18-36-15-kitty.png`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L121"></a>121 | <code>That&#160;screenshot&#160;showed&#160;Codex&#160;in&#160;IntegraCAD-Alpha&#160;on&#160;the&#160;left&#160;and&#160;the&#160;old-session</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L122"></a>122 | <code>HUD&#160;picker&#160;on&#160;the&#160;right.&#160;A&#160;file&#160;picker&#160;can&#160;be&#160;opened&#160;again&#160;if&#160;needed.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L123"></a>123 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L124"></a>124 | <code>##&#160;Working&#160;rules</code> | Starts the section “Working rules”. |
| <a id="L125"></a>125 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L126"></a>126 | <code>Read&#160;current&#160;`AGENTS.md`&#160;and&#160;applicable&#160;instructions&#160;before&#160;new&#160;changes.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L127"></a>127 | <code>Issues/specs&#160;use&#160;GitHub&#160;Issues&#160;via&#160;`gh`;&#160;canonical&#160;domain&#160;vocabulary&#160;is&#160;in</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L128"></a>128 | <code>`GLOSSARY.md`.&#160;The&#160;workspace&#160;activity&#160;log&#160;is</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L129"></a>129 | <code>`/home/egrantjr/Work/logs/YYYY-MM-DD.md`&#160;using&#160;US/Eastern&#160;timestamps.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L130"></a>130 | <code>Do&#160;not&#160;infer&#160;current&#160;Git&#160;state,&#160;test&#160;results,&#160;or&#160;daemon&#160;behavior&#160;from&#160;this</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L131"></a>131 | <code>historical&#160;conversation.&#160;No&#160;pending&#160;request&#160;authorizes&#160;deleting&#160;files.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L132"></a>132 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L133"></a>133 | <code>Suggested&#160;reopening&#160;message:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L134"></a>134 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L135"></a>135 | <code>&gt;&#160;Open&#160;`/home/egrantjr/Work/IntegraCAD-Alpha`&#160;and&#160;read</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L136"></a>136 | <code>&gt;&#160;`docs/RESTART_HANDOFF.md`&#160;to&#160;restore&#160;context,&#160;then&#160;check&#160;the&#160;current&#160;Git&#160;state.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
