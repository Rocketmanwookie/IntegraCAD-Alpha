"""Source-aware controls proposals. Pure stdlib; no FreeCAD or Qt imports.

Missing sources, profiles and compatibility limits remain unresolved. Arithmetic
is not an approval of conductor/protection ratings or safety performance.
"""
from __future__ import annotations
from collections import defaultdict
from decimal import Decimal, ROUND_CEILING
import math
from typing import Any, Iterable

Record = dict[str, Any]
BLOCKED = 'blocked_missing_input'
PROPOSED = 'needs_engineering_decision'
CANDIDATE = 'resolved_candidate'

def _props(record):
    return record.get('properties', {})

def _number(value, minimum=0, unit=None):
    if isinstance(value, dict):
        if unit and value.get('unit') != unit:
            raise ValueError(f'expected unit {unit}')
        value = value.get('value')
    if isinstance(value, bool):
        raise ValueError('boolean is not a measurement')
    result = float(value)
    if not math.isfinite(result) or result < minimum:
        raise ValueError(f'expected finite value >= {minimum}')
    return result

def _source(value):
    if isinstance(value, str):
        return bool(value.strip())
    return isinstance(value, dict) and bool(value.get('document') or value.get('url') or value.get('title')) and bool(value.get('locator') or value.get('revision') or value.get('checked_date'))


from .controlled_loads import (
    CONTROLLED_LOAD_CATEGORIES,
    controlled_load_defaults,
    derive_controlled_load_requirements,
    motor_plate_defaults,
    normalize_controlled_load,
    validate_controlled_load,
    validate_motor_plate,
)

def managed_load_defaults() -> dict[str, Any]:
    """Stage 3 facts for a driven load, kept separate from controller I/O."""
    return {
        'tag': '', 'load_type': 'motor', 'drive_method': 'vfd',
        'data_source': 'manual', 'datasheet_file': '', 'voltage_v': None,
        'phases': None, 'fla': None, 'continuous': True, 'wire_length_ft': None,
    }


def validate_managed_load(load: dict[str, Any]) -> dict[str, Any]:
    """Validate Stage 3 intake without selecting protection or conductor sizes."""
    issues = []
    if not isinstance(load, dict):
        return {'status': 'draft', 'issues': ['Managed load must be a field map']}
    if not str(load.get('tag', '')).strip():
        issues.append('Load tag or name is required')
    if load.get('load_type') not in {'motor', 'heater', 'solenoid', 'valve', 'other'}:
        issues.append('Select a managed load type')
    if load.get('drive_method') not in {'vfd', 'contactor', 'motor_starter', 'driver'}:
        issues.append('Select the drive method')
    data_source = load.get('data_source')
    if data_source not in {'manual', 'datasheet'}:
        issues.append('Select manual data or datasheet')
    if data_source == 'datasheet' and not str(load.get('datasheet_file', '')).strip():
        issues.append('Select the load datasheet file')
    if data_source == 'manual':
        for key, label in (('voltage_v', 'Rated voltage'), ('fla', 'Full load amps')):
            try:
                _number(load.get(key), .000001)
            except (ValueError, TypeError):
                issues.append(label + ' must be a positive finite value')
        if load.get('phases') not in {1, 3}:
            issues.append('Select one or three phases')
    if load.get('wire_length_ft') not in (None, ''):
        try:
            _number(load.get('wire_length_ft'), 0)
        except (ValueError, TypeError):
            issues.append('Wire length must be a finite nonnegative number')
    return {'status': 'draft' if issues else 'ready', 'issues': issues}


def infeed_power_review(records: Iterable[Record], project: dict[str, Any]) -> dict[str, Any]:
    """Compare recorded load FLA to the entered infeed breaker without sizing it.

    This is a planning review. Demand factors, largest-motor treatment and a
    replacement protective-device recommendation remain source-rule decisions.
    """
    issues, rows = [], []
    try:
        breaker = _number(project.get('upstream_breaker_a'), .000001)
        voltage = _number(project.get('voltage_v'), .000001)
        electrical_type = str(project.get('electrical_type', '')).upper()
        phases = project.get('phases')
        if electrical_type not in {'AC', 'DC'}:
            raise ValueError('project supply type must be AC or DC')
        if electrical_type == 'AC' and phases not in {1, 3}:
            raise ValueError('project supply phases must be 1 or 3')
    except (TypeError, ValueError) as exc:
        return {'status': BLOCKED, 'recorded_fla_a': 0, 'utilization_pct': None,
                'rows': [], 'issues': [str(exc)],
                'basis': 'Recorded FLA only; source-backed demand and protection review required'}
    total = 0.0
    for record in records:
        if record.get('kind') not in {'CI_Circuit', 'CI_MotorBranch', 'CI_ManagedLoad', 'CI_ControlledLoad', 'motor', 'heater', 'servo', 'load', 'circuit'}:
            continue
        props = _props(record)
        try:
            if str(props.get('electrical_type', '')).upper() != electrical_type:
                raise ValueError('supply type does not match project infeed')
            if _number(props.get('voltage_v'), .000001) != voltage or props.get('phases') != phases:
                raise ValueError('voltage or phase does not match project infeed')
            current = _number(props.get('current_a'), .000001)
            quantity = _number(props.get('quantity', 1), 1)
            if not quantity.is_integer():
                raise ValueError('quantity must be a whole number')
            if not _source(props.get('source')):
                raise ValueError('load source is required')
            contribution = current * quantity
            total += contribution
            rows.append({'id': record['id'], 'current_a': contribution, 'status': CANDIDATE})
        except (TypeError, ValueError) as exc:
            issues.append(f"{record.get('id', 'load')}: {exc}")
            rows.append({'id': record.get('id', ''), 'status': BLOCKED, 'issues': [str(exc)]})
    if not rows:
        issues.append('No managed loads are available for infeed comparison')
    utilization = 100 * total / breaker if breaker else None
    return {'status': BLOCKED if issues else PROPOSED, 'recorded_fla_a': total,
            'upstream_breaker_a': breaker, 'utilization_pct': utilization,
            'rows': rows, 'issues': issues,
            'basis': 'Recorded FLA only; source-backed demand and protection review required'}


