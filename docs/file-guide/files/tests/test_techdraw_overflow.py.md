# tests/test_techdraw_overflow.py

[Original file](../../../../tests/test_techdraw_overflow.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for techdraw overflow. Pure-Python pagination & overflow regressions for TechDraw multi-page schedules (#8 / R34).

Source SHA-256: `5288875b0ccf0f48d4f93690b10de02e2433caf4984347864245c41bca2fffd5`. Size: 2,551 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/drawings.py](../freecad/IntegraCADAlpha/drawings.py.md) — import on line 3; literal reference on line 3.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>_rec</code> | [L6](#L6) | Defines _rec(rid, kind, label=None, **props); its body runs when called. |
| <code>TechDrawOverflowPaginationTests</code> | [L10](#L10) | Defines the TechDrawOverflowPaginationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>TechDrawOverflowPaginationTests.test_long_ul_audit_heading_wraps_without_losing_review_disclaimer</code> | [L11](#L11) | Regression scenario: long ul audit heading wraps without losing review disclaimer. Read the assertions for the exact expected result. |
| <code>TechDrawOverflowPaginationTests.test_55_rows_with_long_part_numbers_and_uuids_paginate_without_loss</code> | [L24](#L24) | Regression scenario: 55 rows with long part numbers and uuids paginate without loss. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Pure-Python&#160;pagination&#160;&amp;&#160;overflow&#160;regressions&#160;for&#160;TechDraw&#160;multi-page&#160;schedules&#160;(#8&#160;/&#160;R34).&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;freecad.IntegraCADAlpha.drawings&#160;import&#160;validate_schedule_pagination</code> | Imports validate_schedule_pagination from freecad.IntegraCADAlpha.drawings. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code>def&#160;_rec(rid,&#160;kind,&#160;label=None,&#160;**props):</code> | Defines _rec(rid, kind, label=None, **props); its body runs when called. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;return&#160;{&#x27;id&#x27;:&#160;rid,&#160;&#x27;kind&#x27;:&#160;kind,&#160;&#x27;label&#x27;:&#160;label&#160;or&#160;rid,&#160;&#x27;properties&#x27;:&#160;props,&#160;&#x27;parent_id&#x27;:&#160;None}</code> | Returns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27;, &#x27;parent_id&#x27; to the caller and leaves this function. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code>class&#160;TechDrawOverflowPaginationTests(unittest.TestCase):</code> | Defines the TechDrawOverflowPaginationTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;def&#160;test_long_ul_audit_heading_wraps_without_losing_review_disclaimer(self):</code> | Defines test_long_ul_audit_heading_wraps_without_losing_review_disclaimer(self); its body runs when called. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records&#160;=&#160;[</code> | Assigns a list containing the result of _rec(&#x27;p1&#x27;, &#x27;CI_Project&#x27;, ul508a_enabled=True), the result of _rec(&#x27;d1&#x27;, &#x27;CI_Device&#x27;, part_number=&#x27;X&#x27;, ul_status=&#x27;UL_Listed&#x27;, ul_ccn=&#x27;NRAQ&#x27;, …) to records. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;_rec(&#x27;p1&#x27;,&#160;&#x27;CI_Project&#x27;,&#160;ul508a_enabled=True),</code> | Part of the operation begun on line 12. Supplies named argument ul508a_enabled with True. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;_rec(&#x27;d1&#x27;,&#160;&#x27;CI_Device&#x27;,&#160;part_number=&#x27;X&#x27;,&#160;ul_status=&#x27;UL_Listed&#x27;,</code> | Part of the operation begun on line 12. Supplies named argument part_number with &#x27;X&#x27;. Supplies named argument ul_status with &#x27;UL_Listed&#x27;. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;ul_ccn=&#x27;NRAQ&#x27;,&#160;ul_file_number=&#x27;E116536&#x27;,</code> | Part of the operation begun on line 12. Supplies named argument ul_ccn with &#x27;NRAQ&#x27;. Supplies named argument ul_file_number with &#x27;E116536&#x27;. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;source={&#x27;document&#x27;:&#160;&#x27;UL&#x27;,&#160;&#x27;locator&#x27;:&#160;&#x27;NRAQ.E116536&#x27;}),</code> | Part of the operation begun on line 12. Supplies named argument source with a dictionary with keys &#x27;document&#x27;, &#x27;locator&#x27;. Adds dictionary entry &#x27;document&#x27; → &#x27;UL&#x27;. Adds dictionary entry &#x27;locator&#x27; → &#x27;NRAQ.E116536&#x27;. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]</code> | Closes or continues the expression begun on line 12: Assigns a list containing the result of _rec(&#x27;p1&#x27;, &#x27;CI_Project&#x27;, ul508a_enabled=True), the result of _rec(&#x27;d1&#x27;, &#x27;CI_Device&#x27;, part_number=&#x27;X&#x27;, ul_status=&#x27;UL_Listed&#x27;, ul_ccn=&#x27;NRAQ&#x27;, …) to records. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;report&#160;=&#160;validate_schedule_pagination(records)</code> | Assigns the result of validate_schedule_pagination(records) to report. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(report[&#x27;within_width_bound&#x27;])</code> | Runs the test check self.assertTrue(report[&#x27;within_width_bound&#x27;]); a failed assertion marks the test as failed. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;text&#160;=&#160;&#x27;&#x27;.join(line&#160;for&#160;chunk&#160;in&#160;report[&#x27;chunks&#x27;]&#160;for&#160;line&#160;in&#160;chunk)</code> | Assigns the result of &#x27;&#x27;.join(values built from line, for chunk in report[&#x27;chunks&#x27;]; for line in chunk) to text. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;UL&#160;508A&#160;Component&#160;Audit&#160;-&#160;Acceptance&#160;Documentation&#160;Package&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;UL 508A Component Audit - Acceptance Documentation Package&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(&#x27;Software&#160;output&#160;does&#160;NOT&#160;confer&#160;UL&#160;Listing&#160;or&#160;NITW&#160;certification.&#x27;,&#160;text)</code> | Runs the test check self.assertIn(&#x27;Software output does NOT confer UL Listing or NITW certification.&#x27;, text); a failed assertion marks the test as failed. |
| <a id="L23"></a>23 | <code></code> | Blank separator; no executable instruction. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;def&#160;test_55_rows_with_long_part_numbers_and_uuids_paginate_without_loss(self):</code> | Defines test_55_rows_with_long_part_numbers_and_uuids_paginate_without_loss(self); its body runs when called. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records&#160;=&#160;[_rec(&#x27;p1&#x27;,&#160;&#x27;CI_Project&#x27;,&#160;ul508a_enabled=True)]</code> | Assigns a list containing the result of _rec(&#x27;p1&#x27;, &#x27;CI_Project&#x27;, ul508a_enabled=True) to records. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;expected_tokens&#160;=&#160;[]</code> | Assigns an empty list to expected_tokens. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;idx&#160;in&#160;range(1,&#160;31):</code> | Loops through an integer sequence for 1, 31, assigning each item to idx. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;tok&#160;=&#160;f&#x27;LONG-ARTICLE-NUMBER-{idx:03d}-6ES7214-1AH50-0XB0-ABCDEFGHIJ&#x27;</code> | Assigns formatted text f&#x27;LONG-ARTICLE-NUMBER-{idx:03d}-6ES7214-1AH50-0XB0-ABCDEFGHIJ&#x27; to tok. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;expected_tokens.append(tok)</code> | Calls expected_tokens.append with tok; its implementation determines the effects. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records.append(_rec(</code> | Calls records.append with the result of _rec(formatted text f&#x27;d{idx}&#x27;, &#x27;CI_Device&#x27;, formatted text f&#x27;Device {idx:03d}&#x27;, part_number=tok, ul_status=&#x27;UL_Listed&#x27;, ul_ccn=&#x27;NRAQ&#x27;, …); its implementation determines the effects. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;f&#x27;d{idx}&#x27;,&#160;&#x27;CI_Device&#x27;,&#160;f&#x27;Device&#160;{idx:03d}&#x27;,</code> | Continues the operation begun on line 30: Calls records.append with the result of _rec(formatted text f&#x27;d{idx}&#x27;, &#x27;CI_Device&#x27;, formatted text f&#x27;Device {idx:03d}&#x27;, part_number=tok, ul_status=&#x27;UL_Listed&#x27;, ul_ccn=&#x27;NRAQ&#x27;, …); its implementation determines the effects. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;part_number=tok,&#160;ul_status=&#x27;UL_Listed&#x27;,&#160;ul_ccn=&#x27;NRAQ&#x27;,&#160;ul_file_number=&#x27;E116536&#x27;,</code> | Part of the operation begun on line 30. Supplies named argument part_number with tok. Supplies named argument ul_status with &#x27;UL_Listed&#x27;. Supplies named argument ul_ccn with &#x27;NRAQ&#x27;. Supplies named argument ul_file_number with &#x27;E116536&#x27;. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;source={&#x27;document&#x27;:&#160;&#x27;UL&#x27;,&#160;&#x27;locator&#x27;:&#160;&#x27;NRAQ.E116536&#x27;},</code> | Part of the operation begun on line 30. Supplies named argument source with a dictionary with keys &#x27;document&#x27;, &#x27;locator&#x27;. Adds dictionary entry &#x27;document&#x27; → &#x27;UL&#x27;. Adds dictionary entry &#x27;locator&#x27; → &#x27;NRAQ.E116536&#x27;. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;))</code> | Closes or continues the expression begun on line 30: Calls records.append with the result of _rec(formatted text f&#x27;d{idx}&#x27;, &#x27;CI_Device&#x27;, formatted text f&#x27;Device {idx:03d}&#x27;, part_number=tok, ul_status=&#x27;UL_Listed&#x27;, ul_ccn=&#x27;NRAQ&#x27;, …); its implementation determines the effects. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;idx&#160;in&#160;range(1,&#160;26):</code> | Loops through an integer sequence for 1, 26, assigning each item to idx. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;sig_id&#160;=&#160;f&#x27;SIG-UUID-{idx:03d}-c658d03b-d497-41ab-8cc9-75e62c17b421&#x27;</code> | Assigns formatted text f&#x27;SIG-UUID-{idx:03d}-c658d03b-d497-41ab-8cc9-75e62c17b421&#x27; to sig_id. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;expected_tokens.append(f&#x27;I{idx&#160;//&#160;8}.{idx&#160;%&#160;8}&#x27;)</code> | Calls expected_tokens.append with formatted text f&#x27;I{idx // 8}.{idx % 8}&#x27;; its implementation determines the effects. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records.append(_rec(</code> | Calls records.append with the result of _rec(sig_id, &#x27;CI_Signal&#x27;, formatted text f&#x27;Sensor {idx:03d}&#x27;, signal_class=&#x27;DI&#x27;, interface=&#x27;PNP&#x27;, plc_label=formatted text f&#x27;I{idx // 8}.{idx % 8}&#x27;); its implementation determines the effects. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;sig_id,&#160;&#x27;CI_Signal&#x27;,&#160;f&#x27;Sensor&#160;{idx:03d}&#x27;,</code> | Continues the operation begun on line 38: Calls records.append with the result of _rec(sig_id, &#x27;CI_Signal&#x27;, formatted text f&#x27;Sensor {idx:03d}&#x27;, signal_class=&#x27;DI&#x27;, interface=&#x27;PNP&#x27;, plc_label=formatted text f&#x27;I{idx // 8}.{idx % 8}&#x27;); its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;signal_class=&#x27;DI&#x27;,&#160;interface=&#x27;PNP&#x27;,&#160;plc_label=f&#x27;I{idx&#160;//&#160;8}.{idx&#160;%&#160;8}&#x27;,</code> | Part of the operation begun on line 38. Supplies named argument signal_class with &#x27;DI&#x27;. Supplies named argument interface with &#x27;PNP&#x27;. Supplies named argument plc_label with formatted text f&#x27;I{idx // 8}.{idx % 8}&#x27;. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;))</code> | Closes or continues the expression begun on line 38: Calls records.append with the result of _rec(sig_id, &#x27;CI_Signal&#x27;, formatted text f&#x27;Sensor {idx:03d}&#x27;, signal_class=&#x27;DI&#x27;, interface=&#x27;PNP&#x27;, plc_label=formatted text f&#x27;I{idx // 8}.{idx % 8}&#x27;); its implementation determines the effects. |
| <a id="L42"></a>42 | <code></code> | Blank separator; no executable instruction. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;report&#160;=&#160;validate_schedule_pagination(records)</code> | Assigns the result of validate_schedule_pagination(records) to report. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertGreaterEqual(report[&#x27;sheet_count&#x27;],&#160;4)</code> | Runs the test check self.assertGreaterEqual(report[&#x27;sheet_count&#x27;], 4); a failed assertion marks the test as failed. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(report[&#x27;within_width_bound&#x27;])</code> | Runs the test check self.assertTrue(report[&#x27;within_width_bound&#x27;]); a failed assertion marks the test as failed. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(report[&#x27;within_sheet_bound&#x27;])</code> | Runs the test check self.assertTrue(report[&#x27;within_sheet_bound&#x27;]); a failed assertion marks the test as failed. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;combined&#160;=&#160;&#x27;&#x27;.join(line&#160;for&#160;chunk&#160;in&#160;report[&#x27;chunks&#x27;]&#160;for&#160;line&#160;in&#160;chunk)</code> | Assigns the result of &#x27;&#x27;.join(values built from line, for chunk in report[&#x27;chunks&#x27;]; for line in chunk) to combined. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;token&#160;in&#160;expected_tokens:</code> | Loops through expected_tokens, assigning each item to token. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIn(token,&#160;combined)</code> | Runs the test check self.assertIn(token, combined); a failed assertion marks the test as failed. |
| <a id="L50"></a>50 | <code></code> | Blank separator; no executable instruction. |
| <a id="L51"></a>51 | <code></code> | Blank separator; no executable instruction. |
| <a id="L52"></a>52 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
