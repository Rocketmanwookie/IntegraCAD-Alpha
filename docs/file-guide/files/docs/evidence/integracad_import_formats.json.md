# docs/evidence/integracad_import_formats.json

[Original file](../../../../evidence/integracad_import_formats.json) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Saved machine-readable acceptance evidence for import formats. Recorded results apply to their captured run, not automatically to this checkout.

Source SHA-256: `e5a051e2f425147a1d456c6e3b17a24f06f3d00a0518170533cd6b661705697f`. Size: 519 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/STATUS.md](../STATUS.md.md) — literal reference on line 31.
- [docs/agent_inventory/REMAINING_ITEMS.md](../agent_inventory/REMAINING_ITEMS.md.md) — literal reference on line 24.
- [docs/evidence/2026-11-06-source-package-audit.md](2026-11-06-source-package-audit.md.md) — literal reference on line 26.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;runtime&quot;:&#160;&quot;FreeCAD&#160;1.1.4&#160;(1.1.4R45040)&quot;,</code> | Defines the runtime field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;.step&quot;:&#160;{</code> | Defines the .step field under item: starts a nested object. |
| <a id="L4"></a>4 | <code>&#160;&#160;&#160;&#160;&quot;objects&quot;:&#160;1,</code> | Defines the objects field under item..step with the literal value shown here. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;&quot;volume&quot;:&#160;6000.0</code> | Defines the volume field under item..step with the literal value shown here. |
| <a id="L6"></a>6 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L7"></a>7 | <code>&#160;&#160;&quot;.iges&quot;:&#160;{</code> | Defines the .iges field under item: starts a nested object. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&quot;objects&quot;:&#160;1,</code> | Defines the objects field under item..iges with the literal value shown here. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&quot;volume&quot;:&#160;6000.0</code> | Defines the volume field under item..iges with the literal value shown here. |
| <a id="L10"></a>10 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L11"></a>11 | <code>&#160;&#160;&quot;.igs&quot;:&#160;{</code> | Defines the .igs field under item: starts a nested object. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&quot;objects&quot;:&#160;1,</code> | Defines the objects field under item..igs with the literal value shown here. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&quot;volume&quot;:&#160;6000.0</code> | Defines the volume field under item..igs with the literal value shown here. |
| <a id="L14"></a>14 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L15"></a>15 | <code>&#160;&#160;&quot;.FCStd&quot;:&#160;{</code> | Defines the .FCStd field under item: starts a nested object. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&quot;objects&quot;:&#160;1,</code> | Defines the objects field under item..FCStd with the literal value shown here. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&quot;volume&quot;:&#160;6000.0</code> | Defines the volume field under item..FCStd with the literal value shown here. |
| <a id="L18"></a>18 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L19"></a>19 | <code>&#160;&#160;&quot;corrupt_iges_rollback&quot;:&#160;{</code> | Defines the corrupt_iges_rollback field under item: starts a nested object. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&quot;rejected&quot;:&#160;true,</code> | Defines the rejected field under item.corrupt_iges_rollback with the literal value shown here. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&quot;cad_clean&quot;:&#160;true,</code> | Defines the cad_clean field under item.corrupt_iges_rollback with the literal value shown here. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&quot;db_clean&quot;:&#160;true</code> | Defines the db_clean field under item.corrupt_iges_rollback with the literal value shown here. |
| <a id="L23"></a>23 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L24"></a>24 | <code>&#160;&#160;&quot;empty_iges_rollback&quot;:&#160;{</code> | Defines the empty_iges_rollback field under item: starts a nested object. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&quot;rejected&quot;:&#160;true,</code> | Defines the rejected field under item.empty_iges_rollback with the literal value shown here. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&quot;cad_clean&quot;:&#160;true,</code> | Defines the cad_clean field under item.empty_iges_rollback with the literal value shown here. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&quot;db_clean&quot;:&#160;true</code> | Defines the db_clean field under item.empty_iges_rollback with the literal value shown here. |
| <a id="L28"></a>28 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L29"></a>29 | <code>&#160;&#160;&quot;iges_reopen_volume&quot;:&#160;6000.0,</code> | Defines the iges_reopen_volume field under item with the literal value shown here. |
| <a id="L30"></a>30 | <code>&#160;&#160;&quot;ok&quot;:&#160;true</code> | Defines the ok field under item with the literal value shown here. |
| <a id="L31"></a>31 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
