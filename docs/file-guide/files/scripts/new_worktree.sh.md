# scripts/new_worktree.sh

[Original file](../../../../scripts/new_worktree.sh) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Repository text/configuration file; its original content and line explanations follow.

Source SHA-256: `ba716db0bae5e4ee367113229c01615bfd51cbddee582d8637a52f10999864e6`. Size: 428 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#!/bin/sh</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L2"></a>2 | <code>#&#160;Create&#160;a&#160;git&#160;worktree&#160;for&#160;one&#160;parallel&#160;implementer,&#160;branched&#160;from&#160;main.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L3"></a>3 | <code>#&#160;Usage:&#160;scripts/new_worktree.sh&#160;&lt;branch-name&gt;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L4"></a>4 | <code>#&#160;Each&#160;parallel&#160;agent&#160;gets&#160;its&#160;own&#160;worktree&#160;so&#160;branches&#160;never&#160;collide&#160;in&#160;one&#160;checkout.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L5"></a>5 | <code>set&#160;-e</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L6"></a>6 | <code>[&#160;-n&#160;&quot;$1&quot;&#160;]&#160;&#124;&#124;&#160;{&#160;echo&#160;&quot;usage:&#160;$0&#160;&lt;branch-name&gt;&quot;&#160;&gt;&amp;2;&#160;exit&#160;2;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L7"></a>7 | <code>ROOT=&quot;$(git&#160;rev-parse&#160;--show-toplevel)&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L8"></a>8 | <code>DIR=&quot;${ROOT}-$(echo&#160;&quot;$1&quot;&#160;&#124;&#160;tr&#160;&#x27;/&#x27;&#160;&#x27;-&#x27;)&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L9"></a>9 | <code>git&#160;-C&#160;&quot;$ROOT&quot;&#160;worktree&#160;add&#160;-b&#160;&quot;$1&quot;&#160;&quot;$DIR&quot;&#160;main</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L10"></a>10 | <code>echo&#160;&quot;$DIR&quot;</code> | Literal repository text; its content is preserved in the source column. |
