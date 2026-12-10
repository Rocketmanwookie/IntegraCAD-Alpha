# docs/agent_inventory/AGENT_DATA_SCHEMA.md

[Original file](../../../../agent_inventory/AGENT_DATA_SCHEMA.md) · [All files](../../../FILE_GUIDE.md)

## What it is and what it does

Project document: Agent inventory data schema. The companion lists its sections and direct file references.

Source SHA-256: `4e283faf81a94bf6af14c7296f2a8dba64d4d47aaed5257e7a1e59fb3f056634`. Size: 3,080 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [docs/agent_inventory/AGENTS_ON_FILE.json](AGENTS_ON_FILE.json.md) — literal reference on line 3.

Incoming imports and literal references from other scanned files:

- [docs/agent_inventory/README.md](README.md.md) — literal reference on line 12.

## Document sections

- Agent inventory data schema
- Top-level fields
- Role record (`agent_roles[]`)
- Runtime record (`runtime_instances[]`)
- Remaining work record (`remaining_items[]`)

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>#&#160;Agent&#160;inventory&#160;data&#160;schema</code> | Starts the section “Agent inventory data schema”. |
| <a id="L2"></a>2 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L3"></a>3 | <code>`AGENTS_ON_FILE.json`&#160;separates&#160;standing&#160;project&#160;roles&#160;from&#160;individual&#160;collaboration&#160;threads.&#160;A&#160;role&#160;on&#160;the&#160;roster&#160;does&#160;not&#160;imply&#160;an&#160;active,&#160;credentialed,&#160;or&#160;concurrently&#160;running&#160;agent.&#160;Runtime&#160;statuses&#160;describe&#160;the&#160;last&#160;known&#160;thread&#160;report.&#160;A&#160;completed&#160;consultation&#160;can&#160;leave&#160;implementation&#160;and&#160;engineering&#160;acceptance&#160;open;&#160;active_at_last_snapshot&#160;is&#160;ongoing&#160;work,&#160;not&#160;a&#160;completion&#160;claim.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>##&#160;Top-level&#160;fields</code> | Starts the section “Top-level fields”. |
| <a id="L6"></a>6 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L7"></a>7 | <code>&#124;&#160;Field&#160;&#124;&#160;Meaning&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L8"></a>8 | <code>&#124;---&#124;---&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L9"></a>9 | <code>&#124;&#160;`schema_version`&#160;&#124;&#160;Version&#160;of&#160;this&#160;inventory&#160;format.&#160;Current&#160;value:&#160;`1`.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L10"></a>10 | <code>&#124;&#160;`generated_at`&#160;&#124;&#160;Inventory&#160;snapshot&#160;date&#160;(ISO&#160;`YYYY-MM-DD`).&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L11"></a>11 | <code>&#124;&#160;`project`&#160;&#124;&#160;Project&#160;name,&#160;repository,&#160;inspected&#160;checkpoint,&#160;and&#160;record-authority&#160;note.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L12"></a>12 | <code>&#124;&#160;`agent_roles`&#160;&#124;&#160;Canonical&#160;role&#160;definitions&#160;from&#160;the&#160;Alpha&#160;roster,&#160;including&#160;the&#160;owner-added&#160;Digital&#160;Design&#160;extension.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L13"></a>13 | <code>&#124;&#160;`runtime_instances`&#160;&#124;&#160;Actual&#160;Codex&#160;multi-agent&#160;threads&#160;observed&#160;in&#160;this&#160;work,&#160;each&#160;linked&#160;to&#160;a&#160;role&#160;where&#160;appropriate.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L14"></a>14 | <code>&#124;&#160;`workflow_order`&#160;&#124;&#160;Latest&#160;sequence&#160;supplied&#160;by&#160;the&#160;user;&#160;implementation&#160;alignment&#160;is&#160;still&#160;a&#160;remaining&#160;item.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L15"></a>15 | <code>&#124;&#160;`current_evidence`&#160;&#124;&#160;Latest&#160;agent-reported&#160;test/native&#160;evidence&#160;plus&#160;scope&#160;limitations.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L16"></a>16 | <code>&#124;&#160;`remaining_items`&#160;&#124;&#160;Ordered&#160;work&#160;records&#160;with&#160;priority,&#160;details&#160;and&#160;closure&#160;criteria.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L17"></a>17 | <code>&#124;&#160;`workspace_note`&#160;&#124;&#160;Explains&#160;the&#160;safe&#160;location&#160;used&#160;for&#160;these&#160;deliverables.&#160;&#124;</code> | Markdown table row; its cells associate the values shown in the source column. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>##&#160;Role&#160;record&#160;(`agent_roles[]`)</code> | Starts the section “Role record (`agent_roles[]`)”. |
| <a id="L20"></a>20 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L21"></a>21 | <code>-&#160;`agent_id`:&#160;stable&#160;snake_case&#160;role&#160;key.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L22"></a>22 | <code>-&#160;`display_name`:&#160;human-readable&#160;role&#160;name.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L23"></a>23 | <code>-&#160;`record_type`:&#160;always&#160;`role`.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L24"></a>24 | <code>-&#160;`source`:&#160;roster&#160;document&#160;from&#160;which&#160;the&#160;standing&#160;role&#160;was&#160;transcribed.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L25"></a>25 | <code>-&#160;`layer`:&#160;charter&#160;layer&#160;or&#160;`extension_role`&#160;for&#160;Digital&#160;Design.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L26"></a>26 | <code>-&#160;`planned_wave`:&#160;Alpha&#160;roster&#160;planning&#160;wave;&#160;not&#160;a&#160;completion&#160;status.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L27"></a>27 | <code>-&#160;`reports_to`:&#160;`tony_cad`&#160;for&#160;specialists,&#160;null&#160;for&#160;the&#160;coordinator.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L28"></a>28 | <code>-&#160;`roster_state`:&#160;explicitly&#160;says&#160;the&#160;record&#160;is&#160;a&#160;role,&#160;not&#160;a&#160;live&#160;agent&#160;identity.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L29"></a>29 | <code>-&#160;`planned_effort_percent`:&#160;null&#160;because&#160;the&#160;Alpha&#160;roster&#160;does&#160;not&#160;record&#160;that&#160;value.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L30"></a>30 | <code>-&#160;`responsibility`:&#160;concise&#160;scope&#160;for&#160;the&#160;role.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L31"></a>31 | <code>-&#160;`scope_notes`:&#160;project-specific&#160;change&#160;or&#160;qualification.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L32"></a>32 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L33"></a>33 | <code>##&#160;Runtime&#160;record&#160;(`runtime_instances[]`)</code> | Starts the section “Runtime record (`runtime_instances[]`)”. |
| <a id="L34"></a>34 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L35"></a>35 | <code>-&#160;`agent_id`:&#160;actual&#160;thread&#160;identifier&#160;suffix&#160;(`root`,&#160;`backend_builder`,&#160;etc.).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L36"></a>36 | <code>-&#160;`runtime_path`:&#160;collaboration&#160;path&#160;as&#160;observed&#160;in&#160;the&#160;thread.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L37"></a>37 | <code>-&#160;`role_id`:&#160;closest&#160;roster&#160;role;&#160;a&#160;mapping&#160;does&#160;not&#160;make&#160;the&#160;role&#160;and&#160;runtime&#160;identity&#160;interchangeable.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L38"></a>38 | <code>-&#160;`thread_status`:&#160;last&#160;observed&#160;state.&#160;`credit_limited_after_handoff`&#160;means&#160;work&#160;was&#160;reported&#160;and&#160;then&#160;a&#160;later&#160;continuation&#160;exhausted&#160;credits.&#160;`completed_with_write_block`&#160;records&#160;completion&#160;plus&#160;a&#160;denied&#160;documentation&#160;operation.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L39"></a>39 | <code>-&#160;`work_summary`&#160;and&#160;`last_evidence`:&#160;brief&#160;report,&#160;not&#160;an&#160;independent&#160;release&#160;approval.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L40"></a>40 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L41"></a>41 | <code>##&#160;Remaining&#160;work&#160;record&#160;(`remaining_items[]`)</code> | Starts the section “Remaining work record (`remaining_items[]`)”. |
| <a id="L42"></a>42 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L43"></a>43 | <code>-&#160;`id`:&#160;stable&#160;list&#160;key&#160;(`R-01`,&#160;etc.).</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L44"></a>44 | <code>-&#160;`priority`:&#160;`high`,&#160;`medium`,&#160;or&#160;`low`&#160;project&#160;priority;&#160;not&#160;safety&#160;severity.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L45"></a>45 | <code>-&#160;`title`,&#160;`details`:&#160;task&#160;definition&#160;and&#160;current&#160;condition.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L46"></a>46 | <code>-&#160;`acceptance`:&#160;evidence&#160;required&#160;to&#160;close&#160;the&#160;item.</code> | Records the listed instruction, fact, or reference; this is documentation rather than executable code. |
| <a id="L47"></a>47 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L48"></a>48 | <code>A&#160;JSON&#160;Schema&#160;file&#160;accompanies&#160;this&#160;document.&#160;The&#160;inventory&#160;is&#160;a&#160;dated&#160;snapshot;&#160;update&#160;it&#160;when&#160;the&#160;charter&#160;or&#160;collaboration&#160;thread&#160;status&#160;changes.</code> | Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials. |
