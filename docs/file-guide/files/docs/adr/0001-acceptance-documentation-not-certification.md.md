# docs/adr/0001-acceptance-documentation-not-certification.md

[Original file](../../../../adr/0001-acceptance-documentation-not-certification.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Architecture decision record: Acceptance documentation, not software certification. The companion lists its sections and direct file references.

Source SHA-256: `60245b0191d1d8ebcf6bdab7a9810d2f772ad1f13482792bfd5eec442f8a9e86`. Size: 601 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Acceptance documentation, not software certification

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Acceptance&#160;documentation,&#160;not&#160;software&#160;certification</code> | Starts the section “Acceptance documentation, not software certification”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Status:&#160;accepted</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>IntegraCAD&#160;Alpha&#160;produces&#160;an&#160;**Acceptance&#160;Documentation&#160;Package**&#160;intended&#160;to&#160;be&#160;handed&#160;to&#160;a&#160;qualified&#160;engineer&#160;so&#160;they&#160;can&#160;evaluate&#160;whether&#160;a&#160;control-panel&#160;design&#160;is&#160;acceptable.&#160;Passing&#160;through&#160;the&#160;workbench,&#160;generating&#160;green&#160;automated&#160;tests,&#160;or&#160;setting&#160;a&#160;local&#160;`verified`&#160;attribution&#160;never&#160;certifies&#160;code&#160;compliance,&#160;UL&#160;508A&#160;listing,&#160;or&#160;achieved&#160;machine-safety&#160;performance;&#160;all&#160;exports,&#160;PDFs,&#160;and&#160;review&#160;surfaces&#160;must&#160;retain&#160;unresolved&#160;states,&#160;provenance,&#160;and&#160;explicit&#160;human-review&#160;disclaimers&#160;rather&#160;than&#160;claiming&#160;approval.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
