# docs/plans/README.md

[Original file](../../../../plans/README.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Implementation plan: Plans & Design Specs. The companion lists its sections and direct file references.

Source SHA-256: `2acbeda7810d9a76c6e3383b56445d6e9c96d26a5b4c68b22516668352e77fb8`. Size: 641 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/agents/issue-tracker.md](../agents/issue-tracker.md.md) — literal reference on line 8.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Plans & Design Specs
- Durable Plans vs. Execution Tickets

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Plans&#160;&amp;&#160;Design&#160;Specs</code> | Starts the section “Plans &amp; Design Specs”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Durable&#160;plans,&#160;architectural&#160;specs,&#160;and&#160;cross-session&#160;handoffs&#160;for&#160;this&#160;repository&#160;live&#160;in&#160;this&#160;folder&#160;as&#160;`YYYY-MM-DD-&lt;topic&gt;.md`.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Durable&#160;Plans&#160;vs.&#160;Execution&#160;Tickets</code> | Starts the section “Durable Plans vs. Execution Tickets”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>-&#160;**`docs/plans/YYYY-MM-DD-&lt;topic&gt;.md`&#160;(Durable):**&#160;Approved&#160;feature&#160;specs,&#160;architecture&#160;plans,&#160;migration&#160;blueprints,&#160;and&#160;multi-session&#160;handoff&#160;notes&#160;committed&#160;with&#160;the&#160;codebase.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>-&#160;**Issue&#160;Tracker&#160;(`docs/agents/issue-tracker.md`&#160;or&#160;`.scratch/&lt;feature&gt;/`):**&#160;Granular&#160;execution&#160;tickets&#160;derived&#160;from&#160;an&#160;approved&#160;spec.&#160;Check&#160;`docs/agents/issue-tracker.md`&#160;for&#160;whether&#160;this&#160;repo&#160;tracks&#160;tickets&#160;in&#160;GitHub/GitLab&#160;Issues&#160;or&#160;local&#160;`.scratch/`&#160;markdown.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
