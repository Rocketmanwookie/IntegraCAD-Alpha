# integracad/parts.py

[Original file](../../../../integracad/parts.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Defines the common physical-parts filter used to avoid duplicate or nonphysical entries in native and exported bills of materials.

Source SHA-256: `1d0b4ff634f0fd70e9d6a47e095b0a4341d4016fa9013225df317fa47977a52e`. Size: 532 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/STANDARDS_GUARDRAILS_AND_GAPS.md](../docs/STANDARDS_GUARDRAILS_AND_GAPS.md.md) — literal reference on line 14.
- [freecad/IntegraCADAlpha/integrations.py](../freecad/IntegraCADAlpha/integrations.py.md) — import on line 46; literal reference on line 46.
- [integracad/configurator.py](configurator.py.md) — import on line 15.
- [integracad/exports.py](exports.py.md) — import on line 72.
- [integracad/standards.py](standards.py.md) — import on line 13.
- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 48.
- [tests/test_calculations_persistence.py](../tests/test_calculations_persistence.py.md) — import on line 17; literal reference on line 17.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>bom_candidates</code> | [L9](#L9) | Defines bom_candidates(records); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;One&#160;physical-parts&#160;classification&#160;shared&#160;by&#160;native&#160;and&#160;drawing&#160;BOMs.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>PHYSICAL_KINDS&#160;=&#160;frozenset({</code> | Assigns the result of frozenset(a set containing &#x27;CI_Panel&#x27;, &#x27;CI_Backplate&#x27;, &#x27;CI_DINRail&#x27;, &#x27;CI_WireDuct&#x27;, &#x27;CI_TerminalStrip&#x27;, &#x27;CI_Device&#x27;, &#x27;CI_SiemensS71200&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyDevice&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cab…) to PHYSICAL_KINDS. |
| <a id="L3"></a>3 | <code>&#160;&#160;&#160;&#160;&#x27;CI_Panel&#x27;,&#x27;CI_Backplate&#x27;,&#x27;CI_DINRail&#x27;,&#x27;CI_WireDuct&#x27;,&#x27;CI_TerminalStrip&#x27;,</code> | Continues the operation begun on line 2: Assigns the result of frozenset(a set containing &#x27;CI_Panel&#x27;, &#x27;CI_Backplate&#x27;, &#x27;CI_DINRail&#x27;, &#x27;CI_WireDuct&#x27;, &#x27;CI_TerminalStrip&#x27;, &#x27;CI_Device&#x27;, &#x27;CI_SiemensS71200&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyDevice&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cab…) to PHYSICAL_KINDS. |
| <a id="L4"></a>4 | <code>&#160;&#160;&#160;&#160;&#x27;CI_Device&#x27;,&#x27;CI_SiemensS71200&#x27;,&#x27;CI_Fastener&#x27;,&#x27;CI_SafetyDevice&#x27;,&#x27;CI_Wire&#x27;,&#x27;CI_Cable&#x27;,</code> | Continues the operation begun on line 2: Assigns the result of frozenset(a set containing &#x27;CI_Panel&#x27;, &#x27;CI_Backplate&#x27;, &#x27;CI_DINRail&#x27;, &#x27;CI_WireDuct&#x27;, &#x27;CI_TerminalStrip&#x27;, &#x27;CI_Device&#x27;, &#x27;CI_SiemensS71200&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyDevice&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cab…) to PHYSICAL_KINDS. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;&#x27;device&#x27;,&#x27;panel&#x27;,&#x27;rail&#x27;,&#x27;din_rail&#x27;,&#x27;terminal_strip&#x27;,&#x27;hardware&#x27;,&#x27;cpu&#x27;,&#x27;module&#x27;,&#x27;wire&#x27;,&#x27;cable&#x27;,</code> | Continues the operation begun on line 2: Assigns the result of frozenset(a set containing &#x27;CI_Panel&#x27;, &#x27;CI_Backplate&#x27;, &#x27;CI_DINRail&#x27;, &#x27;CI_WireDuct&#x27;, &#x27;CI_TerminalStrip&#x27;, &#x27;CI_Device&#x27;, &#x27;CI_SiemensS71200&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyDevice&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cab…) to PHYSICAL_KINDS. |
| <a id="L6"></a>6 | <code>})</code> | Closes or continues the expression begun on line 2: Assigns the result of frozenset(a set containing &#x27;CI_Panel&#x27;, &#x27;CI_Backplate&#x27;, &#x27;CI_DINRail&#x27;, &#x27;CI_WireDuct&#x27;, &#x27;CI_TerminalStrip&#x27;, &#x27;CI_Device&#x27;, &#x27;CI_SiemensS71200&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyDevice&#x27;, &#x27;CI_Wire&#x27;, &#x27;CI_Cab…) to PHYSICAL_KINDS. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code>def&#160;bom_candidates(records):</code> | Defines bom_candidates(records); its body runs when called. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;return&#160;[r&#160;for&#160;r&#160;in&#160;records&#160;if&#160;r[&#x27;kind&#x27;]&#160;in&#160;PHYSICAL_KINDS</code> | Returns values built from r, for r in records when (r[&#x27;kind&#x27;] is in PHYSICAL_KINDS) and (the result of r[&#x27;properties&#x27;].get(&#x27;include_in_bom&#x27;) is not the same object as False) to the caller and leaves this function. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;r[&#x27;properties&#x27;].get(&#x27;include_in_bom&#x27;)&#160;is&#160;not&#160;False]</code> | Continues the operation begun on line 10: Returns values built from r, for r in records when (r[&#x27;kind&#x27;] is in PHYSICAL_KINDS) and (the result of r[&#x27;properties&#x27;].get(&#x27;include_in_bom&#x27;) is not the same object as False) to the caller and leaves this function. |