def machine_placement_defaults() -> dict[str, Any]:
    """Stage 8 placement facts; a machine drawing is optional."""
    return {
        'machine_drawing': '', 'mcc_location': '', 'field_run_ft': 25,
        'load_run_ft': 30, 'slack_pct': 10, 'placement_source': '',
    }


def wire_length_plan(placement: dict[str, Any], *, field_devices: int, managed_loads: int) -> dict[str, Any]:
    """Expose calculated-versus-estimated length basis without inventing routes."""
    if not isinstance(placement, dict):
        raise ValueError('Machine placement must be a field map')
    try:
        field_count = _number(field_devices, 0)
        load_count = _number(managed_loads, 0)
        if not field_count.is_integer() or not load_count.is_integer():
            raise ValueError('Device counts must be whole numbers')
        field_run = _number(placement.get('field_run_ft'), 0)
        load_run = _number(placement.get('load_run_ft'), 0)
        slack = _number(placement.get('slack_pct'), 0)
    except (TypeError, ValueError) as exc:
        raise ValueError('Machine placement estimate requires finite nonnegative values') from exc
    has_drawing = bool(str(placement.get('machine_drawing', '')).strip())
    base = field_count * field_run + load_count * load_run
    return {'method': 'calculated_from_machine_drawing' if has_drawing else 'estimated',
            'field_run_ft': field_run, 'load_run_ft': load_run, 'slack_pct': slack,
            'base_length_ft': base, 'planned_length_ft': base * (1 + slack / 100),
            'review_required': not has_drawing,
            'basis': 'Machine drawing placement required for calculated routes; otherwise project estimate'}

def signal_requirements(records: Iterable[Record], spare: float=.2) -> dict[str, Any]:
    """Count only explicit physical channels, with spare per compatible type.

    Guided intake records keep network items and remote stations separate from
    local PLC channels. Legacy flat signal records remain supported.
    """
    requested_fraction = _number(spare)
    fraction = max(requested_fraction, .2)  # User-required minimum per compatible I/O type.
    counts = defaultdict(int)
    remote_counts = defaultdict(int)
    network_requirements = []
    issues = []
    for r in records:
        if r.get('kind') not in {'signal', 'io', 'CI_Signal'}:
            continue
        p = _props(r)
        intake = p.get('intake')
        if intake is not None:
            from integracad.intake import validate_intake
            report = validate_intake(intake)
            issues.extend(f"{r['id']}: {issue}" for issue in report['issues'])
            for key, n in report['channel_counts'].items():
                station, interface_key = key.split(':', 1)
                if station == 'local':
                    counts[interface_key] += n
                else:
                    remote_counts[station + ':' + interface_key] += n
            for signal in intake.get('signals', []):
                if isinstance(signal, dict) and signal.get('transport') == 'network':
                    network_requirements.append({'intake_id': r['id'], 'signal_id': signal.get('id'),
                                                 'protocol': (signal.get('network') or {}).get('protocol')})
            continue
        cls = str(p.get('signal_class', p.get('signal_type',''))).upper()
        if cls not in {'DI','DO','AI','AO','FDI','FDO'}:
            issues.append(f"{r['id']}: unknown or missing signal_class")
            continue
        try:
            q = _number(p.get('quantity', 1), 1)
            if not q.is_integer():
                raise ValueError('quantity must be whole')
        except (ValueError, TypeError) as exc:
            issues.append(f"{r['id']}: {exc}")
            continue
        interface = str(p.get('interface', '')).strip()
        counts[cls + (':' + interface if interface else '')] += int(q)
    def spare_required(groups):
        return {k: int((Decimal(n)*(Decimal(1)+Decimal(str(fraction)))).to_integral_value(rounding=ROUND_CEILING))
                for k, n in groups.items()}
    return {'status': BLOCKED if issues else CANDIDATE, 'counts':dict(counts),
            'required':spare_required(counts), 'remote_counts':dict(remote_counts),
            'remote_required':spare_required(remote_counts),
            'network_requirements':network_requirements, 'spare_fraction':fraction,
            'requested_spare_fraction':requested_fraction, 'issues':issues}

def _capacities(product):
    result = {}
    for key, value in product.get('capacities', {}).items():
        n = _number(value)
        if not n.is_integer():
            raise ValueError('channel capacities must be whole')
        result[str(key)] = int(n)
    return result

