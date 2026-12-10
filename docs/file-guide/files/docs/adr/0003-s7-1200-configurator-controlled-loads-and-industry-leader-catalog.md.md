# docs/adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md

[Original file](../../../../adr/0003-s7-1200-configurator-controlled-loads-and-industry-leader-catalog.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Architecture decision record: Siemens S7-1200 Configurator, Controlled Loads, and industry-leader panel catalog. The companion lists its sections and direct file references.

Source SHA-256: `fbfc2d6efa29aa5e967b0face9ae7e2b778b9e58e6ffe9c9541b088543d5a364`. Size: 1,238 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/ControlPanelStandard.md](../ControlPanelStandard.md.md) — literal reference on line 5.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Siemens S7-1200 Configurator, Controlled Loads, and industry-leader panel catalog
- Consequences

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Siemens&#160;S7-1200&#160;Configurator,&#160;Controlled&#160;Loads,&#160;and&#160;industry-leader&#160;panel&#160;catalog</code> | Starts the section “Siemens S7-1200 Configurator, Controlled Loads, and industry-leader panel catalog”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Status:&#160;accepted</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>IntegraCAD&#160;Alpha&#160;focuses&#160;its&#160;PLC&#160;**Configurator**&#160;on&#160;the&#160;**Siemens&#160;S7-1200**&#160;family&#160;(keeping&#160;Classic&#160;and&#160;G2&#160;strictly&#160;separated)&#160;while&#160;sourcing&#160;all&#160;other&#160;standard&#160;control-panel&#160;hardware&#160;(enclosures,&#160;disconnects,&#160;breakers,&#160;contactors,&#160;VFDs,&#160;power&#160;supplies,&#160;relays,&#160;terminals,&#160;wire&#160;duct,&#160;safety&#160;devices,&#160;and&#160;pilot&#160;devices)&#160;from&#160;recognized&#160;industry&#160;leaders&#160;according&#160;to&#160;`docs/ControlPanelStandard.md`.&#160;Driven&#160;power&#160;branches&#160;are&#160;modeled&#160;canonically&#160;as&#160;**Controlled&#160;Loads**&#160;(motors,&#160;hydraulic&#160;motors,&#160;pumps,&#160;heat&#160;strips,&#160;VFD/controller-driven&#160;motors,&#160;and&#160;similar&#160;branches)&#160;whose&#160;branch-circuit&#160;protection&#160;and&#160;controller&#160;requirements&#160;are&#160;driven&#160;by&#160;**Motor&#160;Plate**&#160;(or&#160;load&#160;nameplate)&#160;data&#160;rather&#160;than&#160;guessed&#160;from&#160;I/O&#160;counts.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Consequences</code> | Starts the section “Consequences”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;Existing&#160;`Managed&#160;Loads`&#160;/&#160;`CI_ManagedLoad`&#160;code&#160;and&#160;UI&#160;surfaces&#160;should&#160;migrate&#160;cleanly&#160;(expand–contract)&#160;to&#160;the&#160;canonical&#160;**Controlled&#160;Load**&#160;vocabulary&#160;while&#160;preserving&#160;backward&#160;compatibility&#160;with&#160;saved&#160;SQLite&#160;project&#160;records.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;The&#160;Configurator&#160;must&#160;collect&#160;both&#160;**Actual&#160;I/O**&#160;and&#160;**Controlled&#160;Loads**&#160;(with&#160;**Motor&#160;Plate**&#160;facts)&#160;before&#160;proposing&#160;PLC&#160;+&#160;branch-protection&#160;+&#160;panel&#160;hardware.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
