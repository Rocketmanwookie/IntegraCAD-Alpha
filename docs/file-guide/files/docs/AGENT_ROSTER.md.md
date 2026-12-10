# docs/AGENT_ROSTER.md

[Original file](../../../AGENT_ROSTER.md) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Project document: Agent roster and delegation. The companion lists its sections and direct file references.

Source SHA-256: `80e64a0796f496d1a466559d0cac594402fd13e496e82b32504ddb7ea7360ab8`. Size: 5,422 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/ICON_DESIGN.md](ICON_DESIGN.md.md) — literal reference on line 56.
- [docs/agents/digital_design/ROLE.md](agents/digital_design/ROLE.md.md) — literal reference on line 55.

Incoming imports and literal references from other scanned files:

- [README.md](../README.md.md) — literal reference on line 12.
- [docs/agent_inventory/AGENTS_ON_FILE.json](agent_inventory/AGENTS_ON_FILE.json.md) — literal reference on line 15.
- [docs/agent_inventory/agents/roles/backend_guy.md](agent_inventory/agents/roles/backend_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/cad_asset_importer.md](agent_inventory/agents/roles/cad_asset_importer.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/cad_asset_scout.md](agent_inventory/agents/roles/cad_asset_scout.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/circuit_protection_sme.md](agent_inventory/agents/roles/circuit_protection_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/competitor_format_adapter_sme.md](agent_inventory/agents/roles/competitor_format_adapter_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/conductor_sizing_code_sme.md](agent_inventory/agents/roles/conductor_sizing_code_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/controls_engineer_guy.md](agent_inventory/agents/roles/controls_engineer_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/digital_design.md](agent_inventory/agents/roles/digital_design.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/docu_nerd.md](agent_inventory/agents/roles/docu_nerd.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/freecad_api_sme.md](agent_inventory/agents/roles/freecad_api_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/freecad_guy.md](agent_inventory/agents/roles/freecad_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/gui_expert.md](agent_inventory/agents/roles/gui_expert.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/historian.md](agent_inventory/agents/roles/historian.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/iec_electrical_standards_sme.md](agent_inventory/agents/roles/iec_electrical_standards_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/integration_scout.md](agent_inventory/agents/roles/integration_scout.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/manual_guy.md](agent_inventory/agents/roles/manual_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/motor_sizing_sme.md](agent_inventory/agents/roles/motor_sizing_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/nfpa_jic_standards_sme.md](agent_inventory/agents/roles/nfpa_jic_standards_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/panel_builder.md](agent_inventory/agents/roles/panel_builder.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/python_guy.md](agent_inventory/agents/roles/python_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/qa_guy.md](agent_inventory/agents/roles/qa_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/readme_guy.md](agent_inventory/agents/roles/readme_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/schema_guy.md](agent_inventory/agents/roles/schema_guy.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/siemens_s7_1200_sme.md](agent_inventory/agents/roles/siemens_s7_1200_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/standards_adapter_sme.md](agent_inventory/agents/roles/standards_adapter_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/tony_cad.md](agent_inventory/agents/roles/tony_cad.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/vendor_catalog_sme.md](agent_inventory/agents/roles/vendor_catalog_sme.md.md) — literal reference on line 9.
- [docs/agent_inventory/agents/roles/web_interface_guy.md](agent_inventory/agents/roles/web_interface_guy.md.md) — literal reference on line 9.

## Document sections

