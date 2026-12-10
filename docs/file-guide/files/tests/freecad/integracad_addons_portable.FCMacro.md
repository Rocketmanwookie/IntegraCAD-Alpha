# tests/freecad/integracad_addons_portable.FCMacro

[Original file](../../../../../tests/freecad/integracad_addons_portable.FCMacro) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Native FreeCAD acceptance macro: addons portable Run inside the documented FreeCAD environment; it may create documents and evidence files.

Source SHA-256: `82d63f0a181b60336e1121df1482924a910f5b44da531f05b38c43ffc6e98a76`. Size: 5,345 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/contract.py](../../freecad/IntegraCADAlpha/contract.py.md) — import on line 14; literal reference on line 14.
- [freecad/IntegraCADAlpha/integrations.py](../../freecad/IntegraCADAlpha/integrations.py.md) — import on line 15; literal reference on line 15.
- [freecad/IntegraCADAlpha/lifecycle.py](../../freecad/IntegraCADAlpha/lifecycle.py.md) — import on line 12; literal reference on line 12.
- [freecad/IntegraCADAlpha/objects.py](../../freecad/IntegraCADAlpha/objects.py.md) — import on line 13; literal reference on line 13.
- [integracad/bundle.py](../../integracad/bundle.py.md) — import on line 77; literal reference on line 77.
- [integracad/project.py](../../integracad/project.py.md) — import on line 11; literal reference on line 11.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCAD`, `FreeCADGui`, `PySide`, `freecad`, `json`, `math`, `pathlib`, `sys`, `tempfile`, `traceback`.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L2"></a>2 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[2]</code> | Assigns Path(__file__).resolve().parents[2] to ROOT. |
| <a id="L3"></a>3 | <code>import&#160;sys,json,traceback,tempfile</code> | Imports sys, json, traceback, tempfile so this scope can use those modules. |
| <a id="L4"></a>4 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L5"></a>5 | <code>sys.path.insert(0,str(ROOT))</code> | Calls sys.path.insert with 0; the text form of ROOT; its implementation determines the effects. |
| <a id="L6"></a>6 | <code>import&#160;freecad</code> | Imports freecad so this scope can use those modules. |
| <a id="L7"></a>7 | <code>freecad.__path__.append(str(ROOT/&#x27;freecad&#x27;))</code> | Calls freecad.__path__.append with the text form of ROOT divided by &#x27;freecad&#x27;; its implementation determines the effects. |
| <a id="L8"></a>8 | <code>import&#160;FreeCAD&#160;as&#160;App,FreeCADGui&#160;as&#160;Gui</code> | Imports FreeCAD as App, FreeCADGui as Gui so this scope can use those modules. |
| <a id="L9"></a>9 | <code>result={}</code> | Assigns an empty dictionary to result. |
| <a id="L10"></a>10 | <code>try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L11"></a>11 | <code>&#160;from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L12"></a>12 | <code>&#160;from&#160;freecad.IntegraCADAlpha.lifecycle&#160;import&#160;attach,transaction,store_for</code> | Imports attach, transaction, store_for from freecad.IntegraCADAlpha.lifecycle. |
| <a id="L13"></a>13 | <code>&#160;from&#160;freecad.IntegraCADAlpha.objects&#160;import&#160;bind,find_object</code> | Imports bind, find_object from freecad.IntegraCADAlpha.objects. |
| <a id="L14"></a>14 | <code>&#160;from&#160;freecad.IntegraCADAlpha.contract&#160;import&#160;create_wire</code> | Imports create_wire from freecad.IntegraCADAlpha.contract. |
| <a id="L15"></a>15 | <code>&#160;from&#160;freecad.IntegraCADAlpha.integrations&#160;import&#160;route_wire,create_fastener,create_bom</code> | Imports route_wire, create_fastener, create_bom from freecad.IntegraCADAlpha.integrations. |
| <a id="L16"></a>16 | <code>&#160;temp=Path(tempfile.mkdtemp(prefix=&#x27;integracad-addons-&#x27;))</code> | Assigns the result of Path(the result of tempfile.mkdtemp(prefix=&#x27;integracad-addons-&#x27;)) to temp. |
| <a id="L17"></a>17 | <code>&#160;doc=App.newDocument(&#x27;AddonAcceptance&#x27;);db=ProjectStore(temp/&#x27;project.sqlite&#x27;);attach(doc,db)</code> | Assigns the result of App.newDocument(&#x27;AddonAcceptance&#x27;) to doc. Assigns the result of ProjectStore(temp divided by &#x27;project.sqlite&#x27;) to db. Calls attach with doc; db; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;with&#160;transaction(doc,&#x27;Create&#160;assembly&#x27;):</code> | Enters the result of transaction(doc, &#x27;Create assembly&#x27;); the context manager handles exit, including exceptions. |
| <a id="L19"></a>19 | <code>&#160;&#160;panel=db.create(&#x27;CI_Panel&#x27;,&#x27;Panel&#x27;,{&#x27;width&#x27;:400,&#x27;height&#x27;:600,&#x27;depth&#x27;:150})</code> | Assigns the result of db.create(&#x27;CI_Panel&#x27;, &#x27;Panel&#x27;, a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;) to panel. |
| <a id="L20"></a>20 | <code>&#160;&#160;a=db.create(&#x27;CI_Terminal&#x27;,&#x27;X1:1&#x27;,{&#x27;position&#x27;:[10,10,10]},panel[&#x27;id&#x27;])</code> | Assigns the result of db.create(&#x27;CI_Terminal&#x27;, &#x27;X1:1&#x27;, a dictionary with keys &#x27;position&#x27;, …) to a. |
| <a id="L21"></a>21 | <code>&#160;&#160;b=db.create(&#x27;CI_Terminal&#x27;,&#x27;X2:1&#x27;,{&#x27;position&#x27;:[100,100,10]},panel[&#x27;id&#x27;])</code> | Assigns the result of db.create(&#x27;CI_Terminal&#x27;, &#x27;X2:1&#x27;, a dictionary with keys &#x27;position&#x27;, …) to b. |
| <a id="L22"></a>22 | <code>&#160;&#160;for&#160;record&#160;in&#160;(panel,a,b):bind(doc,record)</code> | Loops through a tuple containing panel, a, b, assigning each item to record. Calls bind with doc; record; its implementation determines the effects. |
| <a id="L23"></a>23 | <code>&#160;&#160;wire=create_wire(db,a[&#x27;id&#x27;],b[&#x27;id&#x27;],{&#x27;label&#x27;:&#x27;Wire1&#x27;,&#x27;connection_type&#x27;:&#x27;signal&#x27;})</code> | Assigns the result of create_wire(db, a[&#x27;id&#x27;], b[&#x27;id&#x27;], …) to wire. |
| <a id="L24"></a>24 | <code>&#160;&#160;bind(doc,wire)</code> | Calls bind with doc; wire; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L26"></a>26 | <code>&#160;&#160;route=route_wire(doc,db,wire[&#x27;id&#x27;],[[100,10,10]])</code> | Assigns the result of route_wire(doc, db, wire[&#x27;id&#x27;], …) to route. |
| <a id="L27"></a>27 | <code>&#160;&#160;result[&#x27;cables&#x27;]={&#x27;object&#x27;:route.Name,&#x27;proxy&#x27;:type(route.Proxy).__name__,&#x27;points&#x27;:len(route.Points),&#x27;length_m&#x27;:db.get(wire[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;length_m&#x27;],&#x27;shape_edges&#x27;:len(route.Shape.Edges)}</code> | Assigns a dictionary with keys &#x27;object&#x27;, &#x27;proxy&#x27;, &#x27;points&#x27;, &#x27;length_m&#x27;, &#x27;shape_edges&#x27; to result[&#x27;cables&#x27;]. |
| <a id="L28"></a>28 | <code>&#160;&#160;import&#160;math</code> | Imports math so this scope can use those modules. |
| <a id="L29"></a>29 | <code>&#160;&#160;original_length=db.get(wire[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;length_m&#x27;]</code> | Assigns the result of db.get(wire[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;length_m&#x27;] to original_length. |
| <a id="L30"></a>30 | <code>&#160;&#160;route_name=route.Name</code> | Assigns route.Name to route_name. |
| <a id="L31"></a>31 | <code>&#160;&#160;wire_identity=wire[&#x27;id&#x27;]</code> | Assigns wire[&#x27;id&#x27;] to wire_identity. |
| <a id="L32"></a>32 | <code>&#160;&#160;edge_id=next(e[&#x27;id&#x27;]&#160;for&#160;e&#160;in&#160;db.connections()&#160;if&#160;e[&#x27;properties&#x27;].get(&#x27;wire_id&#x27;)==wire_identity)</code> | Assigns the result of next(values built from e[&#x27;id&#x27;], for e in the result of db.connections() when the result of e[&#x27;properties&#x27;].get(&#x27;wire_id&#x27;) equals wire_identity) to edge_id. |
| <a id="L33"></a>33 | <code>&#160;&#160;doc.openTransaction(&#x27;Native&#160;Cables&#160;point&#160;editing&#x27;)</code> | Calls doc.openTransaction with &#x27;Native Cables point editing&#x27;; its implementation determines the effects. |
| <a id="L34"></a>34 | <code>&#160;&#160;route.Points=[App.Vector(10,10,10),App.Vector(100,50,10),App.Vector(100,100,10)]</code> | Assigns a list containing the result of App.Vector(10, 10, 10), the result of App.Vector(100, 50, 10), the result of App.Vector(100, 100, 10) to route.Points. |
| <a id="L35"></a>35 | <code>&#160;&#160;doc.recompute();doc.commitTransaction()</code> | Calls doc.recompute without arguments; its implementation determines the effects. Calls doc.commitTransaction without arguments; its implementation determines the effects. |
| <a id="L36"></a>36 | <code>&#160;&#160;expected=(math.sqrt(90**2+40**2)+50)/1000</code> | Assigns the result of math.sqrt(90 raised to 2 plus 40 raised to 2) plus 50 divided by 1000 to expected. |
| <a id="L37"></a>37 | <code>&#160;&#160;result[&#x27;native_route_points_sync&#x27;]=abs(db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;]-expected)&lt;1e-9</code> | Assigns the result of abs(the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;] minus expected) is less than 1e-09 to result[&#x27;native_route_points_sync&#x27;]. |
| <a id="L38"></a>38 | <code>&#160;&#160;result[&#x27;native_route_edge_sync&#x27;]=abs(next(e&#160;for&#160;e&#160;in&#160;db.connections()&#160;if&#160;e[&#x27;id&#x27;]==edge_id)[&#x27;properties&#x27;][&#x27;length_m&#x27;]-expected)&lt;1e-9</code> | Assigns the result of abs(the result of next(values built from e, for e in the result of db.connections() when e[&#x27;id&#x27;] equals edge_id)[&#x27;properties&#x27;][&#x27;length_m&#x27;] minus expected) is less than 1e-09 to result[&#x27;native_route_edge_sync&#x27;]. |
| <a id="L39"></a>39 | <code>&#160;&#160;result[&#x27;native_route_stable_identity&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;cables_object&#x27;]==route_name</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;cables_object&#x27;] equals route_name to result[&#x27;native_route_stable_identity&#x27;]. |
| <a id="L40"></a>40 | <code>&#160;&#160;doc.undo()</code> | Calls doc.undo without arguments; its implementation determines the effects. |
| <a id="L41"></a>41 | <code>&#160;&#160;result[&#x27;native_route_undo_db&#x27;]=abs(db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;]-original_length)&lt;1e-9</code> | Assigns the result of abs(the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;] minus original_length) is less than 1e-09 to result[&#x27;native_route_undo_db&#x27;]. |
| <a id="L42"></a>42 | <code>&#160;&#160;doc.redo()</code> | Calls doc.redo without arguments; its implementation determines the effects. |
| <a id="L43"></a>43 | <code>&#160;&#160;result[&#x27;native_route_redo_db&#x27;]=abs(db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;]-expected)&lt;1e-9</code> | Assigns the result of abs(the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;length_m&#x27;] minus expected) is less than 1e-09 to result[&#x27;native_route_redo_db&#x27;]. |
| <a id="L44"></a>44 | <code>&#160;&#160;doc.openTransaction(&#x27;Native&#160;Cables&#160;placement&#160;editing&#x27;)</code> | Calls doc.openTransaction with &#x27;Native Cables placement editing&#x27;; its implementation determines the effects. |
| <a id="L45"></a>45 | <code>&#160;&#160;route=doc.getObject(route_name)</code> | Assigns the result of doc.getObject(route_name) to route. |
| <a id="L46"></a>46 | <code>&#160;&#160;route.Placement.Base=App.Vector(25,0,0)</code> | Assigns the result of App.Vector(25, 0, 0) to route.Placement.Base. |
| <a id="L47"></a>47 | <code>&#160;&#160;doc.recompute();doc.commitTransaction()</code> | Calls doc.recompute without arguments; its implementation determines the effects. Calls doc.commitTransaction without arguments; its implementation determines the effects. |
| <a id="L48"></a>48 | <code>&#160;&#160;result[&#x27;native_route_placement_sync&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[35.,10.,10.]</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 35.0, 10.0, 10.0 to result[&#x27;native_route_placement_sync&#x27;]. |
| <a id="L49"></a>49 | <code>&#160;&#160;before_interior=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][1]</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][1] to before_interior. |
| <a id="L50"></a>50 | <code>&#160;&#160;doc.openTransaction(&#x27;Move&#160;mapped&#160;terminal&#x27;)</code> | Calls doc.openTransaction with &#x27;Move mapped terminal&#x27;; its implementation determines the effects. |
| <a id="L51"></a>51 | <code>&#160;&#160;mapped=find_object(doc,a[&#x27;id&#x27;])</code> | Assigns the result of find_object(doc, a[&#x27;id&#x27;]) to mapped. |
| <a id="L52"></a>52 | <code>&#160;&#160;mapped.Placement.Base=App.Vector(60,10,10)</code> | Assigns the result of App.Vector(60, 10, 10) to mapped.Placement.Base. |
| <a id="L53"></a>53 | <code>&#160;&#160;doc.recompute();doc.commitTransaction()</code> | Calls doc.recompute without arguments; its implementation determines the effects. Calls doc.commitTransaction without arguments; its implementation determines the effects. |
| <a id="L54"></a>54 | <code>&#160;&#160;result[&#x27;mapped_terminal_refresh_start&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[60.,10.,10.]</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 60.0, 10.0, 10.0 to result[&#x27;mapped_terminal_refresh_start&#x27;]. |
| <a id="L55"></a>55 | <code>&#160;&#160;result[&#x27;mapped_terminal_preserve_interior&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][1]==before_interior</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][1] equals before_interior to result[&#x27;mapped_terminal_preserve_interior&#x27;]. |
| <a id="L56"></a>56 | <code>&#160;&#160;doc.undo()</code> | Calls doc.undo without arguments; its implementation determines the effects. |
| <a id="L57"></a>57 | <code>&#160;&#160;result[&#x27;mapped_terminal_undo_route&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[35.,10.,10.]</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 35.0, 10.0, 10.0 to result[&#x27;mapped_terminal_undo_route&#x27;]. |
| <a id="L58"></a>58 | <code>&#160;&#160;doc.redo()</code> | Calls doc.redo without arguments; its implementation determines the effects. |
| <a id="L59"></a>59 | <code>&#160;&#160;result[&#x27;mapped_terminal_redo_route&#x27;]=db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[60.,10.,10.]</code> | Assigns the result of db.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 60.0, 10.0, 10.0 to result[&#x27;mapped_terminal_redo_route&#x27;]. |
| <a id="L60"></a>60 | <code></code> | Blank separator; no executable instruction. |
| <a id="L61"></a>61 | <code></code> | Blank separator; no executable instruction. |
| <a id="L62"></a>62 | <code>&#160;except&#160;Exception:result[&#x27;cables_error&#x27;]=traceback.format_exc()</code> | Handles Exception raised by the protected block. Assigns the result of traceback.format_exc() to result[&#x27;cables_error&#x27;]. |
| <a id="L63"></a>63 | <code>&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L64"></a>64 | <code>&#160;&#160;screw=create_fastener(doc,db,panel[&#x27;id&#x27;])</code> | Assigns the result of create_fastener(doc, db, panel[&#x27;id&#x27;]) to screw. |
| <a id="L65"></a>65 | <code>&#160;&#160;result[&#x27;fasteners&#x27;]={&#x27;object&#x27;:screw.Name,&#x27;proxy&#x27;:type(screw.Proxy).__name__,&#x27;volume&#x27;:screw.Shape.Volume,&#x27;identity&#x27;:screw.IntegraID,&#x27;parent&#x27;:db.get(screw.IntegraID)[&#x27;parent_id&#x27;]}</code> | Assigns a dictionary with keys &#x27;object&#x27;, &#x27;proxy&#x27;, &#x27;volume&#x27;, &#x27;identity&#x27;, &#x27;parent&#x27; to result[&#x27;fasteners&#x27;]. |
| <a id="L66"></a>66 | <code>&#160;except&#160;Exception:result[&#x27;fasteners_error&#x27;]=traceback.format_exc()</code> | Handles Exception raised by the protected block. Assigns the result of traceback.format_exc() to result[&#x27;fasteners_error&#x27;]. |
| <a id="L67"></a>67 | <code>&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L68"></a>68 | <code>&#160;&#160;sheet=create_bom(doc,db)</code> | Assigns the result of create_bom(doc, db) to sheet. |
| <a id="L69"></a>69 | <code>&#160;&#160;result[&#x27;bom&#x27;]={&#x27;object&#x27;:sheet.Name,&#x27;label&#x27;:sheet.Label,&#x27;columns&#x27;:[sheet.getContents(c+&#x27;1&#x27;)&#160;for&#160;c&#160;in&#160;&#x27;ABCDEFGHI&#x27;],&#x27;row2&#x27;:[sheet.getContents(c+&#x27;2&#x27;)&#160;for&#160;c&#160;in&#160;&#x27;ABCDEFGHI&#x27;]}</code> | Assigns a dictionary with keys &#x27;object&#x27;, &#x27;label&#x27;, &#x27;columns&#x27;, &#x27;row2&#x27; to result[&#x27;bom&#x27;]. |
| <a id="L70"></a>70 | <code>&#160;except&#160;Exception:result[&#x27;bom_error&#x27;]=traceback.format_exc()</code> | Handles Exception raised by the protected block. Assigns the result of traceback.format_exc() to result[&#x27;bom_error&#x27;]. |
| <a id="L71"></a>71 | <code>&#160;doc.saveAs(str(temp/&#x27;addon-acceptance.FCStd&#x27;));result[&#x27;saved&#x27;]=str(temp/&#x27;addon-acceptance.FCStd&#x27;)</code> | Calls doc.saveAs with the text form of temp divided by &#x27;addon-acceptance.FCStd&#x27;; its implementation determines the effects. Assigns the text form of temp divided by &#x27;addon-acceptance.FCStd&#x27; to result[&#x27;saved&#x27;]. |
| <a id="L72"></a>72 | <code>&#160;App.closeDocument(doc.Name)</code> | Calls App.closeDocument with doc.Name; its implementation determines the effects. |
| <a id="L73"></a>73 | <code>&#160;doc=App.openDocument(str(temp/&#x27;addon-acceptance.FCStd&#x27;))</code> | Assigns the result of App.openDocument(the text form of temp divided by &#x27;addon-acceptance.FCStd&#x27;) to doc. |
| <a id="L74"></a>74 | <code>&#160;restored=store_for(doc)</code> | Assigns the result of store_for(doc) to restored. |
| <a id="L75"></a>75 | <code>&#160;result[&#x27;native_route_reopen&#x27;]=restored.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[60.,10.,10.]</code> | Assigns the result of restored.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 60.0, 10.0, 10.0 to result[&#x27;native_route_reopen&#x27;]. |
| <a id="L76"></a>76 | <code>&#160;result[&#x27;native_route_reopen_edge_identity&#x27;]=next(e&#160;for&#160;e&#160;in&#160;restored.connections()&#160;if&#160;e[&#x27;properties&#x27;].get(&#x27;wire_id&#x27;)==wire_identity)[&#x27;id&#x27;]==edge_id</code> | Assigns the result of next(values built from e, for e in the result of restored.connections() when the result of e[&#x27;properties&#x27;].get(&#x27;wire_id&#x27;) equals wire_identity)[&#x27;id&#x27;] equals edge_id to result[&#x27;native_route_reopen_edge_identity&#x27;]. |
| <a id="L77"></a>77 | <code>&#160;from&#160;integracad.bundle&#160;import&#160;export_bundle,import_bundle</code> | Imports export_bundle, import_bundle from integracad.bundle. |
| <a id="L78"></a>78 | <code>&#160;export_bundle(restored,temp/&#x27;project-bundle.zip&#x27;,files=[&#x27;addon-acceptance.FCStd&#x27;])</code> | Calls export_bundle with restored; temp divided by &#x27;project-bundle.zip&#x27;; files=a list containing &#x27;addon-acceptance.FCStd&#x27;; its implementation determines the effects. |
| <a id="L79"></a>79 | <code>&#160;imported_db=import_bundle(temp/&#x27;project-bundle.zip&#x27;,temp/&#x27;relocated&#x27;)</code> | Assigns the result of import_bundle(temp divided by &#x27;project-bundle.zip&#x27;, temp divided by &#x27;relocated&#x27;) to imported_db. |
| <a id="L80"></a>80 | <code>&#160;App.closeDocument(doc.Name)</code> | Calls App.closeDocument with doc.Name; its implementation determines the effects. |
| <a id="L81"></a>81 | <code>&#160;doc=App.openDocument(str(temp/&#x27;relocated/addon-acceptance.FCStd&#x27;))</code> | Assigns the result of App.openDocument(the text form of temp divided by &#x27;relocated/addon-acceptance.FCStd&#x27;) to doc. |
| <a id="L82"></a>82 | <code>&#160;relocated=store_for(doc)</code> | Assigns the result of store_for(doc) to relocated. |
| <a id="L83"></a>83 | <code>&#160;result[&#x27;bundle_actual_cad_reopens&#x27;]=relocated.path==imported_db.resolve()</code> | Assigns relocated.path equals the result of imported_db.resolve() to result[&#x27;bundle_actual_cad_reopens&#x27;]. |
| <a id="L84"></a>84 | <code>&#160;result[&#x27;bundle_actual_route_preserved&#x27;]=relocated.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0]==[60.,10.,10.]</code> | Assigns the result of relocated.get(wire_identity)[&#x27;properties&#x27;][&#x27;route_points_mm&#x27;][0] equals a list containing 60.0, 10.0, 10.0 to result[&#x27;bundle_actual_route_preserved&#x27;]. |
| <a id="L85"></a>85 | <code></code> | Blank separator; no executable instruction. |
| <a id="L86"></a>86 | <code>&#160;App.closeDocument(doc.Name)</code> | Calls App.closeDocument with doc.Name; its implementation determines the effects. |
| <a id="L87"></a>87 | <code>except&#160;Exception:result[&#x27;error&#x27;]=traceback.format_exc()</code> | Handles Exception raised by the protected block. Assigns the result of traceback.format_exc() to result[&#x27;error&#x27;]. |
| <a id="L88"></a>88 | <code>Path(&#x27;/tmp/integracad_addons_portable.json&#x27;).write_text(json.dumps(result,indent=2))</code> | Calls Path(&#x27;/tmp/integracad_addons_portable.json&#x27;).write_text with the result of json.dumps(result, indent=2); its implementation determines the effects. |
| <a id="L89"></a>89 | <code>from&#160;PySide&#160;import&#160;QtCore</code> | Imports QtCore from PySide. |
| <a id="L90"></a>90 | <code>QtCore.QTimer.singleShot(100,Gui.getMainWindow().close)</code> | Calls QtCore.QTimer.singleShot with 100; Gui.getMainWindow().close; its implementation determines the effects. |