def configure_hardware(records: Iterable[Record], catalog, spare: float=.2) -> dict[str, Any]:
    """Select only explicitly sourced CPU/module combinations.

    Each product has id/kind/source/capacities. Expansion requires CPU
    supported_modules/max_modules/expansion_power_ma/expansion_power_rail_v
    plus module power_ma/power_rail_v. Current budgets are compared only on
    explicitly matching voltage rails; missing rail evidence blocks expansion.
    Interface keys match exactly; family names never establish compatibility.
    """
    demand = signal_requirements(records, spare)
    products = list(catalog.get('products', []) if isinstance(catalog, dict) else catalog)
    issues = list(demand['issues'])
    if demand['remote_counts'] or demand['network_requirements']:
        issues.append('Remote I/O stations and network interfaces require separately verified hardware; local CPU capacity is insufficient evidence')
    if demand['status'] == BLOCKED or issues or not demand['counts']:
        return {**demand, 'status':BLOCKED, 'issues':issues or ['No defined I/O signals'], 'candidates':[], 'selected':None}
    cpus = [p for p in products if str(p.get('kind',p.get('category',''))).lower() == 'cpu']
    modules = {str(p.get('id',p.get('article_number',''))):p for p in products if str(p.get('kind',p.get('category',''))).lower() == 'module'}
    candidates = []
    for cpu in cpus:
        cid = str(cpu.get('id',cpu.get('article_number','')))
        try:
            if not cid or not _source(cpu.get('source')):
                raise ValueError('missing CPU identity or source')
            onboard = _capacities(cpu)
            remaining = {k:max(0,n-onboard.get(k,0)) for k,n in demand['required'].items()}
            if not any(remaining.values()):
                candidates.append({'cpu':cid,'modules':[],'capacity':onboard,'power_ma':0,'sources':[cpu['source']],'status':PROPOSED})
                continue
            if not isinstance(cpu.get('supported_modules'),list):
                raise ValueError('explicit supported_modules compatibility evidence required')
            limit = _number(cpu.get('max_modules'))
            if not limit.is_integer() or limit > 32:
                raise ValueError('max_modules must be a whole number <=32')
            budget = _number(cpu.get('expansion_power_ma'), unit='mA')
            bus_voltage = _number(cpu.get('expansion_power_rail_v'), .000001, 'V')
            compatible = []
            for mid in cpu['supported_modules']:
                mod = modules.get(str(mid))
                if not mod or not _source(mod.get('source')):
                    continue
                try:
                    module_voltage = _number(mod.get('power_rail_v'), .000001, 'V')
                except (ValueError, TypeError):
                    issues.append(f'{cid}/{mid}: missing or invalid module power_rail_v')
                    continue
                if module_voltage != bus_voltage:
                    issues.append(f'{cid}/{mid}: module current is on {module_voltage:g}V, CPU budget on {bus_voltage:g}V')
                    continue
                caps = _capacities(mod)
                if any(caps.get(k,0) and remaining[k] for k in remaining):
                    compatible.append((str(mid),caps,_number(mod.get('power_ma'),unit='mA'),mod['source']))
            keys = sorted(remaining)
            states = {tuple(0 for _ in keys):(0.,[],[])}
            solution = None
            for _ in range(int(limit)):
                next_states = {}
                for state,(power,chosen,sources) in states.items():
                    for mid,caps,consumption,source in compatible:
                        total = power+consumption
                        if total > budget:
                            continue
                        vector = tuple(min(remaining[k],state[i]+caps.get(k,0)) for i,k in enumerate(keys))
                        if vector == state:
                            continue
                        old = next_states.get(vector)
                        if old is None or total < old[0]:
                            next_states[vector] = (total,chosen+[mid],sources+[source])
                target = tuple(remaining[k] for k in keys)
                if target in next_states:
                    solution = next_states[target]
                    break
                if len(next_states)>100000:
                    raise ValueError('search exceeds safe state bound; refine catalog')
                states = next_states
                if not states:
                    break
            if solution:
                power,chosen,sources = solution
                capacity = dict(onboard)
                for mid in chosen:
                    for k,n in _capacities(modules[mid]).items():
                        capacity[k] = capacity.get(k,0)+n
                candidates.append({'cpu':cid,'modules':chosen,'capacity':capacity,'power_ma':power,'power_rail_v':bus_voltage,'sources':[cpu['source']]+sources,'status':PROPOSED})
            else:
                issues.append(f'{cid}: no compatible combination meets channel, slot and power limits')
        except (ValueError,TypeError) as exc:
            issues.append(f'{cid or "CPU"}: {exc}')
    candidates.sort(key=lambda c:(len(c['modules']),c['power_ma'],c['cpu']))
    if not cpus:
        issues.append('No CPU records with explicit capabilities')
    return {**demand,'status':PROPOSED if candidates else BLOCKED,'issues':issues,'candidates':candidates,'selected':candidates[0] if candidates else None,'selection_basis':'fewest modules, then expansion current, then identity; review required'}

def wire_schedule(records: Iterable[Record], rules=None) -> dict[str,Any]:
    """Rules keyed by circuit id require profile/source/color/size/size_unit.

    A wire may supply properties.wire_rule. No code colors or sizes are inferred.
    """
    records = list(records)
    identities = {r['id'] for r in records}
    rows,issues = [],[]
    by_circuit = (rules or {}).get('circuits',rules or {})
    for r in records:
        if r.get('kind') not in {'wire','cable','CI_Wire','CI_Cable'}:
            continue
        p = _props(r)
        rule = p.get('wire_rule') or by_circuit.get(str(p.get('circuit_id','')), {})
        missing = [k for k in ('profile','color','size','size_unit') if not rule.get(k)]
        if not _source(rule.get('source')):
            missing.append('source')
        try:
            if 'size' not in missing:
                _number(rule['size'],.000001)
            if rule.get('size_unit') not in {None,'AWG','mm2'}:
                missing.append('recognized size_unit')
        except (ValueError,TypeError):
            missing.append('valid size')
        if not p.get('from_id') or not p.get('to_id'):
            missing.append('both endpoint identities')
        elif p['from_id'] not in identities or p['to_id'] not in identities:
            missing.append('existing endpoint records')
        if missing:
            issues.append(f"{r['id']}: missing {', '.join(missing)}")
        rows.append({'id':r['id'],'label':r.get('label',''),'from_id':p.get('from_id',''),'to_id':p.get('to_id',''),'circuit_id':p.get('circuit_id',''),'color':rule.get('color',''),'size':rule.get('size',''),'size_unit':rule.get('size_unit',''),'profile':rule.get('profile',''),'source':rule.get('source',''),'status':BLOCKED if missing else PROPOSED,'review_status':p.get('review_status','unreviewed'),'issues':missing})
    return {'status':BLOCKED if issues else PROPOSED if rows else 'not_applicable','rows':rows,'issues':issues}


