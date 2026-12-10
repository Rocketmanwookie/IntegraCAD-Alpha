# docs/adr/0002-ul508a-universal-part-listing-and-standards-guardrails.md

[Original file](../../../../adr/0002-ul508a-universal-part-listing-and-standards-guardrails.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Architecture decision record: UL 508A universal part listing gate and standards profile guardrails. The companion lists its sections and direct file references.

Source SHA-256: `ce293319758a7eac10a261b902b0fca544b1b04bb564a45db1b7735564db2654`. Size: 1,202 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- UL 508A universal part listing gate and standards profile guardrails
- Consequences

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;UL&#160;508A&#160;universal&#160;part&#160;listing&#160;gate&#160;and&#160;standards&#160;profile&#160;guardrails</code> | Starts the section “UL 508A universal part listing gate and standards profile guardrails”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Status:&#160;accepted</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>When&#160;a&#160;project&#160;enables&#160;UL&#160;508A,&#160;the&#160;parts&#160;database&#160;and&#160;every&#160;exported&#160;PDF/BOM&#160;must&#160;enforce&#160;a&#160;**UL&#160;508A&#160;Listing&#160;Gate**:&#160;all&#160;parts&#160;must&#160;carry&#160;verified&#160;UL&#160;508A&#160;Listed/Recognized&#160;metadata,&#160;and&#160;any&#160;part&#160;lacking&#160;that&#160;evidence&#160;must&#160;surface&#160;as&#160;an&#160;explicit&#160;blocker&#160;rather&#160;than&#160;silently&#160;passing.&#160;Simultaneously,&#160;**NFPA&#160;79:2024**&#160;implementation&#160;rules&#160;and&#160;other&#160;controls&#160;standards&#160;(UL&#160;508A,&#160;IEC&#160;60204-1,&#160;NEC,&#160;ISO&#160;13849-1&#160;Category&#160;3,&#160;and&#160;NEC&#160;hazardous-location&#160;rules)&#160;must&#160;sit&#160;behind&#160;explicit&#160;**Standards&#160;Profile&#160;Guardrails**&#160;so&#160;normative&#160;tables,&#160;wire&#160;conventions,&#160;or&#160;ordinary-location&#160;hardware&#160;never&#160;silently&#160;cross&#160;standard&#160;boundaries.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>##&#160;Consequences</code> | Starts the section “Consequences”. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>-&#160;Parts-database&#160;records&#160;and&#160;PDF&#160;schedules&#160;must&#160;carry&#160;explicit&#160;certification/listing&#160;fields&#160;(agency,&#160;listing&#160;type,&#160;UL&#160;file/category&#160;code,&#160;edition/source)&#160;plus&#160;hazardous-location&#160;suitability&#160;metadata.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>-&#160;Standards&#160;research&#160;and&#160;guardrail&#160;definitions&#160;are&#160;vetted&#160;by&#160;the&#160;Controls&#160;Engineering&#160;SME&#160;across&#160;four&#160;tracked&#160;cases&#160;(UL&#160;508A,&#160;NFPA&#160;79&#160;+&#160;cross-standard&#160;guardrails,&#160;Category&#160;3&#160;safety,&#160;and&#160;explosion-proof/hazardous&#160;environments)&#160;before&#160;normative&#160;rules&#160;are&#160;enabled&#160;in&#160;code.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
