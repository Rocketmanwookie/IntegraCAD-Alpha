# docs/WORKFLOW_HANDS_ON_TEST.md

[Original file](../../../WORKFLOW_HANDS_ON_TEST.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Workflow hands-on test. The companion lists its sections and direct file references.

Source SHA-256: `d9e5aeac7f6124136f38b0e57599e9e219e67eba2a0a35a98a44327cd3abe7d7`. Size: 1,887 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Workflow hands-on test

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Workflow&#160;hands-on&#160;test</code> | Starts the section “Workflow hands-on test”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Use&#160;a&#160;new&#160;disposable&#160;folder&#160;and&#160;SQLite&#160;database.&#160;This&#160;checks&#160;the&#160;current&#160;user&#160;flow;&#160;values&#160;are&#160;example&#160;inputs,&#160;not&#160;released&#160;engineering&#160;values.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>1.&#160;Open&#160;**Project&#160;Setup&#160;&amp;&#160;Infeed**.&#160;Save&#160;a&#160;new&#160;database.&#160;Select&#160;AC,&#160;480&#160;V,&#160;three&#160;phase&#160;and&#160;a&#160;breaker&#160;rating.&#160;Save.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code>2.&#160;Open&#160;**Signal&#160;/&#160;I/O&#160;Definition**.&#160;Add&#160;a&#160;pushbutton&#160;as&#160;a&#160;DI&#160;with&#160;Dry&#160;contact.&#160;Confirm&#160;the&#160;I/O&#160;scope&#160;and&#160;save.&#160;Add&#160;a&#160;pressure&#160;transmitter&#160;as&#160;an&#160;AI,&#160;select&#160;4–20&#160;mA&#160;and&#160;set&#160;its&#160;conductor&#160;count.&#160;Save.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L7"></a>7 | <code>3.&#160;Open&#160;**Managed&#160;Loads**.&#160;Add&#160;a&#160;motor&#160;load&#160;with&#160;VFD&#160;drive,&#160;manual&#160;480&#160;V,&#160;three&#160;phase&#160;and&#160;recorded&#160;FLA.&#160;Save.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>4.&#160;Open&#160;**S7-1200&#160;Hardware&#160;Configuration**&#160;and&#160;run&#160;the&#160;sourced&#160;catalog&#160;proposal&#160;if&#160;a&#160;catalog&#160;is&#160;available.&#160;Then&#160;open&#160;**Power&#160;Analysis**&#160;and&#160;confirm&#160;it&#160;reports&#160;recorded&#160;FLA&#160;versus&#160;the&#160;entered&#160;breaker&#160;without&#160;claiming&#160;a&#160;final&#160;breaker&#160;size.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>5.&#160;Open&#160;**Control&#160;Panel&#160;Layout**.&#160;Choose&#160;**Create&#160;enclosure&#160;/&#160;panel**,&#160;then&#160;choose&#160;**Place&#160;DIN&#160;rail**.&#160;The&#160;rail&#160;must&#160;be&#160;a&#160;child&#160;of&#160;the&#160;panel&#160;or&#160;backplate&#160;in&#160;the&#160;tree.&#160;Place&#160;DIN&#160;hardware&#160;under&#160;that&#160;rail.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>6.&#160;Open&#160;**Generate&#160;Draft&#160;Drawings**&#160;and&#160;choose&#160;an&#160;output&#160;folder.&#160;Confirm&#160;that&#160;SVG&#160;drafts&#160;appear&#160;and&#160;unresolved&#160;facts&#160;remain&#160;visible.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>7.&#160;Open&#160;**Machine&#160;Placement**.&#160;Leave&#160;the&#160;machine&#160;drawing&#160;empty&#160;to&#160;exercise&#160;estimated&#160;lengths,&#160;or&#160;choose&#160;a&#160;drawing.&#160;Confirm&#160;its&#160;stated&#160;length&#160;basis.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>8.&#160;Use&#160;**Field&#160;Wiring&#160;&amp;&#160;Routing**&#160;to&#160;connect&#160;two&#160;mapped&#160;terminals.&#160;Open&#160;**Review&#160;Wire&#160;Schedule**&#160;and&#160;confirm&#160;unresolved&#160;wire-rule&#160;facts&#160;remain&#160;visible&#160;until&#160;you&#160;provide&#160;a&#160;sourced&#160;rule.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>9.&#160;Define&#160;any&#160;required&#160;circuits&#160;and&#160;safety&#160;functions.&#160;Use&#160;**Documentation&#160;&amp;&#160;Export**&#160;for&#160;the&#160;full&#160;package,&#160;then&#160;**Bill&#160;of&#160;materials**&#160;to&#160;create&#160;the&#160;physical-parts&#160;spreadsheet.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>Report&#160;the&#160;first&#160;unexpected&#160;dialog,&#160;missing&#160;command,&#160;tree&#160;relationship,&#160;or&#160;generated-file&#160;problem.&#160;The&#160;FreeCAD&#160;version,&#160;operating&#160;system&#160;and&#160;screenshot&#160;of&#160;the&#160;dialog&#160;are&#160;enough&#160;to&#160;reproduce&#160;most&#160;UI&#160;issues.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
