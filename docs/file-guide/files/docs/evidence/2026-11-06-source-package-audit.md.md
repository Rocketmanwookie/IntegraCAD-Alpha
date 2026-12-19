# docs/evidence/2026-11-06-source-package-audit.md

[Original file](../../../../evidence/2026-11-06-source-package-audit.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Historical activity or verification record: Focused source-package and import audit — 2026-11-06. The companion lists its sections and direct file references.

Source SHA-256: `74cc78ed2c22ef8e4413463648458b558a78b63ff7a6fd7b102a7a81990d53b1`. Size: 5,396 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/evidence/integracad_import_formats.json](integracad_import_formats.json.md) — literal reference on line 26.
- [package.xml](../../package.xml.md) — literal reference on line 20.
- [scripts/package_workbench.py](../../scripts/package_workbench.py.md) — literal reference on line 9.

Incoming imports and literal references from other scanned files:

- [docs/STATUS.md](../STATUS.md.md) — literal reference on line 51.

## Document sections

- Focused source-package and import audit — 2026-11-06
- Package provenance: verified artifact and fixed workflow
- Python source distribution: unsupported developer artifact
- Native CAD format acceptance: IGES is still failing
- Metadata and acceptance traceability

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Focused&#160;source-package&#160;and&#160;import&#160;audit&#160;—&#160;2026-11-06</code> | Starts the section “Focused source-package and import audit — 2026-11-06”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Inspected&#160;clean&#160;branch&#160;`develop`,&#160;HEAD&#160;`0092efab64fe5d5770bce33b0a4252cbe05d587f`,&#160;then&#160;made&#160;the&#160;bounded&#160;packaging&#160;fix&#160;below.&#160;This&#160;report&#160;does&#160;not&#160;grant&#160;complete-product&#160;acceptance.&#160;No&#160;original&#160;checkout,&#160;live&#160;service,&#160;user&#160;project&#160;or&#160;external&#160;repository&#160;was&#160;modified.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Package&#160;provenance:&#160;verified&#160;artifact&#160;and&#160;fixed&#160;workflow</code> | Starts the section “Package provenance: verified artifact and fixed workflow”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>Independently&#160;opened&#160;`IntegraCAD-Alpha-0092efa-development.zip`&#160;and&#160;compared&#160;**all&#160;107&#160;tracked&#160;source&#160;entries**&#160;against&#160;`git&#160;show&#160;0092efa:&lt;path&gt;`.&#160;There&#160;were&#160;**zero&#160;mismatches**.&#160;Its&#160;BUILD_INFO&#160;commit&#160;matches&#160;that&#160;HEAD.&#160;ZIP&#160;SHA256:&#160;`7584863fb4932113dfa1b3f3726d389f3bf451f3f5d3f160e817d0c30e1538f5`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>Found&#160;and&#160;fixed&#160;a&#160;workflow&#160;bug:&#160;the&#160;packager&#160;wrote&#160;HEAD&#160;into&#160;BUILD_INFO&#160;but&#160;read&#160;arbitrary&#160;current&#160;working-tree&#160;bytes.&#160;Dirty/staged&#160;changes&#160;could&#160;therefore&#160;be&#160;mislabeled&#160;as&#160;committed&#160;source,&#160;and&#160;untracked&#160;modules&#160;silently&#160;omitted.&#160;`scripts/package_workbench.py`&#160;now&#160;refuses&#160;modified,&#160;staged&#160;or&#160;untracked&#160;nonignored&#160;content&#160;before&#160;creating&#160;an&#160;archive.&#160;Normal&#160;Git-ignored&#160;build&#160;artifacts&#160;remain&#160;excluded.&#160;The&#160;isolated&#160;regression&#160;creates&#160;a&#160;temporary&#160;Git&#160;fixture;&#160;two&#160;negative&#160;tests&#160;failed&#160;against&#160;the&#160;old&#160;script&#160;and&#160;pass&#160;after&#160;the&#160;fix.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>Executed:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>-&#160;`python3&#160;-W&#160;error::ResourceWarning&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests&#160;-p&#160;test_packaging.py&#160;-v`:&#160;**3&#160;tests&#160;passed&#160;in&#160;0.309&#160;seconds**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>-&#160;`python3&#160;-W&#160;error::ResourceWarning&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests&#160;-q`:&#160;**137&#160;tests&#160;passed&#160;in&#160;4.517&#160;seconds**.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>The&#160;existing0092efa&#160;ZIP&#160;remains&#160;accurate&#160;for&#160;its&#160;recorded&#160;old&#160;commit.&#160;It&#160;cannot&#160;include&#160;this&#160;subsequent&#160;fix/tests/docs&#160;until&#160;they&#160;are&#160;committed&#160;and&#160;a&#160;newly&#160;named&#160;source&#160;archive&#160;is&#160;built.&#160;No&#160;existing&#160;deliverable&#160;was&#160;overwritten.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>##&#160;Python&#160;source&#160;distribution:&#160;unsupported&#160;developer&#160;artifact</code> | Starts the section “Python source distribution: unsupported developer artifact”. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>A&#160;local&#160;setuptools&#160;sdist&#160;build&#160;succeeds&#160;and&#160;includes&#160;the&#160;current&#160;domain/library/panel&#160;selection&#160;modules,&#160;but&#160;it&#160;omits&#160;root&#160;InitGui.py,&#160;package.xml,&#160;installation/packaging&#160;scripts,&#160;QUICK_START&#160;and&#160;the&#160;example&#160;catalog.&#160;It&#160;includes&#160;test_packaging.py,&#160;which&#160;references&#160;the&#160;omitted&#160;packaging&#160;script;&#160;the&#160;sdist&#x27;s&#160;bundled&#160;tests&#160;are&#160;therefore&#160;not&#160;a&#160;self-contained&#160;test&#160;distribution.&#160;It&#160;must&#160;remain&#160;an&#160;explicitly&#160;unsupported&#160;developer&#160;artifact,&#160;not&#160;a&#160;FreeCAD&#160;Addon&#160;or&#160;complete&#160;source-delivery&#160;archive.&#160;The&#160;coordinator&#160;chose&#160;not&#160;to&#160;broaden&#160;packaging&#160;scope&#160;during&#160;this&#160;audit.&#160;The&#160;source&#160;Addon&#160;ZIP&#160;is&#160;the&#160;intended&#160;distributable.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>Setuptools&#160;also&#160;reports&#160;a&#160;deprecation&#160;warning&#160;for&#160;the&#160;TOML&#160;table&#160;license&#160;form.&#160;The&#160;MIT&#160;license&#160;is&#160;present;&#160;migrating&#160;to&#160;SPDX&#160;string&#160;syntax&#160;requires&#160;coordinating&#160;the&#160;setuptools&#160;minimum&#160;and&#160;is&#160;a&#160;future&#160;maintenance&#160;task,&#160;not&#160;evidence&#160;of&#160;changed&#160;license&#160;rights.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L23"></a>23 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L24"></a>24 | <code>##&#160;Native&#160;CAD&#160;format&#160;acceptance:&#160;IGES&#160;is&#160;still&#160;failing</code> | Starts the section “Native CAD format acceptance: IGES is still failing”. |
| <a id="L25"></a>25 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L26"></a>26 | <code>Committed&#160;`docs/evidence/integracad_import_formats.json`&#160;reports:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L27"></a>27 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L28"></a>28 | <code>&#124;&#160;Fixture&#160;format&#160;&#124;&#160;Objects&#160;&#124;&#160;Volume&#160;&#124;&#160;Result&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L29"></a>29 | <code>&#124;---&#124;---:&#124;---:&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L30"></a>30 | <code>&#124;&#160;STEP&#160;&#124;&#160;1&#160;&#124;&#160;6000&#160;&#124;&#160;Fixture&#160;geometry&#160;imported&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L31"></a>31 | <code>&#124;&#160;IGES&#160;&#124;&#160;0&#160;&#124;&#160;0&#160;&#124;&#160;**Failed&#160;/&#160;unclosed**&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L32"></a>32 | <code>&#124;&#160;FCStd&#160;&#124;&#160;1&#160;&#124;&#160;6000&#160;&#124;&#160;Fixture&#160;geometry&#160;imported&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L33"></a>33 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L34"></a>34 | <code>The&#160;report&#160;has&#160;`ok=false`.&#160;A&#160;file&#160;filter&#160;listing&#160;IGES&#160;or&#160;a&#160;library&#160;signature-validation&#160;test&#160;does&#160;not&#160;close&#160;native&#160;import&#160;acceptance.&#160;R10&#160;remains&#160;partial&#160;until&#160;a&#160;valid&#160;native&#160;IGES&#160;sample&#160;creates&#160;expected&#160;geometry&#160;and&#160;failure&#160;handling&#160;is&#160;checked.&#160;These&#160;are&#160;synthetic&#160;fixture&#160;results,&#160;not&#160;manufacturer-model&#160;validation.&#160;The&#160;record&#160;does&#160;not&#160;yet&#160;isolate&#160;whether&#160;export&#160;fixture&#160;generation,&#160;importer&#160;choice&#160;or&#160;import&#160;behavior&#160;caused&#160;the&#160;zero-object&#160;result.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L35"></a>35 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L36"></a>36 | <code>##&#160;Metadata&#160;and&#160;acceptance&#160;traceability</code> | Starts the section “Metadata and acceptance traceability”. |
| <a id="L37"></a>37 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L38"></a>38 | <code>package.xml&#160;parses&#160;under&#160;the&#160;FreeCAD&#160;metadata&#160;namespace,&#160;declares0.1.0/IntegraCADWorkbench/develop,&#160;references&#160;an&#160;existing&#160;root&#160;icon,&#160;and&#160;includes&#160;dependency&#160;names.&#160;This&#160;audit&#160;checked&#160;those&#160;structural&#160;fields;&#160;it&#160;did&#160;not&#160;independently&#160;run&#160;Addon&#160;Manager&#160;installation&#160;or&#160;establish&#160;every&#160;supported&#160;FreeCAD&#160;version.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L39"></a>39 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L40"></a>40 | <code>&#124;&#160;Requirement&#160;&#124;&#160;Existing&#160;evidence&#160;&#124;&#160;Still&#160;needed&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L41"></a>41 | <code>&#124;---&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L42"></a>42 | <code>&#124;&#160;R10&#160;STEP/IGES/FCStd&#160;&#124;&#160;Native&#160;format&#160;report&#160;above;&#160;STEP/FCStd&#160;fixture&#160;success&#160;&#124;&#160;Correct/verify&#160;IGES&#160;and&#160;retain&#160;failure&#160;rollback&#160;evidence&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L43"></a>43 | <code>&#124;&#160;R11&#160;electro-enhanced&#160;terminals&#160;&#124;&#160;Manual&#160;mapping/explicit&#160;JSON&#160;metadata&#160;contracts&#160;and&#160;native&#160;fixture&#160;reports&#160;&#124;&#160;Actual&#160;manufacturer&#x27;s&#160;electro-enhanced&#160;export&#160;and&#160;retained&#160;terminal&#160;semantics&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L44"></a>44 | <code>&#124;&#160;R12&#160;project/global&#160;library&#160;&#124;&#160;Global-library&#160;native22checks/14forms&#160;and&#160;unit&#160;regression&#160;evidence&#160;&#124;&#160;Relevant&#160;real&#160;vendor&#160;asset&#160;plus&#160;whole-project&#160;acceptance&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L45"></a>45 | <code>&#124;&#160;R19/R21/R22&#160;hardware/system&#160;selection&#160;&#124;&#160;Current&#160;G2&#160;CPU+fourSM&#160;catalog;&#160;generic&#160;source-governed21-role&#160;panel&#160;selector&#160;&#124;&#160;Full&#160;reviewed&#160;project&#160;inventory/policies;&#160;actual&#160;network/HMI/accessory&#160;scenarios&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L46"></a>46 | <code>&#124;&#160;R34/R35&#160;drawings&#160;&#124;&#160;Native&#160;projections/reference&#160;dimensions&#160;and&#160;embedded&#160;fixture&#160;tables&#160;&#124;&#160;Full&#160;real-machine&#160;fabrication/tolerance/revision&#160;reconciliation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L47"></a>47 | <code>&#124;&#160;R40&#160;install/distribution&#160;&#124;&#160;Working&#160;source&#160;Addon&#160;ZIP&#160;byte-for-byte&#160;against0092efa;&#160;QUICK_START&#160;exists&#160;&#124;&#160;New&#160;checkpoint&#160;archive&#160;after&#160;this&#160;fix&#160;and&#160;install/walkthrough&#160;validation;&#160;unsupported&#160;sdist&#160;must&#160;not&#160;be&#160;offered&#160;as&#160;complete&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L48"></a>48 | <code>&#124;&#160;R42&#160;complete&#160;release&#160;&#124;&#160;Full&#160;matrix&#160;and&#160;open-scope&#160;status&#160;retained&#160;&#124;&#160;All&#160;original&#160;required&#160;feature&#160;evidence,&#160;engineering/user&#160;reviews&#160;and&#160;remaining&#160;findings&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L49"></a>49 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L50"></a>50 | <code>The&#160;matrix&#160;is&#160;a&#160;requirement&#160;checklist;&#160;its&#160;existing&#160;owner/evidence-type&#160;column&#160;alone&#160;is&#160;not&#160;a&#160;per-row&#160;execution&#160;receipt.&#160;Preserve&#160;explicit&#160;results/artifact/runtime/reviewer&#160;links&#160;when&#160;closing&#160;each&#160;row.&#160;Current&#160;algorithms&#160;and&#160;metadata&#160;are&#160;not&#160;a&#160;substitute&#160;for&#160;reviewed&#160;normative&#160;wire/sizing/safety&#160;rule&#160;data.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
