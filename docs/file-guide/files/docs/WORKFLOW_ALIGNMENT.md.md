# docs/WORKFLOW_ALIGNMENT.md

[Original file](../../../WORKFLOW_ALIGNMENT.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Workflow alignment. The companion lists its sections and direct file references.

Source SHA-256: `4c32cbd28ed7188cb862f3b505794d7824e252d9bc65d4ca6a0da97806c946f8`. Size: 1,570 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/REQUIREMENTS_ACCEPTANCE.md](REQUIREMENTS_ACCEPTANCE.md.md) — literal reference on line 27.
- [workflow.toml](../workflow.toml.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Workflow alignment

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Workflow&#160;alignment</code> | Starts the section “Workflow alignment”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>`workflow.toml`&#160;is&#160;the&#160;governing&#160;stage&#160;model&#160;for&#160;IntegraCAD&#160;Alpha.&#160;The&#160;workbench&#160;uses&#160;these&#160;stages&#160;in&#160;this&#160;order:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>1.&#160;Project&#160;Intake</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L6"></a>6 | <code>2.&#160;I/O&#160;Definition</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L7"></a>7 | <code>3.&#160;Managed&#160;Loads</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L8"></a>8 | <code>4.&#160;PLC&#160;Configuration</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L9"></a>9 | <code>5.&#160;Power&#160;Analysis</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L10"></a>10 | <code>6.&#160;Enclosure&#160;Layout</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L11"></a>11 | <code>7.&#160;Drawing&#160;Generation</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L12"></a>12 | <code>8.&#160;Machine&#160;Placement</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L13"></a>13 | <code>9.&#160;Wire&#160;Schedule</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L14"></a>14 | <code>10.&#160;Bill&#160;of&#160;Materials</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>The&#160;workflow&#160;is&#160;a&#160;planning&#160;and&#160;navigation&#160;model.&#160;A&#160;stage&#160;can&#160;display&#160;draft&#160;output&#160;while&#160;required&#160;information&#160;remains&#160;unresolved.&#160;In&#160;particular,&#160;drawings&#160;generated&#160;before&#160;machine&#160;placement&#160;and&#160;wire&#160;scheduling&#160;must&#160;identify&#160;their&#160;estimated&#160;or&#160;missing&#160;wire&#160;facts.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L17"></a>17 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L18"></a>18 | <code>The&#160;following&#160;user-directed&#160;rules&#160;apply&#160;to&#160;every&#160;stage:</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L19"></a>19 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L20"></a>20 | <code>-&#160;Actual&#160;I/O&#160;is&#160;the&#160;single&#160;place&#160;to&#160;create&#160;and&#160;review&#160;controller&#160;channels.&#160;Function/device&#160;prompts&#160;do&#160;not&#160;create&#160;channels.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L21"></a>21 | <code>-&#160;Managed&#160;loads&#160;cover&#160;motor&#160;and&#160;other&#160;driven&#160;load&#160;circuits&#160;separately&#160;from&#160;controller&#160;I/O.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;Hardware&#160;selection&#160;must&#160;meet&#160;explicit&#160;I/O&#160;demand&#160;plus&#160;20&#160;percent&#160;spare&#160;capacity&#160;for&#160;AI,&#160;AO,&#160;DI,&#160;and&#160;DO.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;IEC&#160;device&#160;naming&#160;is&#160;used&#160;throughout.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;Power,&#160;conductor,&#160;protection,&#160;safety,&#160;hazardous-location,&#160;and&#160;enclosure&#160;results&#160;require&#160;their&#160;stated&#160;inputs,&#160;source-backed&#160;rules,&#160;and&#160;engineer&#160;review.&#160;The&#160;workflow&#x27;s&#160;placeholder&#160;factors&#160;do&#160;not&#160;by&#160;themselves&#160;prove&#160;code&#160;compliance&#160;or&#160;construction&#160;suitability.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;Rail-mounted&#160;parts&#160;are&#160;children&#160;of&#160;their&#160;specific&#160;DIN&#160;rail&#160;in&#160;the&#160;project&#160;tree.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L27"></a>27 | <code>Current&#160;implementation&#160;work&#160;must&#160;close&#160;each&#160;stage&#x27;s&#160;stated&#160;inputs&#160;and&#160;outputs&#160;before&#160;claiming&#160;that&#160;stage&#160;complete.&#160;`docs/REQUIREMENTS_ACCEPTANCE.md`&#160;records&#160;the&#160;implementation&#160;evidence&#160;and&#160;remaining&#160;acceptance&#160;work.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