def wire_schedule_review(records: Iterable[Record], rules=None) -> dict[str, Any]:
    """Stage 9 review gate for the stored wire schedule before BOM use."""
    report = wire_schedule(records, rules)
    return {**report, 'row_count': len(report['rows']),
            'ready_for_bom': report['status'] == PROPOSED and bool(report['rows']),
            'basis': 'Stored endpoints and sourced wire rules only; field routing review remains required'}

def load_totals(records: Iterable[Record]) -> dict[str,Any]:
    """Connected input watts and current by supply domain, not code sizing.

    Explicit electrical_type AC/DC, voltage_v, phases (1/3 AC), source and
    electrical_input_w or current_a are required. AC requires power_factor.
    Fields accept numbers or {value,unit}. Shaft watts are never input watts.
    """
    rows,issues = [],[]
    total_w = 0.
    currents = defaultdict(float)
    for r in records:
        p = _props(r)
        if r.get('kind') not in {'load','motor','heater','servo','circuit','CI_Circuit','CI_MotorBranch','CI_ManagedLoad','CI_ControlledLoad'} or p.get('exclude_from_loads'):
            continue
        try:
            kind = str(p.get('electrical_type','')).upper()
            if kind not in {'AC','DC'}:
                raise ValueError('electrical_type must explicitly be AC or DC')
            voltage = _number(p.get('voltage_v'),.000001,'V')
            phases = p.get('phases')
            if kind=='AC' and (isinstance(phases,bool) or phases not in {1,3}):
                raise ValueError('AC phases must be 1 or 3; voltage is L-N for 1, L-L for 3')
            if kind=='DC' and phases not in {None,0}:
                raise ValueError('DC must not have AC phases')
            q = _number(p.get('quantity',1),1)
            if not q.is_integer():
                raise ValueError('load quantity must be whole')
            watts = p.get('electrical_input_w')
            if watts is None and p.get('input_kw') is not None:
                watts = _number(p['input_kw'],unit='kW')*1000
            if watts is None and 'power_w' in p:
                if p.get('power_basis') != 'electrical_input':
                    raise ValueError('power_w requires explicit electrical_input basis; shaft watts differ')
                watts = p['power_w']
            watts = _number(watts,unit='W') if watts is not None else None
            current = _number(p['current_a'],unit='A') if p.get('current_a') is not None else None
            pf = 1. if kind=='DC' else _number(p.get('power_factor'),.000001)
            if pf>1:
                raise ValueError('power_factor must be <=1')
            multiplier = math.sqrt(3) if phases==3 else 1.
            if watts is None and current is None:
                raise ValueError('electrical_input_w or current_a required')
            if watts is None:
                watts = multiplier*voltage*current*pf
            if current is None:
                current = watts/(multiplier*voltage*pf)
            if not math.isclose(watts,multiplier*voltage*current*pf,rel_tol=.05,abs_tol=.01):
                raise ValueError('power/current disagree >5%; resolve input evidence')
            _number(watts*q)
            _number(current*q)
            status = CANDIDATE if _source(p.get('source')) else BLOCKED
            if status==BLOCKED:
                issues.append(f"{r['id']}: missing load source")
            domain = f'{kind}:{voltage:g}V:{phases or 0}ph'
            rows.append({'id':r['id'],'input_w':watts*q,'current_a':current*q,'quantity':int(q),'domain':domain,'status':status,'source':p.get('source',''),'review_status':p.get('review_status','unreviewed')})
            total_w += watts*q
            currents[domain] += current*q
        except (ValueError,TypeError) as exc:
            issues.append(f"{r['id']}: {exc}")
            rows.append({'id':r['id'],'status':BLOCKED,'issues':[str(exc)]})
    return {'status':BLOCKED if issues else CANDIDATE if rows else 'not_applicable','connected_input_w':total_w,'current_by_supply_domain':dict(currents),'partial':bool(issues),'rows':rows,'issues':issues,'basis':'connected arithmetic only; no demand, protection, conductor or SCCR conclusion'}

def safety_summary(records: Iterable[Record]) -> dict[str,Any]:
    """Safety documentation metadata, not calculated/certified performance."""
    rows = []
    for r in records:
        if r.get('kind') not in {'safety_circuit','safety_device','CI_SafetyCircuit','CI_SafetyDevice'}:
            continue
        p = _props(r)
        missing = [k for k in ('function','safe_state','reset_behavior','reviewer') if not p.get(k)]
        if not _source(p.get('source')):
            missing.append('source')
        rows.append({'id':r['id'],'label':r.get('label',''),'function':p.get('function',''),'safe_state':p.get('safe_state',''),'reset_behavior':p.get('reset_behavior',''),'reviewer':p.get('reviewer',''),'review_status':p.get('review_status','unreviewed'),'required_performance':p.get('required_performance',''),'source':p.get('source',''),'status':BLOCKED if missing else PROPOSED,'missing':missing})
    return {'status':BLOCKED if any(r['missing'] for r in rows) else PROPOSED if rows else 'not_applicable','rows':rows,'certified':False,'basis':'requirements documentation; performance and validation require project review'}

def _require_axis_aligned_layout(properties):
    """Reject rotations that this translation-only bounds model cannot resolve.

    Native CAD may rotate geometry freely, but a stored width/height rectangle
    is not its projected extent after rotation. Identity quaternions of either
    sign are equivalent; malformed or nonunit quaternions are invalid inputs.
    """
    if 'rotation' not in properties:return
    rotation=properties['rotation']
    if (not isinstance(rotation,(list,tuple)) or len(rotation)!=4 or
            any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for v in rotation)):
        raise ValueError('Invalid finite rotation quaternion for layout bounds')
    if not math.isclose(sum(v*v for v in rotation),1.,rel_tol=1e-9,abs_tol=1e-9):
        raise ValueError('Invalid unit rotation quaternion for layout bounds')
    if any(not math.isclose(v,0.,abs_tol=1e-10) for v in rotation[:3]) or not math.isclose(abs(rotation[3]),1.,abs_tol=1e-10):
        raise ValueError('Rotated geometry requires actual projected bounds; translation-only layout is unresolved')


