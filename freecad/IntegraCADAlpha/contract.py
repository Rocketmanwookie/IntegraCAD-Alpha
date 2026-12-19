"""Validated boundary between external terminal metadata and CAD objects.

JSON is our explicit interchange contract, not a claim that STEP contains
vendor electrical semantics. Coordinates are millimetres in the part frame.
"""
import math


def terminal_records(data, *, require_direction=False):
    """Validate terminal vectors; bulk source imports require supplied directions.

    Manual mapping callers may retain the display default. A missing source
    direction must never acquire manufacturer attribution through that default.
    """
    if data.get('units', 'mm') != 'mm':
        raise ValueError('Terminal metadata coordinates must be millimetres')
    result, pins = [], set()
    for item in data.get('terminals', []):
        pin = str(item.get('pin', '')).strip()
        if not pin or pin in pins:
            raise ValueError('Terminal pin identifiers must be nonempty and unique')
        if require_direction and item.get('direction') is None:
            raise ValueError('Source terminal '+pin+' has no direction; use Place Terminal to confirm a manual direction')
        position = [float(v) for v in item['position']]
        direction = [float(v) for v in item.get('direction', [0, 0, 1])]
        if len(position) != 3 or len(direction) != 3 or not all(math.isfinite(v) for v in position + direction):
            raise ValueError('Positions and directions require three finite coordinates')
        length = math.sqrt(sum(v*v for v in direction))
        if not length:
            raise ValueError('Terminal direction cannot be zero')
        result.append(dict(item, pin=pin, position=position, direction=[v/length for v in direction]))
        pins.add(pin)
    return result


def validate_mount(mounting, parent_kind):
    if mounting == 'DIN' and parent_kind != 'CI_DINRail':
        raise ValueError('A DIN-mounted component must be a daughter of its DIN rail')


def form_defaults(kind):
    """Canonical native-form payloads shared with engineering regression tests."""
    if kind == 'CI_Signal':
        from integracad.intake import new_actual_io_intake
        return dict(intake=new_actual_io_intake())
    if kind == 'CI_Circuit':
        return dict(load_type='motor',electrical_type='AC',voltage_v=None,phases=3,electrical_input_w=None,current_a=None,power_factor=None,quantity=1,braking=False,source='',review_status='unreviewed')
    if kind == 'CI_SafetyCircuit':
        return dict(devices=[],hazard='',function='',safe_state='',independent_shutdown=True,stop_category=None,reset_behavior='',restart_prevention='',required_performance='',source='',reviewer='',review_status='unreviewed')
    if kind == 'CI_Panel':
        return dict(width=800,height=1200,depth=300,width_mm=800,height_mm=1200,position=[0,0,0],manufacturer='',article_number='',review_status='unreviewed')
    return dict(width=100,height=50,depth=40,position=[0,0,0],manufacturer='',article_number='',review_status='unreviewed')


def create_wire(project, source_id, target_id, properties):
    """One physical conductor + graph edge, atomically and without duplicate BOM."""
    p=dict(properties,from_id=source_id,to_id=target_id)
    with project.transaction():
        project.get(source_id)
        project.get(target_id)
        wire=project.create('CI_Wire',p.pop('label','Wire'),p)
        project.connect(source_id,target_id,dict(p,wire_id=wire['id']))
    return wire


def snapshot_records(project):
    """Canonical object/edge view for all reports, keeping physical wires once."""
    from integracad.portable import form_records
    from integracad.calculations import enrich_calculation_records
    records=project.list()
    forms=form_records(project)
    by_id={record['id']:record for record in records}
    for form in forms:
        target=by_id.get(form['properties'].get('record_id'))
        if target is not None:
            target['properties'].setdefault('form_submission_ids',[]).append(form['id'])
            target['properties'].setdefault('form_request_ids',[]).append(form['properties']['request_id'])
    records.extend(forms)
    known={r['id'] for r in records}
    for edge in project.connections():
        p=dict(edge['properties'])
        if p.get('wire_id') in known:
            continue
        p.update(from_id=edge['source_id'],to_id=edge['target_id'])
        records.append(dict(id=edge['id'],kind='connection',label=p.get('label',edge['id']),parent_id=None,properties=p))
    return enrich_calculation_records(records)
