# tests/test_integrations.py

[Original file](../../../../tests/test_integrations.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for integrations. The test methods below specify the individual success and failure cases.

Source SHA-256: `6f76c7fdabbe942511101bc3a1b0c21b7bcab92e2c4a8f2af21c01558fdaa1da`. Size: 990 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/integrations.py](../freecad/IntegraCADAlpha/integrations.py.md) — import on line 2; literal reference on line 2.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>IntegrationContractTests</code> | [L4](#L4) | Defines the IntegrationContractTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>IntegrationContractTests.test_routing_preserves_waypoints_and_measures_polyline</code> | [L5](#L5) | Regression scenario: routing preserves waypoints and measures polyline. Read the assertions for the exact expected result. |
| <code>IntegrationContractTests.test_routing_rejects_bad_and_identical_endpoints</code> | [L9](#L9) | Regression scenario: routing rejects bad and identical endpoints. Read the assertions for the exact expected result. |
| <code>IntegrationContractTests.test_bom_excludes_logical_objects_and_library_prototypes</code> | [L12](#L12) | Regression scenario: bom excludes logical objects and library prototypes. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L2"></a>2 | <code>from&#160;freecad.IntegraCADAlpha.integrations&#160;import&#160;route_points,route_length_mm,bom_candidates</code> | Imports route_points, route_length_mm, bom_candidates from freecad.IntegraCADAlpha.integrations. |
| <a id="L3"></a>3 | <code></code> | Blank separator; no executable instruction. |
| <a id="L4"></a>4 | <code>class&#160;IntegrationContractTests(unittest.TestCase):</code> | Defines the IntegrationContractTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;def&#160;test_routing_preserves_waypoints_and_measures_polyline(self):</code> | Defines test_routing_preserves_waypoints_and_measures_polyline(self); its body runs when called. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;points=route_points([0,0,0],[3,4,12],[[3,4,0]])</code> | Assigns the result of route_points(a list containing 0, 0, 0, a list containing 3, 4, 12, a list containing a list containing 3, 4, 0) to points. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(points,[[0.,0.,0.],[3.,4.,0.],[3.,4.,12.]])</code> | Runs the test check self.assertEqual(points, [[0.0, 0.0, 0.0], [3.0, 4.0, 0.0], [3.0, 4.0, 12.0]]); a failed assertion marks the test as failed. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(route_length_mm(points),17.)</code> | Runs the test check self.assertEqual(route_length_mm(points), 17.0); a failed assertion marks the test as failed. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;def&#160;test_routing_rejects_bad_and_identical_endpoints(self):</code> | Defines test_routing_rejects_bad_and_identical_endpoints(self); its body runs when called. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):route_points([0,0,0],[0,0,0])</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls route_points with a list containing 0, 0, 0; a list containing 0, 0, 0; its implementation determines the effects. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):route_points([0,0,0],[float(&#x27;inf&#x27;),0,0])</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls route_points with a list containing 0, 0, 0; a list containing the floating-point form of &#x27;inf&#x27;, 0, 0; its implementation determines the effects. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;def&#160;test_bom_excludes_logical_objects_and_library_prototypes(self):</code> | Defines test_bom_excludes_logical_objects_and_library_prototypes(self); its body runs when called. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records=[{&#x27;id&#x27;:str(i),&#x27;kind&#x27;:kind,&#x27;properties&#x27;:{}}&#160;for&#160;i,kind&#160;in&#160;enumerate([&#x27;CI_Device&#x27;,&#x27;CI_LibraryPart&#x27;,&#x27;CI_Terminal&#x27;,&#x27;CI_Circuit&#x27;,&#x27;CI_Signal&#x27;,&#x27;CI_Fastener&#x27;,&#x27;CI_SafetyCircuit&#x27;])]</code> | Assigns values built from a dictionary with keys &#x27;id&#x27;, &#x27;kind&#x27;, &#x27;properties&#x27;, for (i, kind) in index/value pairs from a list containing &#x27;CI_Device&#x27;, &#x27;CI_LibraryPart&#x27;, &#x27;CI_Terminal&#x27;, &#x27;CI_Circuit&#x27;, &#x27;CI_Signal&#x27;, &#x27;CI_Fastener&#x27;, &#x27;CI_SafetyCircuit&#x27; to records. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([r[&#x27;kind&#x27;]&#160;for&#160;r&#160;in&#160;bom_candidates(records)],[&#x27;CI_Device&#x27;,&#x27;CI_Fastener&#x27;])</code> | Runs the test check self.assertEqual([r[&#x27;kind&#x27;] for r in bom_candidates(records)], [&#x27;CI_Device&#x27;, &#x27;CI_Fastener&#x27;]); a failed assertion marks the test as failed. |