def layout_fit(records: Iterable[Record], panel_size=None) -> dict[str,Any]:
    """2D mm bounds/clearances; device overlaps allowed with rail, not duct.

    Panel width_mm/height_mm; component properties.layout={x,y,width,height,
    clearance}. Nonidentity child/ancestor rotations require actual projected
    bounds and remain unresolved here; panel global orientation does not alter
    local fit. This check does not establish thermal/electrical suitability.
    """
    records = list(records)
    panels = [r for r in records if r.get('kind') in {'panel','CI_Panel'}]
    issues,rectangles = [],[]
    if panel_size is None:
        if len(panels)!=1:
            return {'status':BLOCKED,'issues':['Choose one panel for layout validation'],'rectangles':[]}
        p = _props(panels[0])
        panel_size = (p.get('width_mm'),p.get('height_mm'))
    try:
        width,height = (_number(v,.000001,'mm') for v in panel_size)
    except (ValueError,TypeError):
        return {'status':BLOCKED,'issues':['Panel requires positive width_mm/height_mm'],'rectangles':[]}
    lookup = {r['id']:r for r in records}
    for r in records:
        if r.get('kind') in {'panel','CI_Panel','backplate','CI_Backplate'}:
            continue
        layout = _props(r).get('layout')
        if layout is None:
            continue
        try:
            _require_axis_aligned_layout(_props(r))
            x,y = (_number(layout.get(k),minimum=-math.inf,unit='mm') for k in ('x','y'))
            plane = _props(r).get('layout_plane','XY')
            if plane not in ('XY','XZ'):raise ValueError('Unsupported layout plane')
            ancestor = r.get('parent_id')
            visited = {r['id']}
            while ancestor:
                if ancestor in visited or ancestor not in lookup:
                    raise ValueError('missing or cyclic layout parent')
                visited.add(ancestor)
                parent = lookup[ancestor]
                if parent.get('kind') in {'panel','CI_Panel'}:
                    break
                pp = _props(parent)
                _require_axis_aligned_layout(pp)
                if 'layout' in pp:
                    x += _number(pp['layout'].get('x'),minimum=-math.inf,unit='mm')
                    y += _number(pp['layout'].get('y'),minimum=-math.inf,unit='mm')
                elif 'position' in pp:
                    x += _number(pp['position'][0],minimum=-math.inf,unit='mm')
                    y += _number(pp['position'][2 if plane=='XZ' else 1],minimum=-math.inf,unit='mm')
                ancestor = parent.get('parent_id')
            w,h = (_number(layout.get(k),.000001,'mm') for k in ('width','height'))
            c = _number(layout.get('clearance',0),unit='mm')
            rectangles.append({'id':r['id'],'kind':r.get('kind'),'label':r.get('label',''),'x':x,'y':y,'width':w,'height':h,'clearance':c})
            if x-c<0 or y-c<0 or x+w+c>width or y+h+c>height:
                issues.append(f"{r['id']}: component/clearance outside panel")
        except (ValueError,TypeError) as exc:
            issues.append(f"{r['id']}: invalid layout ({exc})")
    for i,a in enumerate(rectangles):
        for b in rectangles[i+1:]:
            if a['kind'] in {'rail','din_rail','CI_DINRail'} or b['kind'] in {'rail','din_rail','CI_DINRail'}:
                continue
            ac,bc = a['clearance'],b['clearance']
            if a['x']-ac < b['x']+b['width']+bc and b['x']-bc < a['x']+a['width']+ac and a['y']-ac < b['y']+b['height']+bc and b['y']-bc < a['y']+a['height']+ac:
                issues.append(f"{a['id']} overlaps {b['id']} including clearance")
    return {'status':BLOCKED if issues else CANDIDATE,'panel_size':[width,height],'rectangles':rectangles,'issues':issues,'basis':'2D bounds only; thermal/electrical/manufacturer suitability requires review'}


def _governed(rule):
    if not rule.get('profile') or not _source(rule.get('source')):
        raise ValueError('explicit profile and locatable rule source required')


def operating_cases(records: Iterable[Record], cases: Iterable[Record]) -> dict[str,Any]:
    """Calculate named concurrency/start cases, without inventing demand factors.

    cases: {id,profile,source,loads:{load_id:{quantity, factor,
    starting_multiplier}}}. Every load coefficient must be supplied. Factors
    multiply connected input watts/current. Starting multipliers are applied to
    current only; motor electrical power is not inferred during acceleration.
    """
    records=list(records)
    base=load_totals(records)
    loads={r['id']:r for r in base['rows']}
    output,issues=[],[]
    for case in cases:
        cid=case.get('id','unnamed')
        try:
            _governed(case)
            if not case.get('loads'):
                raise ValueError('explicit load operating set required')
            watts=0.
            running,starting=defaultdict(float),defaultdict(float)
            for identity,coefficients in case['loads'].items():
                load=loads.get(identity)
                if not load or load['status']==BLOCKED:
                    raise ValueError(f'{identity}: missing or unresolved load')
                q=_number(coefficients.get('quantity'),1)
                if not q.is_integer() or q>load['quantity']:
                    raise ValueError(f'{identity}: invalid case quantity')
                factor=_number(coefficients.get('factor'))
                start=_number(coefficients.get('starting_multiplier'),1)
                scale=q/load['quantity']*factor
                watts+=load['input_w']*scale
                domain=load['domain']
                running[domain]+=load['current_a']*scale
                starting[domain]+=load['current_a']*scale*start
            output.append({'id':cid,'status':PROPOSED,'input_w':watts,'running_current_by_domain':dict(running),'starting_current_by_domain':dict(starting),'source':case['source'],'profile':case['profile']})
        except (ValueError,TypeError,KeyError) as exc:
            issues.append(f'{cid}: {exc}')
            output.append({'id':cid,'status':BLOCKED,'issues':[str(exc)]})
    return {'status':BLOCKED if issues else PROPOSED if output else 'not_applicable','rows':output,'issues':issues,'basis':'explicit project operating factors; starting currents are scenario arithmetic, not a transient network study'}


