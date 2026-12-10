# docs/ICON_DESIGN.md

[Original file](../../../ICON_DESIGN.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: IntegraCAD Alpha icon family. The companion lists its sections and direct file references.

Source SHA-256: `7310f7b9c02454ef875bbafef8c9ba0c3a5edd9694b8e0aec30d410ab78637c4`. Size: 5,827 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/evidence/place-terminal-sizes.png](evidence/place-terminal-sizes.png.md) — literal reference on line 109.
- [docs/evidence/toolbar-icons-dark.png](evidence/toolbar-icons-dark.png.md) — literal reference on line 72.
- [docs/evidence/toolbar-icons-light.png](evidence/toolbar-icons-light.png.md) — literal reference on line 73.

Incoming imports and literal references from other scanned files:

- [docs/AGENT_ROSTER.md](AGENT_ROSTER.md.md) — literal reference on line 56.
- [docs/FILE_CLEANUP_AUDIT.md](FILE_CLEANUP_AUDIT.md.md) — literal reference on line 52.
- [docs/STATUS.md](STATUS.md.md) — literal reference on line 29.
- [docs/WORKBENCH_GUIDE_REVIEW.md](WORKBENCH_GUIDE_REVIEW.md.md) — literal reference on line 49.

## Document sections

- IntegraCAD Alpha icon family
- Digital Design agent
- Visual basis
- Command handoff
- Verification
- Workbench creation references
- Terminal placement addition

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;IntegraCAD&#160;Alpha&#160;icon&#160;family</code> | Starts the section “IntegraCAD Alpha icon family”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>##&#160;Digital&#160;Design&#160;agent</code> | Starts the section “Digital Design agent”. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>The&#160;owner&#160;requested&#160;a&#160;dedicated&#160;Digital&#160;Design&#160;agent&#160;to&#160;own&#160;toolbar&#160;artwork.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code>This&#160;role&#160;owns&#160;the&#160;SVG&#160;assets,&#160;visual&#160;consistency,&#160;small-size&#160;rendering&#160;checks,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L7"></a>7 | <code>and&#160;design&#160;handoff.&#160;GUI&#160;engineering&#160;owns&#160;command&#160;registration&#160;and&#160;sizing.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>##&#160;Visual&#160;basis</code> | Starts the section “Visual basis”. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>The&#160;owner&#x27;s&#160;current&#160;FreeCAD&#160;toolbar&#160;screenshot&#160;is&#160;the&#160;primary&#160;visual&#160;reference:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code>compact&#160;industrial&#160;forms,&#160;strong&#160;dark&#160;contours,&#160;blue/red/yellow/cyan&#160;accents,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>subtle&#160;material&#160;shading,&#160;and&#160;transparent&#160;silhouettes&#160;on&#160;a&#160;dark&#160;toolbar.&#160;The&#160;set</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code>uses&#160;original&#160;vector&#160;artwork;&#160;it&#160;does&#160;not&#160;copy&#160;FreeCAD&#x27;s&#160;existing&#160;icon&#160;files.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L15"></a>15 | <code>All&#160;new&#160;artwork&#160;is&#160;covered&#160;by&#160;the&#160;project&#x27;s&#160;MIT&#160;license.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>-&#160;Primary&#160;target:&#160;**24&#160;px**,&#160;with&#160;16,&#160;32&#160;and&#160;48&#160;px&#160;scaling&#160;checks.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L18"></a>18 | <code>-&#160;SVG&#160;coordinate&#160;grid:&#160;32&#160;×&#160;32.&#160;No&#160;bitmap&#160;images,&#160;scripts,&#160;fonts&#160;or&#160;external&#160;links.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L19"></a>19 | <code>-&#160;Contours:&#160;dark&#160;blue-black,&#160;approximately&#160;1.6&#160;design&#160;units.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L20"></a>20 | <code>-&#160;Functional&#160;colors:&#160;blue&#160;for&#160;hardware,&#160;green&#160;for&#160;placement/import,&#160;yellow&#160;for</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>&#160;&#160;power/fastening,&#160;red&#160;for&#160;safety.&#160;Shape&#160;and&#160;tooltip&#160;identify&#160;the&#160;command;&#160;color</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code>&#160;&#160;alone&#160;never&#160;carries&#160;the&#160;meaning.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code>-&#160;Native&#160;forms&#160;use&#160;restrained&#160;two-stop&#160;gradients&#160;and&#160;light&#160;edge&#160;highlights.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;No&#160;solid&#160;square&#160;background&#160;or&#160;common&#160;brand&#160;tile&#160;surrounds&#160;every&#160;command.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;`integracad.svg`&#160;remains&#160;the&#160;existing&#160;workbench&#160;brand/fallback&#160;artwork.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;`preferences-integracadalpha.svg`&#160;is&#160;the&#160;extra&#160;workbench-preferences&#160;emblem.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>The&#160;artwork&#160;scales&#160;through&#160;FreeCAD&#x27;s&#160;existing&#160;toolbar-size&#160;preference.&#160;Command</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code>code&#160;must&#160;not&#160;force&#160;a&#160;global&#160;icon&#160;size.&#160;Disabled,&#160;hover&#160;and&#160;active&#160;rendering</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L30"></a>30 | <code>belong&#160;to&#160;FreeCAD/Qt;&#160;these&#160;SVGs&#160;represent&#160;the&#160;enabled&#160;state.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>##&#160;Command&#160;handoff</code> | Starts the section “Command handoff”. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>&#124;&#160;Command&#160;&#124;&#160;SVG&#160;file&#160;&#124;&#160;Recognition&#160;cue&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L35"></a>35 | <code>&#124;---&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L36"></a>36 | <code>&#124;&#160;IA_Project&#160;&#124;&#160;project.svg&#160;&#124;&#160;Project&#160;sheet&#160;with&#160;infeed&#160;lightning&#160;bolt&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L37"></a>37 | <code>&#124;&#160;IA_Import&#160;&#124;&#160;import.svg&#160;&#124;&#160;Shaded&#160;CAD&#160;solid&#160;with&#160;incoming&#160;arrow&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L38"></a>38 | <code>&#124;&#160;IA_Terminal&#160;&#124;&#160;terminal.svg&#160;&#124;&#160;Screw-terminal&#160;block&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L39"></a>39 | <code>&#124;&#160;IA_PlaceTerminal&#160;&#124;&#160;place_terminal.svg&#160;&#124;&#160;Terminal&#160;block,&#160;target&#160;and&#160;diagonal&#160;placement&#160;arrow&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L40"></a>40 | <code>&#124;&#160;IA_Signal&#160;&#124;&#160;signal.svg&#160;&#124;&#160;Square-wave&#160;I/O&#160;signal&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L41"></a>41 | <code>&#124;&#160;IA_Circuit&#160;&#124;&#160;circuit.svg&#160;&#124;&#160;Wired&#160;load/contactor&#160;symbol&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L42"></a>42 | <code>&#124;&#160;IA_Safety&#160;&#124;&#160;safety.svg&#160;&#124;&#160;Red&#160;shield&#160;and&#160;check&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L43"></a>43 | <code>&#124;&#160;IA_Wiring&#160;&#124;&#160;wiring.svg&#160;&#124;&#160;Routed&#160;conductor&#160;and&#160;endpoints&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L44"></a>44 | <code>&#124;&#160;IA_Hardware&#160;&#124;&#160;hardware.svg&#160;&#124;&#160;PLC&#160;housing&#160;with&#160;terminal&#160;rows&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L45"></a>45 | <code>&#124;&#160;IA_Panel&#160;&#124;&#160;panel.svg&#160;&#124;&#160;Cabinet&#160;and&#160;internal&#160;mounting&#160;rows&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L46"></a>46 | <code>&#124;&#160;IA_Documents&#160;&#124;&#160;documents.svg&#160;&#124;&#160;Drawing&#160;sheets&#160;with&#160;outgoing&#160;arrow&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L47"></a>47 | <code>&#124;&#160;IA_Open&#160;&#124;&#160;open.svg&#160;&#124;&#160;Open&#160;project&#160;folder&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L48"></a>48 | <code>&#124;&#160;IA_Manager&#160;&#124;&#160;manager.svg&#160;&#124;&#160;I/O&#160;table&#160;with&#160;selected&#160;cells&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L49"></a>49 | <code>&#124;&#160;IA_Forms&#160;&#124;&#160;forms.svg&#160;&#124;&#160;Review&#160;clipboard&#160;and&#160;checks&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L50"></a>50 | <code>&#124;&#160;IA_Library&#160;&#124;&#160;library.svg&#160;&#124;&#160;Project&#160;reference&#160;books&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L51"></a>51 | <code>&#124;&#160;IA_Trace&#160;&#124;&#160;trace.svg&#160;&#124;&#160;Connection&#160;path&#160;and&#160;magnifier&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L52"></a>52 | <code>&#124;&#160;IA_Remount&#160;&#124;&#160;remount.svg&#160;&#124;&#160;Device&#160;clipping&#160;onto&#160;rail&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L53"></a>53 | <code>&#124;&#160;IA_TerminalMetadata&#160;&#124;&#160;terminal_metadata.svg&#160;&#124;&#160;Pin&#160;block&#160;with&#160;incoming&#160;document&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L54"></a>54 | <code>&#124;&#160;IA_Fasteners&#160;&#124;&#160;fasteners.svg&#160;&#124;&#160;Hex-socket&#160;mounting&#160;screw&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L55"></a>55 | <code>&#124;&#160;IA_BOM&#160;&#124;&#160;bom.svg&#160;&#124;&#160;Component&#160;cube&#160;and&#160;parts&#160;list&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L56"></a>56 | <code>&#124;&#160;IA_Preferences&#160;&#124;&#160;preferences.svg&#160;&#124;&#160;Settings&#160;gear&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L57"></a>57 | <code>&#124;&#160;IA_Ladder&#160;&#124;&#160;ladder.svg&#160;&#124;&#160;Contacts&#160;and&#160;coils&#160;between&#160;ladder&#160;rails&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L58"></a>58 | <code>&#124;&#160;IA_Edit&#160;&#124;&#160;edit.svg&#160;&#124;&#160;Drafting&#160;pencil&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L59"></a>59 | <code>&#124;&#160;IA_Calculations&#160;&#124;&#160;calculations.svg&#160;&#124;&#160;Engineering&#160;calculator&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L60"></a>60 | <code>&#124;&#160;IA_GlobalLibrary&#160;&#124;&#160;global_library.svg&#160;&#124;&#160;Shared&#160;library&#160;and&#160;globe&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L61"></a>61 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L62"></a>62 | <code>##&#160;Verification</code> | Starts the section “Verification”. |
| <a id="L63"></a>63 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L64"></a>64 | <code>The&#160;Digital&#160;Design&#160;agent&#160;rendered&#160;and&#160;visually&#160;inspected&#160;**25&#160;original&#160;assets**</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L65"></a>65 | <code>(24&#160;command&#160;icons&#160;plus&#160;one&#160;preferences&#160;emblem)&#160;at&#160;16/24/32/48&#160;px&#160;on&#160;both&#160;light</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L66"></a>66 | <code>and&#160;dark&#160;backgrounds:&#160;**200&#160;size/theme&#160;renderings**.&#160;Every&#160;SVG&#160;parsed&#160;as&#160;XML,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L67"></a>67 | <code>uses&#160;the&#160;32-unit&#160;viewBox,&#160;rendered&#160;a&#160;nonempty&#160;image,&#160;and&#160;contained&#160;no&#160;script,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L68"></a>68 | <code>embedded&#160;raster&#160;image,&#160;foreignObject&#160;or&#160;external&#160;dependency.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L69"></a>69 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L70"></a>70 | <code>Contact&#160;sheets:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L71"></a>71 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L72"></a>72 | <code>-&#160;[Dark&#160;toolbar](evidence/toolbar-icons-dark.png)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L73"></a>73 | <code>-&#160;[Light&#160;toolbar](evidence/toolbar-icons-light.png)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>The&#160;primary&#160;workflow&#160;has&#160;distinct&#160;silhouettes&#160;at&#160;24&#160;px.&#160;At&#160;16&#160;px,&#160;screw&#160;detail,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L76"></a>76 | <code>PLC&#160;terminal&#160;divisions&#160;and&#160;calculator&#160;keys&#160;become&#160;secondary&#160;texture;&#160;the&#160;main</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L77"></a>77 | <code>block/shield/route/cabinet/document&#160;silhouettes&#160;remain&#160;recognizable.&#160;Signal&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L78"></a>78 | <code>ladder&#160;strokes&#160;have&#160;dark&#160;under-contours&#160;to&#160;retain&#160;contrast&#160;on&#160;light&#160;toolbars.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L79"></a>79 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L80"></a>80 | <code>The&#160;GUI&#160;engineer&#160;separately&#160;validates&#160;all&#160;24&#160;command&#160;resource&#160;paths&#160;and&#160;actual</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L81"></a>81 | <code>FreeCAD&#160;rendering.&#160;XML/raster&#160;checks&#160;alone&#160;do&#160;not&#160;prove&#160;that&#160;the&#160;commands&#160;are</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L82"></a>82 | <code>registered&#160;correctly&#160;in&#160;FreeCAD.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L83"></a>83 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L84"></a>84 | <code>##&#160;Workbench&#160;creation&#160;references</code> | Starts the section “Workbench creation references”. |
| <a id="L85"></a>85 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L86"></a>86 | <code>The&#160;owner&#160;supplied&#160;FreeCAD&#x27;s&#160;Workbench&#160;creation&#160;guide&#160;and&#160;starter&#160;kit.&#160;The&#160;old</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L87"></a>87 | <code>starter-kit&#160;repository&#160;declares&#160;itself&#160;deprecated&#160;and&#160;points&#160;to&#160;the&#160;maintained</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L88"></a>88 | <code>Addon-Template&#160;cookie&#160;branch.&#160;These&#160;are&#160;packaging&#160;references,&#160;not&#160;instructions</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L89"></a>89 | <code>to&#160;replace&#160;the&#160;working&#160;IntegraCAD&#160;codebase&#160;or&#160;import&#160;another&#160;license&#x27;s&#160;artwork.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L90"></a>90 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L91"></a>91 | <code>-&#160;https://wiki.freecad.org/Workbench_creation</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L92"></a>92 | <code>-&#160;https://github.com/FreeCAD/freecad.workbench_starterkit</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L93"></a>93 | <code>-&#160;https://github.com/FreeCAD/Addon-Template/tree/cookie</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L94"></a>94 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L95"></a>95 | <code>The&#160;wiki&#160;returned&#160;an&#160;Anubis&#160;access&#160;denial&#160;in&#160;the&#160;initial&#160;browser&#160;retrieval.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L96"></a>96 | <code>The&#160;supplied&#160;Google&#160;Lens&#160;PDF&#160;URL&#160;was&#160;not&#160;accessible&#160;through&#160;that&#160;tool;&#160;no&#160;claim</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L97"></a>97 | <code>is&#160;made&#160;that&#160;its&#160;contents&#160;were&#160;reviewed.&#160;The&#160;coordinator&#160;is&#160;checking&#160;available</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L98"></a>98 | <code>primary-source&#160;mirrors&#160;and&#160;any&#160;locally&#160;provided&#160;PDF.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L99"></a>99 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L100"></a>100 | <code>##&#160;Terminal&#160;placement&#160;addition</code> | Starts the section “Terminal placement addition”. |
| <a id="L101"></a>101 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L102"></a>102 | <code>`IA_PlaceTerminal`&#160;uses&#160;`place_terminal.svg`.&#160;Its&#160;target&#160;and&#160;diagonal&#160;placement</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L103"></a>103 | <code>arrow&#160;distinguish&#160;placing&#160;a&#160;terminal&#160;on&#160;a&#160;selected&#160;device&#160;from&#160;the&#160;existing</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L104"></a>104 | <code>terminal-definition&#160;workflow.&#160;The&#160;hardware&#160;category/product&#160;chooser&#160;continues</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L105"></a>105 | <code>to&#160;use&#160;`hardware.svg`,&#160;because&#160;it&#160;is&#160;the&#160;same&#160;hardware-selection&#160;action.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L106"></a>106 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L107"></a>107 | <code>The&#160;additional&#160;SVG&#160;was&#160;checked&#160;as&#160;XML&#160;and&#160;rendered&#160;at&#160;16/24/32/48&#160;px&#160;on&#160;dark</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L108"></a>108 | <code>and&#160;light&#160;backgrounds&#160;(eight&#160;additional&#160;size/theme&#160;renderings),&#160;then&#160;visually</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L109"></a>109 | <code>inspected.&#160;See&#160;[terminal&#160;placement&#160;size&#160;checks](evidence/place-terminal-sizes.png).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L110"></a>110 | <code>There&#160;are&#160;now&#160;26&#160;original&#160;assets:&#160;25&#160;command&#160;icons&#160;and&#160;one&#160;preferences&#160;emblem.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L111"></a>111 | <code>The&#160;existing&#160;brand&#160;SVG&#160;remains&#160;separate.&#160;GUI&#160;engineering&#160;owns&#160;registration&#160;of</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L112"></a>112 | <code>the&#160;new&#160;command&#160;and&#160;native&#160;Qt&#160;resource&#160;validation.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
