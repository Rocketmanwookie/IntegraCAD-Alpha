# tests/test_catalog.py

[Original file](../../../../tests/test_catalog.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for catalog. The shipped catalog must exercise real sourced expansion constraints.

Source SHA-256: `e3c8f9a676c3f24d6d7d01402c7237cbddf13e849e7fde6129f081bc0f6b7540`. Size: 3,459 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [examples/siemens-g2-catalog.json](../examples/siemens-g2-catalog.json.md) — literal reference on line 10.
- [integracad/engineering.py](../integracad/engineering.py.md) — import on line 6; literal reference on line 6.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`copy`, `json`, `pathlib`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>SiemensCatalogTests</code> | [L8](#L8) | Defines the SiemensCatalogTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>SiemensCatalogTests.setUp</code> | [L9](#L9) | Defines setUp(self); its body runs when called. |
| <code>SiemensCatalogTests.test_sourced_expansion_satisfies_spare_channels_slot_and_bus_budget</code> | [L13](#L13) | Regression scenario: sourced expansion satisfies spare channels slot and bus budget. Read the assertions for the exact expected result. |
| <code>SiemensCatalogTests.test_catalog_keeps_single_mode_channels_and_g2_identity_without_fake_terminals</code> | [L27](#L27) | Regression scenario: catalog keeps single mode channels and g2 identity without fake terminals. Read the assertions for the exact expected result. |
| <code>SiemensCatalogTests.test_unlisted_classic_module_cannot_satisfy_g2_demand</code> | [L38](#L38) | Regression scenario: unlisted classic module cannot satisfy g2 demand. Read the assertions for the exact expected result. |
| <code>SiemensCatalogTests.test_over_bus_budget_is_blocked</code> | [L44](#L44) | Regression scenario: over bus budget is blocked. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;The&#160;shipped&#160;catalog&#160;must&#160;exercise&#160;real&#160;sourced&#160;expansion&#160;constraints.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;copy</code> | Imports copy so this scope can use those modules. |
| <a id="L3"></a>3 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L4"></a>4 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L5"></a>5 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L6"></a>6 | <code>from&#160;integracad.engineering&#160;import&#160;configure_hardware</code> | Imports configure_hardware from integracad.engineering. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code>class&#160;SiemensCatalogTests(unittest.TestCase):</code> | Defines the SiemensCatalogTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;def&#160;setUp(self):</code> | Defines setUp(self); its body runs when called. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.catalog=json.loads((Path(__file__).resolve().parents[1]/&#x27;examples/siemens-g2-catalog.json&#x27;).read_text())</code> | Assigns the result of json.loads(the result of (Path(__file__).resolve().parents[1] / &#x27;examples/siemens-g2-catalog.json&#x27;).read_text()) to self.catalog. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.records=[{&#x27;id&#x27;:key,&#x27;kind&#x27;:&#x27;CI_Signal&#x27;,&#x27;label&#x27;:key,&#x27;properties&#x27;:{&#x27;signal_class&#x27;:kind,&#x27;interface&#x27;:interface,&#x27;quantity&#x27;:quantity}}</code> | Assigns values built from a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27;, for (key, kind, interface, quantity) in a list containing a tuple containing &#x27;di&#x27;, &#x27;DI&#x27;, &#x27;PNP&#x27;, 14, a tuple containing &#x27;do&#x27;, &#x27;DO&#x27;, &#x27;PNP&#x27;, 10, a tuple containing &#x27;ai&#x27;, &#x27;A… to self.records. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;key,kind,interface,quantity&#160;in&#160;[(&#x27;di&#x27;,&#x27;DI&#x27;,&#x27;PNP&#x27;,14),(&#x27;do&#x27;,&#x27;DO&#x27;,&#x27;PNP&#x27;,10),(&#x27;ai&#x27;,&#x27;AI&#x27;,&#x27;4-20mA&#x27;,2),(&#x27;ao&#x27;,&#x27;AO&#x27;,&#x27;0-10V&#x27;,1)]]</code> | Continues the operation begun on line 11: Assigns values built from a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;label&#x27;, &#x27;properties&#x27;, for (key, kind, interface, quantity) in a list containing a tuple containing &#x27;di&#x27;, &#x27;DI&#x27;, &#x27;PNP&#x27;, 14, a tuple containing &#x27;do&#x27;, &#x27;DO&#x27;, &#x27;PNP&#x27;, 10, a tuple containing &#x27;ai&#x27;, &#x27;A… to self.records. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;test_sourced_expansion_satisfies_spare_channels_slot_and_bus_budget(self):</code> | Defines test_sourced_expansion_satisfies_spare_channels_slot_and_bus_budget(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=configure_hardware(self.records,self.catalog,spare=.2)</code> | Assigns the result of configure_hardware(self.records, self.catalog, spare=0.2) to result. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(result[&#x27;required&#x27;],{&#x27;DI:PNP&#x27;:17,&#x27;DO:PNP&#x27;:12,&#x27;AI:4-20mA&#x27;:3,&#x27;AO:0-10V&#x27;:2})</code> | Runs the test check self.assertEqual(result[&#x27;required&#x27;], {&#x27;DI:PNP&#x27;: 17, &#x27;DO:PNP&#x27;: 12, &#x27;AI:4-20mA&#x27;: 3, &#x27;AO:0-10V&#x27;: 2}); a failed assertion marks the test as failed. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;selected=result[&#x27;selected&#x27;];self.assertIsNotNone(selected)</code> | Assigns result[&#x27;selected&#x27;] to selected. Runs the test check self.assertIsNotNone(selected); a failed assertion marks the test as failed. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(selected[&#x27;modules&#x27;])</code> | Runs the test check self.assertTrue(selected[&#x27;modules&#x27;]); a failed assertion marks the test as failed. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;by_id={p[&#x27;id&#x27;]:p&#160;for&#160;p&#160;in&#160;self.catalog[&#x27;products&#x27;]};cpu=by_id[selected[&#x27;cpu&#x27;]]</code> | Assigns values built from p[&#x27;id&#x27;]: p, for p in self.catalog[&#x27;products&#x27;] to by_id. Assigns by_id[selected[&#x27;cpu&#x27;]] to cpu. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertLessEqual(len(selected[&#x27;modules&#x27;]),cpu[&#x27;max_modules&#x27;])</code> | Runs the test check self.assertLessEqual(len(selected[&#x27;modules&#x27;]), cpu[&#x27;max_modules&#x27;]); a failed assertion marks the test as failed. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertLessEqual(selected[&#x27;power_ma&#x27;],cpu[&#x27;expansion_power_ma&#x27;][&#x27;value&#x27;])</code> | Runs the test check self.assertLessEqual(selected[&#x27;power_ma&#x27;], cpu[&#x27;expansion_power_ma&#x27;][&#x27;value&#x27;]); a failed assertion marks the test as failed. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(selected[&#x27;power_rail_v&#x27;],5)</code> | Runs the test check self.assertEqual(selected[&#x27;power_rail_v&#x27;], 5); a failed assertion marks the test as failed. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(cpu[&#x27;expansion_power_rail_v&#x27;],{&#x27;value&#x27;:5,&#x27;unit&#x27;:&#x27;V&#x27;})</code> | Runs the test check self.assertEqual(cpu[&#x27;expansion_power_rail_v&#x27;], {&#x27;value&#x27;: 5, &#x27;unit&#x27;: &#x27;V&#x27;}); a failed assertion marks the test as failed. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(all(by_id[mid][&#x27;power_rail_v&#x27;]==selected[&#x27;power_rail_v&#x27;]&#160;for&#160;mid&#160;in&#160;selected[&#x27;modules&#x27;]))</code> | Runs the test check self.assertTrue(all((by_id[mid][&#x27;power_rail_v&#x27;] == selected[&#x27;power_rail_v&#x27;] for mid in selected[&#x27;modules&#x27;]))); a failed assertion marks the test as failed. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;key,required&#160;in&#160;result[&#x27;required&#x27;].items():self.assertGreaterEqual(selected[&#x27;capacity&#x27;].get(key,0),required)</code> | Loops through the result of result[&#x27;required&#x27;].items(), assigning each item to (key, required). Runs the test check self.assertGreaterEqual(selected[&#x27;capacity&#x27;].get(key, 0), required); a failed assertion marks the test as failed. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(set(selected[&#x27;modules&#x27;]),set(cpu[&#x27;supported_modules&#x27;]))</code> | Runs the test check self.assertEqual(set(selected[&#x27;modules&#x27;]), set(cpu[&#x27;supported_modules&#x27;])); a failed assertion marks the test as failed. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(all(source[&#x27;url&#x27;].startswith(&#x27;https://docs.tia.siemens.cloud/&#x27;)&#160;for&#160;source&#160;in&#160;selected[&#x27;sources&#x27;]))</code> | Runs the test check self.assertTrue(all((source[&#x27;url&#x27;].startswith(&#x27;https://docs.tia.siemens.cloud/&#x27;) for source in selected[&#x27;sources&#x27;]))); a failed assertion marks the test as failed. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;def&#160;test_catalog_keeps_single_mode_channels_and_g2_identity_without_fake_terminals(self):</code> | Defines test_catalog_keeps_single_mode_channels_and_g2_identity_without_fake_terminals(self); its body runs when called. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;by_id={p[&#x27;id&#x27;]:p&#160;for&#160;p&#160;in&#160;self.catalog[&#x27;products&#x27;]}</code> | Assigns values built from p[&#x27;id&#x27;]: p, for p in self.catalog[&#x27;products&#x27;] to by_id. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(by_id),5)</code> | Runs the test check self.assertEqual(len(by_id), 5); a failed assertion marks the test as failed. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;product&#160;in&#160;by_id.values():</code> | Loops through the result of by_id.values(), assigning each item to product. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(product[&#x27;generation&#x27;],&#x27;S7-1200&#160;G2&#x27;)</code> | Runs the test check self.assertEqual(product[&#x27;generation&#x27;], &#x27;S7-1200 G2&#x27;); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotIn(&#x27;terminals&#x27;,product);self.assertNotIn(&#x27;asset_path&#x27;,product)</code> | Runs the test check self.assertNotIn(&#x27;terminals&#x27;, product); a failed assertion marks the test as failed. Runs the test check self.assertNotIn(&#x27;asset_path&#x27;, product); a failed assertion marks the test as failed. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(product[&#x27;geometry_basis&#x27;],&#x27;manufacturer&#160;dimensional&#160;envelope;&#160;not&#160;electro-enhanced&#160;CAD&#x27;)</code> | Runs the test check self.assertEqual(product[&#x27;geometry_basis&#x27;], &#x27;manufacturer dimensional envelope; not electro-enhanced CAD&#x27;); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(product[&#x27;height&#x27;],125);self.assertEqual(product[&#x27;depth&#x27;],100)</code> | Runs the test check self.assertEqual(product[&#x27;height&#x27;], 125); a failed assertion marks the test as failed. Runs the test check self.assertEqual(product[&#x27;depth&#x27;], 100); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(product[&#x27;source&#x27;][&#x27;locator&#x27;])</code> | Runs the test check self.assertTrue(product[&#x27;source&#x27;][&#x27;locator&#x27;]); a failed assertion marks the test as failed. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;product[&#x27;kind&#x27;]==&#x27;module&#x27;:self.assertEqual(len(product[&#x27;capacities&#x27;]),1)</code> | Checks whether product[&#x27;kind&#x27;] equals &#x27;module&#x27;; runs this branch only when true. Runs the test check self.assertEqual(len(product[&#x27;capacities&#x27;]), 1); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(by_id[&#x27;6ES7214-1AH50-0XB0&#x27;][&#x27;width&#x27;],80)</code> | Runs the test check self.assertEqual(by_id[&#x27;6ES7214-1AH50-0XB0&#x27;][&#x27;width&#x27;], 80); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;def&#160;test_unlisted_classic_module_cannot_satisfy_g2_demand(self):</code> | Defines test_unlisted_classic_module_cannot_satisfy_g2_demand(self); its body runs when called. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;catalog=copy.deepcopy(self.catalog)</code> | Assigns the result of copy.deepcopy(self.catalog) to catalog. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;catalog[&#x27;products&#x27;].append({&#x27;id&#x27;:&#x27;CLASSIC-UNSUPPORTED&#x27;,&#x27;kind&#x27;:&#x27;module&#x27;,&#x27;generation&#x27;:&#x27;S7-1200&#x27;,&#x27;capacities&#x27;:{&#x27;DI:PNP&#x27;:1000},&#x27;power_ma&#x27;:1,&#x27;source&#x27;:&#x27;fixture&#160;explicitly&#160;not&#160;compatible&#x27;})</code> | Calls catalog[&#x27;products&#x27;].append with a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;generation&#x27;, &#x27;capacities&#x27;, &#x27;power_ma&#x27;, &#x27;source&#x27;; its implementation determines the effects. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=[{&#x27;id&#x27;:&#x27;many&#x27;,&#x27;kind&#x27;:&#x27;CI_Signal&#x27;,&#x27;properties&#x27;:{&#x27;signal_class&#x27;:&#x27;DI&#x27;,&#x27;interface&#x27;:&#x27;PNP&#x27;,&#x27;quantity&#x27;:200}}]</code> | Assigns a list containing a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27; to records. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=configure_hardware(records,catalog)</code> | Assigns the result of configure_hardware(records, catalog) to result. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(result[&#x27;selected&#x27;])</code> | Runs the test check self.assertIsNone(result[&#x27;selected&#x27;]); a failed assertion marks the test as failed. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;def&#160;test_over_bus_budget_is_blocked(self):</code> | Defines test_over_bus_budget_is_blocked(self); its body runs when called. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;catalog=copy.deepcopy(self.catalog)</code> | Assigns the result of copy.deepcopy(self.catalog) to catalog. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;product&#160;in&#160;catalog[&#x27;products&#x27;]:</code> | Loops through catalog[&#x27;products&#x27;], assigning each item to product. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;product[&#x27;kind&#x27;]==&#x27;module&#x27;:product[&#x27;power_ma&#x27;]=1601</code> | Checks whether product[&#x27;kind&#x27;] equals &#x27;module&#x27;; runs this branch only when true. Assigns 1601 to product[&#x27;power_ma&#x27;]. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertIsNone(configure_hardware(self.records,catalog)[&#x27;selected&#x27;])</code> | Runs the test check self.assertIsNone(configure_hardware(self.records, catalog)[&#x27;selected&#x27;]); a failed assertion marks the test as failed. |
