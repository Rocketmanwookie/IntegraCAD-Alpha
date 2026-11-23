"""Portable CSV schedules and printable SVG engineering drawings.

Drawings use project geometry/relationships and user-authored ladder rungs.
They do not synthesize manufacturer geometry or approved electrical designs.
"""
from __future__ import annotations
import csv
import html
import json
import math
import textwrap
from pathlib import Path
from typing import Any, Iterable
from .engineering import wire_schedule, safety_summary, load_totals, layout_fit
from .calculations import evaluate_staleness
from .standards import evaluate_standards_guardrails, standards_profile_tuple, ul508a_gate_for_records

ACCEPTANCE_DISCLAIMER = (
    'IntegraCAD Alpha generates Acceptance Documentation Packages for qualified engineer review. '
    'Passing through software never grants engineering approval, UL listing, code compliance, or safety certification.'
)
ACCEPTANCE_BLOCKED_BANNER = 'BLOCKED - UNRESOLVED DEFECTS (NOT READY FOR ENGINEERING ACCEPTANCE)'
ACCEPTANCE_READY_BANNER = 'ACCEPTANCE DOCUMENTATION PACKAGE - FOR QUALIFIED ENGINEER REVIEW ONLY'


def acceptance_documentation_summary(records: Iterable[Record], rules=None) -> dict[str, Any]:
    """Aggregate UL 508A, Standards Guardrail, and calculation-staleness blockers for engineer handoff."""
    recs = list(records)
    projects = [r for r in recs if r.get('kind') in {'CI_Project', 'project', 'infeed'}]
    proj = _p(projects[0]) if projects else {}
    ul508a = ul508a_gate_for_records(recs)
    guardrails = evaluate_standards_guardrails(recs, rules=rules)
    calcs = [r for r in recs if r.get('kind') == 'CI_Calculation']
    stale_calcs = []
    for c in calcs:
        state = evaluate_staleness(c, recs, all_calc_records=calcs)
        if state['stale']:
            stale_calcs.append({'id': c['id'], 'calc_type': _p(c).get('calc_type', ''), 'reasons': state['stale_reasons']})

    blockers: list[dict[str, Any]] = []
    for b in ul508a.get('blockers', []):
        blockers.append({'source': 'ul508a_listing_gate', 'code': b['code'], 'message': b['message']})
    for f in guardrails.get('findings', []):
        if f.get('severity') == 'blocker':
            blockers.append({'source': 'standards_guardrails', 'code': f['code'], 'message': f['message']})
    for sc in stale_calcs:
        blockers.append({
            'source': 'calculation_staleness',
            'code': 'stale_calculation',
            'message': f"Calculation '{sc['id']}' ({sc['calc_type']}) is stale: {'; '.join(sc['reasons'])}",
        })

    return {
        'package_type': 'Acceptance Documentation Package',
        'standards_profile': standards_profile_tuple(proj),
        'status': 'blocked_unresolved_defects' if blockers else 'ready_for_engineer_review',
        'blocker_count': len(blockers),
        'blockers': blockers,
        'ul508a_status': ul508a['status'],
        'guardrails_status': guardrails['status'],
        'stale_calculation_count': len(stale_calcs),
        'banner': ACCEPTANCE_BLOCKED_BANNER if blockers else ACCEPTANCE_READY_BANNER,
        'disclaimer': ACCEPTANCE_DISCLAIMER,
        'certified': False,
        'approved_by_software': False,
    }


def draft_drawing_types() -> tuple[str, ...]:
    """Drawing views available before final machine routing and BOM release."""
    return ('panel', 'ladder', 'single_line', 'safety')
from .parts import bom_candidates

Record = dict[str, Any]


def _p(record):
    return record.get('properties', {})


def _text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True) if isinstance(value,(dict,list)) else str(value if value is not None else '')


