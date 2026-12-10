# docs/evidence/2026-11-06-hardware-terminal-integration-qa.md

[Original file](../../../../evidence/2026-11-06-hardware-terminal-integration-qa.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Historical activity or verification record: Hardware browser and terminal integration QA — 2026-11-06. The companion lists its sections and direct file references.

Source SHA-256: `7074eedd4f8c6a35689fd84419042d04df8947dbc25a9aacf249ed9eb35003d4`. Size: 4,105 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [tests/freecad/integracad_hardware_terminal.FCMacro](../../tests/freecad/integracad_hardware_terminal.FCMacro.md) — literal reference on line 13.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

## Document sections

- Hardware browser and terminal integration QA — 2026-11-06
- Independently rerun checks
- Retained native evidence reviewed
- Toolbar and package qualification
- Remaining scope

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Hardware&#160;browser&#160;and&#160;terminal&#160;integration&#160;QA&#160;—&#160;2026-11-06</code> | Starts the section “Hardware browser and terminal integration QA — 2026-11-06”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>Independent&#160;source&#160;review&#160;at&#160;HEAD&#160;`eb12ce32fbbb2fb1ffd011b3461ac6425b9f0d1a`&#160;plus&#160;the&#160;current&#160;uncommitted&#160;integration&#160;changes.&#160;This&#160;is&#160;a&#160;bounded&#160;development&#160;acceptance&#160;check,&#160;not&#160;a&#160;complete&#160;engineering&#160;or&#160;release&#160;signoff.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Independently&#160;rerun&#160;checks</code> | Starts the section “Independently rerun checks”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>`python3&#160;-m&#160;unittest&#160;discover&#160;-s&#160;tests&#160;-p&#160;&lt;pattern&gt;&#160;-v`&#160;passed&#160;for&#160;`test_packaging.py`&#160;(3),&#160;`test_cad_contract.py`&#160;(10),&#160;`test_exports.py`&#160;(12),&#160;and&#160;`test_hardware_browser.py`&#160;(4):&#160;**29&#160;tests&#160;passed**.&#160;The&#160;backend&#160;builder&#160;separately&#160;reports&#160;the&#160;full&#160;164-test&#160;suite&#160;passed;&#160;that&#160;full&#160;count&#160;was&#160;not&#160;independently&#160;rerun&#160;in&#160;this&#160;pass.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L8"></a>8 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L9"></a>9 | <code>The&#160;bulk&#160;terminal&#160;command&#160;validates&#160;the&#160;entire&#160;JSON&#160;packet&#160;with&#160;`require_direction=True`&#160;before&#160;starting&#160;its&#160;import&#160;transaction.&#160;A&#160;missing&#160;source&#160;direction&#160;produces&#160;a&#160;manual-mapping&#160;instruction&#160;instead&#160;of&#160;silently&#160;persisting&#160;a&#160;default&#160;direction&#160;as&#160;manufacturer&#160;metadata.&#160;Complete&#160;vectors&#160;are&#160;normalized&#160;and&#160;retain&#160;explicit&#160;`mapping=metadata`&#160;and&#160;`direction_basis=metadata_supplied`&#160;provenance.&#160;The&#160;generic&#160;CPU&#160;category&#160;now&#160;requires&#160;both&#160;Siemens&#160;manufacturer&#160;identity&#160;and&#160;a&#160;recognized&#160;S7-1200&#160;family&#160;before&#160;creating&#160;the&#160;specialized&#160;Siemens&#160;kind.&#160;Hardware&#160;schedules&#160;include&#160;catalog-selected&#160;generic&#160;device&#160;instances&#160;while&#160;excluding&#160;ordinary&#160;field&#160;devices&#160;and&#160;library&#160;prototypes&#160;in&#160;the&#160;focused&#160;fixture.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L10"></a>10 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L11"></a>11 | <code>##&#160;Retained&#160;native&#160;evidence&#160;reviewed</code> | Starts the section “Retained native evidence reviewed”. |
| <a id="L12"></a>12 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L13"></a>13 | <code>Backend&#160;engineering&#160;executed&#160;the&#160;guarded&#160;repository&#160;macro&#160;`tests/freecad/integracad_hardware_terminal.FCMacro`&#160;in&#160;isolated&#160;FreeCAD&#160;1.1.4.&#160;I&#160;inspected&#160;the&#160;resulting&#160;`/tmp/integracad_hardware_terminal_lead.json`&#160;and&#160;corresponding&#160;retained&#160;macro:&#160;**22&#160;Boolean&#160;checks&#160;true,&#160;seven&#160;native&#160;forms,&#160;ok=true**.&#160;This&#160;includes&#160;the&#160;bulk&#160;mixed-packet&#160;rejection&#160;and&#160;supplied-direction&#160;provenance,&#160;generic&#160;CPU&#160;identity,&#160;metadata&#160;pin&#160;position,&#160;pin-name-only&#160;manual&#160;attribution,&#160;picked&#160;coordinates,&#160;remap&#160;identity/wiring,&#160;duplicate&#160;rejection,&#160;undo/redo,&#160;reopen,&#160;and&#160;three&#160;cleanup&#160;checks.&#160;It&#160;was&#160;not&#160;rerun&#160;here&#160;because&#160;the&#160;assigned&#160;procedure&#160;explicitly&#160;avoids&#160;duplicating&#160;the&#160;backend&#160;native&#160;run.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L14"></a>14 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L15"></a>15 | <code>The&#160;macro&#160;requires&#160;the&#160;isolated-process&#160;flag,&#160;refuses&#160;pre-existing&#160;open&#160;documents,&#160;restores&#160;patched&#160;hooks&#160;and&#160;the&#160;catalog&#160;preference,&#160;closes&#160;only&#160;documents&#160;it&#160;created/opened,&#160;and&#160;writes&#160;its&#160;report&#160;atomically.&#160;The&#160;fixture&#160;catalog&#160;and&#160;box&#160;STEP&#160;are&#160;explicitly&#160;synthetic;&#160;the&#160;geometry&#160;check&#160;does&#160;not&#160;establish&#160;Siemens&#160;vendor&#160;geometry&#160;or&#160;electro-enhanced&#160;export&#160;semantics.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L16"></a>16 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L17"></a>17 | <code>##&#160;Toolbar&#160;and&#160;package&#160;qualification</code> | Starts the section “Toolbar and package qualification”. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>Source&#160;order&#160;is&#160;verified:&#160;`commands.C.WORKFLOW`&#160;(the&#160;module&#160;constant&#160;`commands.WORKFLOW`)&#160;is&#160;Project&#160;→&#160;Import&#160;→&#160;Terminal&#160;→&#160;Signal&#160;→&#160;Circuit&#160;→&#160;Hardware&#160;→&#160;Panel&#160;→&#160;Wiring&#160;→&#160;Safety&#160;→&#160;Documents,&#160;and&#160;`Workbench.Initialize`&#160;passes&#160;that&#160;ordered&#160;list&#160;to&#160;`appendToolbar`.&#160;The&#160;native&#160;macro&#160;currently&#160;checks&#160;the&#160;list&#160;constant;&#160;it&#160;does&#160;**not**&#160;separately&#160;inspect&#160;runtime&#160;QAction&#160;order.&#160;Do&#160;not&#160;label&#160;this&#160;as&#160;a&#160;captured&#160;runtime-toolbar&#160;assertion.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>The&#160;source&#160;package&#160;clean-tree&#160;guard&#160;remains&#160;compatible&#160;and&#160;its&#160;three&#160;isolated&#160;regressions&#160;pass.&#160;Current&#160;uncommitted/untracked&#160;integration&#160;files&#160;prevent&#160;a&#160;fresh&#160;source&#160;Addon&#160;archive&#160;by&#160;design:&#160;commit&#160;the&#160;intended&#160;integration&#160;first,&#160;then&#160;build&#160;and&#160;verify&#160;a&#160;new&#160;archive&#160;and&#160;its&#160;BUILD_INFO&#160;commit.&#160;An&#160;older&#160;archive&#160;does&#160;not&#160;deliver&#160;these&#160;new&#160;files.&#160;Python&#160;sdist/wheel&#160;remains&#160;an&#160;unsupported&#160;developer&#160;artifact,&#160;not&#160;the&#160;complete&#160;FreeCAD&#160;Addon&#160;delivery.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L22"></a>22 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L23"></a>23 | <code>##&#160;Remaining&#160;scope</code> | Starts the section “Remaining scope”. |
| <a id="L24"></a>24 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L25"></a>25 | <code>No&#160;independently&#160;confirmed&#160;new&#160;release-blocking&#160;regression&#160;was&#160;found&#160;in&#160;these&#160;focused&#160;changes.&#160;Keep&#160;broader&#160;R43/R44&#160;invalid-owner,&#160;cancel/empty-category,&#160;complete&#160;inventory&#160;and&#160;movement&#160;cases&#160;open&#160;until&#160;demonstrated.&#160;Real&#160;manufacturer&#160;terminal&#160;semantics&#160;remain&#160;unverified;&#160;the&#160;committed&#160;import-format&#160;report&#160;still&#160;has&#160;IGES&#160;0&#160;objects/0&#160;volume&#160;and&#160;ok=false.&#160;Source-backed&#160;engineering&#160;rule&#160;content,&#160;complete&#160;accessory&#160;catalogs,&#160;machine/safety&#160;validation,&#160;and&#160;final&#160;fabrication&#160;review&#160;are&#160;not&#160;established&#160;by&#160;these&#160;test&#160;counts.&#160;Existing&#160;documentation&#160;that&#160;still&#160;cites&#160;14&#160;native&#160;checks/five&#160;forms&#160;or&#160;a&#160;pending&#160;pin-name&#160;fix&#160;should&#160;be&#160;reconciled&#160;with&#160;the&#160;latest&#160;bounded&#160;evidence&#160;rather&#160;than&#160;treated&#160;as&#160;the&#160;latest&#160;state.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