def branch_proposals(records: Iterable[Record], catalog, rules) -> dict[str,Any]:
    """Calculate load branches and select explicitly approved catalog sets.

    Rule by load id or kind: profile/source/protection_factor/conductor_factor,
    minimum_protection_a, standard_ratings_a, rating_policy ('at_least' or
    'not_exceed'), required_roles and approved_catalog_sets [{role:product_id}].
    Products: id,source,supported_load_types,voltages_v,rated_current_a.
    Protection defaults to fixed rating and must equal the proposed rating.
    Adjustable protection requires protection_type='adjustable', trip_source
    and either exact trip_settings_a or trip_range_a={min,max,continuous:True}.
    Frame current alone never establishes a protective trip setting.
    The supplied rule establishes factor semantics and approved combinations;
    this module never substitutes historical code multipliers or vendor pairs.
    """
    records=list(records)
    products=catalog.get('products',[]) if isinstance(catalog,dict) else catalog
    products={str(p['id']):p for p in products if p.get('id')}
    loads={r['id']:r for r in records}
    arithmetic=load_totals(records)
    rows,issues=[],[]
    for load in arithmetic['rows']:
        identity=load['id']
        record=loads[identity]
        p=_props(record)
        load_kind=p.get('load_type', 'motor' if record['kind']=='CI_MotorBranch' else record['kind'])
        rule=rules.get(identity,rules.get(load_kind,rules.get(record['kind'],{})))
        try:
            _governed(rule)
            if load['status']==BLOCKED:
                raise ValueError('load input/source unresolved')
            current=load['current_a']/load['quantity']
            protection_factor=_number(rule.get('protection_factor'),.000001)
            conductor_factor=_number(rule.get('conductor_factor'),.000001)
            target=_number(max(current*protection_factor,_number(rule.get('minimum_protection_a'))))
            ratings=sorted(set(_number(n,.000001,'A') for n in rule.get('standard_ratings_a',[])))
            policy=rule.get('rating_policy')
            if policy=='at_least':
                eligible=[n for n in ratings if n>=target]
                selected_rating=min(eligible) if eligible else None
            elif policy=='not_exceed':
                eligible=[n for n in ratings if n<=target and n>=_number(rule.get('minimum_protection_a'))]
                selected_rating=max(eligible) if eligible else None
            else:
                raise ValueError('rating_policy must specify at_least or not_exceed')
            if selected_rating is None:
                raise ValueError('no supplied standard protection rating satisfies rule')
            required=rule.get('required_roles')
            if not isinstance(required,list) or not required:
                raise ValueError('explicit required_roles must cover this branch type')
            voltage=_number(p.get('voltage_v'),.000001,'V')
            candidates=[]
            for combination in rule.get('approved_catalog_sets',[]):
                accepted=True
                for role in required:
                    product=products.get(str(combination.get(role,'')))
                    if not product or not _source(product.get('source')) or load_kind not in product.get('supported_load_types',[]):
                        accepted=False
                        break
                    if voltage not in [_number(v,.000001,'V') for v in product.get('voltages_v',[])]:
                        accepted=False
                        break
                    rated_current=_number(product.get('rated_current_a'),unit='A')
                    if role=='protection':
                        mode=product.get('protection_type','fixed')
                        if mode=='fixed':
                            if rated_current != selected_rating:
                                accepted=False
                                break
                        elif mode=='adjustable':
                            if rated_current < selected_rating or not _source(product.get('trip_source')):
                                accepted=False
                                break
                            if 'trip_settings_a' in product:
                                settings=[_number(n,.000001,'A') for n in product['trip_settings_a']]
                                supported=selected_rating in settings
                            else:
                                span=product.get('trip_range_a',{})
                                supported=(span.get('continuous') is True
                                    and _number(span.get('min'),.000001,'A') <= selected_rating
                                    <= _number(span.get('max'),.000001,'A'))
                            if not supported:
                                accepted=False
                                break
                        else:
                            accepted=False
                            break
                    elif rated_current<current:
                        accepted=False
                        break
                if accepted:
                    candidates.append({role:combination[role] for role in required})
            if not candidates:
                raise ValueError('no fully sourced approved catalog set satisfies voltage/current/role requirements')
            rows.append({'id':identity,'status':PROPOSED,'load_kind':load_kind,'instances':load['quantity'],'per_instance_current_a':current,'protection_target_a':target,'protection_rating_a':selected_rating,'protection_setting_basis':'exact fixed rating or explicitly sourced adjustable setting; frame current is not trip current','conductor_required_a':current*conductor_factor,'rating_policy':policy,'catalog_sets':candidates,'selected':candidates[0],'source':rule['source'],'profile':rule['profile'],'required_consultations':['motor_sizing_sme','circuit_protection_sme'] if load_kind in {'motor','servo'} else ['circuit_protection_sme'],'review_status':p.get('review_status','unreviewed')})
        except (ValueError,TypeError,KeyError) as exc:
            rows.append({'id':identity,'status':BLOCKED,'issues':[str(exc)]})
            issues.append(f'{identity}: {exc}')
    return {'status':BLOCKED if issues else PROPOSED if rows else 'not_applicable','rows':rows,'issues':issues,'basis':'caller-governed branch rules and approved component sets; settings and combinations require review'}