- Agent roster and delegation
- Coordination rules
- Owner-requested extension — Digital Design

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Agent&#160;roster&#160;and&#160;delegation</code> | Starts the section “Agent roster and delegation”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Source:&#160;the&#160;prior&#160;project&#x27;s&#160;canonical&#160;27-role&#160;charter&#160;and&#160;roster,&#160;read&#160;during&#160;planning.&#160;Roles&#160;retain&#160;their&#160;specialties;&#160;prior&#160;project&#160;names,&#160;smallest-MVP&#160;language&#160;and&#160;historical&#160;catalog&#160;counts&#160;are&#160;not&#160;new&#160;Alpha&#160;requirements.&#160;The&#160;approved&#160;complete&#160;Alpha&#160;scope&#160;governs.&#160;All&#160;report&#160;to&#160;Tony&#160;CAD.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>At&#160;most&#160;four&#160;agents&#160;run&#160;concurrently:&#160;Tony&#160;CAD&#160;plus&#160;three&#160;specialists.&#160;Assignment&#160;of&#160;a&#160;role&#160;does&#160;not&#160;mean&#160;a&#160;separate&#160;agent&#160;is&#160;currently&#160;running.&#160;Specialists&#160;may&#160;execute&#160;in&#160;successive&#160;waves;&#160;independent&#160;review&#160;must&#160;remain&#160;separate&#160;from&#160;implementation&#160;of&#160;the&#160;reviewed&#160;surface.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>&#124;&#160;Role&#160;ID&#160;&#124;&#160;Role&#160;/&#160;Alpha&#160;responsibility&#160;&#124;&#160;Planned&#160;wave&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L8"></a>8 | <code>&#124;---&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L9"></a>9 | <code>&#124;&#160;tony_cad&#160;&#124;&#160;Project&#160;manager;&#160;scope,&#160;architecture&#160;contracts,&#160;integration&#160;and&#160;evidence-backed&#160;completion&#160;&#124;&#160;All&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L10"></a>10 | <code>&#124;&#160;integration_scout&#160;&#124;&#160;Verify&#160;SDK/addon&#160;versions,&#160;installation&#160;and&#160;license&#160;provenance&#160;&#124;&#160;Foundation/integration&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L11"></a>11 | <code>&#124;&#160;cad_asset_scout&#160;&#124;&#160;Locate&#160;accessible&#160;terminal-visible&#160;vendor&#160;assets;&#160;coordinate&#160;access&#160;failures&#160;with&#160;user&#160;&#124;&#160;Assets&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L12"></a>12 | <code>&#124;&#160;python_guy&#160;&#124;&#160;Pure&#160;Python&#160;domain&#160;logic,&#160;identity,&#160;graph&#160;validation&#160;and&#160;engineering&#160;services&#160;&#124;&#160;Domain&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L13"></a>13 | <code>&#124;&#160;gui_expert&#160;&#124;&#160;PySide&#160;dialogs,&#160;task&#160;panels,&#160;ViewProviders,&#160;forms&#160;and&#160;I/O&#160;manager&#160;&#124;&#160;FreeCAD/UI&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L14"></a>14 | <code>&#124;&#160;backend_guy&#160;&#124;&#160;Transactions,&#160;command&#160;plumbing,&#160;serialization,&#160;persistence&#160;and&#160;export&#160;adapters&#160;&#124;&#160;Domain/integration&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L15"></a>15 | <code>&#124;&#160;schema_guy&#160;&#124;&#160;Data&#160;contracts,&#160;schema/migrations,&#160;structured-format&#160;validation&#160;&#124;&#160;Foundation/domain&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L16"></a>16 | <code>&#124;&#160;web_interface_guy&#160;&#124;&#160;ACTIVE:&#160;portable&#160;submission/review&#160;UI&#160;and&#160;optional&#160;authenticated&#160;service;&#160;hosted&#160;deployment&#160;no&#160;longer&#160;required&#160;&#124;&#160;Service&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L17"></a>17 | <code>&#124;&#160;cad_asset_importer&#160;&#124;&#160;Normalize&#160;STEP/IGES/FCStd&#160;and&#160;electro&#160;metadata;&#160;manual&#160;mapping&#160;fallback&#160;&#124;&#160;Assets&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L18"></a>18 | <code>&#124;&#160;panel_builder&#160;&#124;&#160;Native&#160;panel/rail/DIN-daughter&#160;placement,&#160;ducts/strips&#160;and&#160;typed&#160;components&#160;&#124;&#160;Physical&#160;model&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L19"></a>19 | <code>&#124;&#160;qa_guy&#160;&#124;&#160;Independent&#160;correctness,&#160;security,&#160;persistence&#160;and&#160;documentation&#160;review&#160;&#124;&#160;Review&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L20"></a>20 | <code>&#124;&#160;freecad_guy&#160;&#124;&#160;Native&#160;lifecycle,&#160;commands,&#160;GUI,&#160;transactions&#160;and&#160;FCStd&#160;acceptance&#160;&#124;&#160;FreeCAD/review&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L21"></a>21 | <code>&#124;&#160;controls_engineer_guy&#160;&#124;&#160;Joint&#160;requirements,&#160;engineering&#160;graph,&#160;wire-table&#160;verification,&#160;catalog&#160;and&#160;output&#160;truthfulness&#160;&#124;&#160;All&#160;engineering/review&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L22"></a>22 | <code>&#124;&#160;docu_nerd&#160;&#124;&#160;Architecture/spec/plan&#160;and&#160;public&#160;API&#160;documentation&#160;fidelity&#160;&#124;&#160;All/docs&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L23"></a>23 | <code>&#124;&#160;historian&#160;&#124;&#160;Changelog&#160;and&#160;why-decisions&#160;history&#160;&#124;&#160;All/docs&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L24"></a>24 | <code>&#124;&#160;readme_guy&#160;&#124;&#160;Installation,&#160;repository&#160;discovery&#160;and&#160;quick-start&#160;&#124;&#160;Docs/handoff&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L25"></a>25 | <code>&#124;&#160;manual_guy&#160;&#124;&#160;End-user&#160;tutorials&#160;and&#160;actual&#160;GUI&#160;acceptance&#160;evidence&#160;&#124;&#160;UI/review/docs&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L26"></a>26 | <code>&#124;&#160;iec_electrical_standards_sme&#160;&#124;&#160;IEC&#160;naming/symbols&#160;and&#160;applicable&#160;IEC&#160;source&#160;interpretation&#160;&#124;&#160;Engineering&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L27"></a>27 | <code>&#124;&#160;nfpa_jic_standards_sme&#160;&#124;&#160;NFPA&#160;79/JIC&#160;and&#160;US&#160;profile&#160;interpretation;&#160;distinguish&#160;IEC&#160;conventions&#160;&#124;&#160;Engineering&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L28"></a>28 | <code>&#124;&#160;siemens_s7_1200_sme&#160;&#124;&#160;Classic/G2&#160;family&#160;boundaries,&#160;actual&#160;catalog&#160;compatibility&#160;and&#160;sizing&#160;constraints&#160;&#124;&#160;Catalog/configuration&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L29"></a>29 | <code>&#124;&#160;freecad_api_sme&#160;&#124;&#160;FeaturePython,&#160;Addon&#160;Manager&#160;and&#160;Cables&#160;API&#160;consultation&#160;&#124;&#160;Foundation/integration&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L30"></a>30 | <code>&#124;&#160;standards_adapter_sme&#160;&#124;&#160;Official&#160;structured-format&#160;contract&#160;review&#160;where&#160;used&#160;&#124;&#160;Serialization&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L31"></a>31 | <code>&#124;&#160;competitor_format_adapter_sme&#160;&#124;&#160;Proprietary&#160;compatibility&#160;review;&#160;real-tool&#160;evidence&#160;before&#160;any&#160;claim&#160;&#124;&#160;Bounded&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L32"></a>32 | <code>&#124;&#160;conductor_sizing_code_sme&#160;&#124;&#160;Conductor/load/ambient/voltage-drop/fault&#160;inputs&#160;and&#160;source-backed&#160;sizing&#160;&#124;&#160;Engineering&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L33"></a>33 | <code>&#124;&#160;circuit_protection_sme&#160;&#124;&#160;Breaker/fuse/overload/coordination/SCCR;&#160;joint&#160;motor&#160;review&#160;&#124;&#160;Engineering&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L34"></a>34 | <code>&#124;&#160;motor_sizing_sme&#160;&#124;&#160;Motor/VFD/servo&#160;branch&#160;and&#160;overload&#160;sizing;&#160;joint&#160;protection&#160;review&#160;&#124;&#160;Engineering&#160;consultation&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L35"></a>35 | <code>&#124;&#160;vendor_catalog_sme&#160;&#124;&#160;Exact&#160;variant,&#160;current&#160;source,&#160;CAD/electro&#160;assets&#160;and&#160;permitted&#160;access&#160;&#124;&#160;Catalog/assets&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L36"></a>36 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L37"></a>37 | <code>##&#160;Coordination&#160;rules</code> | Starts the section “Coordination rules”. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>-&#160;Consult&#160;Vendor&#160;Catalog&#160;SME&#160;before&#160;acquiring&#160;a&#160;new&#160;vendor&#160;variant.&#160;Preserve&#160;credentials&#160;outside&#160;source&#160;control;&#160;use&#160;permitted&#160;access;&#160;check&#160;redistribution&#160;rights.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code>-&#160;Asset&#160;expectation&#160;is&#160;electro-enhanced&#160;terminal&#160;geometry/metadata&#160;where&#160;available,&#160;not&#160;arbitrary&#160;recognition.&#160;Never&#160;silently&#160;claim&#160;missing&#160;semantics&#160;were&#160;imported.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L41"></a>41 | <code>-&#160;Every&#160;DIN-compatible&#160;clipped&#160;component&#160;is&#160;owned&#160;by&#160;its&#160;specific&#160;DIN&#160;rail;&#160;electrical&#160;identities&#160;survive&#160;reparenting.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L42"></a>42 | <code>-&#160;Motor&#160;and&#160;protection&#160;sizing&#160;requires&#160;both&#160;corresponding&#160;SMEs.&#160;Record&#160;source&#160;title/date/locator,&#160;conclusion,&#160;uncertainty&#160;and&#160;reviewer&#160;disposition.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L43"></a>43 | <code>-&#160;Controls&#160;Engineer&#160;Guy&#160;verifies&#160;software-populated&#160;wire&#160;schedules;&#160;the&#160;user&#160;reviews&#160;safety&#160;in&#160;consultation&#160;with&#160;that&#160;role.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;QA&#160;Guy&#160;and&#160;Controls&#160;Engineer&#160;Guy&#160;are&#160;release-review&#160;roles.&#160;SME&#160;consultation&#160;does&#160;not&#160;itself&#160;approve&#160;construction,&#160;safety&#160;or&#160;compliance.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;Preserve&#160;the&#160;older&#160;checkout&#160;with&#160;its&#160;uncommitted&#160;work.&#160;Only&#160;verified&#160;reusable&#160;components&#160;may&#160;be&#160;copied&#160;into&#160;Alpha&#160;with&#160;provenance.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>-&#160;Hosted&#160;service&#160;availability,&#160;dependency&#160;integration&#160;and&#160;manual&#160;FreeCAD&#160;acceptance&#160;are&#160;demonstrated&#160;separately&#160;from&#160;pure-Python&#160;tests.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code>-&#160;Completion&#160;requires&#160;all&#160;original&#160;feature&#160;families,&#160;not&#160;only&#160;the&#160;conveyor&#160;baseline&#160;or&#160;working&#160;toolbar.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L48"></a>48 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L49"></a>49 | <code>##&#160;Owner-requested&#160;extension&#160;—&#160;Digital&#160;Design</code> | Starts the section “Owner-requested extension — Digital Design”. |
| <a id="L50"></a>50 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L51"></a>51 | <code>The&#160;owner&#160;added&#160;**Digital&#160;Design**&#160;during&#160;implementation.&#160;This&#160;is&#160;an&#160;additional</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L52"></a>52 | <code>role&#160;beyond&#160;the&#160;inherited&#160;27-role&#160;roster.&#160;It&#160;owns&#160;original&#160;toolbar/preference&#160;SVG</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L53"></a>53 | <code>artwork,&#160;current&#160;FreeCAD&#160;aesthetic&#160;matching,&#160;24px-primary&#160;multi-size&#160;review&#160;and</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L54"></a>54 | <code>asset&#160;provenance.&#160;GUI&#160;Expert&#160;owns&#160;bindings;&#160;QA&#160;owns&#160;native/resource&#160;verification.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L55"></a>55 | <code>Persistent&#160;definition:&#160;[Digital&#160;Design&#160;role](agents/digital_design/ROLE.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L56"></a>56 | <code>Delivered&#160;design&#160;and&#160;mapping:&#160;[Icon&#160;design](ICON_DESIGN.md).</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
