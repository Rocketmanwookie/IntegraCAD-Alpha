# tests/freecad/integracad_icons.FCMacro

[Original file](../../../../../tests/freecad/integracad_icons.FCMacro) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Native FreeCAD acceptance macro: icons Run inside the documented FreeCAD environment; it may create documents and evidence files.

Source SHA-256: `bc7332b27344078d3ced57e4b45e9bc45c18706566f295a5f3590f2fc961121c`. Size: 2,427 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](../../freecad/IntegraCADAlpha/commands.py.md) — import on line 15; literal reference on line 15.
- [freecad/IntegraCADAlpha/init_gui.py](../../freecad/IntegraCADAlpha/init_gui.py.md) — literal reference on line 12.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCAD`, `FreeCADGui`, `PySide`, `freecad`, `importlib`, `json`, `pathlib`, `sys`, `traceback`.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L2"></a>2 | <code>import&#160;sys,&#160;json,&#160;traceback,&#160;importlib</code> | Imports sys, json, traceback, importlib so this scope can use those modules. |
| <a id="L3"></a>3 | <code>ROOT&#160;=&#160;Path(__file__).resolve().parents[2]</code> | Assigns Path(__file__).resolve().parents[2] to ROOT. |
| <a id="L4"></a>4 | <code>sys.path.insert(0,&#160;str(ROOT))</code> | Calls sys.path.insert with 0; the text form of ROOT; its implementation determines the effects. |
| <a id="L5"></a>5 | <code>import&#160;freecad</code> | Imports freecad so this scope can use those modules. |
| <a id="L6"></a>6 | <code>if&#160;str(ROOT&#160;/&#160;&#x27;freecad&#x27;)&#160;not&#160;in&#160;freecad.__path__:</code> | Checks whether the text form of ROOT divided by &#x27;freecad&#x27; is not in freecad.__path__; runs this branch only when true. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;freecad.__path__.append(str(ROOT&#160;/&#160;&#x27;freecad&#x27;))</code> | Calls freecad.__path__.append with the text form of ROOT divided by &#x27;freecad&#x27;; its implementation determines the effects. |
| <a id="L8"></a>8 | <code>import&#160;FreeCAD&#160;as&#160;App,&#160;FreeCADGui&#160;as&#160;Gui</code> | Imports FreeCAD as App, FreeCADGui as Gui so this scope can use those modules. |
| <a id="L9"></a>9 | <code>from&#160;PySide&#160;import&#160;QtCore,&#160;QtGui,&#160;QtWidgets</code> | Imports QtCore, QtGui, QtWidgets from PySide. |
| <a id="L10"></a>10 | <code>result&#160;=&#160;{}</code> | Assigns an empty dictionary to result. |
| <a id="L11"></a>11 | <code>try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;importlib.import_module(&#x27;freecad.IntegraCADAlpha.init_gui&#x27;)</code> | Calls importlib.import_module with &#x27;freecad.IntegraCADAlpha.init_gui&#x27;; its implementation determines the effects. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;importlib.reload(sys.modules[&#x27;freecad.IntegraCADAlpha.init_gui&#x27;])</code> | Calls importlib.reload with sys.modules[&#x27;freecad.IntegraCADAlpha.init_gui&#x27;]; its implementation determines the effects. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;Gui.activateWorkbench(&#x27;IntegraCADWorkbench&#x27;)</code> | Calls Gui.activateWorkbench with &#x27;IntegraCADWorkbench&#x27;; its implementation determines the effects. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;from&#160;freecad.IntegraCADAlpha.commands&#160;import&#160;WORKFLOW,&#160;SUPPORT,&#160;Command</code> | Imports WORKFLOW, SUPPORT, Command from freecad.IntegraCADAlpha.commands. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;ids&#160;=&#160;WORKFLOW&#160;+&#160;SUPPORT</code> | Assigns WORKFLOW plus SUPPORT to ids. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;paths&#160;=&#160;[]</code> | Assigns an empty list to paths. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;valid&#160;=&#160;[]</code> | Assigns an empty list to valid. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;for&#160;identifier&#160;in&#160;ids:</code> | Loops through ids, assigning each item to identifier. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;resource&#160;=&#160;Command(identifier,&#160;lambda:&#160;None,&#160;identifier).GetResources()</code> | Assigns the result of Command(identifier, lambda: None, identifier).GetResources() to resource. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path&#160;=&#160;resource[&#x27;Pixmap&#x27;]</code> | Assigns resource[&#x27;Pixmap&#x27;] to path. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;paths.append(path)</code> | Calls paths.append with path; its implementation determines the effects. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;valid.append(all(not&#160;QtGui.QIcon(path).pixmap(size,&#160;size).isNull()&#160;for&#160;size&#160;in&#160;(16,&#160;24,&#160;32,&#160;48)))</code> | Calls valid.append with whether every supplied item is true in values built from not (the result of QtGui.QIcon(path).pixmap(size, size).isNull()), for size in a tuple containing 16, 24, 32, 48; its implementation determines the effects. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;mw&#160;=&#160;Gui.getMainWindow()</code> | Assigns the result of Gui.getMainWindow() to mw. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;tb_actions&#160;=&#160;{}</code> | Assigns an empty dictionary to tb_actions. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;for&#160;tb&#160;in&#160;mw.findChildren(QtWidgets.QToolBar):</code> | Loops through the result of mw.findChildren(QtWidgets.QToolBar), assigning each item to tb. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;title&#160;=&#160;tb.windowTitle()&#160;or&#160;tb.objectName()</code> | Assigns (the result of tb.windowTitle()) or (the result of tb.objectName()) to title. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;title&#160;in&#160;(&#x27;IntegraCAD&#160;Workflow&#x27;,&#160;&#x27;IntegraCAD&#160;Designer&#x27;):</code> | Checks whether title is in a tuple containing &#x27;IntegraCAD Workflow&#x27;, &#x27;IntegraCAD Designer&#x27;; runs this branch only when true. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;tb_actions[title]&#160;=&#160;[a.objectName()&#160;for&#160;a&#160;in&#160;tb.actions()&#160;if&#160;not&#160;a.isSeparator()]</code> | Assigns values built from the result of a.objectName(), for a in the result of tb.actions() when not (the result of a.isSeparator()) to tb_actions[title]. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;result[&#x27;count&#x27;]&#160;=&#160;len(ids)</code> | Assigns the number of items in ids to result[&#x27;count&#x27;]. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;result[&#x27;workflow_count&#x27;]&#160;=&#160;len(WORKFLOW)</code> | Assigns the number of items in WORKFLOW to result[&#x27;workflow_count&#x27;]. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;result[&#x27;support_count&#x27;]&#160;=&#160;len(SUPPORT)</code> | Assigns the number of items in SUPPORT to result[&#x27;support_count&#x27;]. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;result[&#x27;unique_icon_paths&#x27;]&#160;=&#160;len(set(paths))</code> | Assigns the number of items in a set of unique values from paths to result[&#x27;unique_icon_paths&#x27;]. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;result[&#x27;all_native_qicons_render&#x27;]&#160;=&#160;all(valid)</code> | Assigns whether every supplied item is true in valid to result[&#x27;all_native_qicons_render&#x27;]. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;result[&#x27;registration_idempotent&#x27;]&#160;=&#160;&#x27;IntegraCADWorkbench&#x27;&#160;in&#160;Gui.listWorkbenches()</code> | Assigns &#x27;IntegraCADWorkbench&#x27; is in the result of Gui.listWorkbenches() to result[&#x27;registration_idempotent&#x27;]. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;result[&#x27;toolbars_native&#x27;]&#160;=&#160;Gui.activeWorkbench().name()&#160;==&#160;&#x27;IntegraCADWorkbench&#x27;</code> | Assigns the result of Gui.activeWorkbench().name() equals &#x27;IntegraCADWorkbench&#x27; to result[&#x27;toolbars_native&#x27;]. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;result[&#x27;runtime_workflow_order&#x27;]&#160;=&#160;tb_actions.get(&#x27;IntegraCAD&#160;Workflow&#x27;,&#160;[])</code> | Assigns the result of tb_actions.get(&#x27;IntegraCAD Workflow&#x27;, an empty list) to result[&#x27;runtime_workflow_order&#x27;]. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;result[&#x27;runtime_designer_order&#x27;]&#160;=&#160;tb_actions.get(&#x27;IntegraCAD&#160;Designer&#x27;,&#160;[])</code> | Assigns the result of tb_actions.get(&#x27;IntegraCAD Designer&#x27;, an empty list) to result[&#x27;runtime_designer_order&#x27;]. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;result[&#x27;workflow_order_matches&#x27;]&#160;=&#160;result[&#x27;runtime_workflow_order&#x27;]&#160;==&#160;WORKFLOW</code> | Assigns result[&#x27;runtime_workflow_order&#x27;] equals WORKFLOW to result[&#x27;workflow_order_matches&#x27;]. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;result[&#x27;designer_order_matches&#x27;]&#160;=&#160;result[&#x27;runtime_designer_order&#x27;]&#160;==&#160;SUPPORT</code> | Assigns result[&#x27;runtime_designer_order&#x27;] equals SUPPORT to result[&#x27;designer_order_matches&#x27;]. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;result[&#x27;ok&#x27;]&#160;=&#160;(</code> | Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;len(ids)&#160;==&#160;30</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;all(valid)</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;result[&#x27;registration_idempotent&#x27;]</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;result[&#x27;toolbars_native&#x27;]</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;result[&#x27;workflow_order_matches&#x27;]</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;and&#160;result[&#x27;designer_order_matches&#x27;]</code> | Continues the operation begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;)</code> | Closes or continues the expression begun on line 41: Assigns (the number of items in ids equals 30) and (whether every supplied item is true in valid) and (result[&#x27;registration_idempotent&#x27;]) and (result[&#x27;toolbars_native&#x27;]) and (result[&#x27;workflow_order_matches&#x27;]) and (result[&#x27;designer_order_matches&#x27;]) to result[&#x27;ok&#x27;]. |
| <a id="L49"></a>49 | <code>except&#160;Exception:</code> | Handles Exception raised by the protected block. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;result[&#x27;error&#x27;]&#160;=&#160;traceback.format_exc()</code> | Assigns the result of traceback.format_exc() to result[&#x27;error&#x27;]. |
| <a id="L51"></a>51 | <code>Path(&#x27;/tmp/integracad_icons.json&#x27;).write_text(json.dumps(result,&#160;indent=2))</code> | Calls Path(&#x27;/tmp/integracad_icons.json&#x27;).write_text with the result of json.dumps(result, indent=2); its implementation determines the effects. |
| <a id="L52"></a>52 | <code>QtCore.QTimer.singleShot(100,&#160;Gui.getMainWindow().close)</code> | Calls QtCore.QTimer.singleShot with 100; Gui.getMainWindow().close; its implementation determines the effects. |
