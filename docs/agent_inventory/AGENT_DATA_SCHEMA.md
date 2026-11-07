# Agent inventory data schema

`AGENTS_ON_FILE.json` separates standing project roles from individual collaboration threads. A role on the roster does not imply an active, credentialed, or concurrently running agent. Runtime statuses describe the last known thread report. A completed consultation can leave implementation and engineering acceptance open; active_at_last_snapshot is ongoing work, not a completion claim.

## Top-level fields

| Field | Meaning |
|---|---|
| `schema_version` | Version of this inventory format. Current value: `1`. |
| `generated_at` | Inventory snapshot date (ISO `YYYY-MM-DD`). |
| `project` | Project name, repository, inspected checkpoint, and record-authority note. |
| `agent_roles` | Canonical role definitions from the Alpha roster, including the owner-added Digital Design extension. |
| `runtime_instances` | Actual Codex multi-agent threads observed in this work, each linked to a role where appropriate. |
| `workflow_order` | Latest sequence supplied by the user; implementation alignment is still a remaining item. |
| `current_evidence` | Latest agent-reported test/native evidence plus scope limitations. |
| `remaining_items` | Ordered work records with priority, details and closure criteria. |
| `workspace_note` | Explains the safe location used for these deliverables. |

## Role record (`agent_roles[]`)

- `agent_id`: stable snake_case role key.
- `display_name`: human-readable role name.
- `record_type`: always `role`.
- `source`: roster document from which the standing role was transcribed.
- `layer`: charter layer or `extension_role` for Digital Design.
- `planned_wave`: Alpha roster planning wave; not a completion status.
- `reports_to`: `tony_cad` for specialists, null for the coordinator.
- `roster_state`: explicitly says the record is a role, not a live agent identity.
- `planned_effort_percent`: null because the Alpha roster does not record that value.
- `responsibility`: concise scope for the role.
- `scope_notes`: project-specific change or qualification.

## Runtime record (`runtime_instances[]`)

- `agent_id`: actual thread identifier suffix (`root`, `backend_builder`, etc.).
- `runtime_path`: collaboration path as observed in the thread.
- `role_id`: closest roster role; a mapping does not make the role and runtime identity interchangeable.
- `thread_status`: last observed state. `credit_limited_after_handoff` means work was reported and then a later continuation exhausted credits. `completed_with_write_block` records completion plus a denied documentation operation.
- `work_summary` and `last_evidence`: brief report, not an independent release approval.

## Remaining work record (`remaining_items[]`)

- `id`: stable list key (`R-01`, etc.).
- `priority`: `high`, `medium`, or `low` project priority; not safety severity.
- `title`, `details`: task definition and current condition.
- `acceptance`: evidence required to close the item.

A JSON Schema file accompanies this document. The inventory is a dated snapshot; update it when the charter or collaboration thread status changes.
