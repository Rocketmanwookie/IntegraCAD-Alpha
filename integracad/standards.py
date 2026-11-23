"""UL 508A Listing Gate and Standards Profile Guardrails (pure stdlib).

Evaluates physical parts, wire rules, safety circuits, and hazardous-location
declarations against explicit project standards profiles. Software outputs form
part of an Acceptance Documentation Package for qualified engineer review and
never confer UL listing, code compliance, or achieved safety PL/Category.
"""
from __future__ import annotations

import math
from typing import Any, Iterable

from .parts import bom_candidates

Record = dict[str, Any]

UL508A_BLOCKED = 'blocked_ul508a_defect'
UL508A_READY = 'ready_for_ul508a_review'
UL508A_BLOCKED_BANNER = (
    'BLOCKED - UNRESOLVED UL 508A DEFECTS (NOT READY FOR PANEL SHOP INSPECTION)'
)
UL508A_REVIEW_DISCLAIMER = (
    'Acceptance Documentation Package for qualified engineer & UL 508A MTR review. '
    'Software output does NOT confer UL Listing or NITW certification.'
)


def _props(record: Record) -> dict[str, Any]:
    p = record.get('properties')
    return p if isinstance(p, dict) else {}


def _has_source(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    return (
        isinstance(value, dict)
        and bool(value.get('document') or value.get('url') or value.get('title'))
        and bool(value.get('locator') or value.get('revision') or value.get('checked_date'))
    )


def _project_props(records_or_project: Any) -> dict[str, Any]:
    if isinstance(records_or_project, dict):
        if 'properties' in records_or_project and isinstance(records_or_project['properties'], dict):
            return records_or_project['properties']
        return records_or_project
    for r in records_or_project or ():
        if isinstance(r, dict) and r.get('kind') in {'CI_Project', 'project', 'infeed'}:
            return _props(r)
    return {}


def _extract_ul_fields(part: dict[str, Any]) -> dict[str, Any]:
    p = _props(part) if 'properties' in part and isinstance(part['properties'], dict) else part
    cert = p.get('certification') if isinstance(p.get('certification'), dict) else {}
    ul_status = p.get('ul_status', p.get('ul508a_status', cert.get('ul_status', cert.get('ul508a_status'))))
    ul_ccn = p.get('ul_ccn', p.get('ul_category_code', cert.get('ul_ccn', cert.get('ul_category_code', ''))))
    ul_file = p.get('ul_file_number', cert.get('ul_file_number', ''))
    ul_std = p.get('ul_standard', cert.get('ul_standard', ''))
    source = p.get('listing_source', cert.get('listing_source', p.get('source')))
    coas = p.get('ul_conditions_of_acceptability', cert.get('ul_conditions_of_acceptability', []))
    coa_reviewed = p.get('coa_reviewed', cert.get('coa_reviewed', False))
    coa_disp = p.get('coa_reviewer_disposition', cert.get('coa_reviewer_disposition', ''))
    return {
        'ul_status': str(ul_status).strip() if ul_status not in (None, '') else 'Unverified',
        'ul_ccn': str(ul_ccn or '').strip(),
        'ul_file_number': str(ul_file or '').strip(),
        'ul_standard': str(ul_std or '').strip(),
        'listing_source': source,
        'ul_conditions_of_acceptability': list(coas) if isinstance(coas, list) else ([str(coas)] if coas else []),
        'coa_reviewed': bool(coa_reviewed),
        'coa_reviewer_disposition': str(coa_disp or '').strip(),
        'circuit_zone': str(p.get('circuit_zone') or '').strip().lower(),
        'device_role': str(p.get('device_role') or p.get('role') or '').strip().lower(),
        'sccr_ka': p.get('sccr_ka'),
        'article_number': str(p.get('article_number') or p.get('part_number') or '').strip(),
        'manufacturer': str(p.get('manufacturer') or '').strip(),
    }


def evaluate_ul508a_listing_gate(
    project: dict[str, Any] | None,
    physical_parts: Iterable[dict[str, Any]],
) -> dict[str, Any]:
    """Enforce universal UL 508A part listing across database & PDF exports."""
    proj = _project_props(project or {})
    enabled = bool(proj.get('ul508a_enabled'))
    parts = list(physical_parts)
    if not enabled:
        return {
            'enabled': False,
            'status': 'not_applicable',
            'compliant_parts': [],
            'blockers': [],
            'rows': [],
            'banner': '',
            'certified': False,
            'basis': 'UL 508A is not enabled on this project',
        }

    compliant: list[str] = []
    blockers: list[dict[str, Any]] = []
    rows: list[dict[str, Any]] = []

    for index, part in enumerate(parts, 1):
        pid = str(part.get('id') or f'part-{index}')
        label = str(part.get('label') or pid)
        meta = _extract_ul_fields(part)
        part_issues: list[tuple[str, str]] = []

        if meta['ul_status'] not in {'UL_Listed', 'UL_Recognized'}:
            part_issues.append((
                'unlisted_or_unverified',
                f"Part '{label}' has UL status '{meta['ul_status']}'; every part in a UL 508A project must be UL_Listed or UL_Recognized",
            ))
        if not meta['ul_file_number']:
            part_issues.append(('missing_ul_file_number', f"Part '{label}' is missing a verified UL file number (e.g., E123456)"))
        if not meta['ul_ccn']:
            part_issues.append(('missing_ul_ccn', f"Part '{label}' is missing a UL Category Control Number (CCN)"))
        if not _has_source(meta['listing_source']):
            part_issues.append(('missing_listing_source', f"Part '{label}' is missing a locatable UL listing source citation"))
        if meta['ul_status'] == 'UL_Recognized':
            if not meta['ul_conditions_of_acceptability'] or not meta['coa_reviewed']:
                part_issues.append((
                    'unreviewed_recognized_coa',
                    f"UL Recognized part '{label}' requires documented Conditions of Acceptability and reviewer sign-off (coa_reviewed=True)",
                ))

        # Hard guardrail: UL 1077 / QVNU2 supplementary protectors cannot serve as Feeder/Branch OCPD.
        is_ul1077 = meta['ul_standard'].upper().replace(' ', '') == 'UL1077' or meta['ul_ccn'].upper() == 'QVNU2'
        if is_ul1077 and (
            meta['circuit_zone'] in {'feeder', 'branch'}
            or meta['device_role'] in {'circuit_breaker', 'disconnect', 'fuse_assembly', 'bcpd'}
        ):
            part_issues.append((
                'ul1077_in_branch_or_feeder_slot',
                f"Part '{label}' is UL 1077 / QVNU2 supplementary protection and is hard-blocked from Feeder/Branch OCPD slots under UL 508A",
            ))

        # UL 508A Rev. 2025-06-26: one-port SPDs connected to power circuits require explicit SCCR.
        if (meta['device_role'] == 'spd' or meta['ul_ccn'].upper() == 'VZCA') and meta['circuit_zone'] != 'control':
            sccr = meta['sccr_ka']
            valid_sccr = False
            if sccr not in (None, '') and not isinstance(sccr, bool):
                try:
                    valid_sccr = math.isfinite(float(sccr)) and float(sccr) > 0
                except (TypeError, ValueError):
                    valid_sccr = False
            if not valid_sccr:
                part_issues.append((
                    'spd_missing_sccr',
                    f"Power-circuit SPD '{label}' requires an explicit marked SCCR (kA) under UL 508A Rev. 2025-06-26",
                ))

        for code, msg in part_issues:
            blockers.append({
                'part_id': pid,
                'label': label,
                'article_number': meta['article_number'],
                'code': code,
                'message': msg,
            })

        if not part_issues:
            compliant.append(pid)

        rows.append({
            'id': pid,
            'label': label,
            'article_number': meta['article_number'],
            'manufacturer': meta['manufacturer'],
            'ul_status': meta['ul_status'],
            'ul_ccn': meta['ul_ccn'],
            'ul_file_number': meta['ul_file_number'],
            'ul_standard': meta['ul_standard'],
            'coa_status': (
                'reviewed' if meta['ul_status'] == 'UL_Recognized' and meta['coa_reviewed']
                else ('coa_review_required' if meta['ul_status'] == 'UL_Recognized' else 'n/a')
            ),
            'circuit_zone': meta['circuit_zone'] or 'unspecified',
            'sccr_ka': '' if meta['sccr_ka'] is None else meta['sccr_ka'],
            'gate_status': 'blocked' if part_issues else 'verified_metadata',
            'issues': '; '.join(msg for _, msg in part_issues),
        })

    if not parts:
        blockers.append({
            'part_id': '',
            'label': 'Project BOM',
            'article_number': '',
            'code': 'empty_bom',
            'message': 'UL 508A project contains no physical parts to audit',
        })

    status = UL508A_BLOCKED if blockers else UL508A_READY
    return {
        'enabled': True,
        'status': status,
        'compliant_parts': compliant,
        'blockers': blockers,
        'rows': rows,
        'banner': UL508A_BLOCKED_BANNER if blockers else UL508A_REVIEW_DISCLAIMER,
        'certified': False,
        'basis': UL508A_REVIEW_DISCLAIMER,
    }


def ul508a_gate_for_records(records: Iterable[Record]) -> dict[str, Any]:
    """Convenience helper evaluating the UL 508A Listing Gate on a full record list."""
    recs = list(records)
    return evaluate_ul508a_listing_gate(_project_props(recs), bom_candidates(recs))
