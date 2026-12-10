# docs/evidence/integracad_persistence_e2e.json

[Original file](../../../../evidence/integracad_persistence_e2e.json) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Saved machine-readable acceptance evidence for persistence e2e. Recorded results apply to their captured run, not automatically to this checkout.

Source SHA-256: `13b171bb10f3068b238c8a701078cfd11871b03fdc30aec549621464f1f81e18`. Size: 780 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/STATUS.md](../STATUS.md.md) — literal reference on line 43.
- [docs/agent_inventory/REMAINING_ITEMS.md](../agent_inventory/REMAINING_ITEMS.md.md) — literal reference on line 25.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;runtime&quot;:&#160;&quot;FreeCAD&#160;1.1.4&#160;(1.1.4R45040)&quot;,</code> | Defines the runtime field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;using_real_siemens_cad&quot;:&#160;true,</code> | Defines the using_real_siemens_cad field under item with the literal value shown here. |
| <a id="L4"></a>4 | <code>&#160;&#160;&quot;siemens_article&quot;:&#160;&quot;6ES7212-1AG50-0XB0&quot;,</code> | Defines the siemens_article field under item with the literal value shown here. |
| <a id="L5"></a>5 | <code>&#160;&#160;&quot;prototype_finite_bounds&quot;:&#160;true,</code> | Defines the prototype_finite_bounds field under item with the literal value shown here. |
| <a id="L6"></a>6 | <code>&#160;&#160;&quot;prototype_bbox_mm&quot;:&#160;[</code> | Defines the prototype_bbox_mm field under item: starts a list of values/records. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;71.2,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;130.0,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;100.29</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L10"></a>10 | <code>&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L11"></a>11 | <code>&#160;&#160;&quot;eplan_terminals_imported&quot;:&#160;23,</code> | Defines the eplan_terminals_imported field under item with the literal value shown here. |
| <a id="L12"></a>12 | <code>&#160;&#160;&quot;eplan_expected_23&quot;:&#160;true,</code> | Defines the eplan_expected_23 field under item with the literal value shown here. |
| <a id="L13"></a>13 | <code>&#160;&#160;&quot;terminal_arrow_marker_rendered&quot;:&#160;true,</code> | Defines the terminal_arrow_marker_rendered field under item with the literal value shown here. |
| <a id="L14"></a>14 | <code>&#160;&#160;&quot;sidecar_roundtrip_ok&quot;:&#160;true,</code> | Defines the sidecar_roundtrip_ok field under item with the literal value shown here. |
| <a id="L15"></a>15 | <code>&#160;&#160;&quot;global_lib_terminal_update&quot;:&#160;true,</code> | Defines the global_lib_terminal_update field under item with the literal value shown here. |
| <a id="L16"></a>16 | <code>&#160;&#160;&quot;instance_sync_preserves_wire&quot;:&#160;true,</code> | Defines the instance_sync_preserves_wire field under item with the literal value shown here. |
| <a id="L17"></a>17 | <code>&#160;&#160;&quot;direct_reopen_auto_attached&quot;:&#160;true,</code> | Defines the direct_reopen_auto_attached field under item with the literal value shown here. |
| <a id="L18"></a>18 | <code>&#160;&#160;&quot;direct_reopen_native_move_synced&quot;:&#160;true,</code> | Defines the direct_reopen_native_move_synced field under item with the literal value shown here. |
| <a id="L19"></a>19 | <code>&#160;&#160;&quot;route_preserved_without_cables_obj&quot;:&#160;true,</code> | Defines the route_preserved_without_cables_obj field under item with the literal value shown here. |
| <a id="L20"></a>20 | <code>&#160;&#160;&quot;calculation_stale_after_edit&quot;:&#160;true,</code> | Defines the calculation_stale_after_edit field under item with the literal value shown here. |
| <a id="L21"></a>21 | <code>&#160;&#160;&quot;export_has_calculations_csv&quot;:&#160;true,</code> | Defines the export_has_calculations_csv field under item with the literal value shown here. |
| <a id="L22"></a>22 | <code>&#160;&#160;&quot;export_reports_stale_calc&quot;:&#160;true,</code> | Defines the export_reports_stale_calc field under item with the literal value shown here. |
| <a id="L23"></a>23 | <code>&#160;&#160;&quot;bundle_contains_cad_and_rule&quot;:&#160;true,</code> | Defines the bundle_contains_cad_and_rule field under item with the literal value shown here. |
| <a id="L24"></a>24 | <code>&#160;&#160;&quot;divergence_detected_and_backed_up&quot;:&#160;true,</code> | Defines the divergence_detected_and_backed_up field under item with the literal value shown here. |
| <a id="L25"></a>25 | <code>&#160;&#160;&quot;ok&quot;:&#160;true</code> | Defines the ok field under item with the literal value shown here. |
| <a id="L26"></a>26 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
