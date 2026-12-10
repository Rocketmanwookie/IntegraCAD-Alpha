# freecad/IntegraCADAlpha/objects.py

[Original file](../../../../../freecad/IntegraCADAlpha/objects.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Binds persistent record IDs and ownership to native FreeCAD objects, proxies, terminal markers, and envelope geometry.

Source SHA-256: `572b6a9cded6db26dbe3b1adae3ab80b5b9b3a4cfb429262a8f40c864d18b97f`. Size: 6,125 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/resources/icons/integracad.svg](resources/icons/integracad.svg.md) — literal reference on line 22.

Incoming imports and literal references from other scanned files:

- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](../../docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 107.
- [freecad/IntegraCADAlpha/collaboration.py](collaboration.py.md) — import on line 66.
- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 1090; import on line 1175; import on line 133; import on line 183; import on line 190; import on line 222; import on line 253; import on line 294; import on line 321; import on line 397; import on line 421; import on line 456; import on line 527; import on line 568; import on line 675; import on line 692; import on line 709; import on line 794; import on line 844; import on line 965; import on line 983.
- [freecad/IntegraCADAlpha/integrations.py](integrations.py.md) — import on line 113; import on line 155; import on line 52; import on line 83.
- [freecad/IntegraCADAlpha/terminal_placement.py](terminal_placement.py.md) — import on line 121.
- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 64.
- [tests/freecad/integracad_addons_portable.FCMacro](../../tests/freecad/integracad_addons_portable.FCMacro.md) — import on line 13; literal reference on line 13.
- [tests/freecad/integracad_drawings_debug.FCMacro](../../tests/freecad/integracad_drawings_debug.FCMacro.md) — import on line 12; literal reference on line 12.
- [tests/freecad/integracad_gui_global_library.FCMacro](../../tests/freecad/integracad_gui_global_library.FCMacro.md) — import on line 13; literal reference on line 13.
- [tests/freecad/integracad_gui_intake_edge_cases.FCMacro](../../tests/freecad/integracad_gui_intake_edge_cases.FCMacro.md) — import on line 41; literal reference on line 41.
- [tests/freecad/integracad_hardware_terminal.FCMacro](../../tests/freecad/integracad_hardware_terminal.FCMacro.md) — import on line 39; literal reference on line 39.
- [tests/freecad/integracad_import_formats.FCMacro](../../tests/freecad/integracad_import_formats.FCMacro.md) — import on line 17; literal reference on line 17.
- [tests/freecad/integracad_lifecycle_extended.FCMacro](../../tests/freecad/integracad_lifecycle_extended.FCMacro.md) — import on line 12; literal reference on line 12.
- [tests/freecad/integracad_persistence_e2e.FCMacro](../../tests/freecad/integracad_persistence_e2e.FCMacro.md) — import on line 34; literal reference on line 34.
- [tests/freecad/integracad_techdraw_overflow.FCMacro](../../tests/freecad/integracad_techdraw_overflow.FCMacro.md) — import on line 39; literal reference on line 39.
- [tests/test_lifecycle.py](../../tests/test_lifecycle.py.md) — import on line 10; literal reference on line 10.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCAD`, `Part`, `json`, `math`, `pathlib`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>ObjectProxy</code> | [L5](#L5) | Defines the ObjectProxy class. Its methods and attributes are defined below. |
| <code>ObjectProxy.__init__</code> | [L6](#L6) | Defines __init__(self, obj); its body runs when called. |
| <code>ObjectProxy.execute</code> | [L8](#L8) | Defines execute(self, obj); its body runs when called. |
| <code>ObjectProxy.dumps</code> | [L10](#L10) | Defines dumps(self); its body runs when called. |
| <code>ObjectProxy.loads</code> | [L12](#L12) | Defines loads(self, state); its body runs when called. |
| <code>ViewProvider</code> | [L15](#L15) | Defines the ViewProvider class. Its methods and attributes are defined below. |
| <code>ViewProvider.__init__</code> | [L16](#L16) | Defines __init__(self, obj); its body runs when called. |
| <code>ViewProvider.attach</code> | [L18](#L18) | Defines attach(self, obj); its body runs when called. |
| <code>ViewProvider.getIcon</code> | [L20](#L20) | Defines getIcon(self); its body runs when called. |
| <code>ViewProvider.dumps</code> | [L23](#L23) | Defines dumps(self); its body runs when called. |
| <code>ViewProvider.loads</code> | [L25](#L25) | Defines loads(self, state); its body runs when called. |
| <code>find_object</code> | [L29](#L29) | Defines find_object(doc, record_id); its body runs when called. |
| <code>validate_record_geometry</code> | [L33](#L33) | Reject malformed geometry inputs before any native object is modified. |
| <code>_terminal_marker_shape</code> | [L50](#L50) | Render terminal contact sphere plus a directional wire-entry arrow when known. |
| <code>bind</code> | [L69](#L69) | Defines bind(doc, record, obj=None); its body runs when called. |
| <code>EnvelopeProxy</code> | [L128](#L128) | Defines the EnvelopeProxy class. Its methods and attributes are defined below. |
| <code>EnvelopeProxy.__init__</code> | [L129](#L129) | Defines __init__(self, obj); its body runs when called. |
| <code>EnvelopeProxy.execute</code> | [L130](#L130) | Defines execute(self, obj); its body runs when called. |
| <code>EnvelopeProxy.dumps</code> | [L137](#L137) | Defines dumps(self); its body runs when called. |
| <code>EnvelopeProxy.loads</code> | [L138](#L138) | Defines loads(self, state); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Native&#160;document&#160;ownership&#160;and&#160;stable&#160;links&#160;to&#160;the&#160;project&#160;database.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L3"></a>3 | <code>import&#160;math</code> | Imports math so this scope can use those modules. |
| <a id="L4"></a>4 | <code></code> | Blank separator; no executable instruction. |
| <a id="L5"></a>5 | <code>class&#160;ObjectProxy:</code> | Defines the ObjectProxy class. Its methods and attributes are defined below. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;def&#160;__init__(self,&#160;obj):</code> | Defines __init__(self, obj); its body runs when called. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.Proxy&#160;=&#160;self</code> | Assigns self to obj.Proxy. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;def&#160;execute(self,&#160;obj):</code> | Defines execute(self, obj); its body runs when called. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;def&#160;dumps(self):</code> | Defines dumps(self); its body runs when called. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;{}</code> | Returns an empty dictionary to the caller and leaves this function. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;def&#160;loads(self,&#160;state):</code> | Defines loads(self, state); its body runs when called. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L14"></a>14 | <code></code> | Blank separator; no executable instruction. |
| <a id="L15"></a>15 | <code>class&#160;ViewProvider:</code> | Defines the ViewProvider class. Its methods and attributes are defined below. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;def&#160;__init__(self,&#160;obj):</code> | Defines __init__(self, obj); its body runs when called. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.Proxy&#160;=&#160;self</code> | Assigns self to obj.Proxy. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;def&#160;attach(self,&#160;obj):</code> | Defines attach(self, obj); its body runs when called. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;def&#160;getIcon(self):</code> | Defines getIcon(self); its body runs when called. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;str(Path(__file__).parent/&#x27;resources/icons/integracad.svg&#x27;)</code> | Returns the text form of Path(__file__).parent divided by &#x27;resources/icons/integracad.svg&#x27; to the caller and leaves this function. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;def&#160;dumps(self):</code> | Defines dumps(self); its body runs when called. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;{}</code> | Returns an empty dictionary to the caller and leaves this function. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;def&#160;loads(self,&#160;state):</code> | Defines loads(self, state); its body runs when called. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L27"></a>27 | <code></code> | Blank separator; no executable instruction. |
| <a id="L28"></a>28 | <code></code> | Blank separator; no executable instruction. |
| <a id="L29"></a>29 | <code>def&#160;find_object(doc,&#160;record_id):</code> | Defines find_object(doc, record_id); its body runs when called. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;return&#160;next((o&#160;for&#160;o&#160;in&#160;doc.Objects&#160;if&#160;getattr(o,&#160;&#x27;IntegraID&#x27;,&#160;None)&#160;==&#160;record_id),&#160;None)</code> | Returns the result of next(values built from o, for o in doc.Objects when the result of getattr(o, &#x27;IntegraID&#x27;, None (no supplied value)) equals record_id, None (no supplied value)) to the caller and leaves this function. |
| <a id="L31"></a>31 | <code></code> | Blank separator; no executable instruction. |
| <a id="L32"></a>32 | <code></code> | Blank separator; no executable instruction. |
| <a id="L33"></a>33 | <code>def&#160;validate_record_geometry(props):</code> | Defines validate_record_geometry(props); its body runs when called. Purpose: Reject malformed geometry inputs before any native object is modified. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Reject&#160;malformed&#160;geometry&#160;inputs&#160;before&#160;any&#160;native&#160;object&#160;is&#160;modified.&quot;&quot;&quot;</code> | Documentation string: describes validate_record_geometry; it supplies documentation rather than performing the described action. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;for&#160;name,count&#160;in&#160;((&#x27;position&#x27;,3),(&#x27;rotation&#x27;,4)):</code> | Loops through a tuple containing a tuple containing &#x27;position&#x27;, 3, a tuple containing &#x27;rotation&#x27;, 4, assigning each item to (name, count). |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name&#160;in&#160;props:</code> | Checks whether name is in props; runs this branch only when true. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;values=props[name]</code> | Assigns props[name] to values. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;isinstance(values,(list,tuple))&#160;or&#160;len(values)!=count&#160;or&#160;not&#160;all(isinstance(v,(int,float))&#160;and&#160;not&#160;isinstance(v,bool)&#160;and&#160;math.isfinite(v)&#160;for&#160;v&#160;in&#160;values):</code> | Checks whether (not (whether the value has the specified type: values, a tuple containing list, tuple)) or (the number of items in values does not equal count) or (not (whether every supplied item is true in values built from (whether the value has the specified type: v, a tuple containing int, float) and (not (w…; runs this branch only when true. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(name+&#x27;&#160;requires&#160;&#x27;+str(count)+&#x27;&#160;finite&#160;coordinates&#x27;)</code> | Raises the result of ValueError(name plus &#x27;requires&#x27; plus the text form of count plus &#x27;finite coordinates&#x27;); normal execution stops here unless handled. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name==&#x27;rotation&#x27;&#160;and&#160;not&#160;any(values):</code> | Checks whether (name equals &#x27;rotation&#x27;) and (not (whether any supplied item is true in values)); runs this branch only when true. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;A&#160;rotation&#160;quaternion&#160;cannot&#160;be&#160;zero&#x27;)</code> | Raises the result of ValueError(&#x27;A rotation quaternion cannot be zero&#x27;); normal execution stops here unless handled. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;dimensions=(&#x27;width&#x27;,&#x27;height&#x27;,&#x27;depth&#x27;)</code> | Assigns a tuple containing &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27; to dimensions. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;if&#160;any(key&#160;in&#160;props&#160;for&#160;key&#160;in&#160;dimensions):</code> | Checks whether whether any supplied item is true in values built from key is in props, for key in dimensions; runs this branch only when true. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;all(key&#160;in&#160;props&#160;for&#160;key&#160;in&#160;dimensions):</code> | Checks whether not (whether every supplied item is true in values built from key is in props, for key in dimensions); runs this branch only when true. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Envelope&#160;requires&#160;width,&#160;height&#160;and&#160;depth&#160;together&#x27;)</code> | Raises the result of ValueError(&#x27;Envelope requires width, height and depth together&#x27;); normal execution stops here unless handled. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;all(isinstance(props[key],(int,float))&#160;and&#160;not&#160;isinstance(props[key],bool)&#160;and&#160;math.isfinite(props[key])&#160;and&#160;props[key]&gt;0&#160;for&#160;key&#160;in&#160;dimensions):</code> | Checks whether not (whether every supplied item is true in values built from (whether the value has the specified type: props[key], a tuple containing int, float) and (not (whether the value has the specified type: props[key], bool)) and …); runs this branch only when true. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Envelope&#160;dimensions&#160;must&#160;be&#160;positive&#160;finite&#160;numbers&#x27;)</code> | Raises the result of ValueError(&#x27;Envelope dimensions must be positive finite numbers&#x27;); normal execution stops here unless handled. |
| <a id="L48"></a>48 | <code></code> | Blank separator; no executable instruction. |
| <a id="L49"></a>49 | <code></code> | Blank separator; no executable instruction. |
| <a id="L50"></a>50 | <code>def&#160;_terminal_marker_shape(props):</code> | Defines _terminal_marker_shape(props); its body runs when called. Purpose: Render terminal contact sphere plus a directional wire-entry arrow when known. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Render&#160;terminal&#160;contact&#160;sphere&#160;plus&#160;a&#160;directional&#160;wire-entry&#160;arrow&#160;when&#160;known.&quot;&quot;&quot;</code> | Documentation string: describes _terminal_marker_shape; it supplies documentation rather than performing the described action. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;import&#160;FreeCAD&#160;as&#160;App</code> | Imports FreeCAD as App so this scope can use those modules. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;import&#160;Part</code> | Imports Part so this scope can use those modules. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;sphere&#160;=&#160;Part.makeSphere(1.5)</code> | Assigns the result of Part.makeSphere(1.5) to sphere. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;direction&#160;=&#160;props.get(&#x27;direction&#x27;)</code> | Assigns the result of props.get(&#x27;direction&#x27;) to direction. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;if&#160;isinstance(direction,&#160;(list,&#160;tuple))&#160;and&#160;len(direction)&#160;==&#160;3:</code> | Checks whether (whether the value has the specified type: direction, a tuple containing list, tuple) and (the number of items in direction equals 3); runs this branch only when true. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;vec&#160;=&#160;App.Vector(float(direction[0]),&#160;float(direction[1]),&#160;float(direction[2]))</code> | Assigns the result of App.Vector(the floating-point form of direction[0], the floating-point form of direction[1], the floating-point form of direction[2]) to vec. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;vec.Length&#160;&gt;&#160;1e-9:</code> | Checks whether vec.Length is greater than 1e-09; runs this branch only when true. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;vec.normalize()</code> | Calls vec.normalize without arguments; its implementation determines the effects. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;stem&#160;=&#160;Part.makeCylinder(0.45,&#160;3.5,&#160;App.Vector(0,&#160;0,&#160;0),&#160;vec)</code> | Assigns the result of Part.makeCylinder(0.45, 3.5, the result of App.Vector(0, 0, 0), …) to stem. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;tip&#160;=&#160;Part.makeCone(1.1,&#160;0.0,&#160;2.2,&#160;vec&#160;*&#160;3.5,&#160;vec)</code> | Assigns the result of Part.makeCone(1.1, 0.0, 2.2, …) to tip. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;sphere.fuse(stem).fuse(tip)</code> | Returns the result of sphere.fuse(stem).fuse(tip) to the caller and leaves this function. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;except&#160;Exception:</code> | Handles Exception raised by the protected block. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pass</code> | Does nothing; supplies a syntactically valid empty body. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;return&#160;sphere</code> | Returns sphere to the caller and leaves this function. |
| <a id="L67"></a>67 | <code></code> | Blank separator; no executable instruction. |
| <a id="L68"></a>68 | <code></code> | Blank separator; no executable instruction. |
| <a id="L69"></a>69 | <code>def&#160;bind(doc,&#160;record,&#160;obj=None):</code> | Defines bind(doc, record, obj=None); its body runs when called. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;validate_record_geometry(record[&#x27;properties&#x27;])</code> | Calls validate_record_geometry with record[&#x27;properties&#x27;]; its implementation determines the effects. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;if&#160;obj&#160;is&#160;not&#160;None&#160;and&#160;obj.Document&#160;is&#160;not&#160;doc:</code> | Checks whether (obj is not the same object as None (no supplied value)) and (obj.Document is not the same object as doc); runs this branch only when true. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Cannot&#160;bind&#160;an&#160;object&#160;from&#160;a&#160;different&#160;FreeCAD&#160;document&#x27;)</code> | Raises the result of ValueError(&#x27;Cannot bind an object from a different FreeCAD document&#x27;); normal execution stops here unless handled. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;import&#160;FreeCAD&#160;as&#160;App</code> | Imports FreeCAD as App so this scope can use those modules. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;parent_id&#160;=&#160;record.get(&#x27;parent_id&#x27;)</code> | Assigns the result of record.get(&#x27;parent_id&#x27;) to parent_id. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;parent&#160;=&#160;find_object(doc,&#160;parent_id)&#160;if&#160;parent_id&#160;else&#160;None</code> | Assigns the result of find_object(doc, parent_id) if parent_id; otherwise None (no supplied value) to parent. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;if&#160;parent_id&#160;and&#160;(parent&#160;is&#160;None&#160;or&#160;not&#160;hasattr(parent,&#160;&#x27;addObject&#x27;)):</code> | Checks whether (parent_id) and ((parent is the same object as None (no supplied value)) or (not (the result of hasattr(parent, &#x27;addObject&#x27;)))); runs this branch only when true. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Create&#160;a&#160;native&#160;parent&#160;container&#160;before&#160;its&#160;children&#x27;)</code> | Raises the result of ValueError(&#x27;Create a native parent container before its children&#x27;); normal execution stops here unless handled. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;&#160;obj&#160;=&#160;obj&#160;or&#160;find_object(doc,&#160;record[&#x27;id&#x27;])</code> | Assigns (obj) or (the result of find_object(doc, record[&#x27;id&#x27;])) to obj. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;if&#160;obj&#160;is&#160;not&#160;None&#160;and&#160;getattr(obj,&#x27;IntegraID&#x27;,record[&#x27;id&#x27;])&#160;!=&#160;record[&#x27;id&#x27;]:</code> | Checks whether (obj is not the same object as None (no supplied value)) and (the result of getattr(obj, &#x27;IntegraID&#x27;, record[&#x27;id&#x27;]) does not equal record[&#x27;id&#x27;]); runs this branch only when true. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Cannot&#160;replace&#160;another&#160;object&#160;identity&#160;while&#160;binding&#x27;)</code> | Raises the result of ValueError(&#x27;Cannot replace another object identity while binding&#x27;); normal execution stops here unless handled. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;if&#160;obj&#160;is&#160;None:</code> | Checks whether obj is the same object as None (no supplied value); runs this branch only when true. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj&#160;=&#160;doc.addObject(&#x27;App::Part&#x27;,&#160;&#x27;IA_&#x27;&#160;+&#160;record[&#x27;id&#x27;].replace(&#x27;-&#x27;,&#160;&#x27;&#x27;))</code> | Assigns the result of doc.addObject(&#x27;App::Part&#x27;, &#x27;IA_&#x27; plus the result of record[&#x27;id&#x27;].replace(&#x27;-&#x27;, &#x27;&#x27;)) to obj. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;(&#x27;IntegraID&#x27;,&#160;&#x27;IntegraKind&#x27;,&#160;&#x27;IntegraProperties&#x27;):</code> | Loops through a tuple containing &#x27;IntegraID&#x27;, &#x27;IntegraKind&#x27;, &#x27;IntegraProperties&#x27;, assigning each item to name. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name&#160;not&#160;in&#160;obj.PropertiesList:</code> | Checks whether name is not in obj.PropertiesList; runs this branch only when true. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.addProperty(&#x27;App::PropertyString&#x27;,&#160;name,&#160;&#x27;IntegraCAD&#x27;)</code> | Calls obj.addProperty with &#x27;App::PropertyString&#x27;; name; &#x27;IntegraCAD&#x27;; its implementation determines the effects. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;obj.IntegraID,&#160;obj.IntegraKind&#160;=&#160;record[&#x27;id&#x27;],&#160;record[&#x27;kind&#x27;]</code> | Assigns a tuple containing record[&#x27;id&#x27;], record[&#x27;kind&#x27;] to (obj.IntegraID, obj.IntegraKind). |
| <a id="L87"></a>87 | <code>&#160;&#160;&#160;&#160;obj.IntegraProperties&#160;=&#160;json.dumps(record[&#x27;properties&#x27;],&#160;sort_keys=True)</code> | Assigns the result of json.dumps(record[&#x27;properties&#x27;], sort_keys=True) to obj.IntegraProperties. |
| <a id="L88"></a>88 | <code>&#160;&#160;&#160;&#160;obj.Label&#160;=&#160;record[&#x27;label&#x27;]</code> | Assigns record[&#x27;label&#x27;] to obj.Label. |
| <a id="L89"></a>89 | <code>&#160;&#160;&#160;&#160;parent_id&#160;=&#160;record.get(&#x27;parent_id&#x27;)</code> | Assigns the result of record.get(&#x27;parent_id&#x27;) to parent_id. |
| <a id="L90"></a>90 | <code>&#160;&#160;&#160;&#160;if&#160;parent_id:</code> | Checks whether parent_id; runs this branch only when true. |
| <a id="L91"></a>91 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;parent&#160;=&#160;find_object(doc,&#160;parent_id)</code> | Assigns the result of find_object(doc, parent_id) to parent. |
| <a id="L92"></a>92 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;parent&#160;is&#160;None:</code> | Checks whether parent is the same object as None (no supplied value); runs this branch only when true. |
| <a id="L93"></a>93 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Create&#160;the&#160;parent&#160;CAD&#160;object&#160;before&#160;its&#160;children&#x27;)</code> | Raises the result of ValueError(&#x27;Create the parent CAD object before its children&#x27;); normal execution stops here unless handled. |
| <a id="L94"></a>94 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;hasattr(parent,&#160;&#x27;addObject&#x27;):</code> | Checks whether not (the result of hasattr(parent, &#x27;addObject&#x27;)); runs this branch only when true. |
| <a id="L95"></a>95 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Mounting&#160;parent&#160;must&#160;be&#160;a&#160;native&#160;container&#x27;)</code> | Raises the result of ValueError(&#x27;Mounting parent must be a native container&#x27;); normal execution stops here unless handled. |
| <a id="L96"></a>96 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;parent.addObject(obj)</code> | Calls parent.addObject with obj; its implementation determines the effects. |
| <a id="L97"></a>97 | <code>&#160;&#160;&#160;&#160;else:</code> | Runs the alternative branch when the preceding if/elif conditions did not match. |
| <a id="L98"></a>98 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;previous&#160;in&#160;list(obj.InList):</code> | Loops through a list made from obj.InList, assigning each item to previous. |
| <a id="L99"></a>99 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;getattr(previous,&#x27;IntegraID&#x27;,None)&#160;and&#160;hasattr(previous,&#x27;Group&#x27;)&#160;and&#160;obj&#160;in&#160;previous.Group:</code> | Checks whether (the result of getattr(previous, &#x27;IntegraID&#x27;, None (no supplied value))) and (the result of hasattr(previous, &#x27;Group&#x27;)) and (obj is in previous.Group); runs this branch only when true. |
| <a id="L100"></a>100 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;previous.removeObject(obj)</code> | Calls previous.removeObject with obj; its implementation determines the effects. |
| <a id="L101"></a>101 | <code>&#160;&#160;&#160;&#160;props&#160;=&#160;record[&#x27;properties&#x27;]</code> | Assigns record[&#x27;properties&#x27;] to props. |
| <a id="L102"></a>102 | <code>&#160;&#160;&#160;&#160;if&#160;&#x27;position&#x27;&#160;in&#160;props:</code> | Checks whether &#x27;position&#x27; is in props; runs this branch only when true. |
| <a id="L103"></a>103 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.Placement.Base&#160;=&#160;App.Vector(*props[&#x27;position&#x27;])</code> | Assigns the result of App.Vector(*props[&#x27;position&#x27;]) to obj.Placement.Base. |
| <a id="L104"></a>104 | <code>&#160;&#160;&#160;&#160;if&#160;&#x27;rotation&#x27;&#160;in&#160;props:</code> | Checks whether &#x27;rotation&#x27; is in props; runs this branch only when true. |
| <a id="L105"></a>105 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.Placement.Rotation&#160;=&#160;App.Rotation(*props[&#x27;rotation&#x27;])</code> | Assigns the result of App.Rotation(*props[&#x27;rotation&#x27;]) to obj.Placement.Rotation. |
| <a id="L106"></a>106 | <code>&#160;&#160;&#160;&#160;if&#160;hasattr(obj,&#160;&#x27;Group&#x27;)&#160;and&#160;not&#160;obj.Group&#160;and&#160;all(k&#160;in&#160;props&#160;for&#160;k&#160;in&#160;(&#x27;width&#x27;,&#160;&#x27;height&#x27;,&#160;&#x27;depth&#x27;)):</code> | Checks whether (the result of hasattr(obj, &#x27;Group&#x27;)) and (not (obj.Group)) and (whether every supplied item is true in values built from k is in props, for k in a tuple containing &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;); runs this branch only when true. |
| <a id="L107"></a>107 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;Part</code> | Imports Part so this scope can use those modules. |
| <a id="L108"></a>108 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;feature&#160;=&#160;doc.addObject(&#x27;PartDesign::FeaturePython&#x27;,&#160;&#x27;Geometry&#x27;)</code> | Assigns the result of doc.addObject(&#x27;PartDesign::FeaturePython&#x27;, &#x27;Geometry&#x27;) to feature. |
| <a id="L109"></a>109 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;feature.Label&#160;=&#160;record[&#x27;label&#x27;]&#160;+&#160;&#x27;&#160;envelope&#160;(not&#160;vendor&#160;geometry)&#x27;</code> | Assigns record[&#x27;label&#x27;] plus &#x27;envelope (not vendor geometry)&#x27; to feature.Label. |
| <a id="L110"></a>110 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;feature.Shape&#160;=&#160;Part.makeBox(float(props[&#x27;width&#x27;]),&#160;float(props[&#x27;depth&#x27;]),&#160;float(props[&#x27;height&#x27;]))</code> | Assigns the result of Part.makeBox(the floating-point form of props[&#x27;width&#x27;], the floating-point form of props[&#x27;depth&#x27;], the floating-point form of props[&#x27;height&#x27;]) to feature.Shape. |
| <a id="L111"></a>111 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.addObject(feature)</code> | Calls obj.addObject with feature; its implementation determines the effects. |
| <a id="L112"></a>112 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;EnvelopeProxy(feature)</code> | Calls EnvelopeProxy with feature; its implementation determines the effects. |
| <a id="L113"></a>113 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;feature.ViewObject&#160;is&#160;not&#160;None:</code> | Checks whether feature.ViewObject is not the same object as None (no supplied value); runs this branch only when true. |
| <a id="L114"></a>114 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;ViewProvider(feature.ViewObject)</code> | Calls ViewProvider with feature.ViewObject; its implementation determines the effects. |
| <a id="L115"></a>115 | <code>&#160;&#160;&#160;&#160;if&#160;record[&#x27;kind&#x27;]&#160;==&#160;&#x27;CI_Terminal&#x27;&#160;and&#160;hasattr(obj,&#160;&#x27;Group&#x27;):</code> | Checks whether (record[&#x27;kind&#x27;] equals &#x27;CI_Terminal&#x27;) and (the result of hasattr(obj, &#x27;Group&#x27;)); runs this branch only when true. |
| <a id="L116"></a>116 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;marker&#160;=&#160;next((c&#160;for&#160;c&#160;in&#160;obj.Group&#160;if&#160;c.Name.startswith(&#x27;TerminalMarker&#x27;)),&#160;None)</code> | Assigns the result of next(values built from c, for c in obj.Group when the result of c.Name.startswith(&#x27;TerminalMarker&#x27;), None (no supplied value)) to marker. |
| <a id="L117"></a>117 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;marker&#160;is&#160;None&#160;and&#160;not&#160;obj.Group:</code> | Checks whether (marker is the same object as None (no supplied value)) and (not (obj.Group)); runs this branch only when true. |
| <a id="L118"></a>118 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;marker&#160;=&#160;doc.addObject(&#x27;PartDesign::FeaturePython&#x27;,&#160;&#x27;TerminalMarker&#x27;)</code> | Assigns the result of doc.addObject(&#x27;PartDesign::FeaturePython&#x27;, &#x27;TerminalMarker&#x27;) to marker. |
| <a id="L119"></a>119 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.addObject(marker)</code> | Calls obj.addObject with marker; its implementation determines the effects. |
| <a id="L120"></a>120 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;marker&#160;is&#160;not&#160;None:</code> | Checks whether marker is not the same object as None (no supplied value); runs this branch only when true. |
| <a id="L121"></a>121 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;marker.Shape&#160;=&#160;_terminal_marker_shape(props)</code> | Assigns the result of _terminal_marker_shape(props) to marker.Shape. |
| <a id="L122"></a>122 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;marker.ViewObject&#160;is&#160;not&#160;None:</code> | Checks whether marker.ViewObject is not the same object as None (no supplied value); runs this branch only when true. |
| <a id="L123"></a>123 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;marker.ViewObject.ShapeColor&#160;=&#160;(0.9,&#160;0.1,&#160;0.1)</code> | Assigns a tuple containing 0.9, 0.1, 0.1 to marker.ViewObject.ShapeColor. |
| <a id="L124"></a>124 | <code>&#160;&#160;&#160;&#160;doc.recompute()</code> | Calls doc.recompute without arguments; its implementation determines the effects. |
| <a id="L125"></a>125 | <code>&#160;&#160;&#160;&#160;return&#160;obj</code> | Returns obj to the caller and leaves this function. |
| <a id="L126"></a>126 | <code></code> | Blank separator; no executable instruction. |
| <a id="L127"></a>127 | <code></code> | Blank separator; no executable instruction. |
| <a id="L128"></a>128 | <code>class&#160;EnvelopeProxy:</code> | Defines the EnvelopeProxy class. Its methods and attributes are defined below. |
| <a id="L129"></a>129 | <code>&#160;&#160;&#160;&#160;def&#160;__init__(self,obj):&#160;obj.Proxy&#160;=&#160;self</code> | Defines __init__(self, obj); its body runs when called. Assigns self to obj.Proxy. |
| <a id="L130"></a>130 | <code>&#160;&#160;&#160;&#160;def&#160;execute(self,obj):</code> | Defines execute(self, obj); its body runs when called. |
| <a id="L131"></a>131 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;Part</code> | Imports Part so this scope can use those modules. |
| <a id="L132"></a>132 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;parents&#160;=&#160;[p&#160;for&#160;p&#160;in&#160;obj.InList&#160;if&#160;hasattr(p,&#x27;IntegraProperties&#x27;)]</code> | Assigns values built from p, for p in obj.InList when the result of hasattr(p, &#x27;IntegraProperties&#x27;) to parents. |
| <a id="L133"></a>133 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;parents:&#160;return</code> | Checks whether not (parents); runs this branch only when true. Returns no value to the caller and leaves this function. |
| <a id="L134"></a>134 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;props&#160;=&#160;json.loads(parents[0].IntegraProperties)</code> | Assigns the result of json.loads(parents[0].IntegraProperties) to props. |
| <a id="L135"></a>135 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;all(k&#160;in&#160;props&#160;for&#160;k&#160;in&#160;(&#x27;width&#x27;,&#x27;height&#x27;,&#x27;depth&#x27;)):</code> | Checks whether whether every supplied item is true in values built from k is in props, for k in a tuple containing &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;; runs this branch only when true. |
| <a id="L136"></a>136 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;obj.Shape&#160;=&#160;Part.makeBox(float(props[&#x27;width&#x27;]),float(props[&#x27;depth&#x27;]),float(props[&#x27;height&#x27;]))</code> | Assigns the result of Part.makeBox(the floating-point form of props[&#x27;width&#x27;], the floating-point form of props[&#x27;depth&#x27;], the floating-point form of props[&#x27;height&#x27;]) to obj.Shape. |
| <a id="L137"></a>137 | <code>&#160;&#160;&#160;&#160;def&#160;dumps(self):&#160;return&#160;{}</code> | Defines dumps(self); its body runs when called. Returns an empty dictionary to the caller and leaves this function. |
| <a id="L138"></a>138 | <code>&#160;&#160;&#160;&#160;def&#160;loads(self,state):&#160;pass</code> | Defines loads(self, state); its body runs when called. Does nothing; supplies a syntactically valid empty body. |
