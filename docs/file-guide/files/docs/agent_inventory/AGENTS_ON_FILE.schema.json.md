# docs/agent_inventory/AGENTS_ON_FILE.schema.json

[Original file](../../../../agent_inventory/AGENTS_ON_FILE.schema.json) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

JSON Schema describing the permitted structure and required fields of the agent inventory.

Source SHA-256: `3aa4c6ed9dcb0a70992637883cf33a0632f92457a12e2bf738858aa7455f8b62`. Size: 4,323 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/__init__.py](../../integracad/__init__.py.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

- [docs/agent_inventory/README.md](README.md.md) — literal reference on line 12.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>{</code> | Starts a JSON object (named fields). |
| <a id="L2"></a>2 | <code>&#160;&#160;&quot;$schema&quot;:&#160;&quot;https://json-schema.org/draft/2020-12/schema&quot;,</code> | Defines the $schema field under item with the literal value shown here. |
| <a id="L3"></a>3 | <code>&#160;&#160;&quot;$id&quot;:&#160;&quot;urn:integracad:agent-inventory:schema:1&quot;,</code> | Defines the $id field under item with the literal value shown here. |
| <a id="L4"></a>4 | <code>&#160;&#160;&quot;title&quot;:&#160;&quot;IntegraCAD&#160;Alpha&#160;Agent&#160;Inventory&quot;,</code> | Defines the title field under item with the literal value shown here. |
| <a id="L5"></a>5 | <code>&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;,</code> | Defines the type field under item with the literal value shown here. |
| <a id="L6"></a>6 | <code>&#160;&#160;&quot;required&quot;:&#160;[</code> | Defines the required field under item: starts a list of values/records. |
| <a id="L7"></a>7 | <code>&#160;&#160;&#160;&#160;&quot;schema_version&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L8"></a>8 | <code>&#160;&#160;&#160;&#160;&quot;generated_at&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L9"></a>9 | <code>&#160;&#160;&#160;&#160;&quot;project&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&quot;agent_roles&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&quot;runtime_instances&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&quot;workflow_order&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&quot;current_evidence&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&quot;remaining_items&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L15"></a>15 | <code>&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L16"></a>16 | <code>&#160;&#160;&quot;properties&quot;:&#160;{</code> | Defines the properties field under item: starts a nested object. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&quot;schema_version&quot;:&#160;{</code> | Defines the schema_version field under item.properties: starts a nested object. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;const&quot;:&#160;1</code> | Defines the const field under item.properties.schema_version with the literal value shown here. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&quot;generated_at&quot;:&#160;{</code> | Defines the generated_at field under item.properties: starts a nested object. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;,</code> | Defines the type field under item.properties.generated_at with the literal value shown here. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;format&quot;:&#160;&quot;date&quot;</code> | Defines the format field under item.properties.generated_at with the literal value shown here. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&quot;project&quot;:&#160;{</code> | Defines the project field under item.properties: starts a nested object. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;,</code> | Defines the type field under item.properties.project with the literal value shown here. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;required&quot;:&#160;[</code> | Defines the required field under item.properties.project: starts a list of values/records. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;name&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;repository&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;checkpoint&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;record_authority&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;properties&quot;:&#160;{</code> | Defines the properties field under item.properties.project: starts a nested object. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;name&quot;:&#160;{</code> | Defines the name field under item.properties.project.properties: starts a nested object. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.project.properties.name with the literal value shown here. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;repository&quot;:&#160;{</code> | Defines the repository field under item.properties.project.properties: starts a nested object. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.project.properties.repository with the literal value shown here. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;checkpoint&quot;:&#160;{</code> | Defines the checkpoint field under item.properties.project.properties: starts a nested object. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.project.properties.checkpoint with the literal value shown here. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;record_authority&quot;:&#160;{</code> | Defines the record_authority field under item.properties.project.properties: starts a nested object. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.project.properties.record_authority with the literal value shown here. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;additionalProperties&quot;:&#160;true</code> | Defines the additionalProperties field under item.properties.project with the literal value shown here. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&quot;agent_roles&quot;:&#160;{</code> | Defines the agent_roles field under item.properties: starts a nested object. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;array&quot;,</code> | Defines the type field under item.properties.agent_roles with the literal value shown here. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;items&quot;:&#160;{</code> | Defines the items field under item.properties.agent_roles: starts a nested object. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;$ref&quot;:&#160;&quot;#/$defs/role&quot;</code> | Defines the $ref field under item.properties.agent_roles.items with the literal value shown here. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&quot;runtime_instances&quot;:&#160;{</code> | Defines the runtime_instances field under item.properties: starts a nested object. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;array&quot;,</code> | Defines the type field under item.properties.runtime_instances with the literal value shown here. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;items&quot;:&#160;{</code> | Defines the items field under item.properties.runtime_instances: starts a nested object. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;$ref&quot;:&#160;&quot;#/$defs/runtime&quot;</code> | Defines the $ref field under item.properties.runtime_instances.items with the literal value shown here. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&quot;workflow_order&quot;:&#160;{</code> | Defines the workflow_order field under item.properties: starts a nested object. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;array&quot;,</code> | Defines the type field under item.properties.workflow_order with the literal value shown here. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;items&quot;:&#160;{</code> | Defines the items field under item.properties.workflow_order: starts a nested object. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.workflow_order.items with the literal value shown here. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&quot;current_evidence&quot;:&#160;{</code> | Defines the current_evidence field under item.properties: starts a nested object. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;</code> | Defines the type field under item.properties.current_evidence with the literal value shown here. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&quot;remaining_items&quot;:&#160;{</code> | Defines the remaining_items field under item.properties: starts a nested object. |
| <a id="L70"></a>70 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;array&quot;,</code> | Defines the type field under item.properties.remaining_items with the literal value shown here. |
| <a id="L71"></a>71 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;items&quot;:&#160;{</code> | Defines the items field under item.properties.remaining_items: starts a nested object. |
| <a id="L72"></a>72 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;$ref&quot;:&#160;&quot;#/$defs/remaining&quot;</code> | Defines the $ref field under item.properties.remaining_items.items with the literal value shown here. |
| <a id="L73"></a>73 | <code>&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L74"></a>74 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L75"></a>75 | <code>&#160;&#160;&#160;&#160;&quot;workspace_note&quot;:&#160;{</code> | Defines the workspace_note field under item.properties: starts a nested object. |
| <a id="L76"></a>76 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.properties.workspace_note with the literal value shown here. |
| <a id="L77"></a>77 | <code>&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L78"></a>78 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L79"></a>79 | <code>&#160;&#160;&quot;$defs&quot;:&#160;{</code> | Defines the $defs field under item: starts a nested object. |
| <a id="L80"></a>80 | <code>&#160;&#160;&#160;&#160;&quot;role&quot;:&#160;{</code> | Defines the role field under item.$defs: starts a nested object. |
| <a id="L81"></a>81 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;,</code> | Defines the type field under item.$defs.role with the literal value shown here. |
| <a id="L82"></a>82 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;required&quot;:&#160;[</code> | Defines the required field under item.$defs.role: starts a list of values/records. |
| <a id="L83"></a>83 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;agent_id&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L84"></a>84 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;display_name&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L85"></a>85 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;record_type&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L86"></a>86 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;source&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L87"></a>87 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;layer&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L88"></a>88 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;planned_wave&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L89"></a>89 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;reports_to&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L90"></a>90 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;roster_state&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L91"></a>91 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;responsibility&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L92"></a>92 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L93"></a>93 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;properties&quot;:&#160;{</code> | Defines the properties field under item.$defs.role: starts a nested object. |
| <a id="L94"></a>94 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;agent_id&quot;:&#160;{</code> | Defines the agent_id field under item.$defs.role.properties: starts a nested object. |
| <a id="L95"></a>95 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;,</code> | Defines the type field under item.$defs.role.properties.agent_id with the literal value shown here. |
| <a id="L96"></a>96 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;pattern&quot;:&#160;&quot;^[a-z0-9_]+$&quot;</code> | Defines the pattern field under item.$defs.role.properties.agent_id with the literal value shown here. |
| <a id="L97"></a>97 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L98"></a>98 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;display_name&quot;:&#160;{</code> | Defines the display_name field under item.$defs.role.properties: starts a nested object. |
| <a id="L99"></a>99 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.display_name with the literal value shown here. |
| <a id="L100"></a>100 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L101"></a>101 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;record_type&quot;:&#160;{</code> | Defines the record_type field under item.$defs.role.properties: starts a nested object. |
| <a id="L102"></a>102 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;const&quot;:&#160;&quot;role&quot;</code> | Defines the const field under item.$defs.role.properties.record_type with the literal value shown here. |
| <a id="L103"></a>103 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L104"></a>104 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;source&quot;:&#160;{</code> | Defines the source field under item.$defs.role.properties: starts a nested object. |
| <a id="L105"></a>105 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.source with the literal value shown here. |
| <a id="L106"></a>106 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L107"></a>107 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;layer&quot;:&#160;{</code> | Defines the layer field under item.$defs.role.properties: starts a nested object. |
| <a id="L108"></a>108 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.layer with the literal value shown here. |
| <a id="L109"></a>109 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L110"></a>110 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;planned_wave&quot;:&#160;{</code> | Defines the planned_wave field under item.$defs.role.properties: starts a nested object. |
| <a id="L111"></a>111 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.planned_wave with the literal value shown here. |
| <a id="L112"></a>112 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L113"></a>113 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;reports_to&quot;:&#160;{</code> | Defines the reports_to field under item.$defs.role.properties: starts a nested object. |
| <a id="L114"></a>114 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;[</code> | Defines the type field under item.$defs.role.properties.reports_to: starts a list of values/records. |
| <a id="L115"></a>115 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;string&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L116"></a>116 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;null&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L117"></a>117 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L118"></a>118 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L119"></a>119 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;roster_state&quot;:&#160;{</code> | Defines the roster_state field under item.$defs.role.properties: starts a nested object. |
| <a id="L120"></a>120 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.roster_state with the literal value shown here. |
| <a id="L121"></a>121 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L122"></a>122 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;planned_effort_percent&quot;:&#160;{</code> | Defines the planned_effort_percent field under item.$defs.role.properties: starts a nested object. |
| <a id="L123"></a>123 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;[</code> | Defines the type field under item.$defs.role.properties.planned_effort_percent: starts a list of values/records. |
| <a id="L124"></a>124 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;number&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L125"></a>125 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;null&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L126"></a>126 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L127"></a>127 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;minimum&quot;:&#160;0,</code> | Defines the minimum field under item.$defs.role.properties.planned_effort_percent with the literal value shown here. |
| <a id="L128"></a>128 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;maximum&quot;:&#160;100</code> | Defines the maximum field under item.$defs.role.properties.planned_effort_percent with the literal value shown here. |
| <a id="L129"></a>129 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L130"></a>130 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;responsibility&quot;:&#160;{</code> | Defines the responsibility field under item.$defs.role.properties: starts a nested object. |
| <a id="L131"></a>131 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.responsibility with the literal value shown here. |
| <a id="L132"></a>132 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L133"></a>133 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;scope_notes&quot;:&#160;{</code> | Defines the scope_notes field under item.$defs.role.properties: starts a nested object. |
| <a id="L134"></a>134 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.role.properties.scope_notes with the literal value shown here. |
| <a id="L135"></a>135 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L136"></a>136 | <code>&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L137"></a>137 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;additionalProperties&quot;:&#160;false</code> | Defines the additionalProperties field under item.$defs.role with the literal value shown here. |
| <a id="L138"></a>138 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L139"></a>139 | <code>&#160;&#160;&#160;&#160;&quot;runtime&quot;:&#160;{</code> | Defines the runtime field under item.$defs: starts a nested object. |
| <a id="L140"></a>140 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;,</code> | Defines the type field under item.$defs.runtime with the literal value shown here. |
| <a id="L141"></a>141 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;required&quot;:&#160;[</code> | Defines the required field under item.$defs.runtime: starts a list of values/records. |
| <a id="L142"></a>142 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;agent_id&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L143"></a>143 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;display_name&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L144"></a>144 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;runtime_path&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L145"></a>145 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;role_id&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L146"></a>146 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;thread_status&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L147"></a>147 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;work_summary&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L148"></a>148 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;last_evidence&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L149"></a>149 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L150"></a>150 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;properties&quot;:&#160;{</code> | Defines the properties field under item.$defs.runtime: starts a nested object. |
| <a id="L151"></a>151 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;agent_id&quot;:&#160;{</code> | Defines the agent_id field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L152"></a>152 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.agent_id with the literal value shown here. |
| <a id="L153"></a>153 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L154"></a>154 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;display_name&quot;:&#160;{</code> | Defines the display_name field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L155"></a>155 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.display_name with the literal value shown here. |
| <a id="L156"></a>156 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L157"></a>157 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;runtime_path&quot;:&#160;{</code> | Defines the runtime_path field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L158"></a>158 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.runtime_path with the literal value shown here. |
| <a id="L159"></a>159 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L160"></a>160 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;role_id&quot;:&#160;{</code> | Defines the role_id field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L161"></a>161 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.role_id with the literal value shown here. |
| <a id="L162"></a>162 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L163"></a>163 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;thread_status&quot;:&#160;{</code> | Defines the thread_status field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L164"></a>164 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;enum&quot;:&#160;[</code> | Defines the enum field under item.$defs.runtime.properties.thread_status: starts a list of values/records. |
| <a id="L165"></a>165 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;active_at_last_snapshot&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L166"></a>166 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;completed&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L167"></a>167 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;completed_with_write_block&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L168"></a>168 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;credit_limited_after_handoff&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L169"></a>169 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;unknown&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L170"></a>170 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L171"></a>171 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L172"></a>172 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;work_summary&quot;:&#160;{</code> | Defines the work_summary field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L173"></a>173 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.work_summary with the literal value shown here. |
| <a id="L174"></a>174 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L175"></a>175 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;last_evidence&quot;:&#160;{</code> | Defines the last_evidence field under item.$defs.runtime.properties: starts a nested object. |
| <a id="L176"></a>176 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.runtime.properties.last_evidence with the literal value shown here. |
| <a id="L177"></a>177 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L178"></a>178 | <code>&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L179"></a>179 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;additionalProperties&quot;:&#160;false</code> | Defines the additionalProperties field under item.$defs.runtime with the literal value shown here. |
| <a id="L180"></a>180 | <code>&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L181"></a>181 | <code>&#160;&#160;&#160;&#160;&quot;remaining&quot;:&#160;{</code> | Defines the remaining field under item.$defs: starts a nested object. |
| <a id="L182"></a>182 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;object&quot;,</code> | Defines the type field under item.$defs.remaining with the literal value shown here. |
| <a id="L183"></a>183 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;required&quot;:&#160;[</code> | Defines the required field under item.$defs.remaining: starts a list of values/records. |
| <a id="L184"></a>184 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;id&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L185"></a>185 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;priority&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L186"></a>186 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;title&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L187"></a>187 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;details&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L188"></a>188 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;acceptance&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L189"></a>189 | <code>&#160;&#160;&#160;&#160;&#160;&#160;],</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L190"></a>190 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;properties&quot;:&#160;{</code> | Defines the properties field under item.$defs.remaining: starts a nested object. |
| <a id="L191"></a>191 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;id&quot;:&#160;{</code> | Defines the id field under item.$defs.remaining.properties: starts a nested object. |
| <a id="L192"></a>192 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.remaining.properties.id with the literal value shown here. |
| <a id="L193"></a>193 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L194"></a>194 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;priority&quot;:&#160;{</code> | Defines the priority field under item.$defs.remaining.properties: starts a nested object. |
| <a id="L195"></a>195 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;enum&quot;:&#160;[</code> | Defines the enum field under item.$defs.remaining.properties.priority: starts a list of values/records. |
| <a id="L196"></a>196 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;high&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L197"></a>197 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;medium&quot;,</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L198"></a>198 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;low&quot;</code> | Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions. |
| <a id="L199"></a>199 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;]</code> | Closes the current JSON array; a trailing comma separates it from the next entry. |
| <a id="L200"></a>200 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L201"></a>201 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;title&quot;:&#160;{</code> | Defines the title field under item.$defs.remaining.properties: starts a nested object. |
| <a id="L202"></a>202 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.remaining.properties.title with the literal value shown here. |
| <a id="L203"></a>203 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L204"></a>204 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;details&quot;:&#160;{</code> | Defines the details field under item.$defs.remaining.properties: starts a nested object. |
| <a id="L205"></a>205 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.remaining.properties.details with the literal value shown here. |
| <a id="L206"></a>206 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L207"></a>207 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;acceptance&quot;:&#160;{</code> | Defines the acceptance field under item.$defs.remaining.properties: starts a nested object. |
| <a id="L208"></a>208 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&quot;type&quot;:&#160;&quot;string&quot;</code> | Defines the type field under item.$defs.remaining.properties.acceptance with the literal value shown here. |
| <a id="L209"></a>209 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L210"></a>210 | <code>&#160;&#160;&#160;&#160;&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L211"></a>211 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&quot;additionalProperties&quot;:&#160;false</code> | Defines the additionalProperties field under item.$defs.remaining with the literal value shown here. |
| <a id="L212"></a>212 | <code>&#160;&#160;&#160;&#160;}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L213"></a>213 | <code>&#160;&#160;},</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
| <a id="L214"></a>214 | <code>&#160;&#160;&quot;additionalProperties&quot;:&#160;false</code> | Defines the additionalProperties field under item with the literal value shown here. |
| <a id="L215"></a>215 | <code>}</code> | Closes the current JSON object; a trailing comma separates it from the next entry. |