def conductor_sizing(records: Iterable[Record], rules) -> dict[str,Any]:
    """Select conductors using supplied ampacity/correction/resistance tables.

    Wire: current_a,length_m,voltage_v,circuit_id. Circuit rule: profile/source,
    required_current_factor,correction_factors,voltage_drop_multiplier,
    max_drop_percent,ampacity_table [{size,size_unit,ampacity_a,resistance_ohm_km,
    source}]. voltage_drop_multiplier defines the supplied DC/AC loop method;
    resistance-only results do not model AC reactance or temperature implicitly.
    """
    rows,issues=[],[]
    for record in records:
        if record.get('kind') not in {'wire','cable','CI_Wire','CI_Cable'}:
            continue
        identity=record['id']
        p=_props(record)
        rule=rules.get(str(p.get('circuit_id','')), {})
        try:
            _governed(rule)
            current=_number(p.get('current_a'),unit='A')
            length=_number(p.get('length_m'),unit='m')
            voltage=_number(p.get('voltage_v'),.000001,'V')
            required=current*_number(rule.get('required_current_factor'),.000001)
            if 'correction_factors' not in rule or not isinstance(rule['correction_factors'],list):
                raise ValueError('explicit correction_factors required (empty list means unity)')
            correction=math.prod(_number(v,.000001) for v in rule['correction_factors'])
            multiplier=_number(rule.get('voltage_drop_multiplier'),.000001)
            limit=_number(rule.get('max_drop_percent'),.000001)
            candidates=[]
            for entry in rule.get('ampacity_table',[]):
                if not _source(entry.get('source')) or not entry.get('size') or entry.get('size_unit') not in {'AWG','mm2'}:
                    continue
                ampacity=_number(entry.get('ampacity_a'),unit='A')*correction
                resistance=_number(entry.get('resistance_ohm_km'),unit='ohm/km')
                drop=current*length/1000*resistance*multiplier
                percent=100*drop/voltage
                if ampacity>=required and percent<=limit:
                    candidates.append({**entry,'corrected_ampacity_a':ampacity,'voltage_drop_v':drop,'voltage_drop_percent':percent})
            if not candidates:
                raise ValueError('no sourced table entry satisfies corrected ampacity and drop limit')
            # Caller table order is the explicit preference; no AWG/mm² rank is invented.
            rows.append({'id':identity,'status':PROPOSED,'required_ampacity_a':required,'correction':correction,'selected':candidates[0],'candidates':candidates,'profile':rule['profile'],'source':rule['source']})
        except (ValueError,TypeError,KeyError) as exc:
            issues.append(f'{identity}: {exc}')
            rows.append({'id':identity,'status':BLOCKED,'issues':[str(exc)]})
    return {'status':BLOCKED if issues else PROPOSED if rows else 'not_applicable','rows':rows,'issues':issues,'basis':'explicit ampacity and resistance-only drop method; conductor_sizing_code_sme review required'}


