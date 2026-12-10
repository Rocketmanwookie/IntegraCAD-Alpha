# workflow.toml

[Original file](../../../workflow.toml) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Describes the intended ten-stage workflow, inputs, outputs, forms, and tree layout. It is a declarative design document; no TOML reader is assumed to execute these stages.

Source SHA-256: `3860976af1bac7486a5976b7b848fc3997adba1baf39a8419c175ae2483ee0cc`. Size: 15,945 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/FILE_CLEANUP_AUDIT.md](docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 149.
- [docs/TOOLBAR_WORKFLOW.md](docs/TOOLBAR_WORKFLOW.md.md) — literal reference on line 7.
- [docs/WORKFLOW_ALIGNMENT.md](docs/WORKFLOW_ALIGNMENT.md.md) — literal reference on line 3.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 38.
- [tests/test_retired_modules.py](tests/test_retired_modules.py.md) — literal reference on line 11.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>[workbench]</code> | Selects the workbench settings table. |
| <a id="L2"></a>2 | <code>name&#160;=&#160;&quot;&quot;</code> | Sets name in workbench to &quot;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L3"></a>3 | <code>description&#160;=&#160;&quot;&quot;</code> | Sets description in workbench to &quot;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L4"></a>4 | <code>version&#160;=&#160;&quot;0.1.0&quot;</code> | Sets version in workbench to &quot;0.1.0&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L5"></a>5 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L6"></a>6 | <code>[workflow]</code> | Selects the workflow settings table. |
| <a id="L7"></a>7 | <code>name&#160;=&#160;&quot;&quot;</code> | Sets name in workflow to &quot;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L8"></a>8 | <code>entry&#160;=&#160;&quot;project_intake&quot;</code> | Sets entry in workflow to &quot;project_intake&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L9"></a>9 | <code>stages&#160;=&#160;[</code> | Sets stages in workflow to [. This is declarative data; its consumer decides how it is used. |
| <a id="L10"></a>10 | <code>&#160;&#160;&quot;project_intake&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L11"></a>11 | <code>&#160;&#160;&quot;io_definition&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L12"></a>12 | <code>&#160;&#160;&quot;managed_loads&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L13"></a>13 | <code>&#160;&#160;&quot;plc_configuration&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L14"></a>14 | <code>&#160;&#160;&quot;power_analysis&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L15"></a>15 | <code>&#160;&#160;&quot;enclosure_layout&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L16"></a>16 | <code>&#160;&#160;&quot;drawing_generation&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L17"></a>17 | <code>&#160;&#160;&quot;machine_placement&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L18"></a>18 | <code>&#160;&#160;&quot;wire_schedule&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L19"></a>19 | <code>&#160;&#160;&quot;bom&quot;,</code> | Continues the TOML value opened on a preceding line. |
| <a id="L20"></a>20 | <code>]</code> | Continues the TOML value opened on a preceding line. |
| <a id="L21"></a>21 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L22"></a>22 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L23"></a>23 | <code>#&#160;Stage&#160;1:&#160;Project&#160;Intake</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L24"></a>24 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L25"></a>25 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L26"></a>26 | <code>id&#160;=&#160;&quot;project_intake&quot;</code> | Sets id in stage to &quot;project_intake&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L27"></a>27 | <code>description&#160;=&#160;&quot;Collect&#160;project&#160;identity,&#160;contact,&#160;and&#160;available&#160;power&#160;information&quot;</code> | Sets description in stage to &quot;Collect project identity, contact, and available power information&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L28"></a>28 | <code>inputs&#160;=&#160;[]</code> | Sets inputs in stage to []. This is declarative data; its consumer decides how it is used. |
| <a id="L29"></a>29 | <code>outputs&#160;=&#160;[&quot;project_record&quot;,&#160;&quot;power_infeed&quot;]</code> | Sets outputs in stage to [&quot;project_record&quot;, &quot;power_infeed&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L30"></a>30 | <code>next&#160;=&#160;[&quot;io_definition&quot;]</code> | Sets next in stage to [&quot;io_definition&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L31"></a>31 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L32"></a>32 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L33"></a>33 | <code>id&#160;=&#160;&quot;project_name&quot;</code> | Sets id in stage.field to &quot;project_name&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L34"></a>34 | <code>label&#160;=&#160;&quot;Project&#160;Name&quot;</code> | Sets label in stage.field to &quot;Project Name&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L35"></a>35 | <code>group&#160;=&#160;&quot;project&quot;</code> | Sets group in stage.field to &quot;project&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L36"></a>36 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L37"></a>37 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L38"></a>38 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L39"></a>39 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L40"></a>40 | <code>id&#160;=&#160;&quot;location&quot;</code> | Sets id in stage.field to &quot;location&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L41"></a>41 | <code>label&#160;=&#160;&quot;Location&quot;</code> | Sets label in stage.field to &quot;Location&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L42"></a>42 | <code>group&#160;=&#160;&quot;project&quot;</code> | Sets group in stage.field to &quot;project&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L43"></a>43 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L44"></a>44 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L45"></a>45 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L46"></a>46 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L47"></a>47 | <code>id&#160;=&#160;&quot;contact_name&quot;</code> | Sets id in stage.field to &quot;contact_name&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L48"></a>48 | <code>label&#160;=&#160;&quot;Person&#160;of&#160;Contact&quot;</code> | Sets label in stage.field to &quot;Person of Contact&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L49"></a>49 | <code>group&#160;=&#160;&quot;contact&quot;</code> | Sets group in stage.field to &quot;contact&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L50"></a>50 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L51"></a>51 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L52"></a>52 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L53"></a>53 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L54"></a>54 | <code>id&#160;=&#160;&quot;contact_email&quot;</code> | Sets id in stage.field to &quot;contact_email&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L55"></a>55 | <code>label&#160;=&#160;&quot;Email&quot;</code> | Sets label in stage.field to &quot;Email&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L56"></a>56 | <code>group&#160;=&#160;&quot;contact&quot;</code> | Sets group in stage.field to &quot;contact&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L57"></a>57 | <code>type&#160;=&#160;&quot;email&quot;</code> | Sets type in stage.field to &quot;email&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L58"></a>58 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L59"></a>59 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L60"></a>60 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L61"></a>61 | <code>id&#160;=&#160;&quot;contact_phone&quot;</code> | Sets id in stage.field to &quot;contact_phone&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L62"></a>62 | <code>label&#160;=&#160;&quot;Phone&#160;Number&quot;</code> | Sets label in stage.field to &quot;Phone Number&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L63"></a>63 | <code>group&#160;=&#160;&quot;contact&quot;</code> | Sets group in stage.field to &quot;contact&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L64"></a>64 | <code>type&#160;=&#160;&quot;phone&quot;</code> | Sets type in stage.field to &quot;phone&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L65"></a>65 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L66"></a>66 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L67"></a>67 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L68"></a>68 | <code>id&#160;=&#160;&quot;supply_voltage&quot;</code> | Sets id in stage.field to &quot;supply_voltage&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L69"></a>69 | <code>label&#160;=&#160;&quot;Supply&#160;Voltage&quot;</code> | Sets label in stage.field to &quot;Supply Voltage&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L70"></a>70 | <code>group&#160;=&#160;&quot;power&quot;</code> | Sets group in stage.field to &quot;power&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L71"></a>71 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L72"></a>72 | <code>options&#160;=&#160;[&quot;110V&quot;,&#160;&quot;220V&quot;,&#160;&quot;480V&quot;]</code> | Sets options in stage.field to [&quot;110V&quot;, &quot;220V&quot;, &quot;480V&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L73"></a>73 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L74"></a>74 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L75"></a>75 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L76"></a>76 | <code>id&#160;=&#160;&quot;phase&quot;</code> | Sets id in stage.field to &quot;phase&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L77"></a>77 | <code>label&#160;=&#160;&quot;Phase&quot;</code> | Sets label in stage.field to &quot;Phase&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L78"></a>78 | <code>group&#160;=&#160;&quot;power&quot;</code> | Sets group in stage.field to &quot;power&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L79"></a>79 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L80"></a>80 | <code>options&#160;=&#160;[&quot;1ph&quot;,&#160;&quot;3ph&quot;]</code> | Sets options in stage.field to [&quot;1ph&quot;, &quot;3ph&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L81"></a>81 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L82"></a>82 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L83"></a>83 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L84"></a>84 | <code>id&#160;=&#160;&quot;supply_current&quot;</code> | Sets id in stage.field to &quot;supply_current&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L85"></a>85 | <code>label&#160;=&#160;&quot;Infeed&#160;Breaker&#160;Rating&quot;</code> | Sets label in stage.field to &quot;Infeed Breaker Rating&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L86"></a>86 | <code>group&#160;=&#160;&quot;power&quot;</code> | Sets group in stage.field to &quot;power&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L87"></a>87 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L88"></a>88 | <code>options&#160;=&#160;[&quot;25A&quot;,&#160;&quot;30A&quot;,&#160;&quot;50A&quot;,&#160;&quot;75A&quot;,&#160;&quot;90A&quot;,&#160;&quot;100A&quot;]</code> | Sets options in stage.field to [&quot;25A&quot;, &quot;30A&quot;, &quot;50A&quot;, &quot;75A&quot;, &quot;90A&quot;, &quot;100A&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L89"></a>89 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L90"></a>90 | <code>#&#160;Treated&#160;as&#160;the&#160;infeed&#160;circuit&#160;breaker&#160;rating;&#160;Stage&#160;5&#160;compares&#160;load&#160;against&#160;it</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L91"></a>91 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L92"></a>92 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L93"></a>93 | <code>id&#160;=&#160;&quot;frequency&quot;</code> | Sets id in stage.field to &quot;frequency&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L94"></a>94 | <code>label&#160;=&#160;&quot;Frequency&quot;</code> | Sets label in stage.field to &quot;Frequency&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L95"></a>95 | <code>group&#160;=&#160;&quot;power&quot;</code> | Sets group in stage.field to &quot;power&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L96"></a>96 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L97"></a>97 | <code>options&#160;=&#160;[&quot;60Hz&quot;,&#160;&quot;50Hz&quot;]</code> | Sets options in stage.field to [&quot;60Hz&quot;, &quot;50Hz&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L98"></a>98 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L99"></a>99 | <code>default&#160;=&#160;&quot;60Hz&quot;</code> | Sets default in stage.field to &quot;60Hz&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L100"></a>100 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L101"></a>101 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L102"></a>102 | <code>#&#160;Stage&#160;2:&#160;I/O&#160;Definition</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L103"></a>103 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L104"></a>104 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L105"></a>105 | <code>id&#160;=&#160;&quot;io_definition&quot;</code> | Sets id in stage to &quot;io_definition&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L106"></a>106 | <code>description&#160;=&#160;&quot;Define&#160;channel&#160;counts,&#160;then&#160;describe&#160;each&#160;I/O&#160;point&quot;</code> | Sets description in stage to &quot;Define channel counts, then describe each I/O point&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L107"></a>107 | <code>inputs&#160;=&#160;[&quot;project_record&quot;]</code> | Sets inputs in stage to [&quot;project_record&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L108"></a>108 | <code>outputs&#160;=&#160;[&quot;io_list&quot;]</code> | Sets outputs in stage to [&quot;io_list&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L109"></a>109 | <code>next&#160;=&#160;[&quot;managed_loads&quot;]</code> | Sets next in stage to [&quot;managed_loads&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L110"></a>110 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L111"></a>111 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L112"></a>112 | <code>id&#160;=&#160;&quot;ai_count&quot;</code> | Sets id in stage.field to &quot;ai_count&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L113"></a>113 | <code>label&#160;=&#160;&quot;Number&#160;of&#160;Analog&#160;Inputs&#160;(AI)&quot;</code> | Sets label in stage.field to &quot;Number of Analog Inputs (AI)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L114"></a>114 | <code>group&#160;=&#160;&quot;counts&quot;</code> | Sets group in stage.field to &quot;counts&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L115"></a>115 | <code>type&#160;=&#160;&quot;integer&quot;</code> | Sets type in stage.field to &quot;integer&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L116"></a>116 | <code>min&#160;=&#160;0</code> | Sets min in stage.field to 0. This is declarative data; its consumer decides how it is used. |
| <a id="L117"></a>117 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L118"></a>118 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L119"></a>119 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L120"></a>120 | <code>id&#160;=&#160;&quot;ao_count&quot;</code> | Sets id in stage.field to &quot;ao_count&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L121"></a>121 | <code>label&#160;=&#160;&quot;Number&#160;of&#160;Analog&#160;Outputs&#160;(AO)&quot;</code> | Sets label in stage.field to &quot;Number of Analog Outputs (AO)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L122"></a>122 | <code>group&#160;=&#160;&quot;counts&quot;</code> | Sets group in stage.field to &quot;counts&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L123"></a>123 | <code>type&#160;=&#160;&quot;integer&quot;</code> | Sets type in stage.field to &quot;integer&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L124"></a>124 | <code>min&#160;=&#160;0</code> | Sets min in stage.field to 0. This is declarative data; its consumer decides how it is used. |
| <a id="L125"></a>125 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L126"></a>126 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L127"></a>127 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L128"></a>128 | <code>id&#160;=&#160;&quot;di_count&quot;</code> | Sets id in stage.field to &quot;di_count&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L129"></a>129 | <code>label&#160;=&#160;&quot;Number&#160;of&#160;Digital&#160;Inputs&#160;(DI)&quot;</code> | Sets label in stage.field to &quot;Number of Digital Inputs (DI)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L130"></a>130 | <code>group&#160;=&#160;&quot;counts&quot;</code> | Sets group in stage.field to &quot;counts&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L131"></a>131 | <code>type&#160;=&#160;&quot;integer&quot;</code> | Sets type in stage.field to &quot;integer&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L132"></a>132 | <code>min&#160;=&#160;0</code> | Sets min in stage.field to 0. This is declarative data; its consumer decides how it is used. |
| <a id="L133"></a>133 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L134"></a>134 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L135"></a>135 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L136"></a>136 | <code>id&#160;=&#160;&quot;do_count&quot;</code> | Sets id in stage.field to &quot;do_count&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L137"></a>137 | <code>label&#160;=&#160;&quot;Number&#160;of&#160;Digital&#160;Outputs&#160;(DO)&quot;</code> | Sets label in stage.field to &quot;Number of Digital Outputs (DO)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L138"></a>138 | <code>group&#160;=&#160;&quot;counts&quot;</code> | Sets group in stage.field to &quot;counts&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L139"></a>139 | <code>type&#160;=&#160;&quot;integer&quot;</code> | Sets type in stage.field to &quot;integer&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L140"></a>140 | <code>min&#160;=&#160;0</code> | Sets min in stage.field to 0. This is declarative data; its consumer decides how it is used. |
| <a id="L141"></a>141 | <code>required&#160;=&#160;true</code> | Sets required in stage.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L142"></a>142 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L143"></a>143 | <code>#&#160;One&#160;entry&#160;is&#160;generated&#160;for&#160;each&#160;channel&#160;counted&#160;above.</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L144"></a>144 | <code>[stage.point]</code> | Selects the stage.point settings table. |
| <a id="L145"></a>145 | <code>repeat_for&#160;=&#160;[&quot;ai_count&quot;,&#160;&quot;ao_count&quot;,&#160;&quot;di_count&quot;,&#160;&quot;do_count&quot;]</code> | Sets repeat_for in stage.point to [&quot;ai_count&quot;, &quot;ao_count&quot;, &quot;di_count&quot;, &quot;do_count&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L146"></a>146 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L147"></a>147 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L148"></a>148 | <code>id&#160;=&#160;&quot;tag&quot;</code> | Sets id in stage.point.field to &quot;tag&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L149"></a>149 | <code>label&#160;=&#160;&quot;Tag&#160;/&#160;Name&quot;</code> | Sets label in stage.point.field to &quot;Tag / Name&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L150"></a>150 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.point.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L151"></a>151 | <code>required&#160;=&#160;true</code> | Sets required in stage.point.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L152"></a>152 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L153"></a>153 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L154"></a>154 | <code>id&#160;=&#160;&quot;io_type&quot;</code> | Sets id in stage.point.field to &quot;io_type&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L155"></a>155 | <code>label&#160;=&#160;&quot;I/O&#160;Type&quot;</code> | Sets label in stage.point.field to &quot;I/O Type&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L156"></a>156 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.point.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L157"></a>157 | <code>options&#160;=&#160;[&quot;AI&quot;,&#160;&quot;AO&quot;,&#160;&quot;DI&quot;,&#160;&quot;DO&quot;]</code> | Sets options in stage.point.field to [&quot;AI&quot;, &quot;AO&quot;, &quot;DI&quot;, &quot;DO&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L158"></a>158 | <code>required&#160;=&#160;true</code> | Sets required in stage.point.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L159"></a>159 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L160"></a>160 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L161"></a>161 | <code>id&#160;=&#160;&quot;polarity&quot;</code> | Sets id in stage.point.field to &quot;polarity&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L162"></a>162 | <code>label&#160;=&#160;&quot;Sink&#160;or&#160;Source&quot;</code> | Sets label in stage.point.field to &quot;Sink or Source&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L163"></a>163 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.point.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L164"></a>164 | <code>options&#160;=&#160;[&quot;sink&quot;,&#160;&quot;source&quot;]</code> | Sets options in stage.point.field to [&quot;sink&quot;, &quot;source&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L165"></a>165 | <code>required&#160;=&#160;true</code> | Sets required in stage.point.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L166"></a>166 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L167"></a>167 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L168"></a>168 | <code>id&#160;=&#160;&quot;wiring&quot;</code> | Sets id in stage.point.field to &quot;wiring&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L169"></a>169 | <code>label&#160;=&#160;&quot;Wiring&quot;</code> | Sets label in stage.point.field to &quot;Wiring&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L170"></a>170 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.point.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L171"></a>171 | <code>options&#160;=&#160;[&quot;1wire&quot;,&#160;&quot;2wire&quot;,&#160;&quot;3wire&quot;]</code> | Sets options in stage.point.field to [&quot;1wire&quot;, &quot;2wire&quot;, &quot;3wire&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L172"></a>172 | <code>required&#160;=&#160;true</code> | Sets required in stage.point.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L173"></a>173 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L174"></a>174 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L175"></a>175 | <code>id&#160;=&#160;&quot;signal&quot;</code> | Sets id in stage.point.field to &quot;signal&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L176"></a>176 | <code>label&#160;=&#160;&quot;Signal&#160;Description&quot;</code> | Sets label in stage.point.field to &quot;Signal Description&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L177"></a>177 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.point.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L178"></a>178 | <code>options&#160;=&#160;[&quot;0-10V&quot;,&#160;&quot;4-20mA&quot;,&#160;&quot;24VDC&quot;,&#160;&quot;120VAC&quot;,&#160;&quot;dry_contact&quot;]</code> | Sets options in stage.point.field to [&quot;0-10V&quot;, &quot;4-20mA&quot;, &quot;24VDC&quot;, &quot;120VAC&quot;, &quot;dry_contact&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L179"></a>179 | <code>required&#160;=&#160;true</code> | Sets required in stage.point.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L180"></a>180 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L181"></a>181 | <code>[[stage.point.field]]</code> | Starts another record in the stage.point.field array of tables. |
| <a id="L182"></a>182 | <code>id&#160;=&#160;&quot;description&quot;</code> | Sets id in stage.point.field to &quot;description&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L183"></a>183 | <code>label&#160;=&#160;&quot;Description&quot;</code> | Sets label in stage.point.field to &quot;Description&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L184"></a>184 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.point.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L185"></a>185 | <code>required&#160;=&#160;false</code> | Sets required in stage.point.field to false. This is declarative data; its consumer decides how it is used. |
| <a id="L186"></a>186 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L187"></a>187 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L188"></a>188 | <code>#&#160;Stage&#160;3:&#160;Managed&#160;Loads</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L189"></a>189 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L190"></a>190 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L191"></a>191 | <code>id&#160;=&#160;&quot;managed_loads&quot;</code> | Sets id in stage to &quot;managed_loads&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L192"></a>192 | <code>description&#160;=&#160;&quot;Define&#160;loads&#160;driven&#160;by&#160;a&#160;VFD,&#160;contactor,&#160;or&#160;driver&quot;</code> | Sets description in stage to &quot;Define loads driven by a VFD, contactor, or driver&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L193"></a>193 | <code>inputs&#160;=&#160;[&quot;project_record&quot;,&#160;&quot;power_infeed&quot;]</code> | Sets inputs in stage to [&quot;project_record&quot;, &quot;power_infeed&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L194"></a>194 | <code>outputs&#160;=&#160;[&quot;load_list&quot;]</code> | Sets outputs in stage to [&quot;load_list&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L195"></a>195 | <code>next&#160;=&#160;[&quot;plc_configuration&quot;]</code> | Sets next in stage to [&quot;plc_configuration&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L196"></a>196 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L197"></a>197 | <code>[[stage.load]]</code> | Starts another record in the stage.load array of tables. |
| <a id="L198"></a>198 | <code>repeat&#160;=&#160;true</code> | Sets repeat in stage.load to true. This is declarative data; its consumer decides how it is used. |
| <a id="L199"></a>199 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L200"></a>200 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L201"></a>201 | <code>id&#160;=&#160;&quot;tag&quot;</code> | Sets id in stage.load.field to &quot;tag&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L202"></a>202 | <code>label&#160;=&#160;&quot;Load&#160;Tag&#160;/&#160;Name&quot;</code> | Sets label in stage.load.field to &quot;Load Tag / Name&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L203"></a>203 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.load.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L204"></a>204 | <code>required&#160;=&#160;true</code> | Sets required in stage.load.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L205"></a>205 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L206"></a>206 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L207"></a>207 | <code>id&#160;=&#160;&quot;load_type&quot;</code> | Sets id in stage.load.field to &quot;load_type&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L208"></a>208 | <code>label&#160;=&#160;&quot;Load&#160;Type&quot;</code> | Sets label in stage.load.field to &quot;Load Type&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L209"></a>209 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.load.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L210"></a>210 | <code>options&#160;=&#160;[&quot;motor&quot;,&#160;&quot;heater&quot;,&#160;&quot;solenoid&quot;,&#160;&quot;valve&quot;,&#160;&quot;other&quot;]</code> | Sets options in stage.load.field to [&quot;motor&quot;, &quot;heater&quot;, &quot;solenoid&quot;, &quot;valve&quot;, &quot;other&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L211"></a>211 | <code>required&#160;=&#160;true</code> | Sets required in stage.load.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L212"></a>212 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L213"></a>213 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L214"></a>214 | <code>id&#160;=&#160;&quot;drive_method&quot;</code> | Sets id in stage.load.field to &quot;drive_method&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L215"></a>215 | <code>label&#160;=&#160;&quot;Driven&#160;By&quot;</code> | Sets label in stage.load.field to &quot;Driven By&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L216"></a>216 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.load.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L217"></a>217 | <code>options&#160;=&#160;[&quot;vfd&quot;,&#160;&quot;contactor&quot;,&#160;&quot;motor_starter&quot;,&#160;&quot;driver&quot;]</code> | Sets options in stage.load.field to [&quot;vfd&quot;, &quot;contactor&quot;, &quot;motor_starter&quot;, &quot;driver&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L218"></a>218 | <code>required&#160;=&#160;true</code> | Sets required in stage.load.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L219"></a>219 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L220"></a>220 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L221"></a>221 | <code>id&#160;=&#160;&quot;data_source&quot;</code> | Sets id in stage.load.field to &quot;data_source&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L222"></a>222 | <code>label&#160;=&#160;&quot;Motor&#160;/&#160;Load&#160;Data&#160;Source&quot;</code> | Sets label in stage.load.field to &quot;Motor / Load Data Source&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L223"></a>223 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.load.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L224"></a>224 | <code>options&#160;=&#160;[&quot;manual&quot;,&#160;&quot;datasheet&quot;]</code> | Sets options in stage.load.field to [&quot;manual&quot;, &quot;datasheet&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L225"></a>225 | <code>required&#160;=&#160;true</code> | Sets required in stage.load.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L226"></a>226 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L227"></a>227 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L228"></a>228 | <code>id&#160;=&#160;&quot;datasheet_file&quot;</code> | Sets id in stage.load.field to &quot;datasheet_file&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L229"></a>229 | <code>label&#160;=&#160;&quot;Datasheet&quot;</code> | Sets label in stage.load.field to &quot;Datasheet&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L230"></a>230 | <code>type&#160;=&#160;&quot;file&quot;</code> | Sets type in stage.load.field to &quot;file&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L231"></a>231 | <code>required&#160;=&#160;false</code> | Sets required in stage.load.field to false. This is declarative data; its consumer decides how it is used. |
| <a id="L232"></a>232 | <code>show_if&#160;=&#160;&quot;data_source&#160;==&#160;&#x27;datasheet&#x27;&quot;</code> | Sets show_if in stage.load.field to &quot;data_source == &#x27;datasheet&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L233"></a>233 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L234"></a>234 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L235"></a>235 | <code>id&#160;=&#160;&quot;power_rating&quot;</code> | Sets id in stage.load.field to &quot;power_rating&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L236"></a>236 | <code>label&#160;=&#160;&quot;Power&#160;Rating&#160;(HP&#160;or&#160;kW)&quot;</code> | Sets label in stage.load.field to &quot;Power Rating (HP or kW)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L237"></a>237 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.load.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L238"></a>238 | <code>show_if&#160;=&#160;&quot;data_source&#160;==&#160;&#x27;manual&#x27;&quot;</code> | Sets show_if in stage.load.field to &quot;data_source == &#x27;manual&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L239"></a>239 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L240"></a>240 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L241"></a>241 | <code>id&#160;=&#160;&quot;voltage&quot;</code> | Sets id in stage.load.field to &quot;voltage&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L242"></a>242 | <code>label&#160;=&#160;&quot;Rated&#160;Voltage&quot;</code> | Sets label in stage.load.field to &quot;Rated Voltage&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L243"></a>243 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.load.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L244"></a>244 | <code>show_if&#160;=&#160;&quot;data_source&#160;==&#160;&#x27;manual&#x27;&quot;</code> | Sets show_if in stage.load.field to &quot;data_source == &#x27;manual&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L245"></a>245 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L246"></a>246 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L247"></a>247 | <code>id&#160;=&#160;&quot;phase&quot;</code> | Sets id in stage.load.field to &quot;phase&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L248"></a>248 | <code>label&#160;=&#160;&quot;Phase&quot;</code> | Sets label in stage.load.field to &quot;Phase&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L249"></a>249 | <code>type&#160;=&#160;&quot;choice&quot;</code> | Sets type in stage.load.field to &quot;choice&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L250"></a>250 | <code>options&#160;=&#160;[&quot;1ph&quot;,&#160;&quot;3ph&quot;]</code> | Sets options in stage.load.field to [&quot;1ph&quot;, &quot;3ph&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L251"></a>251 | <code>show_if&#160;=&#160;&quot;data_source&#160;==&#160;&#x27;manual&#x27;&quot;</code> | Sets show_if in stage.load.field to &quot;data_source == &#x27;manual&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L252"></a>252 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L253"></a>253 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L254"></a>254 | <code>id&#160;=&#160;&quot;fla&quot;</code> | Sets id in stage.load.field to &quot;fla&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L255"></a>255 | <code>label&#160;=&#160;&quot;Full&#160;Load&#160;Amps&#160;(FLA)&quot;</code> | Sets label in stage.load.field to &quot;Full Load Amps (FLA)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L256"></a>256 | <code>type&#160;=&#160;&quot;float&quot;</code> | Sets type in stage.load.field to &quot;float&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L257"></a>257 | <code>show_if&#160;=&#160;&quot;data_source&#160;==&#160;&#x27;manual&#x27;&quot;</code> | Sets show_if in stage.load.field to &quot;data_source == &#x27;manual&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L258"></a>258 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L259"></a>259 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L260"></a>260 | <code>id&#160;=&#160;&quot;continuous&quot;</code> | Sets id in stage.load.field to &quot;continuous&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L261"></a>261 | <code>label&#160;=&#160;&quot;Continuous&#160;Duty&quot;</code> | Sets label in stage.load.field to &quot;Continuous Duty&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L262"></a>262 | <code>type&#160;=&#160;&quot;boolean&quot;</code> | Sets type in stage.load.field to &quot;boolean&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L263"></a>263 | <code>default&#160;=&#160;true</code> | Sets default in stage.load.field to true. This is declarative data; its consumer decides how it is used. |
| <a id="L264"></a>264 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L265"></a>265 | <code>[[stage.load.field]]</code> | Starts another record in the stage.load.field array of tables. |
| <a id="L266"></a>266 | <code>id&#160;=&#160;&quot;wire_length&quot;</code> | Sets id in stage.load.field to &quot;wire_length&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L267"></a>267 | <code>label&#160;=&#160;&quot;Wire&#160;Length&#160;(user&#160;estimate,&#160;optional)&quot;</code> | Sets label in stage.load.field to &quot;Wire Length (user estimate, optional)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L268"></a>268 | <code>type&#160;=&#160;&quot;float&quot;</code> | Sets type in stage.load.field to &quot;float&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L269"></a>269 | <code>unit&#160;=&#160;&quot;ft&quot;</code> | Sets unit in stage.load.field to &quot;ft&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L270"></a>270 | <code>required&#160;=&#160;false</code> | Sets required in stage.load.field to false. This is declarative data; its consumer decides how it is used. |
| <a id="L271"></a>271 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L272"></a>272 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L273"></a>273 | <code>#&#160;Stage&#160;4:&#160;PLC&#160;Configuration</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L274"></a>274 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L275"></a>275 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L276"></a>276 | <code>id&#160;=&#160;&quot;plc_configuration&quot;</code> | Sets id in stage to &quot;plc_configuration&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L277"></a>277 | <code>description&#160;=&#160;&quot;Select&#160;CPU,&#160;I/O&#160;modules,&#160;power&#160;supply,&#160;and&#160;communication&#160;hardware&#160;from&#160;the&#160;I/O&#160;list&#160;plus&#160;spare&#160;capacity&quot;</code> | Sets description in stage to &quot;Select CPU, I/O modules, power supply, and communication hardware from the I/O list plus spare capacity&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L278"></a>278 | <code>inputs&#160;=&#160;[&quot;io_list&quot;,&#160;&quot;load_list&quot;,&#160;&quot;power_infeed&quot;]</code> | Sets inputs in stage to [&quot;io_list&quot;, &quot;load_list&quot;, &quot;power_infeed&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L279"></a>279 | <code>outputs&#160;=&#160;[&quot;equipment_list&quot;]</code> | Sets outputs in stage to [&quot;equipment_list&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L280"></a>280 | <code>next&#160;=&#160;[&quot;power_analysis&quot;]</code> | Sets next in stage to [&quot;power_analysis&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L281"></a>281 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L282"></a>282 | <code>[stage.spare]</code> | Selects the stage.spare settings table. |
| <a id="L283"></a>283 | <code>enabled&#160;=&#160;true</code> | Sets enabled in stage.spare to true. This is declarative data; its consumer decides how it is used. |
| <a id="L284"></a>284 | <code>percent&#160;=&#160;20</code> | Sets percent in stage.spare to 20. This is declarative data; its consumer decides how it is used. |
| <a id="L285"></a>285 | <code>apply_per&#160;=&#160;[&quot;AI&quot;,&#160;&quot;AO&quot;,&#160;&quot;DI&quot;,&#160;&quot;DO&quot;]</code> | Sets apply_per in stage.spare to [&quot;AI&quot;, &quot;AO&quot;, &quot;DI&quot;, &quot;DO&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L286"></a>286 | <code>rounding&#160;=&#160;&quot;up&quot;</code> | Sets rounding in stage.spare to &quot;up&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L287"></a>287 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L288"></a>288 | <code>[stage.configurator]</code> | Selects the stage.configurator settings table. |
| <a id="L289"></a>289 | <code>mode&#160;=&#160;&quot;auto&quot;</code> | Sets mode in stage.configurator to &quot;auto&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L290"></a>290 | <code>select_vendor&#160;=&#160;true</code> | Sets select_vendor in stage.configurator to true. This is declarative data; its consumer decides how it is used. |
| <a id="L291"></a>291 | <code>default_catalog&#160;=&#160;&quot;brand1_line1&quot;</code> | Sets default_catalog in stage.configurator to &quot;brand1_line1&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L292"></a>292 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L293"></a>293 | <code>[[stage.catalog]]</code> | Starts another record in the stage.catalog array of tables. |
| <a id="L294"></a>294 | <code>id&#160;=&#160;&quot;brand1_line1&quot;</code> | Sets id in stage.catalog to &quot;brand1_line1&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L295"></a>295 | <code>vendor&#160;=&#160;&quot;&quot;</code> | Sets vendor in stage.catalog to &quot;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L296"></a>296 | <code>product_line&#160;=&#160;&quot;&quot;</code> | Sets product_line in stage.catalog to &quot;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L297"></a>297 | <code>source&#160;=&#160;&quot;catalog/brand1_line1.toml&quot;</code> | Sets source in stage.catalog to &quot;catalog/brand1_line1.toml&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L298"></a>298 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L299"></a>299 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L300"></a>300 | <code>id&#160;=&#160;&quot;size_io&quot;</code> | Sets id in stage.step to &quot;size_io&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L301"></a>301 | <code>description&#160;=&#160;&quot;Required&#160;channels&#160;per&#160;type&#160;=&#160;ceil(count&#160;*&#160;(1&#160;+&#160;spare));&#160;compare&#160;to&#160;CPU&#160;onboard&#160;I/O&quot;</code> | Sets description in stage.step to &quot;Required channels per type = ceil(count * (1 + spare)); compare to CPU onboard I/O&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L302"></a>302 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L303"></a>303 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L304"></a>304 | <code>id&#160;=&#160;&quot;select_cpu&quot;</code> | Sets id in stage.step to &quot;select_cpu&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L305"></a>305 | <code>description&#160;=&#160;&quot;Smallest&#160;CPU&#160;meeting&#160;I/O&#160;capacity,&#160;memory,&#160;and&#160;communication&#160;needs&quot;</code> | Sets description in stage.step to &quot;Smallest CPU meeting I/O capacity, memory, and communication needs&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L306"></a>306 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L307"></a>307 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L308"></a>308 | <code>id&#160;=&#160;&quot;select_modules&quot;</code> | Sets id in stage.step to &quot;select_modules&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L309"></a>309 | <code>description&#160;=&#160;&quot;Add&#160;expansion&#160;modules&#160;per&#160;type&#160;until&#160;required&#160;channels&#160;are&#160;met&quot;</code> | Sets description in stage.step to &quot;Add expansion modules per type until required channels are met&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L310"></a>310 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L311"></a>311 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L312"></a>312 | <code>id&#160;=&#160;&quot;select_comms&quot;</code> | Sets id in stage.step to &quot;select_comms&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L313"></a>313 | <code>description&#160;=&#160;&quot;Add&#160;communication&#160;modules&#160;or&#160;ports&#160;for&#160;the&#160;protocols&#160;required&quot;</code> | Sets description in stage.step to &quot;Add communication modules or ports for the protocols required&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L314"></a>314 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L315"></a>315 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L316"></a>316 | <code>id&#160;=&#160;&quot;select_power_supply&quot;</code> | Sets id in stage.step to &quot;select_power_supply&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L317"></a>317 | <code>description&#160;=&#160;&quot;Size&#160;the&#160;PLC&#160;power&#160;supply&#160;to&#160;the&#160;CPU&#160;and&#160;module&#160;load,&#160;with&#160;headroom&quot;</code> | Sets description in stage.step to &quot;Size the PLC power supply to the CPU and module load, with headroom&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L318"></a>318 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L319"></a>319 | <code>[stage.equipment_item]</code> | Selects the stage.equipment_item settings table. |
| <a id="L320"></a>320 | <code>fields&#160;=&#160;[&quot;id&quot;,&#160;&quot;role&quot;,&#160;&quot;part_number&quot;,&#160;&quot;qty&quot;,&#160;&quot;width_mm&quot;,&#160;&quot;height_mm&quot;,&#160;&quot;depth_mm&quot;,&#160;&quot;slot_order&quot;,&#160;&quot;input_power_w&quot;]</code> | Sets fields in stage.equipment_item to [&quot;id&quot;, &quot;role&quot;, &quot;part_number&quot;, &quot;qty&quot;, &quot;width_mm&quot;, &quot;height_mm&quot;, &quot;depth_mm&quot;, &quot;slot_order&quot;, &quot;input_power_w&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L321"></a>321 | <code>roles&#160;=&#160;[&quot;cpu&quot;,&#160;&quot;io_module&quot;,&#160;&quot;power_supply&quot;,&#160;&quot;comm_module&quot;,&#160;&quot;backplane&quot;]</code> | Sets roles in stage.equipment_item to [&quot;cpu&quot;, &quot;io_module&quot;, &quot;power_supply&quot;, &quot;comm_module&quot;, &quot;backplane&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L322"></a>322 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L323"></a>323 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L324"></a>324 | <code>#&#160;Stage&#160;5:&#160;Power&#160;Analysis</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L325"></a>325 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L326"></a>326 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L327"></a>327 | <code>id&#160;=&#160;&quot;power_analysis&quot;</code> | Sets id in stage to &quot;power_analysis&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L328"></a>328 | <code>description&#160;=&#160;&quot;Calculate&#160;total&#160;power&#160;consumption&#160;and&#160;compare&#160;it&#160;to&#160;the&#160;infeed&#160;breaker;&#160;recommend&#160;a&#160;change&#160;if&#160;needed&quot;</code> | Sets description in stage to &quot;Calculate total power consumption and compare it to the infeed breaker; recommend a change if needed&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L329"></a>329 | <code>inputs&#160;=&#160;[&quot;load_list&quot;,&#160;&quot;equipment_list&quot;,&#160;&quot;power_infeed&quot;]</code> | Sets inputs in stage to [&quot;load_list&quot;, &quot;equipment_list&quot;, &quot;power_infeed&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L330"></a>330 | <code>outputs&#160;=&#160;[&quot;power_summary&quot;,&#160;&quot;infeed_recommendation&quot;]</code> | Sets outputs in stage to [&quot;power_summary&quot;, &quot;infeed_recommendation&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L331"></a>331 | <code>next&#160;=&#160;[&quot;enclosure_layout&quot;]</code> | Sets next in stage to [&quot;enclosure_layout&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L332"></a>332 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L333"></a>333 | <code>#&#160;---&#160;Consumption&#160;------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L334"></a>334 | <code>[stage.consumption]</code> | Selects the stage.consumption settings table. |
| <a id="L335"></a>335 | <code>sources&#160;=&#160;[&quot;load_list&quot;,&#160;&quot;equipment_list&quot;]&#160;&#160;&#160;#&#160;managed&#160;loads&#160;plus&#160;PLC&#160;and&#160;control&#160;power</code> | Sets sources in stage.consumption to [&quot;load_list&quot;, &quot;equipment_list&quot;]   # managed loads plus PLC and control power. This is declarative data; its consumer decides how it is used. |
| <a id="L336"></a>336 | <code>load_basis&#160;=&#160;&quot;fla&quot;</code> | Sets load_basis in stage.consumption to &quot;fla&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L337"></a>337 | <code>convert_to&#160;=&#160;&quot;infeed&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;express&#160;everything&#160;as&#160;amps&#160;at&#160;the&#160;infeed&#160;voltage&#160;and&#160;phase</code> | Sets convert_to in stage.consumption to &quot;infeed&quot;            # express everything as amps at the infeed voltage and phase. This is declarative data; its consumer decides how it is used. |
| <a id="L338"></a>338 | <code>largest_motor_factor&#160;=&#160;1.25&#160;&#160;&#160;&#160;&#160;&#160;#&#160;largest&#160;motor&#160;counted&#160;at&#160;125%</code> | Sets largest_motor_factor in stage.consumption to 1.25      # largest motor counted at 125%. This is declarative data; its consumer decides how it is used. |
| <a id="L339"></a>339 | <code>continuous_factor&#160;=&#160;1.25&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;other&#160;continuous&#160;loads&#160;counted&#160;at&#160;125%</code> | Sets continuous_factor in stage.consumption to 1.25         # other continuous loads counted at 125%. This is declarative data; its consumer decides how it is used. |
| <a id="L340"></a>340 | <code>demand_factor&#160;=&#160;1.0&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;lower&#160;it&#160;if&#160;loads&#160;never&#160;run&#160;together</code> | Sets demand_factor in stage.consumption to 1.0              # lower it if loads never run together. This is declarative data; its consumer decides how it is used. |
| <a id="L341"></a>341 | <code>report&#160;=&#160;[&quot;per_load_amps&quot;,&#160;&quot;control_power_amps&quot;,&#160;&quot;total_amps&quot;,&#160;&quot;total_kva&quot;]</code> | Sets report in stage.consumption to [&quot;per_load_amps&quot;, &quot;control_power_amps&quot;, &quot;total_amps&quot;, &quot;total_kva&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L342"></a>342 | <code>#&#160;Verify&#160;these&#160;factors&#160;against&#160;the&#160;electrical&#160;code&#160;edition&#160;used</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L343"></a>343 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L344"></a>344 | <code>#&#160;---&#160;Comparison&#160;to&#160;infeed&#160;breaker&#160;-------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L345"></a>345 | <code>[stage.compare]</code> | Selects the stage.compare settings table. |
| <a id="L346"></a>346 | <code>reference&#160;=&#160;&quot;supply_current&quot;&#160;&#160;&#160;&#160;&#160;#&#160;infeed&#160;breaker&#160;rating&#160;from&#160;Stage&#160;1</code> | Sets reference in stage.compare to &quot;supply_current&quot;     # infeed breaker rating from Stage 1. This is declarative data; its consumer decides how it is used. |
| <a id="L347"></a>347 | <code>warn_at_pct&#160;=&#160;80&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;above&#160;this,&#160;flag&#160;as&#160;tight</code> | Sets warn_at_pct in stage.compare to 80                 # above this, flag as tight. This is declarative data; its consumer decides how it is used. |
| <a id="L348"></a>348 | <code>fail_at_pct&#160;=&#160;100&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;above&#160;this,&#160;flag&#160;as&#160;undersized</code> | Sets fail_at_pct in stage.compare to 100                # above this, flag as undersized. This is declarative data; its consumer decides how it is used. |
| <a id="L349"></a>349 | <code>standard_sizes_a&#160;=&#160;[15,&#160;20,&#160;25,&#160;30,&#160;40,&#160;50,&#160;60,&#160;70,&#160;75,&#160;80,&#160;90,&#160;100,&#160;110,&#160;125,&#160;150,&#160;175,&#160;200]</code> | Sets standard_sizes_a in stage.compare to [15, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90, 100, 110, 125, 150, 175, 200]. This is declarative data; its consumer decides how it is used. |
| <a id="L350"></a>350 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L351"></a>351 | <code>#&#160;---&#160;Recommendation&#160;---------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L352"></a>352 | <code>[stage.recommendation]</code> | Selects the stage.recommendation settings table. |
| <a id="L353"></a>353 | <code>trigger&#160;=&#160;&quot;status&#160;!=&#160;&#x27;ok&#x27;&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;tight&#160;or&#160;undersized</code> | Sets trigger in stage.recommendation to &quot;status != &#x27;ok&#x27;&quot;       # tight or undersized. This is declarative data; its consumer decides how it is used. |
| <a id="L354"></a>354 | <code>action&#160;=&#160;&quot;suggest_next_standard_size&quot;</code> | Sets action in stage.recommendation to &quot;suggest_next_standard_size&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L355"></a>355 | <code>fields&#160;=&#160;[&quot;status&quot;,&#160;&quot;calculated_amps&quot;,&#160;&quot;present_rating_a&quot;,&#160;&quot;recommended_rating_a&quot;,&#160;&quot;reason&quot;]</code> | Sets fields in stage.recommendation to [&quot;status&quot;, &quot;calculated_amps&quot;, &quot;present_rating_a&quot;, &quot;recommended_rating_a&quot;, &quot;reason&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L356"></a>356 | <code>on_recommendation&#160;=&#160;&quot;prompt_user&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;the&#160;user&#160;accepts&#160;or&#160;overrides</code> | Sets on_recommendation in stage.recommendation to &quot;prompt_user&quot;        # the user accepts or overrides. This is declarative data; its consumer decides how it is used. |
| <a id="L357"></a>357 | <code>on_accept&#160;=&#160;&quot;update:project_intake.supply_current&quot;&#160;&#160;&#160;#&#160;also&#160;reruns&#160;dependent&#160;stages</code> | Sets on_accept in stage.recommendation to &quot;update:project_intake.supply_current&quot;   # also reruns dependent stages. This is declarative data; its consumer decides how it is used. |
| <a id="L358"></a>358 | <code>allow_values_outside_intake_list&#160;=&#160;true&#160;&#160;#&#160;recommended&#160;size&#160;may&#160;exceed&#160;the&#160;intake&#160;choices</code> | Sets allow_values_outside_intake_list in stage.recommendation to true  # recommended size may exceed the intake choices. This is declarative data; its consumer decides how it is used. |
| <a id="L359"></a>359 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L360"></a>360 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L361"></a>361 | <code>#&#160;Stage&#160;6:&#160;Enclosure&#160;Layout</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L362"></a>362 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L363"></a>363 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L364"></a>364 | <code>id&#160;=&#160;&quot;enclosure_layout&quot;</code> | Sets id in stage to &quot;enclosure_layout&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L365"></a>365 | <code>description&#160;=&#160;&quot;From&#160;the&#160;equipment&#160;list,&#160;calculate&#160;DIN&#160;rail&#160;count,&#160;enclosure&#160;size,&#160;backplate,&#160;and&#160;wire&#160;gutter&quot;</code> | Sets description in stage to &quot;From the equipment list, calculate DIN rail count, enclosure size, backplate, and wire gutter&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L366"></a>366 | <code>inputs&#160;=&#160;[&quot;equipment_list&quot;,&#160;&quot;load_list&quot;,&#160;&quot;project_record&quot;]</code> | Sets inputs in stage to [&quot;equipment_list&quot;, &quot;load_list&quot;, &quot;project_record&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L367"></a>367 | <code>outputs&#160;=&#160;[&quot;enclosure_record&quot;,&#160;&quot;project_tree&quot;]</code> | Sets outputs in stage to [&quot;enclosure_record&quot;, &quot;project_tree&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L368"></a>368 | <code>next&#160;=&#160;[&quot;drawing_generation&quot;]</code> | Sets next in stage to [&quot;drawing_generation&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L369"></a>369 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L370"></a>370 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L371"></a>371 | <code>id&#160;=&#160;&quot;place_on_rails&quot;</code> | Sets id in stage.step to &quot;place_on_rails&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L372"></a>372 | <code>description&#160;=&#160;&quot;Distribute&#160;equipment&#160;widths&#160;across&#160;DIN&#160;rails;&#160;start&#160;a&#160;new&#160;rail&#160;when&#160;one&#160;is&#160;full&quot;</code> | Sets description in stage.step to &quot;Distribute equipment widths across DIN rails; start a new rail when one is full&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L373"></a>373 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L374"></a>374 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L375"></a>375 | <code>id&#160;=&#160;&quot;size_wire_gutter&quot;</code> | Sets id in stage.step to &quot;size_wire_gutter&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L376"></a>376 | <code>description&#160;=&#160;&quot;Allot&#160;wire&#160;gutter&#160;between&#160;and&#160;beside&#160;rails&#160;based&#160;on&#160;wire&#160;count&quot;</code> | Sets description in stage.step to &quot;Allot wire gutter between and beside rails based on wire count&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L377"></a>377 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L378"></a>378 | <code>[[stage.step]]</code> | Starts another record in the stage.step array of tables. |
| <a id="L379"></a>379 | <code>id&#160;=&#160;&quot;select_enclosure&quot;</code> | Sets id in stage.step to &quot;select_enclosure&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L380"></a>380 | <code>description&#160;=&#160;&quot;Smallest&#160;standard&#160;enclosure&#160;and&#160;backplate&#160;that&#160;fits&#160;the&#160;rails&#160;and&#160;gutter&quot;</code> | Sets description in stage.step to &quot;Smallest standard enclosure and backplate that fits the rails and gutter&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L381"></a>381 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L382"></a>382 | <code>[stage.rules]</code> | Selects the stage.rules settings table. |
| <a id="L383"></a>383 | <code>rail_fill_limit_pct&#160;=&#160;80</code> | Sets rail_fill_limit_pct in stage.rules to 80. This is declarative data; its consumer decides how it is used. |
| <a id="L384"></a>384 | <code>gutter_min_mm&#160;=&#160;40</code> | Sets gutter_min_mm in stage.rules to 40. This is declarative data; its consumer decides how it is used. |
| <a id="L385"></a>385 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L386"></a>386 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L387"></a>387 | <code>#&#160;Stage&#160;7:&#160;Drawing&#160;Generation</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L388"></a>388 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L389"></a>389 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L390"></a>390 | <code>id&#160;=&#160;&quot;drawing_generation&quot;</code> | Sets id in stage to &quot;drawing_generation&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L391"></a>391 | <code>description&#160;=&#160;&quot;Generate&#160;the&#160;I/O&#160;ladder&#160;diagrams&#160;and&#160;the&#160;power&#160;distribution&#160;drawing&quot;</code> | Sets description in stage to &quot;Generate the I/O ladder diagrams and the power distribution drawing&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L392"></a>392 | <code>inputs&#160;=&#160;[&quot;io_list&quot;,&#160;&quot;load_list&quot;,&#160;&quot;equipment_list&quot;,&#160;&quot;enclosure_record&quot;,&#160;&quot;power_infeed&quot;,&#160;&quot;power_summary&quot;]</code> | Sets inputs in stage to [&quot;io_list&quot;, &quot;load_list&quot;, &quot;equipment_list&quot;, &quot;enclosure_record&quot;, &quot;power_infeed&quot;, &quot;power_summary&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L393"></a>393 | <code>outputs&#160;=&#160;[&quot;io_ladder_drawings&quot;,&#160;&quot;power_distribution_drawing&quot;]</code> | Sets outputs in stage to [&quot;io_ladder_drawings&quot;, &quot;power_distribution_drawing&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L394"></a>394 | <code>next&#160;=&#160;[&quot;machine_placement&quot;]</code> | Sets next in stage to [&quot;machine_placement&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L395"></a>395 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L396"></a>396 | <code>[stage.drawing_options]</code> | Selects the stage.drawing_options settings table. |
| <a id="L397"></a>397 | <code>formats&#160;=&#160;[&quot;svg&quot;,&#160;&quot;pdf&quot;,&#160;&quot;dxf&quot;]</code> | Sets formats in stage.drawing_options to [&quot;svg&quot;, &quot;pdf&quot;, &quot;dxf&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L398"></a>398 | <code>standard&#160;=&#160;&quot;NEMA&quot;</code> | Sets standard in stage.drawing_options to &quot;NEMA&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L399"></a>399 | <code>title_block&#160;=&#160;&quot;project_record&quot;</code> | Sets title_block in stage.drawing_options to &quot;project_record&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L400"></a>400 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L401"></a>401 | <code>[[stage.drawing]]</code> | Starts another record in the stage.drawing array of tables. |
| <a id="L402"></a>402 | <code>id&#160;=&#160;&quot;io_ladder_drawings&quot;</code> | Sets id in stage.drawing to &quot;io_ladder_drawings&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L403"></a>403 | <code>type&#160;=&#160;&quot;ladder&quot;</code> | Sets type in stage.drawing to &quot;ladder&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L404"></a>404 | <code>source&#160;=&#160;&quot;io_list&quot;</code> | Sets source in stage.drawing to &quot;io_list&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L405"></a>405 | <code>group_by&#160;=&#160;&quot;module&quot;</code> | Sets group_by in stage.drawing to &quot;module&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L406"></a>406 | <code>rung_per&#160;=&#160;&quot;channel&quot;</code> | Sets rung_per in stage.drawing to &quot;channel&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L407"></a>407 | <code>fields_on_rung&#160;=&#160;[&quot;tag&quot;,&#160;&quot;channel&quot;,&#160;&quot;signal&quot;,&#160;&quot;wiring&quot;,&#160;&quot;polarity&quot;,&#160;&quot;description&quot;]</code> | Sets fields_on_rung in stage.drawing to [&quot;tag&quot;, &quot;channel&quot;, &quot;signal&quot;, &quot;wiring&quot;, &quot;polarity&quot;, &quot;description&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L408"></a>408 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L409"></a>409 | <code>[[stage.drawing]]</code> | Starts another record in the stage.drawing array of tables. |
| <a id="L410"></a>410 | <code>id&#160;=&#160;&quot;power_distribution_drawing&quot;</code> | Sets id in stage.drawing to &quot;power_distribution_drawing&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L411"></a>411 | <code>type&#160;=&#160;&quot;power_distribution&quot;</code> | Sets type in stage.drawing to &quot;power_distribution&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L412"></a>412 | <code>source&#160;=&#160;&quot;power_infeed&quot;</code> | Sets source in stage.drawing to &quot;power_infeed&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L413"></a>413 | <code>include&#160;=&#160;[&quot;load_list&quot;,&#160;&quot;plc_power_supply&quot;]</code> | Sets include in stage.drawing to [&quot;load_list&quot;, &quot;plc_power_supply&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L414"></a>414 | <code>show&#160;=&#160;[&quot;disconnect&quot;,&#160;&quot;branch_protection&quot;,&#160;&quot;vfd&quot;,&#160;&quot;contactor&quot;,&#160;&quot;motor_starter&quot;,&#160;&quot;load&quot;]</code> | Sets show in stage.drawing to [&quot;disconnect&quot;, &quot;branch_protection&quot;, &quot;vfd&quot;, &quot;contactor&quot;, &quot;motor_starter&quot;, &quot;load&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L415"></a>415 | <code>breaker_rating_from&#160;=&#160;&quot;power_summary&quot;&#160;&#160;&#160;#&#160;shows&#160;the&#160;accepted&#160;infeed&#160;rating</code> | Sets breaker_rating_from in stage.drawing to &quot;power_summary&quot;   # shows the accepted infeed rating. This is declarative data; its consumer decides how it is used. |
| <a id="L416"></a>416 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L417"></a>417 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L418"></a>418 | <code>#&#160;Stage&#160;8:&#160;Machine&#160;Placement</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L419"></a>419 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L420"></a>420 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L421"></a>421 | <code>id&#160;=&#160;&quot;machine_placement&quot;</code> | Sets id in stage to &quot;machine_placement&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L422"></a>422 | <code>description&#160;=&#160;&quot;Optionally&#160;place&#160;devices&#160;on&#160;the&#160;machine&#160;drawing&#160;with&#160;the&#160;MCC,&#160;then&#160;calculate&#160;or&#160;estimate&#160;wire&#160;lengths&quot;</code> | Sets description in stage to &quot;Optionally place devices on the machine drawing with the MCC, then calculate or estimate wire lengths&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L423"></a>423 | <code>inputs&#160;=&#160;[&quot;load_list&quot;,&#160;&quot;io_list&quot;,&#160;&quot;equipment_list&quot;,&#160;&quot;enclosure_record&quot;]</code> | Sets inputs in stage to [&quot;load_list&quot;, &quot;io_list&quot;, &quot;equipment_list&quot;, &quot;enclosure_record&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L424"></a>424 | <code>outputs&#160;=&#160;[&quot;placement_record&quot;,&#160;&quot;wire_length_table&quot;]</code> | Sets outputs in stage to [&quot;placement_record&quot;, &quot;wire_length_table&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L425"></a>425 | <code>next&#160;=&#160;[&quot;wire_schedule&quot;]</code> | Sets next in stage to [&quot;wire_schedule&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L426"></a>426 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L427"></a>427 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L428"></a>428 | <code>id&#160;=&#160;&quot;machine_drawing&quot;</code> | Sets id in stage.field to &quot;machine_drawing&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L429"></a>429 | <code>label&#160;=&#160;&quot;Machine&#160;Drawing&quot;</code> | Sets label in stage.field to &quot;Machine Drawing&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L430"></a>430 | <code>type&#160;=&#160;&quot;file&quot;</code> | Sets type in stage.field to &quot;file&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L431"></a>431 | <code>required&#160;=&#160;false</code> | Sets required in stage.field to false. This is declarative data; its consumer decides how it is used. |
| <a id="L432"></a>432 | <code>accept&#160;=&#160;[&quot;dxf&quot;,&#160;&quot;dwg&quot;,&#160;&quot;step&quot;,&#160;&quot;pdf&quot;]</code> | Sets accept in stage.field to [&quot;dxf&quot;, &quot;dwg&quot;, &quot;step&quot;, &quot;pdf&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L433"></a>433 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L434"></a>434 | <code>[[stage.field]]</code> | Starts another record in the stage.field array of tables. |
| <a id="L435"></a>435 | <code>id&#160;=&#160;&quot;mcc_location&quot;</code> | Sets id in stage.field to &quot;mcc_location&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L436"></a>436 | <code>label&#160;=&#160;&quot;MCC&#160;/&#160;Control&#160;Panel&#160;Location&quot;</code> | Sets label in stage.field to &quot;MCC / Control Panel Location&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L437"></a>437 | <code>type&#160;=&#160;&quot;string&quot;</code> | Sets type in stage.field to &quot;string&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L438"></a>438 | <code>required&#160;=&#160;false</code> | Sets required in stage.field to false. This is declarative data; its consumer decides how it is used. |
| <a id="L439"></a>439 | <code>show_if&#160;=&#160;&quot;machine_drawing&#160;!=&#160;&#x27;&#x27;&quot;</code> | Sets show_if in stage.field to &quot;machine_drawing != &#x27;&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L440"></a>440 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L441"></a>441 | <code>[stage.placement]</code> | Selects the stage.placement settings table. |
| <a id="L442"></a>442 | <code>enabled_if&#160;=&#160;&quot;machine_drawing&#160;!=&#160;&#x27;&#x27;&quot;</code> | Sets enabled_if in stage.placement to &quot;machine_drawing != &#x27;&#x27;&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L443"></a>443 | <code>place&#160;=&#160;[&quot;field_devices&quot;,&#160;&quot;managed_loads&quot;,&#160;&quot;mcc&quot;]</code> | Sets place in stage.placement to [&quot;field_devices&quot;, &quot;managed_loads&quot;, &quot;mcc&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L444"></a>444 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L445"></a>445 | <code>[stage.wire_length]</code> | Selects the stage.wire_length settings table. |
| <a id="L446"></a>446 | <code>method_with_cad&#160;=&#160;&quot;calculated&quot;</code> | Sets method_with_cad in stage.wire_length to &quot;calculated&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L447"></a>447 | <code>method_without_cad&#160;=&#160;&quot;estimated&quot;</code> | Sets method_without_cad in stage.wire_length to &quot;estimated&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L448"></a>448 | <code>slack_pct&#160;=&#160;10</code> | Sets slack_pct in stage.wire_length to 10. This is declarative data; its consumer decides how it is used. |
| <a id="L449"></a>449 | <code>prefer_user_value&#160;=&#160;true</code> | Sets prefer_user_value in stage.wire_length to true. This is declarative data; its consumer decides how it is used. |
| <a id="L450"></a>450 | <code>confidence_flag&#160;=&#160;true</code> | Sets confidence_flag in stage.wire_length to true. This is declarative data; its consumer decides how it is used. |
| <a id="L451"></a>451 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L452"></a>452 | <code>[stage.wire_length.estimate_rules]</code> | Selects the stage.wire_length.estimate_rules settings table. |
| <a id="L453"></a>453 | <code>default_field_run_ft&#160;=&#160;25</code> | Sets default_field_run_ft in stage.wire_length.estimate_rules to 25. This is declarative data; its consumer decides how it is used. |
| <a id="L454"></a>454 | <code>default_load_run_ft&#160;=&#160;30</code> | Sets default_load_run_ft in stage.wire_length.estimate_rules to 30. This is declarative data; its consumer decides how it is used. |
| <a id="L455"></a>455 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L456"></a>456 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L457"></a>457 | <code>#&#160;Stage&#160;9:&#160;Wire&#160;Schedule</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L458"></a>458 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L459"></a>459 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L460"></a>460 | <code>id&#160;=&#160;&quot;wire_schedule&quot;</code> | Sets id in stage to &quot;wire_schedule&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L461"></a>461 | <code>description&#160;=&#160;&quot;Build&#160;the&#160;wire&#160;schedule&#160;for&#160;every&#160;connection&#160;in&#160;the&#160;plans&quot;</code> | Sets description in stage to &quot;Build the wire schedule for every connection in the plans&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L462"></a>462 | <code>inputs&#160;=&#160;[&quot;io_list&quot;,&#160;&quot;load_list&quot;,&#160;&quot;wire_length_table&quot;,&#160;&quot;equipment_list&quot;,&#160;&quot;power_infeed&quot;,&#160;&quot;power_summary&quot;]</code> | Sets inputs in stage to [&quot;io_list&quot;, &quot;load_list&quot;, &quot;wire_length_table&quot;, &quot;equipment_list&quot;, &quot;power_infeed&quot;, &quot;power_summary&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L463"></a>463 | <code>outputs&#160;=&#160;[&quot;wire_schedule&quot;]</code> | Sets outputs in stage to [&quot;wire_schedule&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L464"></a>464 | <code>next&#160;=&#160;[&quot;bom&quot;]</code> | Sets next in stage to [&quot;bom&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L465"></a>465 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L466"></a>466 | <code>[stage.wire]</code> | Selects the stage.wire settings table. |
| <a id="L467"></a>467 | <code>fields&#160;=&#160;[&quot;wire_id&quot;,&#160;&quot;from&quot;,&#160;&quot;to&quot;,&#160;&quot;signal&quot;,&#160;&quot;gauge&quot;,&#160;&quot;type&quot;,&#160;&quot;color&quot;,&#160;&quot;length&quot;,&#160;&quot;length_basis&quot;]</code> | Sets fields in stage.wire to [&quot;wire_id&quot;, &quot;from&quot;, &quot;to&quot;, &quot;signal&quot;, &quot;gauge&quot;, &quot;type&quot;, &quot;color&quot;, &quot;length&quot;, &quot;length_basis&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L468"></a>468 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L469"></a>469 | <code>[stage.wire.sizing]</code> | Selects the stage.wire.sizing settings table. |
| <a id="L470"></a>470 | <code>power&#160;=&#160;&quot;from&#160;FLA,&#160;voltage,&#160;and&#160;length&#160;(ampacity&#160;and&#160;voltage&#160;drop)&quot;</code> | Sets power in stage.wire.sizing to &quot;from FLA, voltage, and length (ampacity and voltage drop)&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L471"></a>471 | <code>control&#160;=&#160;&quot;from&#160;signal&#160;type&quot;</code> | Sets control in stage.wire.sizing to &quot;from signal type&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L472"></a>472 | <code>analog&#160;=&#160;&quot;shielded&#160;twisted&#160;pair&quot;</code> | Sets analog in stage.wire.sizing to &quot;shielded twisted pair&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L473"></a>473 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L474"></a>474 | <code>#&#160;---&#160;Standardized&#160;wire&#160;colors&#160;-----------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L475"></a>475 | <code>[stage.wire.colors]</code> | Selects the stage.wire.colors settings table. |
| <a id="L476"></a>476 | <code>standard&#160;=&#160;&quot;NFPA79&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;selectable;&#160;see&#160;the&#160;profiles&#160;below</code> | Sets standard in stage.wire.colors to &quot;NFPA79&quot;            # selectable; see the profiles below. This is declarative data; its consumer decides how it is used. |
| <a id="L477"></a>477 | <code>enforce&#160;=&#160;true&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;every&#160;wire&#160;must&#160;resolve&#160;to&#160;a&#160;color</code> | Sets enforce in stage.wire.colors to true                 # every wire must resolve to a color. This is declarative data; its consumer decides how it is used. |
| <a id="L478"></a>478 | <code>allow_project_override&#160;=&#160;true&#160;&#160;#&#160;a&#160;customer&#160;spec&#160;may&#160;replace&#160;a&#160;color</code> | Sets allow_project_override in stage.wire.colors to true  # a customer spec may replace a color. This is declarative data; its consumer decides how it is used. |
| <a id="L479"></a>479 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L480"></a>480 | <code>[[stage.wire.colors.profile]]</code> | Starts another record in the stage.wire.colors.profile array of tables. |
| <a id="L481"></a>481 | <code>id&#160;=&#160;&quot;NFPA79&quot;</code> | Sets id in stage.wire.colors.profile to &quot;NFPA79&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L482"></a>482 | <code>description&#160;=&#160;&quot;Industrial&#160;machine&#160;panel&#160;colors&quot;</code> | Sets description in stage.wire.colors.profile to &quot;Industrial machine panel colors&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L483"></a>483 | <code>[stage.wire.colors.profile.map]</code> | Selects the stage.wire.colors.profile.map settings table. |
| <a id="L484"></a>484 | <code>power_ungrounded&#160;=&#160;&quot;black&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;AC&#160;or&#160;DC&#160;line&#160;and&#160;load&#160;power</code> | Sets power_ungrounded in stage.wire.colors.profile.map to &quot;black&quot;                 # AC or DC line and load power. This is declarative data; its consumer decides how it is used. |
| <a id="L485"></a>485 | <code>control_ac&#160;=&#160;&quot;red&quot;</code> | Sets control_ac in stage.wire.colors.profile.map to &quot;red&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L486"></a>486 | <code>control_dc&#160;=&#160;&quot;blue&quot;</code> | Sets control_dc in stage.wire.colors.profile.map to &quot;blue&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L487"></a>487 | <code>control_external_source&#160;=&#160;&quot;yellow&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;energized&#160;from&#160;an&#160;outside&#160;source</code> | Sets control_external_source in stage.wire.colors.profile.map to &quot;yellow&quot;         # energized from an outside source. This is declarative data; its consumer decides how it is used. |
| <a id="L488"></a>488 | <code>neutral_ac&#160;=&#160;&quot;white&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;grounded&#160;AC&#160;conductor&#160;(or&#160;natural&#160;gray)</code> | Sets neutral_ac in stage.wire.colors.profile.map to &quot;white&quot;                       # grounded AC conductor (or natural gray). This is declarative data; its consumer decides how it is used. |
| <a id="L489"></a>489 | <code>common_dc&#160;=&#160;&quot;white/blue&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;grounded&#160;DC&#160;conductor</code> | Sets common_dc in stage.wire.colors.profile.map to &quot;white/blue&quot;                   # grounded DC conductor. This is declarative data; its consumer decides how it is used. |
| <a id="L490"></a>490 | <code>ground&#160;=&#160;&quot;green&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;or&#160;green/yellow</code> | Sets ground in stage.wire.colors.profile.map to &quot;green&quot;                           # or green/yellow. This is declarative data; its consumer decides how it is used. |
| <a id="L491"></a>491 | <code>analog_signal&#160;=&#160;&quot;blue&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;DC&#160;signal&#160;pairs,&#160;shielded</code> | Sets analog_signal in stage.wire.colors.profile.map to &quot;blue&quot;                     # DC signal pairs, shielded. This is declarative data; its consumer decides how it is used. |
| <a id="L492"></a>492 | <code>#&#160;Placeholder:&#160;confirm&#160;analog&#160;and&#160;bus&#160;cable&#160;colors&#160;with&#160;your&#160;own&#160;standard</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L493"></a>493 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L494"></a>494 | <code>[[stage.wire.colors.profile]]</code> | Starts another record in the stage.wire.colors.profile array of tables. |
| <a id="L495"></a>495 | <code>id&#160;=&#160;&quot;BUILDING_480_3PH&quot;</code> | Sets id in stage.wire.colors.profile to &quot;BUILDING_480_3PH&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L496"></a>496 | <code>description&#160;=&#160;&quot;Common&#160;480V&#160;building&#160;distribution&#160;colors&quot;</code> | Sets description in stage.wire.colors.profile to &quot;Common 480V building distribution colors&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L497"></a>497 | <code>[stage.wire.colors.profile.map]</code> | Selects the stage.wire.colors.profile.map settings table. |
| <a id="L498"></a>498 | <code>phase_a&#160;=&#160;&quot;brown&quot;</code> | Sets phase_a in stage.wire.colors.profile.map to &quot;brown&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L499"></a>499 | <code>phase_b&#160;=&#160;&quot;orange&quot;</code> | Sets phase_b in stage.wire.colors.profile.map to &quot;orange&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L500"></a>500 | <code>phase_c&#160;=&#160;&quot;yellow&quot;</code> | Sets phase_c in stage.wire.colors.profile.map to &quot;yellow&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L501"></a>501 | <code>neutral&#160;=&#160;&quot;gray&quot;</code> | Sets neutral in stage.wire.colors.profile.map to &quot;gray&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L502"></a>502 | <code>ground&#160;=&#160;&quot;green&quot;</code> | Sets ground in stage.wire.colors.profile.map to &quot;green&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L503"></a>503 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L504"></a>504 | <code>#&#160;Which&#160;profile&#160;applies&#160;to&#160;which&#160;wire&#160;class</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L505"></a>505 | <code>[stage.wire.colors.assignment]</code> | Selects the stage.wire.colors.assignment settings table. |
| <a id="L506"></a>506 | <code>control_and_signal&#160;=&#160;&quot;NFPA79&quot;</code> | Sets control_and_signal in stage.wire.colors.assignment to &quot;NFPA79&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L507"></a>507 | <code>power_infeed&#160;=&#160;&quot;NFPA79&quot;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;#&#160;change&#160;to&#160;&quot;BUILDING_480_3PH&quot;&#160;if&#160;the&#160;customer&#160;requires&#160;it</code> | Sets power_infeed in stage.wire.colors.assignment to &quot;NFPA79&quot;        # change to &quot;BUILDING_480_3PH&quot; if the customer requires it. This is declarative data; its consumer decides how it is used. |
| <a id="L508"></a>508 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L509"></a>509 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L510"></a>510 | <code>#&#160;Stage&#160;10:&#160;Bill&#160;of&#160;Materials</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L511"></a>511 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L512"></a>512 | <code>[[stage]]</code> | Starts another record in the stage array of tables. |
| <a id="L513"></a>513 | <code>id&#160;=&#160;&quot;bom&quot;</code> | Sets id in stage to &quot;bom&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L514"></a>514 | <code>description&#160;=&#160;&quot;Compile&#160;the&#160;BOM&#160;for&#160;the&#160;plans&#160;from&#160;all&#160;earlier&#160;stages&quot;</code> | Sets description in stage to &quot;Compile the BOM for the plans from all earlier stages&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L515"></a>515 | <code>inputs&#160;=&#160;[&quot;equipment_list&quot;,&#160;&quot;enclosure_record&quot;,&#160;&quot;wire_schedule&quot;,&#160;&quot;load_list&quot;,&#160;&quot;power_summary&quot;]</code> | Sets inputs in stage to [&quot;equipment_list&quot;, &quot;enclosure_record&quot;, &quot;wire_schedule&quot;, &quot;load_list&quot;, &quot;power_summary&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L516"></a>516 | <code>outputs&#160;=&#160;[&quot;bom&quot;]</code> | Sets outputs in stage to [&quot;bom&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L517"></a>517 | <code>next&#160;=&#160;[]</code> | Sets next in stage to []. This is declarative data; its consumer decides how it is used. |
| <a id="L518"></a>518 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L519"></a>519 | <code>[stage.bom]</code> | Selects the stage.bom settings table. |
| <a id="L520"></a>520 | <code>formats&#160;=&#160;[&quot;csv&quot;,&#160;&quot;xlsx&quot;,&#160;&quot;pdf&quot;]</code> | Sets formats in stage.bom to [&quot;csv&quot;, &quot;xlsx&quot;, &quot;pdf&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L521"></a>521 | <code>fields&#160;=&#160;[&quot;item&quot;,&#160;&quot;part_number&quot;,&#160;&quot;description&quot;,&#160;&quot;qty&quot;,&#160;&quot;unit&quot;,&#160;&quot;source_stage&quot;]</code> | Sets fields in stage.bom to [&quot;item&quot;, &quot;part_number&quot;, &quot;description&quot;, &quot;qty&quot;, &quot;unit&quot;, &quot;source_stage&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L522"></a>522 | <code>sources&#160;=&#160;[&quot;equipment_list&quot;,&#160;&quot;enclosure_record&quot;,&#160;&quot;wire_schedule&quot;,&#160;&quot;load_list&quot;,&#160;&quot;power_summary&quot;]</code> | Sets sources in stage.bom to [&quot;equipment_list&quot;, &quot;enclosure_record&quot;, &quot;wire_schedule&quot;, &quot;load_list&quot;, &quot;power_summary&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L523"></a>523 | <code>group_by&#160;=&#160;&quot;category&quot;</code> | Sets group_by in stage.bom to &quot;category&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L524"></a>524 | <code>wire_total_per&#160;=&#160;&quot;type_and_gauge&quot;</code> | Sets wire_total_per in stage.bom to &quot;type_and_gauge&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L525"></a>525 | <code>wire_waste_pct&#160;=&#160;10</code> | Sets wire_waste_pct in stage.bom to 10. This is declarative data; its consumer decides how it is used. |
| <a id="L526"></a>526 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L527"></a>527 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L528"></a>528 | <code>#&#160;Project&#160;Tree&#160;(updated&#160;by&#160;every&#160;stage)</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L529"></a>529 | <code>#&#160;---------------------------------------------------------------</code> | TOML comment explaining the adjacent configuration; not a setting. |
| <a id="L530"></a>530 | <code>[tree]</code> | Selects the tree settings table. |
| <a id="L531"></a>531 | <code>separator&#160;=&#160;&#x27;\&#x27;</code> | Sets separator in tree to &#x27;\&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L532"></a>532 | <code>path_template&#160;=&#160;&#x27;project\enclosure\dinrail\plc\module\channel&#x27;</code> | Sets path_template in tree to &#x27;project\enclosure\dinrail\plc\module\channel&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L533"></a>533 | <code>example&#160;=&#160;&#x27;project\enclosure\dinrail\plc\mod1\di1&#x27;</code> | Sets example in tree to &#x27;project\enclosure\dinrail\plc\mod1\di1&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L534"></a>534 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L535"></a>535 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L536"></a>536 | <code>name&#160;=&#160;&quot;project&quot;</code> | Sets name in tree.level to &quot;project&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L537"></a>537 | <code>created_by&#160;=&#160;&quot;project_intake&quot;</code> | Sets created_by in tree.level to &quot;project_intake&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L538"></a>538 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L539"></a>539 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L540"></a>540 | <code>name&#160;=&#160;&quot;enclosure&quot;</code> | Sets name in tree.level to &quot;enclosure&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L541"></a>541 | <code>created_by&#160;=&#160;&quot;enclosure_layout&quot;</code> | Sets created_by in tree.level to &quot;enclosure_layout&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L542"></a>542 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L543"></a>543 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L544"></a>544 | <code>name&#160;=&#160;&quot;dinrail&quot;</code> | Sets name in tree.level to &quot;dinrail&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L545"></a>545 | <code>created_by&#160;=&#160;&quot;enclosure_layout&quot;</code> | Sets created_by in tree.level to &quot;enclosure_layout&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L546"></a>546 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L547"></a>547 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L548"></a>548 | <code>name&#160;=&#160;&quot;plc&quot;</code> | Sets name in tree.level to &quot;plc&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L549"></a>549 | <code>created_by&#160;=&#160;&quot;plc_configuration&quot;</code> | Sets created_by in tree.level to &quot;plc_configuration&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L550"></a>550 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L551"></a>551 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L552"></a>552 | <code>name&#160;=&#160;&quot;module&quot;</code> | Sets name in tree.level to &quot;module&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L553"></a>553 | <code>created_by&#160;=&#160;&quot;plc_configuration&quot;</code> | Sets created_by in tree.level to &quot;plc_configuration&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L554"></a>554 | <code>label_pattern&#160;=&#160;&quot;mod{n}&quot;</code> | Sets label_pattern in tree.level to &quot;mod{n}&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L555"></a>555 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L556"></a>556 | <code>[[tree.level]]</code> | Starts another record in the tree.level array of tables. |
| <a id="L557"></a>557 | <code>name&#160;=&#160;&quot;channel&quot;</code> | Sets name in tree.level to &quot;channel&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L558"></a>558 | <code>created_by&#160;=&#160;&quot;plc_configuration&quot;</code> | Sets created_by in tree.level to &quot;plc_configuration&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L559"></a>559 | <code>label_pattern&#160;=&#160;&quot;{io_type}{n}&quot;</code> | Sets label_pattern in tree.level to &quot;{io_type}{n}&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L560"></a>560 | <code>link_to&#160;=&#160;&quot;io_list&quot;</code> | Sets link_to in tree.level to &quot;io_list&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L561"></a>561 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L562"></a>562 | <code>[[tree.branch]]</code> | Starts another record in the tree.branch array of tables. |
| <a id="L563"></a>563 | <code>path&#160;=&#160;&#x27;project\power&#x27;</code> | Sets path in tree.branch to &#x27;project\power&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L564"></a>564 | <code>created_by&#160;=&#160;&quot;power_analysis&quot;</code> | Sets created_by in tree.branch to &quot;power_analysis&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L565"></a>565 | <code>holds&#160;=&#160;[&quot;power_summary&quot;,&#160;&quot;infeed_recommendation&quot;]</code> | Sets holds in tree.branch to [&quot;power_summary&quot;, &quot;infeed_recommendation&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L566"></a>566 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L567"></a>567 | <code>[[tree.branch]]</code> | Starts another record in the tree.branch array of tables. |
| <a id="L568"></a>568 | <code>path&#160;=&#160;&#x27;project\machine&#x27;</code> | Sets path in tree.branch to &#x27;project\machine&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L569"></a>569 | <code>created_by&#160;=&#160;&quot;machine_placement&quot;</code> | Sets created_by in tree.branch to &quot;machine_placement&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L570"></a>570 | <code>holds&#160;=&#160;[&quot;mcc&quot;,&#160;&quot;field_devices&quot;,&#160;&quot;managed_loads&quot;]</code> | Sets holds in tree.branch to [&quot;mcc&quot;, &quot;field_devices&quot;, &quot;managed_loads&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L571"></a>571 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L572"></a>572 | <code>[[tree.branch]]</code> | Starts another record in the tree.branch array of tables. |
| <a id="L573"></a>573 | <code>path&#160;=&#160;&#x27;project\drawings&#x27;</code> | Sets path in tree.branch to &#x27;project\drawings&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L574"></a>574 | <code>created_by&#160;=&#160;&quot;drawing_generation&quot;</code> | Sets created_by in tree.branch to &quot;drawing_generation&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L575"></a>575 | <code>holds&#160;=&#160;[&quot;io_ladder_drawings&quot;,&#160;&quot;power_distribution_drawing&quot;]</code> | Sets holds in tree.branch to [&quot;io_ladder_drawings&quot;, &quot;power_distribution_drawing&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L576"></a>576 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L577"></a>577 | <code>[[tree.branch]]</code> | Starts another record in the tree.branch array of tables. |
| <a id="L578"></a>578 | <code>path&#160;=&#160;&#x27;project\schedules&#x27;</code> | Sets path in tree.branch to &#x27;project\schedules&#x27;. This is declarative data; its consumer decides how it is used. |
| <a id="L579"></a>579 | <code>created_by&#160;=&#160;&quot;wire_schedule&quot;</code> | Sets created_by in tree.branch to &quot;wire_schedule&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L580"></a>580 | <code>holds&#160;=&#160;[&quot;wire_schedule&quot;,&#160;&quot;bom&quot;]</code> | Sets holds in tree.branch to [&quot;wire_schedule&quot;, &quot;bom&quot;]. This is declarative data; its consumer decides how it is used. |
