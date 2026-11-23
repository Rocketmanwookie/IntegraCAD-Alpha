"""Versioned engineering calculation persistence, stale-input detection, and review guards.

Calculation records are stored as non-physical ``CI_Calculation`` objects in the
existing SQLite ``objects`` table (schema_version=1), so they automatically
participate in undo/redo snapshots, FCStd save/reopen, and portable bundles
while remaining strictly excluded from physical BOMs.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from typing import Any, Iterable

CALC_SCHEMA_VERSION = 1

CALC_TYPES = {
    'load_totals',
    'infeed_power_review',
    'operating_cases',
    'branch_proposals',
    'conductor_sizing',
    'sccr_report',
    'thermal_budget',
    'safety_summary',
    'layout_fit',
    'panel_system_suggestions',
    'wire_schedule_review',
}

REVIEW_DISPOSITIONS = {'unreviewed', 'needs_review', 'accepted_for_design', 'verified', 'rejected'}
ACCEPTED_DISPOSITIONS = {'accepted_for_design', 'verified'}

Record = dict[str, Any]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _canonical_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def _sha256(payload: Any) -> str:
    return hashlib.sha256(_canonical_json(payload).encode('utf-8')).hexdigest()


def _props(record: Record) -> dict[str, Any]:
    p = record.get('properties')
    return p if isinstance(p, dict) else {}


def _is_load_record(record: Record) -> bool:
    kind = record.get('kind', '')
    return kind in {'CI_Circuit', 'CI_MotorBranch', 'CI_ManagedLoad', 'CI_ControlledLoad', 'load', 'motor', 'heater', 'servo', 'circuit'}


def _is_wire_record(record: Record) -> bool:
    return record.get('kind', '') in {'CI_Wire', 'CI_Cable', 'wire', 'cable', 'connection'}


def dependency_slice(records: Iterable[Record], calc_type: str) -> list[Record]:
    """Return the exact deterministic subset of records that govern ``calc_type``."""
    if calc_type not in CALC_TYPES:
        raise ValueError(f'Unsupported calculation type: {calc_type}')
    all_records = [r for r in records if r.get('kind') != 'CI_Calculation']
    by_id = {r['id']: r for r in all_records if 'id' in r}

    if calc_type in {'load_totals', 'infeed_power_review', 'operating_cases', 'branch_proposals'}:
        selected = [r for r in all_records if r.get('kind') == 'CI_Project' or _is_load_record(r)]
    elif calc_type in {'conductor_sizing', 'wire_schedule_review'}:
        selected = [r for r in all_records if r.get('kind') == 'CI_Project' or _is_wire_record(r)]
    elif calc_type == 'sccr_report':
        power_edges = [r for r in all_records if _is_wire_record(r) and _props(r).get('connection_type') == 'power']
        endpoint_ids = {
            eid
            for edge in power_edges
            for eid in (_props(edge).get('from_id'), _props(edge).get('to_id'))
            if eid in by_id
        }
        selected = [
            r for r in all_records
            if r.get('kind') == 'CI_Project' or r in power_edges or r.get('id') in endpoint_ids
        ]
    elif calc_type == 'thermal_budget':
        selected = [
            r for r in all_records
            if r.get('kind') in {'CI_Panel', 'panel'}
            or _props(r).get('thermal_included')
            or 'heat_loss_w' in _props(r)
        ]
    elif calc_type == 'safety_summary':
        selected = [
            r for r in all_records
            if r.get('kind') in {'CI_SafetyCircuit', 'CI_SafetyDevice', 'safety', 'safety_circuit'}
            or (_is_wire_record(r) and _props(r).get('connection_type') == 'safety')
        ]
    elif calc_type == 'layout_fit':
        selected = [
            r for r in all_records
            if r.get('kind') in {'CI_Panel', 'CI_Backplate', 'CI_DINRail', 'panel'}
            or any(k in _props(r) for k in ('layout', 'position', 'rotation', 'width', 'height', 'depth'))
        ]
    else:  # panel_system_suggestions
        selected = [
            r for r in all_records
            if r.get('kind') in {'CI_Project', 'CI_Panel', 'CI_Signal'}
            or _props(r).get('dc_power_included')
            or _props(r).get('field_terminal_required')
            or 'layout' in _props(r)
            or 'depth' in _props(r)
        ]

    selected.sort(key=lambda r: str(r.get('id', '')))
    return selected


def _record_fingerprint_entry(record: Record) -> dict[str, Any]:
    props = dict(_props(record))
    # Strip volatile display-only projections that do not alter engineering inputs
    for ignored in ('form_submission_ids', 'form_request_ids'):
        props.pop(ignored, None)
    return {
        'id': record.get('id', ''),
        'kind': record.get('kind', ''),
        'label': record.get('label', ''),
        'parent_id': record.get('parent_id'),
        'properties': props,
    }


def input_fingerprint(
    records: Iterable[Record],
    calc_type: str,
    rule_snapshot: Any = None,
) -> dict[str, Any]:
    """Compute canonical dependency hashes for automatic staleness checks."""
    sliced = dependency_slice(records, calc_type)
    entries = [_record_fingerprint_entry(r) for r in sliced]
    record_hashes = {entry['id']: _sha256(entry) for entry in entries}
    rule_hash = _sha256(rule_snapshot) if rule_snapshot is not None else None
    combined = _sha256({'calc_type': calc_type, 'records': entries, 'rule_sha256': rule_hash})
    return {
        'input_record_ids': [entry['id'] for entry in entries],
        'input_record_hashes': record_hashes,
        'input_digest_sha256': combined,
        'rule_sha256': rule_hash,
    }


def _collect_records(project) -> list[Record]:
    records = project.list()
    known = {r['id'] for r in records}
    for edge in project.connections():
        p = dict(edge['properties'])
        if p.get('wire_id') in known:
            continue
        p.update(from_id=edge['source_id'], to_id=edge['target_id'])
        records.append({
            'id': edge['id'],
            'kind': 'connection',
            'label': p.get('label', edge['id']),
            'parent_id': None,
            'properties': p,
        })
    return records


def record_calculation(
    project,
    calc_type: str,
    result: dict[str, Any],
    *,
    records: Iterable[Record] | None = None,
    rule_snapshot: Any = None,
    rule_asset_path: str | None = None,
    rule_source: Any = None,
    rule_profile: str = '',
    preconditions: dict[str, Any] | None = None,
    reviewer: str = '',
    review_disposition: str = 'needs_review',
    review_note: str = '',
    label: str | None = None,
) -> Record:
    """Persist a versioned CI_Calculation object into ProjectStore."""
    if calc_type not in CALC_TYPES:
        raise ValueError(f'Unsupported calculation type: {calc_type}')
    if not isinstance(result, dict):
        raise ValueError('Calculation result must be a dictionary')
    if review_disposition not in REVIEW_DISPOSITIONS:
        raise ValueError(f'Unsupported review disposition: {review_disposition}')
    if review_disposition in ACCEPTED_DISPOSITIONS:
        if not str(reviewer).strip():
            raise ValueError('Accepted or verified calculation review requires a reviewer name')
        if result.get('status') == 'blocked_missing_input':
            raise ValueError('Blocked calculation results cannot be marked accepted_for_design or verified')

    source_records = list(records) if records is not None else _collect_records(project)
    fp = input_fingerprint(source_records, calc_type, rule_snapshot=rule_snapshot)

    prior = [
        r for r in project.list('CI_Calculation')
        if _props(r).get('calc_type') == calc_type
    ]
    prior.sort(key=lambda r: int(_props(r).get('calc_version', 0)))
    previous = prior[-1] if prior else None
    version = (int(_props(previous).get('calc_version', 0)) + 1) if previous else 1

    if rule_source is None and isinstance(rule_snapshot, dict):
        rule_source = rule_snapshot.get('source') or rule_snapshot.get('fault_source')
    if not rule_profile and isinstance(rule_snapshot, dict):
        rule_profile = str(rule_snapshot.get('profile', '') or '')

    issues = result.get('issues') if isinstance(result.get('issues'), list) else []
    missing_pre = result.get('missing_preconditions') if isinstance(result.get('missing_preconditions'), list) else []
    unresolved_count = len(issues) + len(missing_pre)

    props = {
        'schema_version': CALC_SCHEMA_VERSION,
        'calc_type': calc_type,
        'calc_version': version,
        'supersedes_id': previous['id'] if previous else None,
        'computed_at': _now(),
        'project_revision': len(project.revisions()),
        'input_record_ids': fp['input_record_ids'],
        'input_record_hashes': fp['input_record_hashes'],
        'input_digest_sha256': fp['input_digest_sha256'],
        'rule_snapshot': rule_snapshot,
        'rule_asset_path': rule_asset_path or '',
        'rule_sha256': fp['rule_sha256'],
        'rule_profile': rule_profile,
        'rule_source': rule_source,
        'preconditions': preconditions or {},
        'result': result,
        'calc_status': str(result.get('status', 'unknown')),
        'unresolved_count': unresolved_count,
        'review_disposition': review_disposition,
        'review_status': 'verified' if review_disposition in ACCEPTED_DISPOSITIONS else review_disposition,
        'reviewer': str(reviewer).strip(),
        'reviewed_at': _now() if str(reviewer).strip() else '',
        'review_note': str(review_note),
        'certified': False,
        'authenticated_reviewer': False,
        'approval_scope': 'Calculation record for engineering review; not code compliance or safety certification',
    }
    record_label = label or f'{calc_type} v{version}'
    return project.create('CI_Calculation', record_label, props)


def evaluate_staleness(
    calc_record: Record,
    current_records: Iterable[Record],
    *,
    all_calc_records: Iterable[Record] | None = None,
) -> dict[str, Any]:
    """Dynamically determine whether a persisted CI_Calculation is current or stale."""
    props = _props(calc_record)
    calc_type = props.get('calc_type', '')
    if calc_type not in CALC_TYPES:
        return {
            'freshness': 'stale',
            'stale': True,
            'superseded': False,
            'review_invalidated': True,
            'stale_reasons': [f'Unknown calculation type: {calc_type}'],
        }

    current_list = list(current_records)
    live_fp = input_fingerprint(current_list, calc_type, rule_snapshot=props.get('rule_snapshot'))
    saved_digest = props.get('input_digest_sha256')
    saved_hashes = props.get('input_record_hashes') if isinstance(props.get('input_record_hashes'), dict) else {}
    live_hashes = live_fp['input_record_hashes']

    reasons = []
    if saved_digest != live_fp['input_digest_sha256']:
        added = sorted(set(live_hashes) - set(saved_hashes))
        removed = sorted(set(saved_hashes) - set(live_hashes))
        modified = sorted(k for k in set(saved_hashes).intersection(live_hashes) if saved_hashes[k] != live_hashes[k])
        if added:
            reasons.append('added inputs: ' + ', '.join(added))
        if removed:
            reasons.append('removed inputs: ' + ', '.join(removed))
        if modified:
            reasons.append('modified inputs: ' + ', '.join(modified))
        if not reasons:
            reasons.append('upstream input digest changed')

    stale = bool(reasons)

    # Check if superseded by a higher version of the same calc_type
    superseded = False
    pool = list(all_calc_records) if all_calc_records is not None else [
        r for r in current_list if r.get('kind') == 'CI_Calculation'
    ]
    my_ver = int(props.get('calc_version', 0))
    for other in pool:
        if other.get('id') != calc_record.get('id') and _props(other).get('calc_type') == calc_type:
            if int(_props(other).get('calc_version', 0)) > my_ver:
                superseded = True
                break

    disposition = props.get('review_disposition', props.get('review_status', 'needs_review'))
    review_invalidated = stale and disposition in ACCEPTED_DISPOSITIONS
    freshness = 'stale' if stale else ('superseded' if superseded else 'current')
    return {
        'freshness': freshness,
        'stale': stale,
        'superseded': superseded,
        'review_invalidated': review_invalidated,
        'stale_reasons': reasons,
    }


def enrich_calculation_records(records: Iterable[Record]) -> list[Record]:
    """Return copies of records with live freshness/staleness attached to CI_Calculation."""
    items = list(records)
    calcs = [r for r in items if r.get('kind') == 'CI_Calculation']
    if not calcs:
        return items
    enriched = []
    for r in items:
        if r.get('kind') != 'CI_Calculation':
            enriched.append(r)
            continue
        status = evaluate_staleness(r, items, all_calc_records=calcs)
        new_props = dict(_props(r), **status)
        enriched.append(dict(r, properties=new_props))
    return enriched


def set_calculation_review(
    project,
    calc_id: str,
    disposition: str,
    reviewer: str,
    note: str = '',
    *,
    current_records: Iterable[Record] | None = None,
) -> Record:
    """Record a local reviewer disposition on a persisted calculation with hard guards."""
    record = project.get(calc_id)
    if record.get('kind') != 'CI_Calculation':
        raise ValueError('Choose a CI_Calculation record to review')
    if disposition not in REVIEW_DISPOSITIONS:
        raise ValueError(f'Unsupported review disposition: {disposition}')
    reviewer_clean = str(reviewer).strip()
    if not reviewer_clean:
        raise ValueError('Reviewer attribution name is required')
    props = _props(record)
    if disposition in ACCEPTED_DISPOSITIONS:
        if props.get('calc_status') == 'blocked_missing_input':
            raise ValueError('Cannot accept a calculation whose status is blocked_missing_input')
        records = list(current_records) if current_records is not None else _collect_records(project)
        state = evaluate_staleness(record, records)
        if state['stale']:
            raise ValueError('Cannot accept a stale calculation; re-run calculation against current inputs first')

    updates = {
        'review_disposition': disposition,
        'review_status': 'verified' if disposition in ACCEPTED_DISPOSITIONS else disposition,
        'reviewer': reviewer_clean,
        'reviewed_at': _now(),
        'review_note': str(note),
    }
    return project.update(calc_id, updates)