def schedule_rows(records: Iterable[Record], kind='signals', rules=None) -> list[dict[str,Any]]:
    """Flat export rows preserve record IDs, source and review status."""
    records = list(records)
    if kind in {'wires','wire'}:
        return wire_schedule(records,rules)['rows']
    if kind == 'safety':
        return safety_summary(records)['rows']
    if kind == 'loads':
        return load_totals(records)['rows']
    if kind == 'controlled_loads':
        from .controlled_loads import derive_controlled_load_requirements, normalize_controlled_load
        projects = [r for r in records if r.get('kind') == 'CI_Project']
        profile = _p(projects[0]) if projects else {}
        rows = []
        for r in records:
            if r.get('kind') not in {'CI_ControlledLoad', 'CI_ManagedLoad', 'CI_Circuit', 'CI_MotorBranch', 'motor', 'heater', 'servo', 'load', 'circuit'}:
                continue
            norm = normalize_controlled_load(r)
            derived = derive_controlled_load_requirements(norm, profile)
            plate = norm['motor_plate']
            rows.append({
                'id': r['id'],
                'tag': norm['tag'],
                'kind': r.get('kind', ''),
                'branch_category': derived['branch_category'],
                'voltage_v': plate.get('connected_voltage_v', norm.get('voltage_v', '')),
                'phases': plate.get('phases', norm.get('phases', '')),
                'nameplate_fla_a': plate.get('nameplate_fla_a', ''),
                'nec_table_flc_a': plate.get('nec_table_flc_a', ''),
                'rated_shaft_power': (
                    f"{plate['rated_shaft_power_value']} {plate['rated_shaft_power_unit']}"
                    if plate.get('rated_shaft_power_value') not in (None, '') else ''
                ),
                'service_factor': plate.get('service_factor', ''),
                'nema_code_letter': plate.get('nema_code_letter', ''),
                'has_holding_brake': plate.get('has_holding_brake', False),
                'required_panel_roles': ', '.join(derived['required_panel_roles']),
                'bcpd_basis': derived['bcpd_basis'],
                'overload_basis': derived['overload_basis'],
                'status': derived['status'],
                'missing_fields': '; '.join(derived['missing_motor_plate_fields']),
                'review_status': _p(r).get('review_status', 'unreviewed'),
            })
        return rows
    if kind == 'calculations':
        calcs = [r for r in records if r.get('kind') == 'CI_Calculation']
        rows = []
        for r in calcs:
            p = _p(r)
            state = evaluate_staleness(r, records, all_calc_records=calcs)
            rows.append({
                'id': r['id'],
                'label': r.get('label', ''),
                'calc_type': p.get('calc_type', ''),
                'calc_version': p.get('calc_version', 1),
                'computed_at': p.get('computed_at', ''),
                'calc_status': p.get('calc_status', ''),
                'freshness': state['freshness'],
                'stale': state['stale'],
                'stale_reasons': '; '.join(state['stale_reasons']),
                'review_disposition': p.get('review_disposition', p.get('review_status', 'needs_review')),
                'review_invalidated': state['review_invalidated'],
                'reviewer': p.get('reviewer', ''),
                'reviewed_at': p.get('reviewed_at', ''),
                'rule_profile': p.get('rule_profile', ''),
                'rule_source': p.get('rule_source', ''),
                'rule_sha256': p.get('rule_sha256', ''),
                'unresolved_count': p.get('unresolved_count', 0),
                'certified': False,
            })
        return rows
    if kind == 'ul508a':
        return ul508a_gate_for_records(records)['rows']
    if kind == 'bom':
        rows = []
        for r in bom_candidates(records):
            p = _p(r)
            cert = p.get('certification') if isinstance(p.get('certification'), dict) else {}
            rows.append({
                'id': r['id'], 'label': r.get('label', ''), 'kind': r.get('kind', ''),
                'quantity': p.get('quantity', 1), 'manufacturer': p.get('manufacturer', ''),
                'part_number': p.get('part_number', p.get('article_number', '')),
                'ul_status': p.get('ul_status', p.get('ul508a_status', cert.get('ul_status', ''))),
                'ul_ccn': p.get('ul_ccn', p.get('ul_category_code', cert.get('ul_ccn', ''))),
                'ul_file_number': p.get('ul_file_number', cert.get('ul_file_number', '')),
                'source': p.get('source', ''),
                'review_status': p.get('review_status', 'unreviewed'),
                'parent_id': r.get('parent_id', ''),
            })
        return rows
    aliases = {
        'signals':{'signal','io','CI_Signal'}, 'terminals':{'terminal','terminal_strip','CI_Terminal','CI_TerminalStrip'},
        'circuits':{'circuit','motor','heater','servo','CI_Circuit','CI_MotorBranch','CI_ManagedLoad','CI_ControlledLoad'},
        'hardware':{'plc','cpu','module','hardware','CI_SiemensS71200'},
        'forms':{'form_submission','CI_FormSubmission'}, 'infeed':{'infeed','CI_Project'},
        'trace':{'connection','wire','cable','CI_Wire','CI_Cable'},
    }
    if kind not in aliases and kind != 'all':
        raise ValueError(f'Unknown schedule kind: {kind}')
    rows = []
    for r in records:
        p = _p(r)
        if kind == 'signals' and r.get('kind') in aliases['signals'] and isinstance(p.get('intake'), dict):
            intake = p['intake']
            function = intake.get('function') or {}
            device = intake.get('device') or {}
            for signal in intake.get('signals', []):
                if not isinstance(signal, dict):
                    continue
                rows.append({
                    'id': signal.get('id', ''), 'intake_id': r['id'], 'kind': 'intake_channel',
                    'label': signal.get('name', ''), 'function': function.get('name', ''),
                    'area': function.get('area', ''), 'device': signal.get('device_ref') or device.get('name', ''),
                    'plc_label': signal.get('plc_label', ''), 'signal_class': signal.get('signal_class', ''),
                    'interface': signal.get('interface', ''), 'transport': signal.get('transport', ''),
                    'station_id': signal.get('station_id', ''), 'wire_count': signal.get('wire_count'),
                    'conductor_roles': signal.get('conductor_roles', []),
                    'supply': signal.get('supply', {}), 'measurement': signal.get('measurement', {}),
                    'network': signal.get('network', {}), 'terminal_refs': signal.get('terminal_refs', []),
                    'source': signal.get('source', ''), 'review_status': signal.get('review_status', 'unreviewed'),
                    'intake_readiness': intake.get('readiness_status', 'draft'),
                })
            continue
        # Browser placements use generic device identity unless a sourced
        # specialized family is known. Keep those selected catalog instances
        # visible here without promoting ordinary field devices or prototypes.
        catalog_hardware=(kind=='hardware' and r.get('kind')=='CI_Device' and
            (p.get('device_role') in {'cpu','module','signal_module'} or
             bool(p.get('catalog_file')) or
             (isinstance(p.get('catalog_item'),dict) and bool(p['catalog_item']))))
        if kind != 'all' and r.get('kind') not in aliases[kind] and not catalog_hardware:
            continue
        rows.append({'id':r['id'],'kind':r.get('kind',''),'label':r.get('label',''),'parent_id':r.get('parent_id',''),'review_status':p.get('review_status','unreviewed'),**p})
    return rows


