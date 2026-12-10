# tests/test_signal_intake_gui.py

[Original file](../../../../tests/test_signal_intake_gui.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for signal intake gui. Pure adapter checks for the guided Signal/I-O manager.

Source SHA-256: `9cfdae3b9f6c32e964295d74db921b00f0aa5553c8032bd9d296501f1143d9f6`. Size: 2,108 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](../freecad/IntegraCADAlpha/commands.py.md) — import on line 4; literal reference on line 4.

Incoming imports and literal references from other scanned files:

- [docs/FILE_CLEANUP_AUDIT.md](../docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 21.
- [docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md](../docs/evidence/2026-12-09-actual-io-after-intake-editor-retirement.md.md) — literal reference on line 27.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>SignalManagerRowsTests</code> | [L7](#L7) | Defines the SignalManagerRowsTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>SignalManagerRowsTests.test_guided_io_points_are_individual_rows_with_one_owner</code> | [L8](#L8) | Regression scenario: guided io points are individual rows with one owner. Read the assertions for the exact expected result. |
| <code>SignalManagerRowsTests.test_empty_guided_draft_and_legacy_record_remain_visible</code> | [L30](#L30) | Regression scenario: empty guided draft and legacy record remain visible. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Pure&#160;adapter&#160;checks&#160;for&#160;the&#160;guided&#160;Signal/I-O&#160;manager.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>from&#160;freecad.IntegraCADAlpha.commands&#160;import&#160;signal_manager_rows</code> | Imports signal_manager_rows from freecad.IntegraCADAlpha.commands. |
| <a id="L5"></a>5 | <code></code> | Blank separator; no executable instruction. |
| <a id="L6"></a>6 | <code></code> | Blank separator; no executable instruction. |
| <a id="L7"></a>7 | <code>class&#160;SignalManagerRowsTests(unittest.TestCase):</code> | Defines the SignalManagerRowsTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;def&#160;test_guided_io_points_are_individual_rows_with_one_owner(self):</code> | Defines test_guided_io_points_are_individual_rows_with_one_owner(self); its body runs when called. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;record&#160;=&#160;{</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to record. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;id&#x27;:&#160;&#x27;assembly-1&#x27;,&#160;&#x27;kind&#x27;:&#160;&#x27;CI_Signal&#x27;,&#160;&#x27;label&#x27;:&#160;&#x27;Conveyor&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;id&#x27; → &#x27;assembly-1&#x27;. Adds dictionary entry &#x27;kind&#x27; → &#x27;CI_Signal&#x27;. Adds dictionary entry &#x27;label&#x27; → &#x27;Conveyor&#x27;. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;properties&#x27;:&#160;{&#x27;intake&#x27;:&#160;{</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;properties&#x27; → a dictionary with keys &#x27;intake&#x27;. Adds dictionary entry &#x27;intake&#x27; → a dictionary with keys &#x27;function&#x27;, &#x27;device&#x27;, &#x27;signals&#x27;. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;function&#x27;:&#160;{&#x27;name&#x27;:&#160;&#x27;Feed&#160;conveyor&#x27;},</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;function&#x27; → a dictionary with keys &#x27;name&#x27;. Adds dictionary entry &#x27;name&#x27; → &#x27;Feed conveyor&#x27;. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;device&#x27;:&#160;{&#x27;name&#x27;:&#160;&#x27;Drive&#160;group&#x27;},</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;device&#x27; → a dictionary with keys &#x27;name&#x27;. Adds dictionary entry &#x27;name&#x27; → &#x27;Drive group&#x27;. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;signals&#x27;:&#160;[</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;signals&#x27; → a list containing a dictionary with keys &#x27;id&#x27;, &#x27;name&#x27;, &#x27;device_ref&#x27;, &#x27;plc_label&#x27;, &#x27;signal_class&#x27;, &#x27;interface&#x27;, &#x27;transport&#x27;, &#x27;review_status&#x27;, a dictionary with keys &#x27;id&#x27;, &#x27;name&#x27;, &#x27;device_ref&#x27;, &#x27;signal_class&#x27;,…. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#160;&#x27;run&#x27;,&#160;&#x27;name&#x27;:&#160;&#x27;Run&#160;request&#x27;,&#160;&#x27;device_ref&#x27;:&#160;&#x27;VFD&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;id&#x27; → &#x27;run&#x27;. Adds dictionary entry &#x27;name&#x27; → &#x27;Run request&#x27;. Adds dictionary entry &#x27;device_ref&#x27; → &#x27;VFD&#x27;. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;plc_label&#x27;:&#160;&#x27;Q0.0&#x27;,&#160;&#x27;signal_class&#x27;:&#160;&#x27;DO&#x27;,&#160;&#x27;interface&#x27;:&#160;&#x27;sourcing&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;plc_label&#x27; → &#x27;Q0.0&#x27;. Adds dictionary entry &#x27;signal_class&#x27; → &#x27;DO&#x27;. Adds dictionary entry &#x27;interface&#x27; → &#x27;sourcing&#x27;. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;transport&#x27;:&#160;&#x27;local&#x27;,&#160;&#x27;review_status&#x27;:&#160;&#x27;proposed&#x27;},</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;transport&#x27; → &#x27;local&#x27;. Adds dictionary entry &#x27;review_status&#x27; → &#x27;proposed&#x27;. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;{&#x27;id&#x27;:&#160;&#x27;fault&#x27;,&#160;&#x27;name&#x27;:&#160;&#x27;Fault&#160;status&#x27;,&#160;&#x27;device_ref&#x27;:&#160;&#x27;VFD&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;id&#x27; → &#x27;fault&#x27;. Adds dictionary entry &#x27;name&#x27; → &#x27;Fault status&#x27;. Adds dictionary entry &#x27;device_ref&#x27; → &#x27;VFD&#x27;. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;signal_class&#x27;:&#160;&#x27;DI&#x27;,&#160;&#x27;interface&#x27;:&#160;&#x27;dry_contact&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;signal_class&#x27; → &#x27;DI&#x27;. Adds dictionary entry &#x27;interface&#x27; → &#x27;dry_contact&#x27;. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;transport&#x27;:&#160;&#x27;local&#x27;,&#160;&#x27;review_status&#x27;:&#160;&#x27;unreviewed&#x27;},</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;transport&#x27; → &#x27;local&#x27;. Adds dictionary entry &#x27;review_status&#x27; → &#x27;unreviewed&#x27;. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes or continues the expression begun on line 9: Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to record. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}},</code> | Closes or continues the expression begun on line 9: Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to record. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes or continues the expression begun on line 9: Assigns a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to record. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rows&#160;=&#160;signal_manager_rows([record])</code> | Assigns the result of signal_manager_rows(a list containing record) to rows. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(rows),&#160;2)</code> | Runs the test check self.assertEqual(len(rows), 2); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(all(owner&#160;is&#160;record&#160;for&#160;owner,&#160;_&#160;in&#160;rows))</code> | Runs the test check self.assertTrue(all((owner is record for owner, _ in rows))); a failed assertion marks the test as failed. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([values[2]&#160;for&#160;_,&#160;values&#160;in&#160;rows],&#160;[&#x27;Run&#160;request&#x27;,&#160;&#x27;Fault&#160;status&#x27;])</code> | Runs the test check self.assertEqual([values[2] for _, values in rows], [&#x27;Run request&#x27;, &#x27;Fault status&#x27;]); a failed assertion marks the test as failed. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(rows[0][1][0:4],&#160;[&#x27;Feed&#160;conveyor&#x27;,&#160;&#x27;VFD&#x27;,&#160;&#x27;Run&#160;request&#x27;,&#160;&#x27;Q0.0&#x27;])</code> | Runs the test check self.assertEqual(rows[0][1][0:4], [&#x27;Feed conveyor&#x27;, &#x27;VFD&#x27;, &#x27;Run request&#x27;, &#x27;Q0.0&#x27;]); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code></code> | Blank separator; no executable instruction. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;def&#160;test_empty_guided_draft_and_legacy_record_remain_visible(self):</code> | Defines test_empty_guided_draft_and_legacy_record_remain_visible(self); its body runs when called. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;draft&#160;=&#160;{&#x27;id&#x27;:&#160;&#x27;draft&#x27;,&#160;&#x27;label&#x27;:&#160;&#x27;Pump&#x27;,&#160;&#x27;properties&#x27;:&#160;{</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to draft. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;intake&#x27;:&#160;{&#x27;function&#x27;:&#160;{&#x27;name&#x27;:&#160;&#x27;Hydraulic&#160;pump&#x27;},</code> | Part of the operation begun on line 31. Adds dictionary entry &#x27;intake&#x27; → a dictionary with keys &#x27;function&#x27;, &#x27;device&#x27;, &#x27;signals&#x27;. Adds dictionary entry &#x27;function&#x27; → a dictionary with keys &#x27;name&#x27;. Adds dictionary entry &#x27;name&#x27; → &#x27;Hydraulic pump&#x27;. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;device&#x27;:&#160;{&#x27;name&#x27;:&#160;&#x27;Power&#160;unit&#x27;},&#160;&#x27;signals&#x27;:&#160;[]}}}</code> | Part of the operation begun on line 31. Adds dictionary entry &#x27;device&#x27; → a dictionary with keys &#x27;name&#x27;. Adds dictionary entry &#x27;signals&#x27; → an empty list. Adds dictionary entry &#x27;name&#x27; → &#x27;Power unit&#x27;. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;legacy&#160;=&#160;{&#x27;id&#x27;:&#160;&#x27;legacy&#x27;,&#160;&#x27;label&#x27;:&#160;&#x27;Old&#160;sensor&#x27;,&#160;&#x27;properties&#x27;:&#160;{</code> | Assigns a dictionary with keys &#x27;id&#x27;, &#x27;label&#x27;, &#x27;properties&#x27; to legacy. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#x27;plc_label&#x27;:&#160;&#x27;I0.0&#x27;,&#160;&#x27;signal_class&#x27;:&#160;&#x27;DI&#x27;,&#160;&#x27;interface&#x27;:&#160;&#x27;PNP&#x27;}}</code> | Part of the operation begun on line 34. Adds dictionary entry &#x27;plc_label&#x27; → &#x27;I0.0&#x27;. Adds dictionary entry &#x27;signal_class&#x27; → &#x27;DI&#x27;. Adds dictionary entry &#x27;interface&#x27; → &#x27;PNP&#x27;. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rows&#160;=&#160;signal_manager_rows([draft,&#160;legacy])</code> | Assigns the result of signal_manager_rows(a list containing draft, legacy) to rows. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(rows[0][1][2],&#160;&#x27;No&#160;I/O&#160;Points&#160;entered&#x27;)</code> | Runs the test check self.assertEqual(rows[0][1][2], &#x27;No I/O Points entered&#x27;); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(rows[0][1][7],&#160;&#x27;draft&#x27;)</code> | Runs the test check self.assertEqual(rows[0][1][7], &#x27;draft&#x27;); a failed assertion marks the test as failed. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(rows[1][1][2:7],&#160;[&#x27;Old&#160;sensor&#x27;,&#160;&#x27;I0.0&#x27;,&#160;&#x27;DI&#x27;,&#160;&#x27;PNP&#x27;,&#160;&#x27;legacy&#x27;])</code> | Runs the test check self.assertEqual(rows[1][1][2:7], [&#x27;Old sensor&#x27;, &#x27;I0.0&#x27;, &#x27;DI&#x27;, &#x27;PNP&#x27;, &#x27;legacy&#x27;]); a failed assertion marks the test as failed. |
| <a id="L40"></a>40 | <code></code> | Blank separator; no executable instruction. |
| <a id="L41"></a>41 | <code></code> | Blank separator; no executable instruction. |
| <a id="L42"></a>42 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;unittest.main()</code> | Runs the test check unittest.main(); a failed assertion marks the test as failed. |
