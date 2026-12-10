# docs/INFEED_SIZING_RULE.md

[Original file](../../../INFEED_SIZING_RULE.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Sourced infeed conductor proposal. The companion lists its sections and direct file references.

Source SHA-256: `cafa9dedef7598492da561a4b095465301fddf96c4d8a483890ce40c59c7f3ec`. Size: 3,900 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/QUICK_START.md](QUICK_START.md.md) — literal reference on line 17.
- [docs/TOOLBAR_WORKFLOW.md](TOOLBAR_WORKFLOW.md.md) — literal reference on line 23.

## Document sections

- Sourced infeed conductor proposal

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Sourced&#160;infeed&#160;conductor&#160;proposal</code> | Starts the section “Sourced infeed conductor proposal”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Project&#160;Intake&#160;records&#160;the&#160;**upstream&#160;breaker&#160;rating**,&#160;**expected&#160;running/load&#160;current**,&#160;**available&#160;fault&#160;current**&#160;and&#160;**one-way&#160;breaker-to-machine-disconnect/control-panel&#160;routed&#160;length&#160;in&#160;feet**&#160;as&#160;separate&#160;facts.&#160;The&#160;wire-status&#160;field&#160;does&#160;not&#160;derive&#160;one&#160;from&#160;another.&#160;If&#160;required&#160;facts&#160;or&#160;rule&#160;data&#160;are&#160;absent,&#160;it&#160;reports&#160;**Unresolved**.&#160;The&#160;user&#160;can&#160;still&#160;save&#160;a&#160;draft&#160;project.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>A&#160;selected&#160;rule&#160;file&#160;is&#160;JSON&#160;with&#160;a&#160;top-level&#160;`infeed`&#160;object.&#160;It&#160;is&#160;a&#160;project-specific&#160;engineering&#160;input,&#160;not&#160;a&#160;bundled&#160;NFPA&#160;79&#160;or&#160;UL&#160;508A&#160;table.&#160;Supply&#160;its&#160;values&#160;from&#160;a&#160;licensed,&#160;applicable&#160;source&#160;and&#160;check&#160;the&#160;installation&#160;conditions&#160;before&#160;using&#160;a&#160;candidate.&#160;The&#160;file&#160;must&#160;be&#160;smaller&#160;than&#160;2&#160;MB.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>```json</code> | Opens a literal example/code block. |
| <a id="L8"></a>8 | <code>{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L9"></a>9 | <code>&#160;&#160;&quot;infeed&quot;:&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&quot;profile&quot;:&#160;&quot;project-specific&#160;reviewed&#160;method&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&quot;source&quot;:&#160;{&quot;document&quot;:&#160;&quot;source&#160;title&quot;,&#160;&quot;revision&quot;:&#160;&quot;source&#160;revision&quot;,&#160;&quot;locator&quot;:&#160;&quot;table/section&quot;},</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&quot;material&quot;:&#160;&quot;reviewed&#160;conductor&#160;material&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&quot;insulation&quot;:&#160;&quot;reviewed&#160;insulation/rating&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&quot;installation_method&quot;:&#160;&quot;reviewed&#160;wiring&#160;method&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&quot;termination_temperature_c&quot;:&#160;75,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&quot;ambient_c&quot;:&#160;30,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&quot;current_carrying_conductors&quot;:&#160;3,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&quot;condition_basis&quot;:&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;ambient_c&quot;:&#160;30,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;current_carrying_conductors&quot;:&#160;3,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;termination_temperature_c&quot;:&#160;75,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;source&quot;:&#160;{&quot;document&quot;:&#160;&quot;condition&#160;source&#160;title&quot;,&#160;&quot;revision&quot;:&#160;&quot;revision&quot;,&#160;&quot;locator&quot;:&#160;&quot;conditions/derating&#160;section&quot;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;},</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&quot;required_current_factor&quot;:&#160;1.0,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&quot;breaker_ampacity_factor&quot;:&#160;1.0,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&quot;voltage_drop_multiplier&quot;:&#160;1.732,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&quot;max_drop_percent&quot;:&#160;3.0,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&quot;correction_factors&quot;:&#160;[],</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&quot;environment_reviewed&quot;:&#160;false,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&quot;hazardous_location_reviewed&quot;:&#160;false,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&quot;hazardous_location_classification&quot;:&#160;&quot;&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&quot;ampacity_table&quot;:&#160;[</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;{</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;size&quot;:&#160;&quot;1/0&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;size_unit&quot;:&#160;&quot;AWG&quot;,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;ampacity_a&quot;:&#160;1,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;resistance_ohm_km&quot;:&#160;1,</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;source&quot;:&#160;{&quot;document&quot;:&#160;&quot;source&#160;title&quot;,&#160;&quot;revision&quot;:&#160;&quot;source&#160;revision&quot;,&#160;&quot;locator&quot;:&#160;&quot;specific&#160;row&quot;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;]</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L41"></a>41 | <code>&#160;&#160;}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L42"></a>42 | <code>}</code> | Literal example or diagram in the document; it is not executed by reading this file. |
| <a id="L43"></a>43 | <code>```</code> | Closes the literal example/code block. |
| <a id="L44"></a>44 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L45"></a>45 | <code>**The&#160;numbers&#160;above&#160;only&#160;illustrate&#160;the&#160;JSON&#160;fields.&#160;They&#160;are&#160;deliberately&#160;unsuitable&#160;for&#160;design.**&#160;Do&#160;not&#160;use&#160;this&#160;example&#160;as&#160;a&#160;real&#160;rule&#160;file.&#160;Table&#160;entries&#160;must&#160;contain&#160;actual&#160;source-backed&#160;ampacity&#160;and&#160;resistance&#160;values&#160;in&#160;the&#160;stated&#160;units&#160;and&#160;be&#160;ordered&#160;by&#160;the&#160;designer&#x27;s&#160;selection&#160;preference;&#160;the&#160;helper&#160;returns&#160;the&#160;first&#160;entry&#160;that&#160;passes.&#160;AWG&#160;accepts&#160;1–40&#160;and&#160;1/0–4/0;&#160;metric&#160;entries&#160;use&#160;a&#160;positive&#160;area&#160;in&#160;mm².&#160;The&#160;`condition_basis`&#160;must&#160;carry&#160;a&#160;source&#160;and&#160;repeat&#160;the&#160;ambient,&#160;current-carrying&#160;conductor&#160;count&#160;and&#160;termination&#160;temperature&#160;used&#160;in&#160;the&#160;rule,&#160;so&#160;the&#160;cited&#160;table&#160;can&#160;be&#160;checked&#160;against&#160;the&#160;actual&#160;conditions.&#160;`correction_factors`&#160;are&#160;explicit&#160;factors&#160;in&#160;`(0,&#160;1]`;&#160;use&#160;an&#160;empty&#160;array&#160;only&#160;when&#160;unity&#160;is&#160;justified.&#160;Set&#160;`environment_reviewed`&#160;to&#160;`true`&#160;after&#160;documenting&#160;harsh-environment&#160;effects&#160;when&#160;that&#160;request&#160;is&#160;checked.&#160;Classified-location&#160;requests&#160;additionally&#160;require&#160;a&#160;nonempty&#160;classification&#160;field&#160;in&#160;Project&#160;Intake,&#160;`hazardous_location_reviewed:&#160;true`&#160;in&#160;the&#160;rule,&#160;and&#160;an&#160;exactly&#160;matching&#160;`hazardous_location_classification`&#160;in&#160;the&#160;rule.&#160;This&#160;records&#160;a&#160;review&#160;gate;&#160;it&#160;does&#160;not&#160;certify&#160;a&#160;hazardous&#160;installation.&#160;The&#160;selected&#160;method&#160;must&#160;match&#160;material,&#160;insulation,&#160;termination&#160;rating,&#160;ambient,&#160;conductor&#160;count,&#160;routing&#160;and&#160;load&#160;duty.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L46"></a>46 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L47"></a>47 | <code>The&#160;helper&#160;checks&#160;corrected&#160;ampacity&#160;against&#160;the&#160;greater&#160;of&#160;`load&#160;current&#160;×&#160;required_current_factor`&#160;and&#160;`breaker&#160;rating&#160;×&#160;breaker_ampacity_factor`.&#160;Its&#160;voltage-drop&#160;estimate&#160;uses&#160;supplied&#160;resistance&#160;and&#160;`voltage_drop_multiplier`&#160;over&#160;the&#160;entered&#160;one-way&#160;length.&#160;It&#160;does&#160;not&#160;calculate&#160;reactance,&#160;short-circuit&#160;withstand,&#160;protective&#160;coordination,&#160;SCCR,&#160;grounding,&#160;hazardous-location&#160;suitability&#160;or&#160;safety-system&#160;performance.&#160;The&#160;result&#160;status&#160;is&#160;**needs&#160;engineering&#160;decision**,&#160;never&#160;a&#160;construction&#160;release.&#160;The&#160;designer&#160;must&#160;verify&#160;the&#160;source,&#160;method,&#160;applicable&#160;edition,&#160;actual&#160;load&#160;and&#160;site&#160;conditions,&#160;and&#160;record&#160;an&#160;independent&#160;approval&#160;in&#160;the&#160;project&#160;process.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
