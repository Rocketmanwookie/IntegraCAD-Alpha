# freecad/IntegraCADAlpha/contract.py

[Original file](../../../../../freecad/IntegraCADAlpha/contract.py) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Validates data crossing into CAD, creates a physical conductor and its graph edge together, and exposes canonical report snapshots.

Source SHA-256: `bb574076aad723ee0e7280d2ae21c3d349a598f68ec4b3d6530d84ad4ea8bb80`. Size: 4,492 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/calculations.py](../../integracad/calculations.py.md) — import on line 69; literal reference on line 69.
- [integracad/intake.py](../../integracad/intake.py.md) — import on line 44; literal reference on line 44.
- [integracad/portable.py](../../integracad/portable.py.md) — import on line 68; literal reference on line 68.

Incoming imports and literal references from other scanned files:

- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](../../docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 96.
- [freecad/IntegraCADAlpha/collaboration.py](collaboration.py.md) — import on line 34.
- [freecad/IntegraCADAlpha/commands.py](commands.py.md) — import on line 1029; import on line 145; import on line 252; import on line 409; import on line 438; import on line 451; import on line 455; import on line 484; import on line 633; import on line 658; import on line 703.
- [freecad/IntegraCADAlpha/terminal_placement.py](terminal_placement.py.md) — import on line 2.
- [scripts/explain_repository.py](../../scripts/explain_repository.py.md) — literal reference on line 61.
- [tests/freecad/integracad_addons_portable.FCMacro](../../tests/freecad/integracad_addons_portable.FCMacro.md) — import on line 14; literal reference on line 14.
- [tests/freecad/integracad_hardware_terminal.FCMacro](../../tests/freecad/integracad_hardware_terminal.FCMacro.md) — import on line 40; literal reference on line 40.
- [tests/freecad/integracad_persistence_e2e.FCMacro](../../tests/freecad/integracad_persistence_e2e.FCMacro.md) — import on line 29; literal reference on line 29.
- [tests/test_cad_contract.py](../../tests/test_cad_contract.py.md) — import on line 2; import on line 45; import on line 58; import on line 73; literal reference on line 2.
- [tests/test_exports.py](../../tests/test_exports.py.md) — import on line 129; literal reference on line 129.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`math`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>terminal_records</code> | [L9](#L9) | Validate terminal vectors; bulk source imports require supplied directions. Manual mapping callers may retain the display default. A missing source direction must never acquire manufacturer attribution through that default. |
| <code>validate_mount</code> | [L36](#L36) | Defines validate_mount(mounting, parent_kind); its body runs when called. |
| <code>form_defaults</code> | [L41](#L41) | Canonical native-form payloads shared with engineering regression tests. |
| <code>create_wire</code> | [L55](#L55) | One physical conductor + graph edge, atomically and without duplicate BOM. |
| <code>snapshot_records</code> | [L66](#L66) | Canonical object/edge view for all reports, keeping physical wires once. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Validated&#160;boundary&#160;between&#160;external&#160;terminal&#160;metadata&#160;and&#160;CAD&#160;objects.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L3"></a>3 | <code>JSON&#160;is&#160;our&#160;explicit&#160;interchange&#160;contract,&#160;not&#160;a&#160;claim&#160;that&#160;STEP&#160;contains</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L4"></a>4 | <code>vendor&#160;electrical&#160;semantics.&#160;Coordinates&#160;are&#160;millimetres&#160;in&#160;the&#160;part&#160;frame.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L5"></a>5 | <code>&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L6"></a>6 | <code>import&#160;math</code> | Imports math so this scope can use those modules. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code>def&#160;terminal_records(data,&#160;*,&#160;require_direction=False):</code> | Defines terminal_records(data, *, require_direction=False); its body runs when called. Purpose: Validate terminal vectors; bulk source imports require supplied directions. Manual mapping callers may retain the display default. A missing source direction must never acquire manufacturer attribution through that default. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Validate&#160;terminal&#160;vectors;&#160;bulk&#160;source&#160;imports&#160;require&#160;supplied&#160;directions.</code> | Documentation string: describes terminal_records; it supplies documentation rather than performing the described action. |
| <a id="L11"></a>11 | <code></code> | Documentation string: describes terminal_records; it supplies documentation rather than performing the described action. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;Manual&#160;mapping&#160;callers&#160;may&#160;retain&#160;the&#160;display&#160;default.&#160;A&#160;missing&#160;source</code> | Documentation string: describes terminal_records; it supplies documentation rather than performing the described action. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;direction&#160;must&#160;never&#160;acquire&#160;manufacturer&#160;attribution&#160;through&#160;that&#160;default.</code> | Documentation string: describes terminal_records; it supplies documentation rather than performing the described action. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;</code> | Documentation string: describes terminal_records; it supplies documentation rather than performing the described action. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;if&#160;data.get(&#x27;units&#x27;,&#160;&#x27;mm&#x27;)&#160;!=&#160;&#x27;mm&#x27;:</code> | Checks whether the result of data.get(&#x27;units&#x27;, &#x27;mm&#x27;) does not equal &#x27;mm&#x27;; runs this branch only when true. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Terminal&#160;metadata&#160;coordinates&#160;must&#160;be&#160;millimetres&#x27;)</code> | Raises the result of ValueError(&#x27;Terminal metadata coordinates must be millimetres&#x27;); normal execution stops here unless handled. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;result,&#160;pins&#160;=&#160;[],&#160;set()</code> | Assigns a tuple containing an empty list, a set of unique values from to (result, pins). |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;for&#160;item&#160;in&#160;data.get(&#x27;terminals&#x27;,&#160;[]):</code> | Loops through the result of data.get(&#x27;terminals&#x27;, an empty list), assigning each item to item. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pin&#160;=&#160;str(item.get(&#x27;pin&#x27;,&#160;&#x27;&#x27;)).strip()</code> | Assigns the result of str(item.get(&#x27;pin&#x27;, &#x27;&#x27;)).strip() to pin. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;pin&#160;or&#160;pin&#160;in&#160;pins:</code> | Checks whether (not (pin)) or (pin is in pins); runs this branch only when true. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Terminal&#160;pin&#160;identifiers&#160;must&#160;be&#160;nonempty&#160;and&#160;unique&#x27;)</code> | Raises the result of ValueError(&#x27;Terminal pin identifiers must be nonempty and unique&#x27;); normal execution stops here unless handled. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;require_direction&#160;and&#160;item.get(&#x27;direction&#x27;)&#160;is&#160;None:</code> | Checks whether (require_direction) and (the result of item.get(&#x27;direction&#x27;) is the same object as None (no supplied value)); runs this branch only when true. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Source&#160;terminal&#160;&#x27;+pin+&#x27;&#160;has&#160;no&#160;direction;&#160;use&#160;Place&#160;Terminal&#160;to&#160;confirm&#160;a&#160;manual&#160;direction&#x27;)</code> | Raises the result of ValueError(&#x27;Source terminal&#x27; plus pin plus &#x27;has no direction; use Place Terminal to confirm a manual direction&#x27;); normal execution stops here unless handled. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;position&#160;=&#160;[float(v)&#160;for&#160;v&#160;in&#160;item[&#x27;position&#x27;]]</code> | Assigns values built from the floating-point form of v, for v in item[&#x27;position&#x27;] to position. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;direction&#160;=&#160;[float(v)&#160;for&#160;v&#160;in&#160;item.get(&#x27;direction&#x27;,&#160;[0,&#160;0,&#160;1])]</code> | Assigns values built from the floating-point form of v, for v in the result of item.get(&#x27;direction&#x27;, a list containing 0, 0, 1) to direction. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;len(position)&#160;!=&#160;3&#160;or&#160;len(direction)&#160;!=&#160;3&#160;or&#160;not&#160;all(math.isfinite(v)&#160;for&#160;v&#160;in&#160;position&#160;+&#160;direction):</code> | Checks whether (the number of items in position does not equal 3) or (the number of items in direction does not equal 3) or (not (whether every supplied item is true in values built from the result of math.isfinite(v), for v in position plus direction)); runs this branch only when true. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Positions&#160;and&#160;directions&#160;require&#160;three&#160;finite&#160;coordinates&#x27;)</code> | Raises the result of ValueError(&#x27;Positions and directions require three finite coordinates&#x27;); normal execution stops here unless handled. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;length&#160;=&#160;math.sqrt(sum(v*v&#160;for&#160;v&#160;in&#160;direction))</code> | Assigns the result of math.sqrt(the result of sum(values built from v multiplied by v, for v in direction)) to length. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;not&#160;length:</code> | Checks whether not (length); runs this branch only when true. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Terminal&#160;direction&#160;cannot&#160;be&#160;zero&#x27;)</code> | Raises the result of ValueError(&#x27;Terminal direction cannot be zero&#x27;); normal execution stops here unless handled. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result.append(dict(item,&#160;pin=pin,&#160;position=position,&#160;direction=[v/length&#160;for&#160;v&#160;in&#160;direction]))</code> | Calls result.append with a dictionary made from item, pin=pin, position=position, direction=values built from v divided by length, for v in direction; its implementation determines the effects. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;pins.add(pin)</code> | Calls pins.add with pin; its implementation determines the effects. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;return&#160;result</code> | Returns result to the caller and leaves this function. |
| <a id="L34"></a>34 | <code></code> | Blank separator; no executable instruction. |
| <a id="L35"></a>35 | <code></code> | Blank separator; no executable instruction. |
| <a id="L36"></a>36 | <code>def&#160;validate_mount(mounting,&#160;parent_kind):</code> | Defines validate_mount(mounting, parent_kind); its body runs when called. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;if&#160;mounting&#160;==&#160;&#x27;DIN&#x27;&#160;and&#160;parent_kind&#160;!=&#160;&#x27;CI_DINRail&#x27;:</code> | Checks whether (mounting equals &#x27;DIN&#x27;) and (parent_kind does not equal &#x27;CI_DINRail&#x27;); runs this branch only when true. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;A&#160;DIN-mounted&#160;component&#160;must&#160;be&#160;a&#160;daughter&#160;of&#160;its&#160;DIN&#160;rail&#x27;)</code> | Raises the result of ValueError(&#x27;A DIN-mounted component must be a daughter of its DIN rail&#x27;); normal execution stops here unless handled. |
| <a id="L39"></a>39 | <code></code> | Blank separator; no executable instruction. |
| <a id="L40"></a>40 | <code></code> | Blank separator; no executable instruction. |
| <a id="L41"></a>41 | <code>def&#160;form_defaults(kind):</code> | Defines form_defaults(kind); its body runs when called. Purpose: Canonical native-form payloads shared with engineering regression tests. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Canonical&#160;native-form&#160;payloads&#160;shared&#160;with&#160;engineering&#160;regression&#160;tests.&quot;&quot;&quot;</code> | Documentation string: describes form_defaults; it supplies documentation rather than performing the described action. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;if&#160;kind&#160;==&#160;&#x27;CI_Signal&#x27;:</code> | Checks whether kind equals &#x27;CI_Signal&#x27;; runs this branch only when true. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;from&#160;integracad.intake&#160;import&#160;new_actual_io_intake</code> | Imports new_actual_io_intake from integracad.intake. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;dict(intake=new_actual_io_intake())</code> | Returns a dictionary made from intake=the result of new_actual_io_intake() to the caller and leaves this function. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;if&#160;kind&#160;==&#160;&#x27;CI_Circuit&#x27;:</code> | Checks whether kind equals &#x27;CI_Circuit&#x27;; runs this branch only when true. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;dict(load_type=&#x27;motor&#x27;,electrical_type=&#x27;AC&#x27;,voltage_v=None,phases=3,electrical_input_w=None,current_a=None,power_factor=None,quantity=1,braking=False,source=&#x27;&#x27;,review_status=&#x27;unreviewed&#x27;)</code> | Returns a dictionary made from load_type=&#x27;motor&#x27;, electrical_type=&#x27;AC&#x27;, voltage_v=None (no supplied value), … to the caller and leaves this function. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;if&#160;kind&#160;==&#160;&#x27;CI_SafetyCircuit&#x27;:</code> | Checks whether kind equals &#x27;CI_SafetyCircuit&#x27;; runs this branch only when true. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;dict(devices=[],hazard=&#x27;&#x27;,function=&#x27;&#x27;,safe_state=&#x27;&#x27;,independent_shutdown=True,stop_category=None,reset_behavior=&#x27;&#x27;,restart_prevention=&#x27;&#x27;,required_performance=&#x27;&#x27;,source=&#x27;&#x27;,reviewer=&#x27;&#x27;,review_status=&#x27;unreviewed&#x27;)</code> | Returns a dictionary made from devices=an empty list, hazard=&#x27;&#x27;, function=&#x27;&#x27;, … to the caller and leaves this function. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;if&#160;kind&#160;==&#160;&#x27;CI_Panel&#x27;:</code> | Checks whether kind equals &#x27;CI_Panel&#x27;; runs this branch only when true. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;dict(width=800,height=1200,depth=300,width_mm=800,height_mm=1200,position=[0,0,0],manufacturer=&#x27;&#x27;,article_number=&#x27;&#x27;,review_status=&#x27;unreviewed&#x27;)</code> | Returns a dictionary made from width=800, height=1200, depth=300, … to the caller and leaves this function. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;return&#160;dict(width=100,height=50,depth=40,position=[0,0,0],manufacturer=&#x27;&#x27;,article_number=&#x27;&#x27;,review_status=&#x27;unreviewed&#x27;)</code> | Returns a dictionary made from width=100, height=50, depth=40, … to the caller and leaves this function. |
| <a id="L53"></a>53 | <code></code> | Blank separator; no executable instruction. |
| <a id="L54"></a>54 | <code></code> | Blank separator; no executable instruction. |
| <a id="L55"></a>55 | <code>def&#160;create_wire(project,&#160;source_id,&#160;target_id,&#160;properties):</code> | Defines create_wire(project, source_id, target_id, properties); its body runs when called. Purpose: One physical conductor + graph edge, atomically and without duplicate BOM. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;One&#160;physical&#160;conductor&#160;+&#160;graph&#160;edge,&#160;atomically&#160;and&#160;without&#160;duplicate&#160;BOM.&quot;&quot;&quot;</code> | Documentation string: describes create_wire; it supplies documentation rather than performing the described action. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;p=dict(properties,from_id=source_id,to_id=target_id)</code> | Assigns a dictionary made from properties, from_id=source_id, to_id=target_id to p. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;with&#160;project.transaction():</code> | Enters the result of project.transaction(); the context manager handles exit, including exceptions. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;project.get(source_id)</code> | Calls project.get with source_id; its implementation determines the effects. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;project.get(target_id)</code> | Calls project.get with target_id; its implementation determines the effects. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;wire=project.create(&#x27;CI_Wire&#x27;,p.pop(&#x27;label&#x27;,&#x27;Wire&#x27;),p)</code> | Assigns the result of project.create(&#x27;CI_Wire&#x27;, the result of p.pop(&#x27;label&#x27;, &#x27;Wire&#x27;), p) to wire. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;project.connect(source_id,target_id,dict(p,wire_id=wire[&#x27;id&#x27;]))</code> | Calls project.connect with source_id; target_id; a dictionary made from p, wire_id=wire[&#x27;id&#x27;]; its implementation determines the effects. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;return&#160;wire</code> | Returns wire to the caller and leaves this function. |
| <a id="L64"></a>64 | <code></code> | Blank separator; no executable instruction. |
| <a id="L65"></a>65 | <code></code> | Blank separator; no executable instruction. |
| <a id="L66"></a>66 | <code>def&#160;snapshot_records(project):</code> | Defines snapshot_records(project); its body runs when called. Purpose: Canonical object/edge view for all reports, keeping physical wires once. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Canonical&#160;object/edge&#160;view&#160;for&#160;all&#160;reports,&#160;keeping&#160;physical&#160;wires&#160;once.&quot;&quot;&quot;</code> | Documentation string: describes snapshot_records; it supplies documentation rather than performing the described action. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;from&#160;integracad.portable&#160;import&#160;form_records</code> | Imports form_records from integracad.portable. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;from&#160;integracad.calculations&#160;import&#160;enrich_calculation_records</code> | Imports enrich_calculation_records from integracad.calculations. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;records=project.list()</code> | Assigns the result of project.list() to records. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;forms=form_records(project)</code> | Assigns the result of form_records(project) to forms. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;by_id={record[&#x27;id&#x27;]:record&#160;for&#160;record&#160;in&#160;records}</code> | Assigns values built from record[&#x27;id&#x27;]: record, for record in records to by_id. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;for&#160;form&#160;in&#160;forms:</code> | Loops through forms, assigning each item to form. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target=by_id.get(form[&#x27;properties&#x27;].get(&#x27;record_id&#x27;))</code> | Assigns the result of by_id.get(the result of form[&#x27;properties&#x27;].get(&#x27;record_id&#x27;)) to target. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;target&#160;is&#160;not&#160;None:</code> | Checks whether target is not the same object as None (no supplied value); runs this branch only when true. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target[&#x27;properties&#x27;].setdefault(&#x27;form_submission_ids&#x27;,[]).append(form[&#x27;id&#x27;])</code> | Calls target[&#x27;properties&#x27;].setdefault(&#x27;form_submission_ids&#x27;, []).append with form[&#x27;id&#x27;]; its implementation determines the effects. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target[&#x27;properties&#x27;].setdefault(&#x27;form_request_ids&#x27;,[]).append(form[&#x27;properties&#x27;][&#x27;request_id&#x27;])</code> | Calls target[&#x27;properties&#x27;].setdefault(&#x27;form_request_ids&#x27;, []).append with form[&#x27;properties&#x27;][&#x27;request_id&#x27;]; its implementation determines the effects. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;&#160;records.extend(forms)</code> | Calls records.extend with forms; its implementation determines the effects. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;known={r[&#x27;id&#x27;]&#160;for&#160;r&#160;in&#160;records}</code> | Assigns values built from r[&#x27;id&#x27;], for r in records to known. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;for&#160;edge&#160;in&#160;project.connections():</code> | Loops through the result of project.connections(), assigning each item to edge. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;p=dict(edge[&#x27;properties&#x27;])</code> | Assigns a dictionary made from edge[&#x27;properties&#x27;] to p. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;p.get(&#x27;wire_id&#x27;)&#160;in&#160;known:</code> | Checks whether the result of p.get(&#x27;wire_id&#x27;) is in known; runs this branch only when true. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;continue</code> | Skips the rest of this loop iteration and starts the next one. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;p.update(from_id=edge[&#x27;source_id&#x27;],to_id=edge[&#x27;target_id&#x27;])</code> | Calls p.update with from_id=edge[&#x27;source_id&#x27;]; to_id=edge[&#x27;target_id&#x27;]; its implementation determines the effects. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;records.append(dict(id=edge[&#x27;id&#x27;],kind=&#x27;connection&#x27;,label=p.get(&#x27;label&#x27;,edge[&#x27;id&#x27;]),parent_id=None,properties=p))</code> | Calls records.append with a dictionary made from id=edge[&#x27;id&#x27;], kind=&#x27;connection&#x27;, label=the result of p.get(&#x27;label&#x27;, edge[&#x27;id&#x27;]), …; its implementation determines the effects. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;return&#160;enrich_calculation_records(records)</code> | Returns the result of enrich_calculation_records(records) to the caller and leaves this function. |
