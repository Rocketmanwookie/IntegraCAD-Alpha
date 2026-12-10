# docs/WORKBENCH_GUIDE_REVIEW.md

[Original file](../../../WORKBENCH_GUIDE_REVIEW.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Workbench guide and template review. The companion lists its sections and direct file references.

Source SHA-256: `94a00d9da3266d8e642430c8a13000d930e331b656844d29ea4b2bfbedd58167`. Size: 2,483 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/ICON_DESIGN.md](ICON_DESIGN.md.md) — literal reference on line 49.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Workbench guide and template review
- Applied checks
- PDF availability
- Icon direction

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Workbench&#160;guide&#160;and&#160;template&#160;review</code> | Starts the section “Workbench guide and template review”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>User&#160;supplied&#160;the&#160;FreeCAD&#160;Workbench&#160;creation&#160;page,&#160;the&#160;old&#160;workbench&#160;starter&#160;kit,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code>a&#160;Google&#160;Lens&#160;PDF&#160;link,&#160;and&#160;native&#160;toolbar&#160;screenshots.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>The&#160;live&#160;wiki&#160;endpoint&#160;denied&#160;automated&#160;access.&#160;The&#160;same&#160;page&#160;was&#160;read&#160;through</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L7"></a>7 | <code>FreeCAD&#x27;s&#160;official&#160;documentation&#160;source:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code>https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Workbench_creation.md</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L9"></a>9 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L10"></a>10 | <code>The&#160;linked&#160;starter&#160;kit&#160;explicitly&#160;marks&#160;itself&#160;deprecated&#160;and&#160;points&#160;to&#160;the</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L11"></a>11 | <code>current&#160;cookiecutter&#160;template:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code>https://github.com/FreeCAD/freecad.workbench_starterkit</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L13"></a>13 | <code>https://github.com/FreeCAD/Addon-Template/tree/cookie</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Current&#160;primary&#160;guidance&#160;also&#160;reviewed:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code>https://freecad.github.io/Addon-Academy/Demos/Minimal-Workbench/</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code>https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/Package_Metadata.md</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;Applied&#160;checks</code> | Starts the section “Applied checks”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>-&#160;Namespaced&#160;package&#160;under&#160;freecad/&#160;without&#160;a&#160;namespace-root&#160;__init__.py.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;Headless&#160;domain&#160;modules&#160;do&#160;not&#160;import&#160;FreeCADGui&#160;or&#160;Qt.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;GUI-only&#160;registration,&#160;deferred&#160;command&#160;imports,&#160;correct&#160;Python&#160;workbench&#160;class.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;Native&#160;command&#160;GetResources,&#160;IsActive&#160;and&#160;Activated&#160;interfaces.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;Command-specific&#160;absolute&#160;SVG&#160;paths&#160;and&#160;native&#160;FreeCAD&#160;icon-size&#160;preferences.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;Package&#160;manifest&#160;namespace,&#160;top-level&#160;icon,&#160;matching&#160;class/subdirectory&#160;and</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>&#160;&#160;exact&#160;installed&#160;dependency&#160;names.&#160;Maintainer&#160;contact&#160;follows&#160;the&#160;existing&#160;Git</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L28"></a>28 | <code>&#160;&#160;author&#160;configuration;&#160;no&#160;contact&#160;was&#160;invented.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L29"></a>29 | <code>-&#160;Legacy&#160;root&#160;entry&#160;shim&#160;plus&#160;duplicate-registration&#160;guard&#160;for&#160;mixed&#160;discovery.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;Source&#160;Addon&#160;archive&#160;includes&#160;root&#160;entry&#160;files&#160;and&#160;manifest;&#160;wheel&#160;is&#160;not</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>&#160;&#160;presented&#160;as&#160;a&#160;standalone&#160;Addon&#160;archive.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>The&#160;current&#160;template&#160;is&#160;a&#160;reference,&#160;not&#160;a&#160;reason&#160;to&#160;regenerate&#160;this&#160;implemented</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L34"></a>34 | <code>repository.&#160;No&#160;legacy&#160;template&#160;code&#160;or&#160;license&#160;was&#160;copied&#160;over&#160;the&#160;MIT&#160;project.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>##&#160;PDF&#160;availability</code> | Starts the section “PDF availability”. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>The&#160;Google&#160;Lens&#160;banana&#160;URL&#160;did&#160;not&#160;return&#160;a&#160;readable&#160;PDF.&#160;Local&#160;searches&#160;found</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code>related&#160;older&#160;setup/design&#160;guides,&#160;but&#160;their&#160;identity&#160;as&#160;the&#160;linked&#160;PDF&#160;is&#160;not</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L40"></a>40 | <code>established.&#160;The&#160;exact&#160;linked&#160;PDF&#160;has&#160;not&#160;been&#160;claimed&#160;read.&#160;The&#160;implementation</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L41"></a>41 | <code>comparison&#160;uses&#160;the&#160;official&#160;sources&#160;above&#160;until&#160;a&#160;readable&#160;PDF&#160;is&#160;available.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>##&#160;Icon&#160;direction</code> | Starts the section “Icon direction”. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>The&#160;user&#x27;s&#160;current&#160;FreeCAD&#160;toolbar&#160;screenshot&#160;is&#160;the&#160;visual&#160;reference:&#160;compact</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code>shaded/beveled&#160;forms,&#160;strong&#160;outlines,&#160;native&#160;blue/red/yellow/teal&#160;vocabulary,</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L47"></a>47 | <code>transparent&#160;backgrounds.&#160;Design&#160;primarily&#160;at&#160;24px;&#160;inspect&#160;16/24/32/48px&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L48"></a>48 | <code>light/dark&#160;toolbar&#160;backgrounds.&#160;Do&#160;not&#160;force&#160;a&#160;global&#160;toolbar&#160;size.&#160;See</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L49"></a>49 | <code>ICON_DESIGN.md&#160;for&#160;the&#160;Digital&#160;Design&#160;agent&#x27;s&#160;delivered&#160;assets&#160;and&#160;evidence.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
