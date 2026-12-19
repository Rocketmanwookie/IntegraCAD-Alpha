# scripts/pr_sanity.sh

[Original file](../../../../scripts/pr_sanity.sh) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Repository text/configuration file; its original content and line explanations follow.

Source SHA-256: `8fe1b29ff7cbec7b6fff3e424e231aa822e56a0474579c9175b1f56867fc74bb`. Size: 728 bytes.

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
| <a id="L2"></a>2 | <code>#&#160;Refuse&#160;a&#160;PR&#160;whose&#160;branch&#160;deletes&#160;more&#160;files&#160;than&#160;it&#160;should&#160;before&#160;it&#160;is&#160;merged.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L3"></a>3 | <code>#&#160;Usage:&#160;scripts/pr_sanity.sh&#160;&lt;branch&gt;&#160;[max-deletions=20]</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L4"></a>4 | <code>#&#160;Exits&#160;non-zero&#160;if&#160;the&#160;branch&#160;deletes&#160;more&#160;than&#160;the&#160;limit&#160;relative&#160;to&#160;origin/main.</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L5"></a>5 | <code>set&#160;-e</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L6"></a>6 | <code>BRANCH=&quot;$1&quot;;&#160;MAX=&quot;${2:-20}&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L7"></a>7 | <code>[&#160;-n&#160;&quot;$BRANCH&quot;&#160;]&#160;&#124;&#124;&#160;{&#160;echo&#160;&quot;usage:&#160;$0&#160;&lt;branch&gt;&#160;[max-deletions]&quot;&#160;&gt;&amp;2;&#160;exit&#160;2;&#160;}</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L8"></a>8 | <code>git&#160;fetch&#160;-q&#160;origin</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L9"></a>9 | <code>DELETED=$(git&#160;diff&#160;--diff-filter=D&#160;--name-only&#160;&quot;origin/main...origin/$BRANCH&quot;&#160;&#124;&#160;wc&#160;-l&#160;&#124;&#160;tr&#160;-d&#160;&#x27;&#160;&#x27;)</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L10"></a>10 | <code>echo&#160;&quot;branch=$BRANCH&#160;files_deleted_vs_main=$DELETED&#160;limit=$MAX&quot;</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L11"></a>11 | <code>if&#160;[&#160;&quot;$DELETED&quot;&#160;-gt&#160;&quot;$MAX&quot;&#160;];&#160;then</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;echo&#160;&quot;REFUSED:&#160;branch&#160;deletes&#160;$DELETED&#160;files&#160;(limit&#160;$MAX).&#160;Inspect&#160;with:&#160;git&#160;diff&#160;--diff-filter=D&#160;--name-only&#160;origin/main...origin/$BRANCH&quot;&#160;&gt;&amp;2</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;exit&#160;1</code> | Literal repository text; its content is preserved in the source column. |
| <a id="L14"></a>14 | <code>fi</code> | Literal repository text; its content is preserved in the source column. |
