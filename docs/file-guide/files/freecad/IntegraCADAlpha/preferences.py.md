# freecad/IntegraCADAlpha/preferences.py

[Original file](../../../../../freecad/IntegraCADAlpha/preferences.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Registers native preferences, reads explicitly sourced wire-rule profiles, and applies selected rules to physical wires.

Source SHA-256: `262cfed0c1c2a67559b6b0f1844f2574311a8c5f1279287bf465be8d7caf23d1`. Size: 5,639 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 43; import on line 84.

Incoming imports and literal references from other scanned files:

- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 1188; import on line 707.
- [freecad/IntegraCADAlpha/workbench.py](workbench.py.md) — import on line 13.
- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 67.
- [tests/test_preferences.py](../../tests/test_preferences.py.md) — import on line 21; import on line 3; literal reference on line 3.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`FreeCAD`, `FreeCADGui`, `json`, `math`, `pathlib`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>read_wire_profile</code> | [L14](#L14) | Validate structure/source and retain user-provided rules exactly. |
| <code>read_wire_profile.reject</code> | [L16](#L16) | Defines reject(value); its body runs when called. |
| <code>selected_wire_rules</code> | [L30](#L30) | Defines selected_wire_rules(project=None); its body runs when called. |
| <code>PreferencesPage</code> | [L41](#L41) | Defines the PreferencesPage class. Its methods and attributes are defined below. |
| <code>PreferencesPage.__init__</code> | [L42](#L42) | Defines __init__(self, parent=None); its body runs when called. |
| <code>PreferencesPage.__init__.choose</code> | [L56](#L56) | Defines choose(); its body runs when called. |
| <code>PreferencesPage.loadSettings</code> | [L67](#L67) | Defines loadSettings(self); its body runs when called. |
| <code>PreferencesPage.saveSettings</code> | [L77](#L77) | Defines saveSettings(self); its body runs when called. |
| <code>register_preferences</code> | [L95](#L95) | Defines register_preferences(); its body runs when called. |
| <code>populate_wire_profile</code> | [L104](#L104) | Apply the selected per-circuit profile to persistent physical wires. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Native&#160;FreeCAD&#160;preferences&#160;and&#160;explicitly&#160;sourced&#160;wire-rule&#160;profiles.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L3"></a>3 | <code>Registration&#160;follows&#160;FreeCAD&#x27;s&#160;shipped&#160;Python&#160;PreferencesPage&#160;API.&#160;Engineering</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L4"></a>4 | <code>rule&#160;contents&#160;come&#160;from&#160;the&#160;selected&#160;project&#160;profile,&#160;not&#160;standards&#160;titles.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L5"></a>5 | <code>&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L6"></a>6 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L7"></a>7 | <code>import&#160;math</code> | Imports math so this scope can use those modules. |
| <a id="L8"></a>8 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L9"></a>9 | <code></code> | Blank separator; no executable instruction. |
| <a id="L10"></a>10 | <code>PARAMETER_PATH=&#x27;User&#160;parameter:BaseApp/Preferences/Mod/IntegraCADAlpha&#x27;</code> | Assigns &#x27;User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha&#x27; to PARAMETER_PATH. |
| <a id="L11"></a>11 | <code>_registered=False</code> | Assigns False to _registered. |
| <a id="L12"></a>12 | <code></code> | Blank separator; no executable instruction. |
| <a id="L13"></a>13 | <code></code> | Blank separator; no executable instruction. |
| <a id="L14"></a>14 | <code>def&#160;read_wire_profile(path):</code> | Defines read_wire_profile(path); its body runs when called. Purpose: Validate structure/source and retain user-provided rules exactly. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Validate&#160;structure/source&#160;and&#160;retain&#160;user-provided&#160;rules&#160;exactly.&quot;&quot;&quot;</code> | Documentation string: describes read_wire_profile; it supplies documentation rather than performing the described action. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;def&#160;reject(value):raise&#160;ValueError(&#x27;Nonfinite&#160;JSON&#160;value:&#160;&#x27;+value)</code> | Defines reject(value); its body runs when called. Raises the result of ValueError(&#x27;Nonfinite JSON value:&#x27; plus value); normal execution stops here unless handled. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;data=json.loads(Path(path).read_text(encoding=&#x27;utf-8&#x27;),parse_constant=reject)</code> | Assigns the result of json.loads(the result of Path(path).read_text(encoding=&#x27;utf-8&#x27;), parse_constant=reject) to data. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;if&#160;not&#160;isinstance(data,dict)&#160;or&#160;not&#160;isinstance(data.get(&#x27;circuits&#x27;),dict):</code> | Checks whether (not (whether the value has the specified type: data, dict)) or (not (whether the value has the specified type: the result of data.get(&#x27;circuits&#x27;), dict)); runs this branch only when true. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Wire&#160;profile&#160;requires&#160;a&#160;circuits&#160;object&#160;keyed&#160;by&#160;circuit&#160;identity&#x27;)</code> | Raises the result of ValueError(&#x27;Wire profile requires a circuits object keyed by circuit identity&#x27;); normal execution stops here unless handled. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;for&#160;circuit,rule&#160;in&#160;data[&#x27;circuits&#x27;].items():</code> | Loops through the result of data[&#x27;circuits&#x27;].items(), assigning each item to (circuit, rule). |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;isinstance(rule,dict)&#160;or&#160;any(not&#160;rule.get(key)&#160;for&#160;key&#160;in&#160;(&#x27;profile&#x27;,&#x27;source&#x27;,&#x27;color&#x27;,&#x27;size_unit&#x27;)):</code> | Checks whether (not (whether the value has the specified type: rule, dict)) or (whether any supplied item is true in values built from not (the result of rule.get(key)), for key in a tuple containing &#x27;profile&#x27;, &#x27;source&#x27;, &#x27;color&#x27;, &#x27;size_unit&#x27;); runs this branch only when true. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Circuit&#160;&#x27;+str(circuit)+&#x27;&#160;requires&#160;profile,&#160;source,&#160;color&#160;and&#160;size_unit&#x27;)</code> | Raises the result of ValueError(&#x27;Circuit&#x27; plus the text form of circuit plus &#x27;requires profile, source, color and size_unit&#x27;); normal execution stops here unless handled. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;value=rule.get(&#x27;size&#x27;)</code> | Assigns the result of rule.get(&#x27;size&#x27;) to value. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;isinstance(value,bool)&#160;or&#160;not&#160;isinstance(value,(int,float))&#160;or&#160;not&#160;math.isfinite(value)&#160;or&#160;value&lt;=0:</code> | Checks whether (whether the value has the specified type: value, bool) or (not (whether the value has the specified type: value, a tuple containing int, float)) or (not (the result of math.isfinite(value))) or (value is at most 0); runs this branch only when true. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Circuit&#160;&#x27;+str(circuit)+&#x27;&#160;requires&#160;a&#160;positive&#160;finite&#160;wire&#160;size&#x27;)</code> | Raises the result of ValueError(&#x27;Circuit&#x27; plus the text form of circuit plus &#x27;requires a positive finite wire size&#x27;); normal execution stops here unless handled. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;rule[&#x27;size_unit&#x27;]&#160;not&#160;in&#160;(&#x27;AWG&#x27;,&#x27;mm2&#x27;):raise&#160;ValueError(&#x27;Wire&#160;size_unit&#160;must&#160;be&#160;AWG&#160;or&#160;mm2&#x27;)</code> | Checks whether rule[&#x27;size_unit&#x27;] is not in a tuple containing &#x27;AWG&#x27;, &#x27;mm2&#x27;; runs this branch only when true. Raises the result of ValueError(&#x27;Wire size_unit must be AWG or mm2&#x27;); normal execution stops here unless handled. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;return&#160;data</code> | Returns data to the caller and leaves this function. |
| <a id="L28"></a>28 | <code></code> | Blank separator; no executable instruction. |
| <a id="L29"></a>29 | <code></code> | Blank separator; no executable instruction. |
| <a id="L30"></a>30 | <code>def&#160;selected_wire_rules(project=None):</code> | Defines selected_wire_rules(project=None); its body runs when called. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;import&#160;FreeCAD&#160;as&#160;App</code> | Imports FreeCAD as App so this scope can use those modules. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;filename=App.ParamGet(PARAMETER_PATH).GetString(&#x27;WireRuleProfile&#x27;,&#x27;&#x27;).strip()</code> | Assigns the result of App.ParamGet(PARAMETER_PATH).GetString(&#x27;WireRuleProfile&#x27;, &#x27;&#x27;).strip() to filename. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;if&#160;not&#160;filename:return&#160;None</code> | Checks whether not (filename); runs this branch only when true. Returns None (no supplied value) to the caller and leaves this function. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;path=Path(filename).expanduser()</code> | Assigns the result of Path(filename).expanduser() to path. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;if&#160;not&#160;path.is_absolute():</code> | Checks whether not (the result of path.is_absolute()); runs this branch only when true. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;project&#160;is&#160;None:raise&#160;ValueError(&#x27;Relative&#160;wire&#160;profile&#160;paths&#160;require&#160;an&#160;open&#160;project&#x27;)</code> | Checks whether project is the same object as None (no supplied value); runs this branch only when true. Raises the result of ValueError(&#x27;Relative wire profile paths require an open project&#x27;); normal execution stops here unless handled. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=project.path.parent/path</code> | Assigns project.path.parent divided by path to path. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;return&#160;read_wire_profile(path)</code> | Returns the result of read_wire_profile(path) to the caller and leaves this function. |
| <a id="L39"></a>39 | <code></code> | Blank separator; no executable instruction. |
| <a id="L40"></a>40 | <code></code> | Blank separator; no executable instruction. |
| <a id="L41"></a>41 | <code>class&#160;PreferencesPage:</code> | Defines the PreferencesPage class. Its methods and attributes are defined below. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;def&#160;__init__(self,parent=None):</code> | Defines __init__(self, parent=None); its body runs when called. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;.commands&#160;import&#160;qt</code> | Imports qt from .commands. Leading dots refer to the current package. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;W,_=qt()</code> | Assigns the result of qt() to (W, _). |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.form=W.QWidget(parent)</code> | Assigns the result of W.QWidget(parent) to self.form. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.form.setWindowTitle(&#x27;Standards&#160;and&#160;wiring&#x27;)</code> | Calls self.form.setWindowTitle with &#x27;Standards and wiring&#x27;; its implementation determines the effects. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;layout=W.QFormLayout(self.form)</code> | Assigns the result of W.QFormLayout(self.form) to layout. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.spare=W.QDoubleSpinBox();self.spare.setRange(0,1000);self.spare.setDecimals(1);self.spare.setSuffix(&#x27;&#160;%&#x27;)</code> | Assigns the result of W.QDoubleSpinBox() to self.spare. Calls self.spare.setRange with 0; 1000; its implementation determines the effects. Calls self.spare.setDecimals with 1; its implementation determines the effects. Calls self.spare.setSuffix with &#x27;%&#x27;; its implementation determines the effects. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.nfpa=W.QComboBox();self.nfpa.addItem(&#x27;2024&#x27;)</code> | Assigns the result of W.QComboBox() to self.nfpa. Calls self.nfpa.addItem with &#x27;2024&#x27;; its implementation determines the effects. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.ul_enabled=W.QCheckBox(&#x27;Use&#160;UL&#160;508A&#160;project&#160;profile&#x27;)</code> | Assigns the result of W.QCheckBox(&#x27;Use UL 508A project profile&#x27;) to self.ul_enabled. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.ul=W.QLineEdit(&#x27;3&#160;(revision&#160;2025-06-26)&#x27;);self.ul.setReadOnly(True)</code> | Assigns the result of W.QLineEdit(&#x27;3 (revision 2025-06-26)&#x27;) to self.ul. Calls self.ul.setReadOnly with True; its implementation determines the effects. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.naming=W.QComboBox();self.naming.addItem(&#x27;IEC&#x27;)</code> | Assigns the result of W.QComboBox() to self.naming. Calls self.naming.addItem with &#x27;IEC&#x27;; its implementation determines the effects. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.wire_profile=W.QLineEdit()</code> | Assigns the result of W.QLineEdit() to self.wire_profile. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;file_row=W.QWidget();row=W.QHBoxLayout(file_row);row.setContentsMargins(0,0,0,0);row.addWidget(self.wire_profile)</code> | Assigns the result of W.QWidget() to file_row. Assigns the result of W.QHBoxLayout(file_row) to row. Calls row.setContentsMargins with 0; 0; 0; 0; its implementation determines the effects. Calls row.addWidget with self.wire_profile; its implementation determines the effects. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;browse=W.QPushButton(&#x27;Browse…&#x27;);row.addWidget(browse)</code> | Assigns the result of W.QPushButton(&#x27;Browse…&#x27;) to browse. Calls row.addWidget with browse; its implementation determines the effects. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;def&#160;choose():</code> | Defines choose(); its body runs when called. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path,_=W.QFileDialog.getOpenFileName(self.form,&#x27;Source-backed&#160;wire&#160;rules&#x27;,self.wire_profile.text(),&#x27;JSON&#160;(*.json)&#x27;)</code> | Assigns the result of W.QFileDialog.getOpenFileName(self.form, &#x27;Source-backed wire rules&#x27;, the result of self.wire_profile.text(), …) to (path, _). |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;path:self.wire_profile.setText(path)</code> | Checks whether path; runs this branch only when true. Calls self.wire_profile.setText with path; its implementation determines the effects. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;browse.clicked.connect(choose)</code> | Calls browse.clicked.connect with choose; its implementation determines the effects. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;layout.addRow(&#x27;Spare&#160;I/O&#x27;,self.spare);layout.addRow(&#x27;NFPA&#160;79&#160;edition&#x27;,self.nfpa)</code> | Calls layout.addRow with &#x27;Spare I/O&#x27;; self.spare; its implementation determines the effects. Calls layout.addRow with &#x27;NFPA 79 edition&#x27;; self.nfpa; its implementation determines the effects. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;layout.addRow(self.ul_enabled);layout.addRow(&#x27;UL&#160;508A&#160;edition&#x27;,self.ul)</code> | Calls layout.addRow with self.ul_enabled; its implementation determines the effects. Calls layout.addRow with &#x27;UL 508A edition&#x27;; self.ul; its implementation determines the effects. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;layout.addRow(&#x27;Device&#160;naming&#160;profile&#x27;,self.naming);layout.addRow(&#x27;Wire-rule&#160;profile&#160;file&#x27;,file_row)</code> | Calls layout.addRow with &#x27;Device naming profile&#x27;; self.naming; its implementation determines the effects. Calls layout.addRow with &#x27;Wire-rule profile file&#x27;; file_row; its implementation determines the effects. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;note=W.QLabel(&#x27;The&#160;profile&#160;must&#160;supply&#160;sourced&#160;per-circuit&#160;colors&#160;and&#160;sizes.&#160;Standards&#160;edition&#160;labels&#160;do&#160;not&#160;provide&#160;code&#160;tables&#160;or&#160;certify&#160;a&#160;design.&#x27;)</code> | Assigns the result of W.QLabel(&#x27;The profile must supply sourced per-circuit colors and sizes. Standards edition labels do not provide code ta…&#x27;) to note. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;note.setWordWrap(True);layout.addRow(note)</code> | Calls note.setWordWrap with True; its implementation determines the effects. Calls layout.addRow with note; its implementation determines the effects. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.loadSettings()</code> | Calls self.loadSettings without arguments; its implementation determines the effects. |
| <a id="L66"></a>66 | <code></code> | Blank separator; no executable instruction. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;def&#160;loadSettings(self):</code> | Defines loadSettings(self); its body runs when called. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;FreeCAD&#160;as&#160;App</code> | Imports FreeCAD as App so this scope can use those modules. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref=App.ParamGet(PARAMETER_PATH)</code> | Assigns the result of App.ParamGet(PARAMETER_PATH) to pref. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.spare.setValue(pref.GetFloat(&#x27;Spare&#x27;,.2)*100)</code> | Calls self.spare.setValue with the result of pref.GetFloat(&#x27;Spare&#x27;, 0.2) multiplied by 100; its implementation determines the effects. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.nfpa.setCurrentText(pref.GetString(&#x27;NFPA79Edition&#x27;,&#x27;2024&#x27;))</code> | Calls self.nfpa.setCurrentText with the result of pref.GetString(&#x27;NFPA79Edition&#x27;, &#x27;2024&#x27;); its implementation determines the effects. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.ul_enabled.setChecked(pref.GetBool(&#x27;UL508AEnabled&#x27;,False))</code> | Calls self.ul_enabled.setChecked with the result of pref.GetBool(&#x27;UL508AEnabled&#x27;, False); its implementation determines the effects. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.ul.setText(pref.GetString(&#x27;UL508AEdition&#x27;,&#x27;3&#160;(revision&#160;2025-06-26)&#x27;))</code> | Calls self.ul.setText with the result of pref.GetString(&#x27;UL508AEdition&#x27;, &#x27;3 (revision 2025-06-26)&#x27;); its implementation determines the effects. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.naming.setCurrentText(pref.GetString(&#x27;NamingProfile&#x27;,&#x27;IEC&#x27;))</code> | Calls self.naming.setCurrentText with the result of pref.GetString(&#x27;NamingProfile&#x27;, &#x27;IEC&#x27;); its implementation determines the effects. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.wire_profile.setText(pref.GetString(&#x27;WireRuleProfile&#x27;,&#x27;&#x27;))</code> | Calls self.wire_profile.setText with the result of pref.GetString(&#x27;WireRuleProfile&#x27;, &#x27;&#x27;); its implementation determines the effects. |
| <a id="L76"></a>76 | <code></code> | Blank separator; no executable instruction. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;def&#160;saveSettings(self):</code> | Defines saveSettings(self); its body runs when called. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;import&#160;FreeCAD&#160;as&#160;App</code> | Imports FreeCAD as App so this scope can use those modules. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;filename=self.wire_profile.text().strip()</code> | Assigns the result of self.wire_profile.text().strip() to filename. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;filename:</code> | Checks whether filename; runs this branch only when true. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=Path(filename).expanduser()</code> | Assigns the result of Path(filename).expanduser() to path. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;path.is_absolute():read_wire_profile(path)</code> | Checks whether the result of path.is_absolute(); runs this branch only when true. Calls read_wire_profile with path; its implementation determines the effects. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;else:</code> | Runs the alternative branch when the preceding if/elif conditions did not match. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;.commands&#160;import&#160;store</code> | Imports store from .commands. Leading dots refer to the current package. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;read_wire_profile(store().path.parent/path)</code> | Calls read_wire_profile with store().path.parent divided by path; its implementation determines the effects. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref=App.ParamGet(PARAMETER_PATH)</code> | Assigns the result of App.ParamGet(PARAMETER_PATH) to pref. |
| <a id="L87"></a>87 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetFloat(&#x27;Spare&#x27;,self.spare.value()/100)</code> | Calls pref.SetFloat with &#x27;Spare&#x27;; the result of self.spare.value() divided by 100; its implementation determines the effects. |
| <a id="L88"></a>88 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetString(&#x27;NFPA79Edition&#x27;,self.nfpa.currentText())</code> | Calls pref.SetString with &#x27;NFPA79Edition&#x27;; the result of self.nfpa.currentText(); its implementation determines the effects. |
| <a id="L89"></a>89 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetBool(&#x27;UL508AEnabled&#x27;,self.ul_enabled.isChecked())</code> | Calls pref.SetBool with &#x27;UL508AEnabled&#x27;; the result of self.ul_enabled.isChecked(); its implementation determines the effects. |
| <a id="L90"></a>90 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetString(&#x27;UL508AEdition&#x27;,self.ul.text())</code> | Calls pref.SetString with &#x27;UL508AEdition&#x27;; the result of self.ul.text(); its implementation determines the effects. |
| <a id="L91"></a>91 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetString(&#x27;NamingProfile&#x27;,self.naming.currentText())</code> | Calls pref.SetString with &#x27;NamingProfile&#x27;; the result of self.naming.currentText(); its implementation determines the effects. |
| <a id="L92"></a>92 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pref.SetString(&#x27;WireRuleProfile&#x27;,filename)</code> | Calls pref.SetString with &#x27;WireRuleProfile&#x27;; filename; its implementation determines the effects. |
| <a id="L93"></a>93 | <code></code> | Blank separator; no executable instruction. |
| <a id="L94"></a>94 | <code></code> | Blank separator; no executable instruction. |
| <a id="L95"></a>95 | <code>def&#160;register_preferences():</code> | Defines register_preferences(); its body runs when called. |
| <a id="L96"></a>96 | <code>&#160;&#160;&#160;&#160;global&#160;_registered</code> | Uses module-level bindings for _registered within this function. |
| <a id="L97"></a>97 | <code>&#160;&#160;&#160;&#160;if&#160;_registered:return</code> | Checks whether _registered; runs this branch only when true. Returns no value to the caller and leaves this function. |
| <a id="L98"></a>98 | <code>&#160;&#160;&#160;&#160;import&#160;FreeCADGui&#160;as&#160;Gui</code> | Imports FreeCADGui as Gui so this scope can use those modules. |
| <a id="L99"></a>99 | <code>&#160;&#160;&#160;&#160;Gui.addIconPath(str(Path(__file__).parent/&#x27;resources/icons&#x27;))</code> | Calls Gui.addIconPath with the text form of Path(__file__).parent divided by &#x27;resources/icons&#x27;; its implementation determines the effects. |
| <a id="L100"></a>100 | <code>&#160;&#160;&#160;&#160;Gui.addPreferencePage(PreferencesPage,&#x27;IntegraCADAlpha&#x27;)</code> | Calls Gui.addPreferencePage with PreferencesPage; &#x27;IntegraCADAlpha&#x27;; its implementation determines the effects. |
| <a id="L101"></a>101 | <code>&#160;&#160;&#160;&#160;_registered=True</code> | Assigns True to _registered. |
| <a id="L102"></a>102 | <code></code> | Blank separator; no executable instruction. |
| <a id="L103"></a>103 | <code></code> | Blank separator; no executable instruction. |
| <a id="L104"></a>104 | <code>def&#160;populate_wire_profile(project,rules):</code> | Defines populate_wire_profile(project, rules); its body runs when called. Purpose: Apply the selected per-circuit profile to persistent physical wires. |
| <a id="L105"></a>105 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Apply&#160;the&#160;selected&#160;per-circuit&#160;profile&#160;to&#160;persistent&#160;physical&#160;wires.&quot;&quot;&quot;</code> | Documentation string: describes populate_wire_profile; it supplies documentation rather than performing the described action. |
| <a id="L106"></a>106 | <code>&#160;&#160;&#160;&#160;changed=[]</code> | Assigns an empty list to changed. |
| <a id="L107"></a>107 | <code>&#160;&#160;&#160;&#160;by_circuit=(rules&#160;or&#160;{}).get(&#x27;circuits&#x27;,{})</code> | Assigns the result of (rules or {}).get(&#x27;circuits&#x27;, an empty dictionary) to by_circuit. |
| <a id="L108"></a>108 | <code>&#160;&#160;&#160;&#160;with&#160;project.transaction():</code> | Enters the result of project.transaction(); the context manager handles exit, including exceptions. |
| <a id="L109"></a>109 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;record&#160;in&#160;project.list():</code> | Loops through the result of project.list(), assigning each item to record. |
| <a id="L110"></a>110 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;record[&#x27;kind&#x27;]&#160;not&#160;in&#160;(&#x27;CI_Wire&#x27;,&#x27;CI_Cable&#x27;,&#x27;wire&#x27;,&#x27;cable&#x27;):continue</code> | Checks whether record[&#x27;kind&#x27;] is not in a tuple containing &#x27;CI_Wire&#x27;, &#x27;CI_Cable&#x27;, &#x27;wire&#x27;, &#x27;cable&#x27;; runs this branch only when true. Skips the rest of this loop iteration and starts the next one. |
| <a id="L111"></a>111 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;rule=by_circuit.get(str(record[&#x27;properties&#x27;].get(&#x27;circuit_id&#x27;,&#x27;&#x27;)))</code> | Assigns the result of by_circuit.get(the text form of the result of record[&#x27;properties&#x27;].get(&#x27;circuit_id&#x27;, &#x27;&#x27;)) to rule. |
| <a id="L112"></a>112 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;rule&#160;is&#160;None&#160;or&#160;record[&#x27;properties&#x27;].get(&#x27;wire_rule&#x27;)==rule:continue</code> | Checks whether (rule is the same object as None (no supplied value)) or (the result of record[&#x27;properties&#x27;].get(&#x27;wire_rule&#x27;) equals rule); runs this branch only when true. Skips the rest of this loop iteration and starts the next one. |
| <a id="L113"></a>113 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;changed.append(project.update(record[&#x27;id&#x27;],{&#x27;wire_rule&#x27;:rule,&#x27;review_status&#x27;:&#x27;needs_review&#x27;}))</code> | Calls changed.append with the result of project.update(record[&#x27;id&#x27;], a dictionary with keys &#x27;wire_rule&#x27;, &#x27;review_status&#x27;); its implementation determines the effects. |
| <a id="L114"></a>114 | <code>&#160;&#160;&#160;&#160;return&#160;changed</code> | Returns changed to the caller and leaves this function. |