def _csv_cell(value):
    text = _text(value)
    if isinstance(value,str) and text.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + text
    return text


def export_csv(records: Iterable[Record], path, kind='signals', rules=None) -> Path:
    rows = schedule_rows(records,kind,rules)
    columns = list(dict.fromkeys(k for row in rows for k in row)) or ['id','kind','label','review_status']
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as stream:
        writer = csv.DictWriter(stream,fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({k:_csv_cell(v) for k,v in row.items()})
    return path


def _esc(text):
    return html.escape(_text(text),quote=True)


def _label(x,y,text,size=12,anchor='start',fill='#172b4d'):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" text-anchor="{anchor}" fill="{fill}">{_esc(text)}</text>'


def _line(x1,y1,x2,y2,**attrs):
    attributes = ' '.join(f'{k.replace("_","-")}="{_esc(v)}"' for k,v in attrs.items())
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" {attributes}/>'


def _rect(x,y,w,h,fill='#f4f7fb',stroke='#172b4d'):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{stroke}"/>'


def _finite(v):
    if isinstance(v,bool):
        raise ValueError('boolean coordinate')
    n = float(v)
    if not math.isfinite(n):
        raise ValueError('nonfinite coordinate')
    return n


def _panel_geometry(records):
    """Draw explicit front layout plus supplied orthographic projections."""
    fit = layout_fit(records)
    parts = []
    if 'panel_size' in fit:
        width,height = fit['panel_size']
        scale = min(900/width,430/height)
        parts += [_label(55,120,'Panel front / supplied layout (millimetres)'),_rect(55,140,width*scale,height*scale,'white')]
        for r in fit['rectangles']:
            parts += [_rect(55+r['x']*scale,140+r['y']*scale,r['width']*scale,r['height']*scale),_label(58+r['x']*scale,153+r['y']*scale,r['label'] or r['id'],9)]
        parts += [_label(55,590,f'Envelope {width:g} × {height:g} mm; plotted scale {scale:g} drawing units/mm',10)]
    else:
        parts.append(_label(55,145,'Panel geometry unresolved: enter panel dimensions and component layouts.'))
    # The host may provide real 3D model projections as named 2D rectangles.
    projections = []
    for r in records:
        for view in _p(r).get('projections',[]):
            try:
                x,y,w,h = (_finite(view[k]) for k in ('x','y','width','height'))
                if w<=0 or h<=0:
                    raise ValueError('projection dimensions must be positive')
                projections.append((r,view,x,y,w,h))
            except (ValueError,TypeError,KeyError):
                fit['issues'].append(f"{r['id']}: invalid supplied projection")
    ybase = 640
    for name in dict.fromkeys(v[1].get('view','projection') for v in projections):
        group = [v for v in projections if v[1].get('view','projection')==name]
        minx,miny = min(v[2] for v in group),min(v[3] for v in group)
        width = max(v[2]+v[4] for v in group)-minx
        height = max(v[3]+v[5] for v in group)-miny
        scale = min(900/width,300/height)
        parts.append(_label(55,ybase-12,f'Supplied {name} view (mm)'))
        for r,view,x,y,w,h in group:
            parts += [_rect(55+(x-minx)*scale,ybase+(y-miny)*scale,w*scale,h*scale),_label(58+(x-minx)*scale,ybase+13+(y-miny)*scale,r.get('label',r['id']),9)]
        ybase += height*scale+65
    return parts,max(640,ybase),fit['issues']


def _ladder(records):
    parts,issues = [],[]
    rungs = []
    for r in records:
        if r.get('kind') == 'ladder':
            for rung in _p(r).get('rungs',[]):
                rungs.append((r['id'],rung))
    if not rungs:
        return [_label(55,145,'No user-authored ladder rungs. I/O assignments do not define machine sequencing.')],220,['No user-authored ladder rungs']
    y = 155
    parts.append(_label(55,120,'User-authored ladder; NO/NC contacts and COIL/SET/RESET outputs'))
    for index,(rid,rung) in enumerate(rungs,1):
        contacts = rung.get('contacts',[])
        coil = rung.get('coil',{})
        if isinstance(coil,str):
            coil = {'label':coil,'type':'COIL'}
        if not coil.get('label') or coil.get('type','COIL') not in {'COIL','SET','RESET'} or not isinstance(contacts,list):
            issues.append(f'{rid} rung {index}: invalid coil/contacts')
            parts.append(_label(55,y,f'Rung {index} unresolved: invalid coil/contacts',12,fill='#a12525'))
            y += 65
            continue
        if any(not isinstance(c,dict) or c.get('type','NO') not in {'NO','NC'} or not c.get('label') for c in contacts):
            issues.append(f'{rid} rung {index}: unsupported or missing contact')
            parts.append(_label(55,y,f'Rung {index} unresolved: contacts require label and NO/NC type',12,fill='#a12525'))
            y += 65
            continue
        # Width expands with contacts; the SVG viewport is kept printable by
        # compressing the spacing, never by dropping a contact.
        spacing = min(145,650/max(1,len(contacts)))
        parts += [_label(55,y-20,f'{index:03d} {rung.get("comment","")}',10),_line(70,y-8,70,y+28),_line(1000,y-8,1000,y+28)]
        x = 95
        for contact in contacts:
            center = x+spacing/2
            parts += [_line(x,y+10,center-12,y+10),_line(center-12,y-2,center-12,y+22),_line(center+12,y-2,center+12,y+22),_line(center+12,y+10,x+spacing,y+10),_label(center,y-8,contact['label'],10,'middle')]
            if contact.get('type')=='NC':
                parts.append(_line(center-17,y+25,center+17,y-5))
            x += spacing
        parts += [_line(70,y+10,95,y+10),_line(x,y+10,904,y+10),f'<path d="M 925 {y-3:g} Q 905 {y+10:g} 925 {y+23:g} M 955 {y-3:g} Q 975 {y+10:g} 955 {y+23:g}" fill="none"/>',_line(976,y+10,1000,y+10),_label(940,y-10,coil['label'],10,'middle')]
        if coil.get('type') in {'SET','RESET'}:
            parts.append(_label(940,y+15,coil['type'][0],10,'middle'))
        y += 85
    return parts,y+25,issues


def _single_line(records, connection_type='power'):
    lookup = {r['id']:r for r in records}
    edges = []
    issues = []
    for r in records:
        if r.get('kind') not in {'connection','wire','cable','CI_Wire','CI_Cable'}:
            continue
        p = _p(r)
        a,b = p.get('from_id'),p.get('to_id')
        if not a or not b or a not in lookup or b not in lookup:
            issues.append(f"{r['id']}: unresolved endpoint")
            continue
        if p.get('connection_type') != connection_type:
            continue
        edges.append((a,b,r))
    if not edges:
        return [_label(55,145,f'No complete {connection_type} connections supplied for this drawing.')],220,issues+[f'No {connection_type} connections']
    ids = list(dict.fromkeys(i for a,b,_ in edges for i in (a,b)))
    # Every edge is retained, including cycles, rather than inferred topology.
    positions = {rid:(110+(i%4)*245,165+(i//4)*125) for i,rid in enumerate(ids)}
    parts = [_label(55,120,f'{connection_type.capitalize()} connection graph — topology from explicit endpoint identities')]
    for a,b,r in edges:
        x1,y1=positions[a]
        x2,y2=positions[b]
        parts += [_line(x1+70,y1+23,x2+70,y2+23,stroke='#3566a8'),_label((x1+x2)/2+70,(y1+y2)/2+12,r.get('label',r['id']),8)]
    for rid,(x,y) in positions.items():
        r=lookup[rid]
        p=_p(r)
        parts += [_rect(x,y,140,46,'white'),_label(x+70,y+17,r.get('label',rid),10,'middle'),_label(x+70,y+34,p.get('rating',r.get('kind','')),9,'middle')]
    return parts,220+math.ceil(len(ids)/4)*125,issues


def _table(parts,y,title,rows,fields):
    parts.append(_label(55,y,title,14))
    y += 24
    if not rows:
        parts.append(_label(55,y,'No records',10))
        return y+35
    step = 930/len(fields)
    for i,f in enumerate(fields):
        parts.append(_label(55+i*step,y,f,9))
    y += 9
    parts.append(_line(55,y,1010,y))
    for row in rows:
        wrapped=[]
        for f in fields:
            text=_text(row.get(f,''))
            maxchars=max(8,int(step/5.2))
            lines=[]
            for paragraph in text.splitlines() or ['']:
                lines.extend(textwrap.wrap(paragraph,width=maxchars,break_long_words=True,break_on_hyphens=False,replace_whitespace=False,drop_whitespace=False) or [''])
            wrapped.append(lines)
        y += 20
        for i,lines in enumerate(wrapped):
            for line_index,line in enumerate(lines):
                parts.append(_label(55+i*step,y+line_index*14,line,9))
        y += (max(len(lines) for lines in wrapped)-1)*14
    return y+40


def export_svg(records: Iterable[Record], path, drawing='panel', title='IntegraCAD Alpha', rules=None) -> Path:
    """Export a framed SVG with geometry plus embedded BOM/wire schedule.

    Panel: properties.layout and optional projections. Ladder: kind=ladder,
    properties.rungs=[{contacts:[{label,type:NO|NC}],coil:{label,type:COIL|SET|RESET}}].
    Single-line: power connection records with from_id/to_id. No invented rungs.
    """
    records=list(records)
    if drawing=='panel':
        parts,y,issues=_panel_geometry(records)
    elif drawing=='ladder':
        parts,y,issues=_ladder(records)
    elif drawing in {'single_line','single-line'}:
        parts,y,issues=_single_line(records)
    elif drawing=='safety':
        report=safety_summary(records)
        parts,y,topology_issues=_single_line(records,'safety')
        y=_table(parts,y+25,'Safety requirements and review register',report['rows'],['label','function','safe_state','review_status'])
        issues=topology_issues+[f"{r['id']}: missing {', '.join(r['missing'])}" for r in report['rows'] if r['missing']]
        parts.append(_label(55,y,'Safety metadata does not establish achieved performance or certification.',11))
        y+=35
    else:
        raise ValueError(f'Unknown drawing type: {drawing}')
    bom=schedule_rows(records,'bom')
    wires=wire_schedule(records,rules)
    ul508a=ul508a_gate_for_records(records)
    bom_fields=['id','label','quantity','part_number','ul_status','ul_file_number'] if ul508a['enabled'] else ['id','label','quantity','part_number']
    y=_table(parts,y+25,'Bill of materials — instances',bom,bom_fields)
    if ul508a['enabled']:
        parts.append(_label(55,y-10,ul508a['banner'],10,fill='#a12525' if ul508a['blockers'] else '#172b4d'))
        y+=18
        y=_table(parts,y,'UL 508A Component Audit Schedule',ul508a['rows'],['label','article_number','ul_status','ul_ccn','ul_file_number','coa_status','gate_status'])
        for blocker in ul508a['blockers']:
            issues.append(f"UL508A [{blocker['code']}]: {blocker['message']}")
    y=_table(parts,y,'Wire schedule — full values in companion CSV',wires['rows'],['label','from_id','to_id','color','size','size_unit','status'])
    forms=schedule_rows(records,'forms')
    if forms:
        y=_table(parts,y,'Form review traceability',forms,['request_id','workflow_status','source_reviewer','local_reviewer','record_id'])
        parts.append(_label(55,y,'Form content review is not engineering/safety approval; reviewer names are attribution only.',10))
        y+=30
        for form in forms:
            if form.get('live_record_state') in ('changed_since_acceptance','removed_or_undone'):
                issues.append(str(form['id'])+': '+form['live_record_state']+'; consult the form review and project audit')
    summary=acceptance_documentation_summary(records,rules=rules)
    for b in summary['blockers']:
        if b['source']!='ul508a_listing_gate':
            issues.append(f"{b['source']} [{b['code']}]: {b['message']}")
    all_issues=issues+wires['issues']
    if all_issues:
        y=_table(parts,y,'Unresolved drawing inputs',[{'issue':x} for x in all_issues],['issue'])
    height=max(800,y+120)
    banner_color='#a12525' if summary['blocker_count'] else '#172b4d'
    head=[f'<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="{height*297/1100:g}mm" viewBox="0 0 1100 {height:g}">','<title>'+_esc(title+' — '+drawing)+'</title>','<style>text{font-family:DejaVu Sans,Arial,sans-serif}line,path{stroke:#172b4d;stroke-width:1.4}rect{stroke-width:1.2}</style>',_rect(25,25,1050,height-50,'white'),_label(55,60,title,22),_label(55,82,f'{drawing} | {summary["banner"]}',11,fill=banner_color),_label(55,97,'Project-authored data | Engineering review required',10),_line(45,104,1055,104)]
    footer=[_line(45,height-78,1055,height-78),_label(55,height-58,f'{len(records)} records | {len(all_issues)} unresolved drawing inputs | {summary["blocker_count"]} acceptance blockers | No certification implied',10),_label(55,height-40,summary['disclaimer'],8.5),'</svg>']
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text('\n'.join(head+parts+footer),encoding='utf-8')
    return path


def export_package(records: Iterable[Record], directory, rules=None) -> dict[str,Any]:
    """Snapshot schedules, drawings and machine-readable review information."""
    records=list(records)
    directory=Path(directory)
    directory.mkdir(parents=True,exist_ok=True)
    paths=[]
    for kind in ('signals','wires','terminals','bom','circuits','hardware','safety','forms','infeed','trace','loads','calculations','all'):
        paths.append(export_csv(records,directory/(kind+'.csv'),kind,rules))
    for drawing in ('panel','ladder','single_line','safety'):
        paths.append(export_svg(records,directory/(drawing+'.svg'),drawing,rules=rules))
    calc_rows=schedule_rows(records,'calculations')
    calc_records=[dict(r,properties=dict(_p(r),**evaluate_staleness(r,records))) for r in records if r.get('kind')=='CI_Calculation']
    ul508a_review=ul508a_gate_for_records(records)
    guardrails_review=evaluate_standards_guardrails(records,rules=rules)
    acceptance_summary=acceptance_documentation_summary(records,rules=rules)
    if ul508a_review['enabled']:
        paths.append(export_csv(records,directory/'ul508a_audit.csv','ul508a',rules))
    report={'record_count':len(records),'record_ids':[r['id'] for r in records],'acceptance_summary':acceptance_summary,'wire_review':wire_schedule(records,rules),'load_review':load_totals(records),'safety_review':safety_summary(records),'layout_review':layout_fit(records),'ul508a_review':ul508a_review,'standards_guardrails':guardrails_review,'calculation_review':{'rows':calc_rows,'records':calc_records,'stale_count':sum(1 for row in calc_rows if row['stale']),'authenticated_reviewers':False,'certified':False,'approval_scope':'Persisted calculation snapshots for engineering review; stale results require recomputation and re-review'},'form_traceability':{'rows':schedule_rows(records,'forms'),'authenticated_reviewers':False,'approval_scope':'Form content review only; not engineering or safety verification'},'basis':'Acceptance Documentation Package snapshot for qualified engineer review; unresolved fields require engineering review'}
    review_path=directory/'engineering_review.json'
    review_path.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
    paths.append(review_path)
    return {'paths':[str(p) for p in paths],'review':report,'status':'exported_for_review'}
