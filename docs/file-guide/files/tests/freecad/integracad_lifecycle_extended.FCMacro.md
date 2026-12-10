# tests/freecad/integracad_lifecycle_extended.FCMacro

[Original file](../../../../../tests/freecad/integracad_lifecycle_extended.FCMacro) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Native FreeCAD acceptance macro: lifecycle extended Run inside the documented FreeCAD environment; it may create documents and evidence files.

Source SHA-256: `af1e9b6116a18ed35a16febaaecee9698fea9928ba7aa313e5f1e3364b51d74e`. Size: 3,863 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/lifecycle.py](../../freecad/IntegraCADAlpha/lifecycle.py.md) — import on line 13; literal reference on line 13.
- [freecad/IntegraCADAlpha/objects.py](../../freecad/IntegraCADAlpha/objects.py.md) — import on line 12; literal reference on line 12.
- [integracad/project.py](../../integracad/project.py.md) — import on line 11; literal reference on line 11.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCAD`, `FreeCADGui`, `PySide`, `freecad`, `json`, `pathlib`, `sys`, `tempfile`, `traceback`.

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
| <a id="L8"></a>8 | <code>import&#160;FreeCAD&#160;as&#160;App,&#160;FreeCADGui&#160;as&#160;Gui</code> | Imports FreeCAD as App, FreeCADGui as Gui so this scope can use those modules. |
| <a id="L9"></a>9 | <code>result={}</code> | Assigns an empty dictionary to result. |
| <a id="L10"></a>10 | <code>try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L11"></a>11 | <code>&#160;from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L12"></a>12 | <code>&#160;from&#160;freecad.IntegraCADAlpha.objects&#160;import&#160;bind,find_object</code> | Imports bind, find_object from freecad.IntegraCADAlpha.objects. |
| <a id="L13"></a>13 | <code>&#160;from&#160;freecad.IntegraCADAlpha.lifecycle&#160;import&#160;attach,transaction,store_for,synchronize</code> | Imports attach, transaction, store_for, synchronize from freecad.IntegraCADAlpha.lifecycle. |
| <a id="L14"></a>14 | <code>&#160;temp=Path(tempfile.mkdtemp(prefix=&#x27;integracad-test-&#x27;))</code> | Assigns the result of Path(the result of tempfile.mkdtemp(prefix=&#x27;integracad-test-&#x27;)) to temp. |
| <a id="L15"></a>15 | <code>&#160;doc=App.newDocument(&#x27;Lifecycle&#x27;)</code> | Assigns the result of App.newDocument(&#x27;Lifecycle&#x27;) to doc. |
| <a id="L16"></a>16 | <code>&#160;db=ProjectStore(temp/&#x27;project.sqlite&#x27;)</code> | Assigns the result of ProjectStore(temp divided by &#x27;project.sqlite&#x27;) to db. |
| <a id="L17"></a>17 | <code>&#160;attach(doc,db)</code> | Calls attach with doc; db; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;with&#160;transaction(doc,&#x27;Build&#160;panel&#x27;):</code> | Enters the result of transaction(doc, &#x27;Build panel&#x27;); the context manager handles exit, including exceptions. |
| <a id="L19"></a>19 | <code>&#160;&#160;p=db.create(&#x27;CI_Panel&#x27;,&#x27;Panel&#x27;,{&#x27;width&#x27;:800,&#x27;height&#x27;:1200,&#x27;depth&#x27;:300})</code> | Assigns the result of db.create(&#x27;CI_Panel&#x27;, &#x27;Panel&#x27;, a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;) to p. |
| <a id="L20"></a>20 | <code>&#160;&#160;r=db.create(&#x27;CI_DINRail&#x27;,&#x27;Rail&#x27;,{&#x27;width&#x27;:500,&#x27;height&#x27;:35,&#x27;depth&#x27;:7.5,&#x27;position&#x27;:[20,30,0]},p[&#x27;id&#x27;])</code> | Assigns the result of db.create(&#x27;CI_DINRail&#x27;, &#x27;Rail&#x27;, a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;, &#x27;position&#x27;, …) to r. |
| <a id="L21"></a>21 | <code>&#160;&#160;d=db.create(&#x27;CI_Device&#x27;,&#x27;PLC&#x27;,{&#x27;mounting&#x27;:&#x27;DIN&#x27;,&#x27;width&#x27;:100,&#x27;height&#x27;:100,&#x27;depth&#x27;:75,&#x27;position&#x27;:[10,0,0]},r[&#x27;id&#x27;])</code> | Assigns the result of db.create(&#x27;CI_Device&#x27;, &#x27;PLC&#x27;, a dictionary with keys &#x27;mounting&#x27;, &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;, &#x27;position&#x27;, …) to d. |
| <a id="L22"></a>22 | <code>&#160;&#160;for&#160;item&#160;in&#160;(p,r,d):bind(doc,item)</code> | Loops through a tuple containing p, r, d, assigning each item to item. Calls bind with doc; item; its implementation determines the effects. |
| <a id="L23"></a>23 | <code>&#160;&#160;signal=db.create(&#x27;CI_Signal&#x27;,&#x27;Unbound&#160;signal&#x27;,{&#x27;signal_type&#x27;:&#x27;DI&#x27;})</code> | Assigns the result of db.create(&#x27;CI_Signal&#x27;, &#x27;Unbound signal&#x27;, a dictionary with keys &#x27;signal_type&#x27;) to signal. |
| <a id="L24"></a>24 | <code>&#160;&#160;db.connect(signal[&#x27;id&#x27;],d[&#x27;id&#x27;],{})</code> | Calls db.connect with signal[&#x27;id&#x27;]; d[&#x27;id&#x27;]; an empty dictionary; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;obj=find_object(doc,d[&#x27;id&#x27;]);&#160;rail=find_object(doc,r[&#x27;id&#x27;])</code> | Assigns the result of find_object(doc, d[&#x27;id&#x27;]) to obj. Assigns the result of find_object(doc, r[&#x27;id&#x27;]) to rail. |
| <a id="L26"></a>26 | <code>&#160;with&#160;transaction(doc,&#x27;Move&#160;rail&#x27;):</code> | Enters the result of transaction(doc, &#x27;Move rail&#x27;); the context manager handles exit, including exceptions. |
| <a id="L27"></a>27 | <code>&#160;&#160;db.update(r[&#x27;id&#x27;],{&#x27;position&#x27;:[120,30,0]})</code> | Calls db.update with r[&#x27;id&#x27;]; a dictionary with keys &#x27;position&#x27;; its implementation determines the effects. |
| <a id="L28"></a>28 | <code>&#160;&#160;bind(doc,db.get(r[&#x27;id&#x27;]))</code> | Calls bind with doc; the result of db.get(r[&#x27;id&#x27;]); its implementation determines the effects. |
| <a id="L29"></a>29 | <code>&#160;result[&#x27;moved&#x27;]=abs(obj.getGlobalPlacement().Base.x-130)&lt;1e-6</code> | Assigns the result of abs(obj.getGlobalPlacement().Base.x minus 130) is less than 1e-06 to result[&#x27;moved&#x27;]. |
| <a id="L30"></a>30 | <code>&#160;doc.undo()</code> | Calls doc.undo without arguments; its implementation determines the effects. |
| <a id="L31"></a>31 | <code>&#160;result[&#x27;undo_db&#x27;]=db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;]==[20,30,0]</code> | Assigns the result of db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;] equals a list containing 20, 30, 0 to result[&#x27;undo_db&#x27;]. |
| <a id="L32"></a>32 | <code>&#160;result[&#x27;undo_cad&#x27;]=abs(obj.getGlobalPlacement().Base.x-30)&lt;1e-6</code> | Assigns the result of abs(obj.getGlobalPlacement().Base.x minus 30) is less than 1e-06 to result[&#x27;undo_cad&#x27;]. |
| <a id="L33"></a>33 | <code>&#160;doc.redo()</code> | Calls doc.redo without arguments; its implementation determines the effects. |
| <a id="L34"></a>34 | <code>&#160;result[&#x27;redo_db&#x27;]=db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;]==[120,30,0]</code> | Assigns the result of db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;] equals a list containing 120, 30, 0 to result[&#x27;redo_db&#x27;]. |
| <a id="L35"></a>35 | <code>&#160;other=App.newDocument(&#x27;OtherProject&#x27;)</code> | Assigns the result of App.newDocument(&#x27;OtherProject&#x27;) to other. |
| <a id="L36"></a>36 | <code>&#160;db2=ProjectStore(temp/&#x27;other.sqlite&#x27;);attach(other,db2)</code> | Assigns the result of ProjectStore(temp divided by &#x27;other.sqlite&#x27;) to db2. Calls attach with other; db2; its implementation determines the effects. |
| <a id="L37"></a>37 | <code>&#160;result[&#x27;two_documents&#x27;]=store_for(doc).path!=store_for(other).path</code> | Assigns store_for(doc).path does not equal store_for(other).path to result[&#x27;two_documents&#x27;]. |
| <a id="L38"></a>38 | <code>&#160;App.setActiveDocument(doc.Name)</code> | Calls App.setActiveDocument with doc.Name; its implementation determines the effects. |
| <a id="L39"></a>39 | <code>&#160;doc.openTransaction(&#x27;Native&#160;rail&#160;movement&#x27;)</code> | Calls doc.openTransaction with &#x27;Native rail movement&#x27;; its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;rail.Placement.Base.x=150</code> | Assigns 150 to rail.Placement.Base.x. |
| <a id="L41"></a>41 | <code>&#160;doc.commitTransaction()</code> | Calls doc.commitTransaction without arguments; its implementation determines the effects. |
| <a id="L42"></a>42 | <code>&#160;result[&#x27;native_move_db&#x27;]=db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;][0]==150</code> | Assigns the result of db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;][0] equals 150 to result[&#x27;native_move_db&#x27;]. |
| <a id="L43"></a>43 | <code>&#160;doc.undo()</code> | Calls doc.undo without arguments; its implementation determines the effects. |
| <a id="L44"></a>44 | <code>&#160;result[&#x27;native_undo_db&#x27;]=db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;][0]==120</code> | Assigns the result of db.get(r[&#x27;id&#x27;])[&#x27;properties&#x27;][&#x27;position&#x27;][0] equals 120 to result[&#x27;native_undo_db&#x27;]. |
| <a id="L45"></a>45 | <code>&#160;result[&#x27;native_undo_cad&#x27;]=abs(rail.Placement.Base.x-120)&lt;1e-6</code> | Assigns the result of abs(rail.Placement.Base.x minus 120) is less than 1e-06 to result[&#x27;native_undo_cad&#x27;]. |
| <a id="L46"></a>46 | <code>&#160;result[&#x27;unbound_survives_native_edits&#x27;]=db.get(signal[&#x27;id&#x27;])[&#x27;label&#x27;]==&#x27;Unbound&#160;signal&#x27;&#160;and&#160;len(db.connections())==1</code> | Assigns (the result of db.get(signal[&#x27;id&#x27;])[&#x27;label&#x27;] equals &#x27;Unbound signal&#x27;) and (the number of items in the result of db.connections() equals 1) to result[&#x27;unbound_survives_native_edits&#x27;]. |
| <a id="L47"></a>47 | <code>&#160;before_names={o.Name&#160;for&#160;o&#160;in&#160;doc.Objects}</code> | Assigns values built from o.Name, for o in doc.Objects to before_names. |
| <a id="L48"></a>48 | <code>&#160;before_snapshot=db.snapshot()</code> | Assigns the result of db.snapshot() to before_snapshot. |
| <a id="L49"></a>49 | <code>&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L50"></a>50 | <code>&#160;&#160;with&#160;transaction(doc,&#x27;Abort&#160;malformed&#160;envelope&#x27;):</code> | Enters the result of transaction(doc, &#x27;Abort malformed envelope&#x27;); the context manager handles exit, including exceptions. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;bad=db.create(&#x27;CI_Device&#x27;,&#x27;Invalid&#x27;,{&#x27;width&#x27;:-1,&#x27;height&#x27;:30,&#x27;depth&#x27;:40})</code> | Assigns the result of db.create(&#x27;CI_Device&#x27;, &#x27;Invalid&#x27;, a dictionary with keys &#x27;width&#x27;, &#x27;height&#x27;, &#x27;depth&#x27;) to bad. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;bind(doc,bad)</code> | Calls bind with doc; bad; its implementation determines the effects. |
| <a id="L53"></a>53 | <code>&#160;except&#160;ValueError:pass</code> | Handles ValueError raised by the protected block. Does nothing; supplies a syntactically valid empty body. |
| <a id="L54"></a>54 | <code>&#160;result[&#x27;rollback_db&#x27;]=db.snapshot()==before_snapshot</code> | Assigns the result of db.snapshot() equals before_snapshot to result[&#x27;rollback_db&#x27;]. |
| <a id="L55"></a>55 | <code>&#160;result[&#x27;rollback_cad&#x27;]={o.Name&#160;for&#160;o&#160;in&#160;doc.Objects}==before_names</code> | Assigns values built from o.Name, for o in doc.Objects equals before_names to result[&#x27;rollback_cad&#x27;]. |
| <a id="L56"></a>56 | <code>&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L57"></a>57 | <code>&#160;&#160;bind(other,db2.create(&#x27;CI_Device&#x27;,&#x27;Foreign&#x27;,{}),obj=rail)</code> | Calls bind with other; the result of db2.create(&#x27;CI_Device&#x27;, &#x27;Foreign&#x27;, an empty dictionary); obj=rail; its implementation determines the effects. |
| <a id="L58"></a>58 | <code>&#160;&#160;result[&#x27;cross_document_rejected&#x27;]=False</code> | Assigns False to result[&#x27;cross_document_rejected&#x27;]. |
| <a id="L59"></a>59 | <code>&#160;except&#160;ValueError:result[&#x27;cross_document_rejected&#x27;]=True</code> | Handles ValueError raised by the protected block. Assigns True to result[&#x27;cross_document_rejected&#x27;]. |
| <a id="L60"></a>60 | <code>&#160;doc.openTransaction(&#x27;Native&#160;rail&#160;deletion&#x27;)</code> | Calls doc.openTransaction with &#x27;Native rail deletion&#x27;; its implementation determines the effects. |
| <a id="L61"></a>61 | <code>&#160;doc.removeObject(rail.Name)</code> | Calls doc.removeObject with rail.Name; its implementation determines the effects. |
| <a id="L62"></a>62 | <code>&#160;doc.commitTransaction()</code> | Calls doc.commitTransaction without arguments; its implementation determines the effects. |
| <a id="L63"></a>63 | <code>&#160;result[&#x27;delete_descendants_cad&#x27;]=find_object(doc,d[&#x27;id&#x27;])&#160;is&#160;None</code> | Assigns the result of find_object(doc, d[&#x27;id&#x27;]) is the same object as None (no supplied value) to result[&#x27;delete_descendants_cad&#x27;]. |
| <a id="L64"></a>64 | <code>&#160;result[&#x27;delete_descendants_db&#x27;]=all(x[&#x27;id&#x27;]&#160;not&#160;in&#160;{r[&#x27;id&#x27;],d[&#x27;id&#x27;]}&#160;for&#160;x&#160;in&#160;db.list())</code> | Assigns whether every supplied item is true in values built from x[&#x27;id&#x27;] is not in a set containing r[&#x27;id&#x27;], d[&#x27;id&#x27;], for x in the result of db.list() to result[&#x27;delete_descendants_db&#x27;]. |
| <a id="L65"></a>65 | <code>&#160;result[&#x27;delete_keeps_domain_signal&#x27;]=db.get(signal[&#x27;id&#x27;])[&#x27;label&#x27;]==&#x27;Unbound&#160;signal&#x27;</code> | Assigns the result of db.get(signal[&#x27;id&#x27;])[&#x27;label&#x27;] equals &#x27;Unbound signal&#x27; to result[&#x27;delete_keeps_domain_signal&#x27;]. |
| <a id="L66"></a>66 | <code>&#160;result[&#x27;delete_removes_links&#x27;]=len(db.connections())==0</code> | Assigns the number of items in the result of db.connections() equals 0 to result[&#x27;delete_removes_links&#x27;]. |
| <a id="L67"></a>67 | <code>&#160;doc.undo()</code> | Calls doc.undo without arguments; its implementation determines the effects. |
| <a id="L68"></a>68 | <code>&#160;result[&#x27;delete_undo_db&#x27;]=db.get(d[&#x27;id&#x27;])[&#x27;parent_id&#x27;]==r[&#x27;id&#x27;]&#160;and&#160;len(db.connections())==1</code> | Assigns (the result of db.get(d[&#x27;id&#x27;])[&#x27;parent_id&#x27;] equals r[&#x27;id&#x27;]) and (the number of items in the result of db.connections() equals 1) to result[&#x27;delete_undo_db&#x27;]. |
| <a id="L69"></a>69 | <code>&#160;result[&#x27;delete_undo_cad&#x27;]=find_object(doc,d[&#x27;id&#x27;])&#160;is&#160;not&#160;None</code> | Assigns the result of find_object(doc, d[&#x27;id&#x27;]) is not the same object as None (no supplied value) to result[&#x27;delete_undo_cad&#x27;]. |
| <a id="L70"></a>70 | <code>&#160;rail=find_object(doc,r[&#x27;id&#x27;])</code> | Assigns the result of find_object(doc, r[&#x27;id&#x27;]) to rail. |
| <a id="L71"></a>71 | <code>&#160;doc.recompute()</code> | Calls doc.recompute without arguments; its implementation determines the effects. |
| <a id="L72"></a>72 | <code>&#160;doc.saveAs(str(temp/&#x27;project.FCStd&#x27;))</code> | Calls doc.saveAs with the text form of temp divided by &#x27;project.FCStd&#x27;; its implementation determines the effects. |
| <a id="L73"></a>73 | <code>&#160;App.closeDocument(doc.Name)</code> | Calls App.closeDocument with doc.Name; its implementation determines the effects. |
| <a id="L74"></a>74 | <code>&#160;doc=App.openDocument(str(temp/&#x27;project.FCStd&#x27;))</code> | Assigns the result of App.openDocument(the text form of temp divided by &#x27;project.FCStd&#x27;) to doc. |
| <a id="L75"></a>75 | <code>&#160;result[&#x27;reopen_database&#x27;]=store_for(doc).get(d[&#x27;id&#x27;])[&#x27;parent_id&#x27;]==r[&#x27;id&#x27;]</code> | Assigns the result of store_for(doc).get(d[&#x27;id&#x27;])[&#x27;parent_id&#x27;] equals r[&#x27;id&#x27;] to result[&#x27;reopen_database&#x27;]. |
| <a id="L76"></a>76 | <code>&#160;App.closeDocument(doc.Name);App.closeDocument(other.Name)</code> | Calls App.closeDocument with doc.Name; its implementation determines the effects. Calls App.closeDocument with other.Name; its implementation determines the effects. |
| <a id="L77"></a>77 | <code>&#160;result[&#x27;ok&#x27;]=all(result.values())</code> | Assigns whether every supplied item is true in the result of result.values() to result[&#x27;ok&#x27;]. |
| <a id="L78"></a>78 | <code>except&#160;Exception:result[&#x27;error&#x27;]=traceback.format_exc()</code> | Handles Exception raised by the protected block. Assigns the result of traceback.format_exc() to result[&#x27;error&#x27;]. |
| <a id="L79"></a>79 | <code>Path(&#x27;/tmp/integracad_lifecycle_extended.json&#x27;).write_text(json.dumps(result,indent=2))</code> | Calls Path(&#x27;/tmp/integracad_lifecycle_extended.json&#x27;).write_text with the result of json.dumps(result, indent=2); its implementation determines the effects. |
| <a id="L80"></a>80 | <code>from&#160;PySide&#160;import&#160;QtCore</code> | Imports QtCore from PySide. |
| <a id="L81"></a>81 | <code>QtCore.QTimer.singleShot(100,Gui.getMainWindow().close)</code> | Calls QtCore.QTimer.singleShot with 100; Gui.getMainWindow().close; its implementation determines the effects. |
