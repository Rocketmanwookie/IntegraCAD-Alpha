# catalogs/index.json

[Original file](../../../../catalogs/index.json) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Declares the modular Sourced Hardware Catalog manifest, subsystem slice order, and explicit open_catalog_gaps for unpopulated Control Panel Standard roles.

Source SHA-256: `b59f1623d05f67a47ed63f58708f7b0889895ac67fec9f6b304480b7ef73b0ca`. Size: 2,441 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [catalogs/controlled_loads_protection_32.json](controlled_loads_protection_32.json.md) — literal reference on line 81.
- [catalogs/din_rail_accessory.json](din_rail_accessory.json.md) — literal reference on line 83.
- [catalogs/distribution_relay_protection_32.json](distribution_relay_protection_32.json.md) — literal reference on line 85.
- [catalogs/enclosure_mounting.json](enclosure_mounting.json.md) — literal reference on line 78.
- [catalogs/hmi_network.json](hmi_network.json.md) — literal reference on line 77.
- [catalogs/io_fuse_gap_roles_32.json](io_fuse_gap_roles_32.json.md) — literal reference on line 86.
- [catalogs/pilot_stack_safety_3sk.json](pilot_stack_safety_3sk.json.md) — literal reference on line 79.
- [catalogs/power_control.json](power_control.json.md) — literal reference on line 84.
- [catalogs/power_supply.json](power_supply.json.md) — literal reference on line 76.
- [catalogs/s7_1200_g2.json](s7_1200_g2.json.md) — literal reference on line 75.
- [catalogs/safety_ground_issue33.json](safety_ground_issue33.json.md) — literal reference on line 82.
- [catalogs/terminal_grounding_spd.json](terminal_grounding_spd.json.md) — literal reference on line 80.

Incoming imports and literal references from other scanned files:

- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 79.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;manifest_version&quot;:&#160;1,</code> | Defines the manifest_version field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;description&quot;:&#160;&quot;IntegraCAD&#160;Alpha&#160;modular&#160;Sourced&#160;Hardware&#160;Catalog&#160;manifest.&#160;Entries&#160;carry&#160;explicit&#160;manufacturer&#160;provenance&#160;and&#160;review_status=&#x27;needs_review&#x27;;&#160;unverified&#160;UL&#160;508A,&#160;SCCR,&#160;Hazardous&#160;Location,&#160;or&#160;safety&#160;ratings&#160;remain&#160;explicitly&#160;unresolved&#160;until&#160;qualified&#160;engineering&#160;review.&quot;,</code> | Defines the description field under item with the literal value shown here. |
| <a id="L4"></a>4 | <code>&#160;&#160;&quot;scope&quot;:&#160;{</code> | Defines the scope field under item: starts a nested object. |
| <a id="L5"></a>5 | <code>&#160;&#160;&#160;&#160;&quot;policy&quot;:&#160;&quot;Acceptance&#160;documentation&#160;seed&#160;metadata&#160;only;&#160;not&#160;an&#160;engineer-approved&#160;parts&#160;list&#160;or&#160;certified&#160;compliance&#160;inventory.&quot;,</code> | Defines the policy field under item.scope with the literal value shown here. |
| <a id="L6"></a>6 | <code>&#160;&#160;&#160;&#160;&quot;siemens_plc_generation_segregation&quot;:&#160;&quot;S7-1200&#160;G2&#160;and&#160;S7-1200&#160;Classic&#160;hardware&#160;are&#160;strictly&#160;segregated.&quot;,</code> | Defines the siemens_plc_generation_segregation field under item.scope with the literal value shown here. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&quot;populated_roles&quot;:&#160;[</code> | Defines the populated_roles field under item.scope: starts a list of values/records. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;plc_cpu&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;plc_module&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;power_supply&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;hmi&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;network_switch&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;enclosure&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;backplate&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;pushbutton&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;indicator&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;stack_light&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;safety_controller&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;terminal_strip&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;wire_duct&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;ground_terminal&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;spd&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;disconnect&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;interlock&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;circuit_breaker&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;motor_starter&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;remote_io&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;fuse_assembly&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;contactor&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;overload_relay&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;vfd&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;safety_contactor&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;safety_device&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;ground_bar&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;din_rail&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;din_accessory&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;dc_ups&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;dc_circuit_protector&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;thermal_ac_hx&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;door_interface_port&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;power_distribution_block&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;supplementary_protector&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;relay&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&quot;open_catalog_gaps&quot;:&#160;[</code> | Defines the open_catalog_gaps field under item.scope: starts a list of values/records. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;cable_entry&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;fastener&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;enclosure_accessory&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;line_side_shroud&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;excepted_disconnect&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;power_monitor_relay&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;power_meter&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;soft_starter&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;servo_drive&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;drive_accessory&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;ssr&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;control_transformer&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;panel_utility&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;communications&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;signal_conditioner&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;network_gateway&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;thin_client&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;horn&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;conductor_material&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;cable_management&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;thermal_cooling&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;thermal_control&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;bonding_jumper&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;nameplate&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;wire_device_marker&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;documentation_kit&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L73"></a>73 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L74"></a>74 | <code>&#160;&#160;&quot;files&quot;:&#160;[</code> | Defines the files field under item: starts a list of values/records. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&quot;s7_1200_g2.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;&quot;power_supply.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;&quot;hmi_network.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L78"></a>78 | <code>&#160;&#160;&#160;&#160;&quot;enclosure_mounting.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L79"></a>79 | <code>&#160;&#160;&#160;&#160;&quot;pilot_stack_safety_3sk.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;&quot;terminal_grounding_spd.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;&quot;controlled_loads_protection_32.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;&#160;&quot;safety_ground_issue33.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;&quot;din_rail_accessory.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&quot;power_control.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&quot;distribution_relay_protection_32.json&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;&quot;io_fuse_gap_roles_32.json&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L87"></a>87 | <code>&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L88"></a>88 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
