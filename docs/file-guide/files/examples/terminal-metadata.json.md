# examples/terminal-metadata.json

[Original file](../../../../examples/terminal-metadata.json) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Shows the terminal metadata interchange shape, including explicit pin positions, directions, and provenance.

Source SHA-256: `44a99ebf0420cf3de4aa176c9f04cc28bac7dc38a8da9f136f195d9b6574720a`. Size: 251 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 79.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;units&quot;:&#160;&quot;mm&quot;,</code> | Defines the units field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;source&quot;:&#160;&quot;Illustrative&#160;format&#160;only;&#160;replace&#160;with&#160;verified&#160;model&#160;data&quot;,</code> | Defines the source field under item with the literal value shown here. |
| <a id="L4"></a>4 | <code>&#160;&#160;&quot;terminals&quot;:&#160;[</code> | Defines the terminals field under item: starts a list of values/records. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;{&quot;pin&quot;:&#160;&quot;X1:1&quot;,&#160;&quot;position&quot;:&#160;[0,&#160;0,&#160;0],&#160;&quot;direction&quot;:&#160;[0,&#160;0,&#160;1]},</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;{&quot;pin&quot;:&#160;&quot;X1:2&quot;,&#160;&quot;position&quot;:&#160;[5,&#160;0,&#160;0],&#160;&quot;direction&quot;:&#160;[0,&#160;0,&#160;1]}</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L7"></a>7 | <code>&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L8"></a>8 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
