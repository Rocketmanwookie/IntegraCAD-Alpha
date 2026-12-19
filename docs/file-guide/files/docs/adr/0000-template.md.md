# docs/adr/0000-template.md

[Original file](../../../../adr/0000-template.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Architecture decision record: ADR-NNNN: <Short Decision Title>. The companion lists its sections and direct file references.

Source SHA-256: `2aa69cf4edf4ad71800baa3bf2dcba81c73f6a7dd958158c83ac1bdac453e4c1`. Size: 607 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- ADR-NNNN: <Short Decision Title>
- Context
- Decision
- Consequences

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;ADR-NNNN:&#160;&lt;Short&#160;Decision&#160;Title&gt;</code> | Starts the section “ADR-NNNN: &lt;Short Decision Title&gt;”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>-&#160;**Date:**&#160;YYYY-MM-DD</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L4"></a>4 | <code>-&#160;**Status:**&#160;Proposed&#160;&#124;&#160;Accepted&#160;&#124;&#160;Superseded&#160;by&#160;ADR-MMMM</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L5"></a>5 | <code>-&#160;**Door&#160;Type:**&#160;One-Way&#160;Door&#160;(hard&#160;to&#160;reverse)&#160;&#124;&#160;Two-Way&#160;Door&#160;(easily&#160;reversible)</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Context</code> | Starts the section “Context”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>&lt;What&#160;problem,&#160;force,&#160;or&#160;constraint&#160;required&#160;a&#160;decision&#160;that&#160;cannot&#160;be&#160;inferred&#160;from&#160;reading&#160;the&#160;code&#160;alone?&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>##&#160;Decision</code> | Starts the section “Decision”. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>&lt;State&#160;the&#160;chosen&#160;architecture,&#160;boundary,&#160;protocol,&#160;or&#160;dependency&#160;clearly&#160;and&#160;directly.&gt;</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>##&#160;Consequences</code> | Starts the section “Consequences”. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>-&#160;**Positive:**&#160;&lt;What&#160;becomes&#160;simpler,&#160;safer,&#160;or&#160;faster.&gt;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L18"></a>18 | <code>-&#160;**Trade-offs&#160;/&#160;Risks:**&#160;&lt;What&#160;costs&#160;or&#160;limits&#160;we&#160;accept,&#160;and&#160;what&#160;would&#160;trigger&#160;revisiting&#160;this&#160;ADR.&gt;</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