def sccr_report(records: Iterable[Record], method) -> dict[str,Any]:
    """Evaluate a supplied reviewed evidence graph using an explicit method.

    Supported method algorithm='minimum_verified_ratings' handles only circuits
    where the supplied method states that plain minimum applies. method requires
    profile/source/reviewer, approved=True and available_fault_ka. Power edges
    must explicitly use connection_type='power'. Every connected power component
    needs sccr_ka/source, or belongs to a supplied combination with component_ids,
    sccr_ka,source and conditions_verified=True. No current-limiting or transformer
    uplift is inferred. Unsupported methods remain unresolved.
    """
    records=list(records)
    issues=[]
    try:
        _governed(method)
        if method.get('approved') is not True or not method.get('reviewer'):
            raise ValueError('method requires explicit reviewer approval')
        if method.get('algorithm')!='minimum_verified_ratings':
            raise ValueError('unsupported SCCR method; do not infer special-case adjustments')
        fault=_number(method.get('available_fault_ka'),.000001,'kA')
        if not _source(method.get('fault_source')):
            raise ValueError('available fault-current source required')
        missing_preconditions=[]
        system_v=None
        if method.get('system_voltage_v') is not None:
            system_v=_number(method.get('system_voltage_v'),.000001,'V')
        else:
            missing_preconditions.append('method.system_voltage_v')
        if method.get('fault_voltage_v') is not None:
            fault_v=_number(method.get('fault_voltage_v'),.000001,'V')
            if system_v is not None and abs(fault_v-system_v)>1e-6:
                raise ValueError('fault_voltage_v must match system_voltage_v')
        elif system_v is not None:
            missing_preconditions.append('method.fault_voltage_v')
        if not method.get('grounding_arrangement'):
            missing_preconditions.append('method.grounding_arrangement')
        for pre in method.get('method_preconditions',[]):
            if not isinstance(pre,dict) or pre.get('verified') is not True or not _source(pre.get('evidence_source')):
                raise ValueError('unverified SCCR method precondition requires verified=True and evidence_source')
        lookup={r['id']:r for r in records}
        edges=[r for r in records if r.get('kind') in {'connection','wire','cable','CI_Wire','CI_Cable'} and _props(r).get('connection_type')=='power']
        ids={i for r in edges for i in (_props(r).get('from_id'),_props(r).get('to_id'))}
        if not ids:
            raise ValueError('explicit power graph required')
        if None in ids or not ids.issubset(lookup):
            raise ValueError('power graph contains missing endpoints')
        covered={}
        evidence=[]
        for combination in method.get('combinations',[]):
            members=set(combination.get('component_ids',[]))
            if not members or not members.issubset(ids) or combination.get('conditions_verified') is not True or not _source(combination.get('source')):
                raise ValueError('combination has missing members/conditions/source')
            if members.intersection(covered):
                raise ValueError('overlapping combination evidence requires explicit engineering disposition')
            rating=_number(combination.get('sccr_ka'),.000001,'kA')
            combo_v=combination.get('sccr_rated_voltage_v')
            if combo_v is not None:
                combo_v_num=_number(combo_v,.000001,'V')
                if system_v is not None and combo_v_num<system_v:
                    raise ValueError('combination sccr_rated_voltage_v is below system_voltage_v')
            elif system_v is not None:
                missing_preconditions.append('combination:' + ','.join(sorted(members)) + ':sccr_rated_voltage_v')
            for identity in members:
                covered[identity]=rating
            entry={'component_ids':sorted(members),'sccr_ka':rating,'source':combination['source']}
            if combo_v is not None:entry['sccr_rated_voltage_v']=combo_v_num
            if combination.get('verified_conditions'):entry['verified_conditions']=combination['verified_conditions']
            evidence.append(entry)
        for identity in sorted(ids):
            if identity in covered:
                continue
            p=_props(lookup[identity])
            if p.get('sccr_not_applicable') is True:
                if not _source(p.get('sccr_exclusion_source')):
                    raise ValueError(f'{identity}: exclusion source required')
                entry={'component_ids':[identity],'status':'not_applicable','source':p['sccr_exclusion_source']}
                if p.get('sccr_exclusion_reason'):entry['reason']=p['sccr_exclusion_reason']
                evidence.append(entry)
                continue
            if not _source(p.get('sccr_source')):
                raise ValueError(f'{identity}: SCCR source required')
            rating=_number(p.get('sccr_ka'),.000001,'kA')
            comp_v=p.get('sccr_rated_voltage_v')
            if comp_v is not None:
                comp_v_num=_number(comp_v,.000001,'V')
                if system_v is not None and comp_v_num<system_v:
                    raise ValueError(f'{identity}: sccr_rated_voltage_v ({comp_v_num} V) is below system_voltage_v ({system_v} V)')
            elif system_v is not None:
                missing_preconditions.append(f'{identity}:sccr_rated_voltage_v')
            if p.get('voltage_rating_type')=='slash' and method.get('grounding_arrangement') and method.get('grounding_arrangement')!='solidly_grounded_wye':
                raise ValueError(f'{identity}: slash-rated voltage device requires solidly_grounded_wye system verification')
            covered[identity]=rating
            entry={'component_ids':[identity],'sccr_ka':rating,'source':p['sccr_source']}
            if comp_v is not None:entry['sccr_rated_voltage_v']=comp_v_num
            if p.get('voltage_rating_type'):entry['voltage_rating_type']=p['voltage_rating_type']
            if p.get('required_upstream_ocpd'):entry['required_upstream_ocpd']=p['required_upstream_ocpd']
            evidence.append(entry)
        if not covered:
            raise ValueError('no applicable verified ratings')
        rating=min(covered.values())
        return {'status':PROPOSED,'sccr_ka':rating,'available_fault_ka':fault,'adequate_for_supplied_fault':rating>=fault,'evidence':evidence,'method':method,'power_edge_ids':[r['id'] for r in edges],'missing_preconditions':missing_preconditions,'basis':'supplied reviewed method; no certification or unstated combination uplift'}
    except (ValueError,TypeError,KeyError) as exc:
        issues.append(str(exc))
    return {'status':BLOCKED,'sccr_ka':None,'issues':issues,'basis':'unresolved evidence cannot establish panel SCCR'}


def thermal_budget(records: Iterable[Record], rules) -> dict[str,Any]:
    """Panel loss/cooling budget using supplied operating derating and capacity.

    rules profile/source, ambient_c, max_internal_c, cooling_capacity_w,
    enclosure_conductance_w_per_k, capacity_derating (explicit, may be unity).
    Included heat sources require properties.heat_loss_w, heat_source and
    thermal_duty_factor. Set thermal_included=True to require missing loss data;
    no efficiency or enclosure heat transfer is invented.
    """
    rows,issues=[],[]
    try:
        _governed(rules)
        ambient=_number(rules.get('ambient_c'),-273.15,'degC')
        maximum=_number(rules.get('max_internal_c'),-273.15,'degC')
        if maximum<ambient:
            raise ValueError('max_internal_c below ambient needs a refrigeration model')
        cooling=_number(rules.get('cooling_capacity_w'),unit='W')
        conductance=_number(rules.get('enclosure_conductance_w_per_k'),unit='W/K')
        derating=_number(rules.get('capacity_derating'),.000001)
        if derating>1:
            raise ValueError('capacity_derating must be a fraction >0 and <=1; enhancement needs a separate sourced model')
        loss=0.
        for record in records:
            p=_props(record)
            if not p.get('thermal_included') and 'heat_loss_w' not in p:
                continue
            if not _source(p.get('heat_source')):
                raise ValueError(f"{record['id']}: heat-loss source required")
            heat=_number(p.get('heat_loss_w'),unit='W')
            duty=_number(p.get('thermal_duty_factor'))
            if duty>1:
                raise ValueError('thermal_duty_factor must be <=1')
            quantity=_number(p.get('quantity',1),1)
            if not quantity.is_integer():
                raise ValueError('thermal quantity must be whole')
            heat*=quantity*duty
            loss+=heat
            rows.append({'id':record['id'],'heat_loss_w':heat,'source':p['heat_source']})
        if not rows:
            raise ValueError('no explicitly documented heat-loss sources')
        capacity=_number((cooling+conductance*(maximum-ambient))*derating)
        _number(loss)
        return {'status':PROPOSED,'total_heat_loss_w':loss,'allowable_heat_w':capacity,'margin_w':capacity-loss,'within_supplied_budget':loss<=capacity,'rows':rows,'profile':rules['profile'],'source':rules['source'],'basis':'steady-state supplied heat-transfer/cooling model; no airflow/hotspot/condensation certification'}
    except (ValueError,TypeError,KeyError) as exc:
        issues.append(str(exc))
    return {'status':BLOCKED,'rows':rows,'issues':issues}
