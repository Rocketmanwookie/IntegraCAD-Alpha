# tests/test_lifecycle.py

[Original file](../../../../tests/test_lifecycle.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for lifecycle. Design records without CAD geometry must survive CAD synchronization.

Source SHA-256: `84eb0245395c3cb453d5794480cc697ee6f387b3ebc790dbdae6b2c61d3aec97`. Size: 4,394 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/lifecycle.py](../freecad/IntegraCADAlpha/lifecycle.py.md) — import on line 9; literal reference on line 9.
- [freecad/IntegraCADAlpha/objects.py](../freecad/IntegraCADAlpha/objects.py.md) — import on line 10; literal reference on line 10.
- [integracad/project.py](../integracad/project.py.md) — import on line 8; literal reference on line 8.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`copy`, `json`, `pathlib`, `tempfile`, `types`, `unittest`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>LifecycleTests</code> | [L12](#L12) | Defines the LifecycleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>LifecycleTests.setUp</code> | [L13](#L13) | Defines setUp(self); its body runs when called. |
| <code>LifecycleTests.tearDown</code> | [L16](#L16) | Defines tearDown(self); its body runs when called. |
| <code>LifecycleTests.cad</code> | [L18](#L18) | Defines cad(self, record); its body runs when called. |
| <code>LifecycleTests.test_unbound_signals_circuits_and_their_links_survive</code> | [L20](#L20) | Regression scenario: unbound signals circuits and their links survive. Read the assertions for the exact expected result. |
| <code>LifecycleTests.test_explicit_parent_deletion_cascades_but_keeps_unrelated_domain_records</code> | [L29](#L29) | Regression scenario: explicit parent deletion cascades but keeps unrelated domain records. Read the assertions for the exact expected result. |
| <code>LifecycleTests.test_geometry_contract_rejects_invalid_before_cad_mutation</code> | [L39](#L39) | Regression scenario: geometry contract rejects invalid before cad mutation. Read the assertions for the exact expected result. |
| <code>LifecycleTests.test_geometry_contract_accepts_terminal_and_positive_envelope</code> | [L42](#L42) | Regression scenario: geometry contract accepts terminal and positive envelope. Read the assertions for the exact expected result. |
| <code>LifecycleTests.test_native_route_geometry_updates_wire_and_edge_without_identity_changes</code> | [L46](#L46) | Regression scenario: native route geometry updates wire and edge without identity changes. Read the assertions for the exact expected result. |
| <code>LifecycleTests.test_native_route_geometry_updates_wire_and_edge_without_identity_changes.Placement</code> | [L51](#L51) | Defines the Placement class. Its methods and attributes are defined below. |
| <code>LifecycleTests.test_native_route_geometry_updates_wire_and_edge_without_identity_changes.Placement.multVec</code> | [L52](#L52) | Defines multVec(self, p); its body runs when called. |
| <code>LifecycleTests.test_snapshot_equivalence_ignores_order_but_rejects_content_changes</code> | [L62](#L62) | Regression scenario: snapshot equivalence ignores order but rejects content changes. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Design&#160;records&#160;without&#160;CAD&#160;geometry&#160;must&#160;survive&#160;CAD&#160;synchronization.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L4"></a>4 | <code>from&#160;types&#160;import&#160;SimpleNamespace</code> | Imports SimpleNamespace from types. |
| <a id="L5"></a>5 | <code>import&#160;tempfile</code> | Imports tempfile so this scope can use those modules. |
| <a id="L6"></a>6 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code>from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L9"></a>9 | <code>from&#160;freecad.IntegraCADAlpha.lifecycle&#160;import&#160;_cad_snapshot,&#160;equivalent_snapshots</code> | Imports _cad_snapshot, equivalent_snapshots from freecad.IntegraCADAlpha.lifecycle. |
| <a id="L10"></a>10 | <code>from&#160;freecad.IntegraCADAlpha.objects&#160;import&#160;validate_record_geometry</code> | Imports validate_record_geometry from freecad.IntegraCADAlpha.objects. |
| <a id="L11"></a>11 | <code></code> | Blank separator; no executable instruction. |
| <a id="L12"></a>12 | <code>class&#160;LifecycleTests(unittest.TestCase):</code> | Defines the LifecycleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;setUp(self):</code> | Defines setUp(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.temp=tempfile.TemporaryDirectory()</code> | Assigns the result of tempfile.TemporaryDirectory() to self.temp. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store=ProjectStore(Path(self.temp.name)/&#x27;project.sqlite&#x27;)</code> | Assigns the result of ProjectStore(the result of Path(self.temp.name) divided by &#x27;project.sqlite&#x27;) to self.store. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;def&#160;tearDown(self):</code> | Defines tearDown(self); its body runs when called. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.close();self.temp.cleanup()</code> | Calls self.store.close without arguments; its implementation determines the effects. Calls self.temp.cleanup without arguments; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;cad(self,record):</code> | Defines cad(self, record); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;SimpleNamespace(IntegraID=record[&#x27;id&#x27;],IntegraKind=record[&#x27;kind&#x27;],IntegraProperties=json.dumps(record[&#x27;properties&#x27;]),Label=record[&#x27;label&#x27;],InList=[])</code> | Returns the result of SimpleNamespace(IntegraID=record[&#x27;id&#x27;], IntegraKind=record[&#x27;kind&#x27;], IntegraProperties=the result of json.dumps(record[&#x27;properties&#x27;]), …) to the caller and leaves this function. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;def&#160;test_unbound_signals_circuits_and_their_links_survive(self):</code> | Defines test_unbound_signals_circuits_and_their_links_survive(self); its body runs when called. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;part=self.store.create(&#x27;CI_Device&#x27;,&#x27;Device&#x27;,{})</code> | Assigns the result of self.store.create(&#x27;CI_Device&#x27;, &#x27;Device&#x27;, an empty dictionary) to part. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;signal=self.store.create(&#x27;CI_Signal&#x27;,&#x27;Signal&#x27;,{&#x27;signal_type&#x27;:&#x27;DI&#x27;})</code> | Assigns the result of self.store.create(&#x27;CI_Signal&#x27;, &#x27;Signal&#x27;, a dictionary with keys &#x27;signal_type&#x27;) to signal. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;circuit=self.store.create(&#x27;CI_Circuit&#x27;,&#x27;Motor&#x27;,{&#x27;load_type&#x27;:&#x27;motor&#x27;})</code> | Assigns the result of self.store.create(&#x27;CI_Circuit&#x27;, &#x27;Motor&#x27;, a dictionary with keys &#x27;load_type&#x27;) to circuit. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.connect(signal[&#x27;id&#x27;],part[&#x27;id&#x27;],{})</code> | Calls self.store.connect with signal[&#x27;id&#x27;]; part[&#x27;id&#x27;]; an empty dictionary; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.connect(circuit[&#x27;id&#x27;],part[&#x27;id&#x27;],{})</code> | Calls self.store.connect with circuit[&#x27;id&#x27;]; part[&#x27;id&#x27;]; an empty dictionary; its implementation determines the effects. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;snapshot=_cad_snapshot(SimpleNamespace(Objects=[self.cad(part)]),self.store)</code> | Assigns the result of _cad_snapshot(the result of SimpleNamespace(Objects=a list containing the result of self.cad(part)), self.store) to snapshot. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual({r[&#x27;id&#x27;]&#160;for&#160;r&#160;in&#160;snapshot[&#x27;objects&#x27;]},{part[&#x27;id&#x27;],signal[&#x27;id&#x27;],circuit[&#x27;id&#x27;]})</code> | Runs the test check self.assertEqual({r[&#x27;id&#x27;] for r in snapshot[&#x27;objects&#x27;]}, {part[&#x27;id&#x27;], signal[&#x27;id&#x27;], circuit[&#x27;id&#x27;]}); a failed assertion marks the test as failed. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(snapshot[&#x27;connections&#x27;]),2)</code> | Runs the test check self.assertEqual(len(snapshot[&#x27;connections&#x27;]), 2); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;def&#160;test_explicit_parent_deletion_cascades_but_keeps_unrelated_domain_records(self):</code> | Defines test_explicit_parent_deletion_cascades_but_keeps_unrelated_domain_records(self); its body runs when called. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rail=self.store.create(&#x27;CI_DINRail&#x27;,&#x27;Rail&#x27;,{})</code> | Assigns the result of self.store.create(&#x27;CI_DINRail&#x27;, &#x27;Rail&#x27;, an empty dictionary) to rail. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;device=self.store.create(&#x27;CI_Device&#x27;,&#x27;PLC&#x27;,{&#x27;mounting&#x27;:&#x27;DIN&#x27;},rail[&#x27;id&#x27;])</code> | Assigns the result of self.store.create(&#x27;CI_Device&#x27;, &#x27;PLC&#x27;, a dictionary with keys &#x27;mounting&#x27;, …) to device. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pin=self.store.create(&#x27;CI_Terminal&#x27;,&#x27;X1&#x27;,{},device[&#x27;id&#x27;])</code> | Assigns the result of self.store.create(&#x27;CI_Terminal&#x27;, &#x27;X1&#x27;, an empty dictionary, …) to pin. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;signal=self.store.create(&#x27;CI_Signal&#x27;,&#x27;DI&#x27;,{})</code> | Assigns the result of self.store.create(&#x27;CI_Signal&#x27;, &#x27;DI&#x27;, an empty dictionary) to signal. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.connect(pin[&#x27;id&#x27;],signal[&#x27;id&#x27;],{})</code> | Calls self.store.connect with pin[&#x27;id&#x27;]; signal[&#x27;id&#x27;]; an empty dictionary; its implementation determines the effects. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;snapshot=_cad_snapshot(SimpleNamespace(Objects=[self.cad(r)&#160;for&#160;r&#160;in&#160;self.store.list()]),self.store,rail[&#x27;id&#x27;])</code> | Assigns the result of _cad_snapshot(the result of SimpleNamespace(Objects=values built from the result of self.cad(r), for r in the result of self.store.list()), self.store, rail[&#x27;id&#x27;]) to snapshot. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual([r[&#x27;id&#x27;]&#160;for&#160;r&#160;in&#160;snapshot[&#x27;objects&#x27;]],[signal[&#x27;id&#x27;]])</code> | Runs the test check self.assertEqual([r[&#x27;id&#x27;] for r in snapshot[&#x27;objects&#x27;]], [signal[&#x27;id&#x27;]]); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(snapshot[&#x27;connections&#x27;],[])</code> | Runs the test check self.assertEqual(snapshot[&#x27;connections&#x27;], []); a failed assertion marks the test as failed. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.replace_snapshot(snapshot)</code> | Calls self.store.replace_snapshot with snapshot; its implementation determines the effects. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;def&#160;test_geometry_contract_rejects_invalid_before_cad_mutation(self):</code> | Defines test_geometry_contract_rejects_invalid_before_cad_mutation(self); its body runs when called. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;props&#160;in&#160;({&#x27;width&#x27;:-1,&#x27;height&#x27;:3,&#x27;depth&#x27;:4},{&#x27;position&#x27;:[0,float(&#x27;nan&#x27;),0]},{&#x27;rotation&#x27;:[0,0,0,0]}):</code> | Loops through a tuple containing a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;, a dictionary with keys &#x27;position&#x27;, a dictionary with keys &#x27;rotation&#x27;, assigning each item to props. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):&#160;validate_record_geometry(props)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls validate_record_geometry with props; its implementation determines the effects. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;def&#160;test_geometry_contract_accepts_terminal_and_positive_envelope(self):</code> | Defines test_geometry_contract_accepts_terminal_and_positive_envelope(self); its body runs when called. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;validate_record_geometry({&#x27;position&#x27;:[1,2,3],&#x27;rotation&#x27;:[0,0,0,1]})</code> | Calls validate_record_geometry with a dictionary with keys &#x27;position&#x27;, &#x27;rotation&#x27;; its implementation determines the effects. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;validate_record_geometry({&#x27;width&#x27;:3,&#x27;height&#x27;:4,&#x27;depth&#x27;:5})</code> | Calls validate_record_geometry with a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;; its implementation determines the effects. |
| <a id="L45"></a>45 | <code></code> | Blank separator; no executable instruction. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;def&#160;test_native_route_geometry_updates_wire_and_edge_without_identity_changes(self):</code> | Defines test_native_route_geometry_updates_wire_and_edge_without_identity_changes(self); its body runs when called. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;a=self.store.create(&#x27;CI_Terminal&#x27;,&#x27;A&#x27;,{});b=self.store.create(&#x27;CI_Terminal&#x27;,&#x27;B&#x27;,{})</code> | Assigns the result of self.store.create(&#x27;CI_Terminal&#x27;, &#x27;A&#x27;, an empty dictionary) to a. Assigns the result of self.store.create(&#x27;CI_Terminal&#x27;, &#x27;B&#x27;, an empty dictionary) to b. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;wire=self.store.create(&#x27;CI_Wire&#x27;,&#x27;W1&#x27;,{&#x27;cables_object&#x27;:&#x27;Route&#x27;,&#x27;length_m&#x27;:99})</code> | Assigns the result of self.store.create(&#x27;CI_Wire&#x27;, &#x27;W1&#x27;, a dictionary with keys &#x27;cables_object&#x27;, &#x27;length_m&#x27;) to wire. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;edge=self.store.connect(a[&#x27;id&#x27;],b[&#x27;id&#x27;],{&#x27;wire_id&#x27;:wire[&#x27;id&#x27;],&#x27;length_m&#x27;:99})</code> | Assigns the result of self.store.connect(a[&#x27;id&#x27;], b[&#x27;id&#x27;], a dictionary with keys &#x27;wire_id&#x27;, &#x27;length_m&#x27;) to edge. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;points=[SimpleNamespace(x=0,y=0,z=0),SimpleNamespace(x=300,y=400,z=0)]</code> | Assigns a list containing the result of SimpleNamespace(x=0, y=0, z=0), the result of SimpleNamespace(x=300, y=400, z=0) to points. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;class&#160;Placement:</code> | Defines the Placement class. Its methods and attributes are defined below. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;def&#160;multVec(self,p):return&#160;SimpleNamespace(x=p.x+10,y=p.y+20,z=p.z+30)</code> | Defines multVec(self, p); its body runs when called. Returns the result of SimpleNamespace(x=p.x plus 10, y=p.y plus 20, z=p.z plus 30) to the caller and leaves this function. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;route=SimpleNamespace(Points=points,getGlobalPlacement=lambda:Placement())</code> | Assigns the result of SimpleNamespace(Points=points, getGlobalPlacement=a small function returning the result of Placement()) to route. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;doc=SimpleNamespace(Objects=[self.cad(wire)],getObject=lambda&#160;name:route&#160;if&#160;name==&#x27;Route&#x27;&#160;else&#160;None)</code> | Assigns the result of SimpleNamespace(Objects=a list containing the result of self.cad(wire), getObject=a small function returning route if name equals &#x27;Route&#x27;; otherwise None (no supplied value)) to doc. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;snapshot=_cad_snapshot(doc,self.store)</code> | Assigns the result of _cad_snapshot(doc, self.store) to snapshot. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;routed=next(r&#160;for&#160;r&#160;in&#160;snapshot[&#x27;objects&#x27;]&#160;if&#160;r[&#x27;id&#x27;]==wire[&#x27;id&#x27;])</code> | Assigns the result of next(values built from r, for r in snapshot[&#x27;objects&#x27;] when r[&#x27;id&#x27;] equals wire[&#x27;id&#x27;]) to routed. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(routed[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;],[[10.,20.,30.],[310.,420.,30.]])</code> | Runs the test check self.assertEqual(routed[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;], [[10.0, 20.0, 30.0], [310.0, 420.0, 30.0]]); a failed assertion marks the test as failed. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertAlmostEqual(routed[&#x27;properties&#x27;][&#x27;length_m&#x27;],0.5)</code> | Runs the test check self.assertAlmostEqual(routed[&#x27;properties&#x27;][&#x27;length_m&#x27;], 0.5); a failed assertion marks the test as failed. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(snapshot[&#x27;connections&#x27;][0][&#x27;id&#x27;],edge[&#x27;id&#x27;])</code> | Runs the test check self.assertEqual(snapshot[&#x27;connections&#x27;][0][&#x27;id&#x27;], edge[&#x27;id&#x27;]); a failed assertion marks the test as failed. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertAlmostEqual(snapshot[&#x27;connections&#x27;][0][&#x27;properties&#x27;][&#x27;length_m&#x27;],0.5)</code> | Runs the test check self.assertAlmostEqual(snapshot[&#x27;connections&#x27;][0][&#x27;properties&#x27;][&#x27;length_m&#x27;], 0.5); a failed assertion marks the test as failed. |
| <a id="L61"></a>61 | <code></code> | Blank separator; no executable instruction. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;def&#160;test_snapshot_equivalence_ignores_order_but_rejects_content_changes(self):</code> | Defines test_snapshot_equivalence_ignores_order_but_rejects_content_changes(self); its body runs when called. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;copy</code> | Imports copy so this scope can use those modules. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;a=self.store.create(&#x27;CI_Device&#x27;,&#x27;A&#x27;,{});b=self.store.create(&#x27;CI_Device&#x27;,&#x27;B&#x27;,{})</code> | Assigns the result of self.store.create(&#x27;CI_Device&#x27;, &#x27;A&#x27;, an empty dictionary) to a. Assigns the result of self.store.create(&#x27;CI_Device&#x27;, &#x27;B&#x27;, an empty dictionary) to b. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.connect(a[&#x27;id&#x27;],b[&#x27;id&#x27;],{})</code> | Calls self.store.connect with a[&#x27;id&#x27;]; b[&#x27;id&#x27;]; an empty dictionary; its implementation determines the effects. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;baseline=self.store.snapshot();reordered=copy.deepcopy(baseline)</code> | Assigns the result of self.store.snapshot() to baseline. Assigns the result of copy.deepcopy(baseline) to reordered. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;reordered[&#x27;objects&#x27;].reverse();reordered[&#x27;connections&#x27;].reverse()</code> | Calls reordered[&#x27;objects&#x27;].reverse without arguments; its implementation determines the effects. Calls reordered[&#x27;connections&#x27;].reverse without arguments; its implementation determines the effects. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertTrue(equivalent_snapshots(baseline,reordered))</code> | Runs the test check self.assertTrue(equivalent_snapshots(baseline, reordered)); a failed assertion marks the test as failed. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;reordered[&#x27;objects&#x27;][0][&#x27;label&#x27;]=&#x27;Changed&#x27;</code> | Assigns &#x27;Changed&#x27; to reordered[&#x27;objects&#x27;][0][&#x27;label&#x27;]. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(equivalent_snapshots(baseline,reordered))</code> | Runs the test check self.assertFalse(equivalent_snapshots(baseline, reordered)); a failed assertion marks the test as failed. |
