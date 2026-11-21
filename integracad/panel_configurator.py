"""Source-backed panel/system accessory proposals, without invented inventory.

Input requirements::

    {'cpu_id': 'exact article', 'generation': 'specific family',
     'items': [{'role': 'power_supply', 'quantity': 1, 'source': {...},
                'constraints': {'output_voltage': {'op':'eq','value':24,'unit':'V'},
                                'rated_current': {'op':'min','value':3,'unit':'A'},
                                'input_voltage': {'op':'covers','value':240,'unit':'V'}}}],
     'policies': {'dc_power': {...}, 'field_terminals': {...}, 'enclosure': {...}}}

Separate requirements for one role may have distinct id values. A derivation
policy targeting that role then needs requirement_id. Per-item cpu_id/generation
can override the top-level context for multi-controller systems.

Catalog products require article_number, manufacturer, roles, structured source,
and properties. Numeric properties are {value,unit}; covers also accepts a
{min,max,unit} interval. contains tests exact list members; capacity compares
whole channel counts by exact interface keys. No unit conversion or implicit
protocol compatibility is assumed. CPU-related roles require an explicit
compatible_cpu_ids list and generation. Optional mounting is copied only when
supplied by the catalog. The source structure records evidence, not its approval.

Absent roles are unresolved applicability decisions. To exclude one explicitly,
provide applicable=False, reason and source. A candidate is never a certified
sizing result; selection, mounting, field loads and code applicability need review.
"""
from __future__ import annotations

import copy
from decimal import Decimal, ROUND_CEILING
import math

ROLE_FACTS = {
 'power_supply':('input_voltage','output_voltage','rated_current'),
 'hmi':('protocols','power_voltage'), 'thin_client':('protocols','power_voltage'),
 'communications':('protocols','power_voltage'),
 'remote_io':('protocols','channel_capacity','power_voltage'),
 'enclosure':('width','height','depth','lockable'),
 'backplate':('width','height','depth'), 'din_rail':('length','profile'),
 'wire_duct':('width','height','length'),
 'terminal_strip':('positions','rated_voltage','rated_current'),
 'disconnect':('rated_voltage','rated_current','poles','lockable'),
 'interlock':('compatible_articles',),
 'circuit_breaker':('rated_voltage','rated_current','poles'),
 'relay':('coil_voltage','contact_voltage','contact_current'),
 'contactor':('coil_voltage','contact_voltage','contact_current'),
 'safety_device':('function','safe_state'),
 'stack_light':('power_voltage','function'), 'horn':('power_voltage',),
 'pushbutton':('contact_voltage','contact_current','function'),
 'indicator':('power_voltage','function'),
 'fastener':('standard','diameter','length','material'),
}
_CPU_ROLES={'hmi','thin_client','communications','remote_io'}


def _source(value):
    return (isinstance(value,dict)
            and any(isinstance(value.get(key),str) and value[key].strip() for key in ('url','document','title'))
            and any(isinstance(value.get(key),str) and value[key].strip() for key in ('revision','locator','checked_date')))


def _number(value,minimum=0):
    if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or value<minimum:
        raise ValueError('Expected finite number >= '+str(minimum))
    return float(value)


def _whole(value,minimum=1):
    value=_number(value,minimum)
    if not value.is_integer():raise ValueError('Expected a whole count')
    return int(value)


def _measurement(value,unit):
    if not isinstance(value,dict) or value.get('unit')!=unit or 'value' not in value:
        raise ValueError('Expected an explicit '+unit+' measurement')
    return _number(value['value'])


def _ceil_spare(count,spare):
    return int((Decimal(str(count))*(Decimal(1)+Decimal(str(spare)))).to_integral_value(rounding=ROUND_CEILING))


def _constraint(spec):
    if not isinstance(spec,dict) or spec.get('op') not in ('eq','min','max','contains','covers','capacity') or 'value' not in spec:
        raise ValueError('Constraint requires op and value')
    value=spec['value'];op=spec['op']
    if isinstance(value,(int,float)) and not isinstance(value,bool):
        _number(value)
        if not isinstance(spec.get('unit'),str) or not spec['unit']:
            raise ValueError('Numeric constraint requires an explicit unit')
    if op in ('min','max','covers'):
        _number(value)
        if not spec.get('unit'):raise ValueError('Numeric constraint requires unit')
    if op=='contains':
        values=value if isinstance(value,list) else [value]
        if not values or not all(isinstance(member,str) and member.strip() for member in values):
            raise ValueError('contains requires nonempty exact member strings')
    if op=='capacity':
        if spec.get('unit')!='count' or not isinstance(value,dict) or not value:
            raise ValueError('capacity requires interface counts and count unit')
        for count in value.values():_whole(count,0)


def _matches(actual,spec):
    _constraint(spec);op=spec['op'];required=spec['value'];unit=spec.get('unit')
    if op=='covers':
        if not isinstance(actual,dict) or actual.get('unit')!=unit:return False
        if 'min' in actual and 'max' in actual:
            return _number(actual['min'])<=required<=_number(actual['max'])
    if unit and op!='capacity':actual=_measurement(actual,unit)
    if op=='min':return actual>=required
    if op=='max':return actual<=required
    if op=='eq':return type(actual) is type(required) and actual==required if isinstance(required,bool) else actual==required
    if op=='covers':return actual==required
    if op=='contains':
        if not isinstance(actual,list):return False
        values=required if isinstance(required,list) else [required]
        return all(value in actual for value in values)
    if op=='capacity':
        if not isinstance(actual,dict):return False
        return all(key in actual and _whole(actual[key],0)>=count for key,count in required.items())
    return False


def _minimum(constraints,key,value,unit):
    """An explicit constraint must not weaken a source-governed minimum."""
    value=_number(value)
    existing=constraints.get(key)
    if existing is None:
        constraints[key]={'op':'min','value':value,'unit':unit}
        return
    _constraint(existing)
    if existing.get('unit')!=unit or existing['op'] not in ('eq','min') or existing['value']<value:
        raise ValueError(key+' conflicts with the source-governed minimum '+str(value)+' '+unit)


def _front_origin(record,lookup):
    """Axis-aligned front-plane origin with parent translation, matching layout_fit."""
    from .engineering import _require_axis_aligned_layout
    props=record['properties'];layout=props['layout'];plane=props.get('layout_plane','XY')
    _require_axis_aligned_layout(props)
    if plane not in ('XY','XZ'):raise ValueError('Unsupported layout plane')
    x,y=float(layout['x']),float(layout['y'])
    if not math.isfinite(x) or not math.isfinite(y):raise ValueError('Layout origin must be finite')
    visited={record['id']};ancestor=record.get('parent_id')
    while ancestor:
        if ancestor in visited or ancestor not in lookup:raise ValueError('Missing or cyclic layout parent')
        visited.add(ancestor);parent=lookup[ancestor]
        if parent.get('kind') in ('panel','CI_Panel'):break
        pp=parent.get('properties',{})
        _require_axis_aligned_layout(pp)
        if 'layout' in pp:
            x+=float(pp['layout']['x']);y+=float(pp['layout']['y'])
        elif 'position' in pp:
            x+=float(pp['position'][0]);y+=float(pp['position'][2 if plane=='XZ' else 1])
        ancestor=parent.get('parent_id')
    if not math.isfinite(x) or not math.isfinite(y):raise ValueError('Layout ancestry must be finite')
    return x,y


def _derive(records,items,policies):
    """Fill only omitted facts using explicit, sourced caller policy."""
    derived=[];issues=[]
    grouped={}
    for item in items:
        if isinstance(item,dict) and item.get('role') in ROLE_FACTS and item.get('applicable') is not False:
            grouped.setdefault(item['role'],[]).append(item)
    by_role={role:values[0] for role,values in grouped.items() if len(values)==1}
    def problem(role,exc):issues.append({'role':role,'missing':['derived policy inputs'],'reason':str(exc)})
    for policy_name,role in (('dc_power','power_supply'),('field_terminals','terminal_strip'),('enclosure','enclosure')):
        if policy_name in policies and len(grouped.get(role,[]))>1:
            policy=policies[policy_name]
            matching=[item for item in grouped[role] if isinstance(policy,dict) and item.get('id')==policy.get('requirement_id') and item.get('id') is not None]
            if len(matching)==1:by_role[role]=matching[0]
            else:problem(role,ValueError('Policy needs a unique requirement_id for multiple '+role+' requirements'))
    if 'dc_power' in policies and 'power_supply' in by_role:
        item=by_role['power_supply'];policy=policies['dc_power']
        try:
            if not isinstance(policy,dict):raise ValueError('DC power policy must be an object')
            if not _source(policy.get('source')):raise ValueError('DC power policy needs structured source')
            voltage=_measurement(policy.get('voltage'),'V')
            if voltage<=0:raise ValueError('DC supply voltage must be positive')
            headroom=_number(policy.get('headroom_fraction'));derating=_number(policy.get('derating'))
            if not 0<derating<=1:raise ValueError('Derating must be >0 and <=1')
            loads=[r for r in records if r.get('properties',{}).get('dc_power_included') is True]
            if not loads:raise ValueError('No explicitly included DC load inventory')
            total=0
            for record in loads:
                p=record['properties']
                if not _source(p.get('source')):raise ValueError('Included DC load lacks source: '+str(record.get('id')))
                if _measurement(p.get('power_voltage'),'V')!=voltage:raise ValueError('Included DC load has a different supply voltage')
                quantity=_whole(p.get('quantity',1))
                if p.get('current_a') is not None:current=_measurement(p['current_a'],'A')
                else:current=_measurement(p.get('electrical_input_w'),'W')/voltage
                total+=current*quantity
            required=total*(1+headroom)/derating
            constraints=item.setdefault('constraints',{})
            _minimum(constraints,'rated_current',required,'A')
            constraints.setdefault('output_voltage',{'op':'eq','value':voltage,'unit':'V'})
            if constraints['output_voltage']!={'op':'eq','value':voltage,'unit':'V'}:raise ValueError('Output voltage conflicts with the explicit DC load policy')
            derived.append({'role':'power_supply','connected_current_a':total,'proposed_current_a':required,'source':policy['source'],'basis':'explicit DC inventory and caller headroom/derating; no transient, field-distribution or code conclusion'})
        except (ValueError,TypeError,KeyError) as exc:problem('power_supply',exc)
    if 'field_terminals' in policies and 'terminal_strip' in by_role:
        item=by_role['terminal_strip'];policy=policies['field_terminals']
        try:
            if not isinstance(policy,dict):raise ValueError('Field terminal policy must be an object')
            if not _source(policy.get('source')):raise ValueError('Field terminal policy needs structured source')
            spare=_number(policy.get('spare_fraction'));positions=_whole(policy.get('positions_per_strip'))
            signals=[r for r in records if r.get('kind') in ('CI_Signal','signal') and r.get('properties',{}).get('field_terminal_required') is True]
            if not signals:raise ValueError('No explicitly included field-terminal signal inventory')
            used=0
            for record in signals:
                p=record['properties']
                if not _source(p.get('source')):raise ValueError('Signal conductor count lacks source: '+str(record.get('id')))
                used+=_whole(p.get('wires'))*_whole(p.get('quantity',1))
            required=_ceil_spare(used,spare)
            quantity=(required+positions-1)//positions
            if 'quantity' in item and _whole(item['quantity'])<quantity:raise ValueError('Terminal strip quantity is below the source-policy minimum')
            item.setdefault('quantity',quantity)
            _minimum(item.setdefault('constraints',{}),'positions',positions,'count')
            derived.append({'role':'terminal_strip','used_positions':used,'required_positions':required,'positions_per_strip':positions,'source':policy['source'],'basis':'caller explicitly allocates one position per included signal conductor; PE, shielding, power distribution and spares require separate inventory'})
        except (ValueError,TypeError,KeyError) as exc:problem('terminal_strip',exc)
    if 'enclosure' in policies and 'enclosure' in by_role:
        item=by_role['enclosure'];policy=policies['enclosure']
        try:
            if not isinstance(policy,dict):raise ValueError('Enclosure policy must be an object')
            if not _source(policy.get('source')):raise ValueError('Enclosure clearance policy needs structured source')
            clearance=_measurement(policy.get('clearance'),'mm');depth_clearance=_measurement(policy.get('depth_clearance'),'mm')
            parts=[r for r in records if isinstance(r.get('properties',{}).get('layout'),dict)]
            if not parts:raise ValueError('No actual component layout bounds supplied')
            bounds=[];depth=0
            lookup={record['id']:record for record in records}
            for record in parts:
                p=record['properties'];layout=p['layout']
                if not _source(p.get('source')):raise ValueError('Layout dimensions lack source: '+str(record.get('id')))
                x,y=_front_origin(record,lookup)
                width,height=_number(layout['width']),_number(layout['height'])
                if width<=0 or height<=0:raise ValueError('Layout extents must be positive millimetres')
                if layout.get('unit','mm')!='mm':raise ValueError('Layout dimensions must be millimetres')
                d=_measurement(p['depth'],'mm') if isinstance(p.get('depth'),dict) else _number(p.get('depth'))
                bounds.append((x,y,x+width,y+height));depth=max(depth,d)
            required={'width':max(b[2] for b in bounds)-min(b[0] for b in bounds)+2*clearance,
                      'height':max(b[3] for b in bounds)-min(b[1] for b in bounds)+2*clearance,
                      'depth':depth+depth_clearance}
            constraints=item.setdefault('constraints',{})
            for key,value in required.items():_minimum(constraints,key,value,'mm')
            derived.append({'role':'enclosure','required_dimensions_mm':required,'source':policy['source'],'basis':'provided physical layout extents only; thermal, access, ingress and manufacturer usable-space constraints remain project review'})
        except (ValueError,TypeError,KeyError) as exc:problem('enclosure',exc)
    return derived,issues


def recommend_system(records,catalog,requirements):
    """Return explainable per-role proposals and every unresolved requirement."""
    if not isinstance(requirements,dict) or not isinstance(requirements.get('items',[]),list):raise ValueError('requirements.items must be a list')
    products=catalog.get('products',[]) if isinstance(catalog,dict) else catalog
    if not isinstance(products,list):raise ValueError('catalog.products must be a list')
    items=copy.deepcopy(requirements.get('items',[]));records=list(records)
    policies=requirements.get('policies',{})
    if not isinstance(policies,dict):raise ValueError('requirements.policies must be an object')
    derived,unresolved=_derive(records,items,policies)
    proposals=[];seen=set();seen_ids=set();blocked_roles={issue['role'] for issue in unresolved}
    for item in items:
        if not isinstance(item,dict) or item.get('role') not in ROLE_FACTS:
            unresolved.append({'role':item.get('role') if isinstance(item,dict) else None,'missing':['recognized role'],'reason':'Use a documented canonical panel role'})
            continue
        role=item['role']
        identifier=item.get('id',role)
        if not isinstance(identifier,str) or not identifier.strip() or identifier in seen_ids:
            unresolved.append({'role':role,'missing':['unique requirement id'],'reason':'Give separate same-role requirements distinct id values'})
            continue
        seen_ids.add(identifier);seen.add(role);missing=[]
        if role in blocked_roles:continue
        if not _source(item.get('source')):missing.append('structured requirement source')
        if item.get('applicable') is False:
            if not item.get('reason'):missing.append('not-applicable reason')
            if missing:unresolved.append({'role':role,'missing':missing,'reason':'Role exclusion must be a sourced project decision'})
            continue
        try:quantity=_whole(item.get('quantity'))
        except (ValueError,TypeError):quantity=None;missing.append('quantity')
        constraints=item.get('constraints',{})
        if not isinstance(constraints,dict):constraints={};missing.append('constraints object')
        missing.extend(key for key in ROLE_FACTS[role] if key not in constraints)
        for key,spec in constraints.items():
            try:_constraint(spec)
            except (ValueError,TypeError) as exc:missing.append(key+': '+str(exc))
        cpu_id=item.get('cpu_id',requirements.get('cpu_id'));generation=item.get('generation',requirements.get('generation'))
        if role in _CPU_ROLES:
            if not isinstance(cpu_id,str) or not cpu_id.strip():missing.append('cpu_id')
            if not isinstance(generation,str) or not generation.strip():missing.append('generation')
        if missing:
            unresolved.append({'role':role,'missing':missing,'reason':'Supply explicit project requirements before selecting hardware'})
            continue
        candidates=[];excluded=[]
        for product in products:
            if not isinstance(product,dict) or not isinstance(product.get('roles'),list) or role not in product['roles']:continue
            reasons=[]
            article=product.get('article_number')
            if not isinstance(article,str) or not article.strip():reasons.append('exact article_number')
            if not isinstance(product.get('manufacturer'),str) or not product['manufacturer'].strip():reasons.append('manufacturer')
            if not _source(product.get('source')):reasons.append('structured catalog source')
            properties=product.get('properties')
            if not isinstance(properties,dict):properties={};reasons.append('properties object')
            if role in _CPU_ROLES:
                if not isinstance(product.get('compatible_cpu_ids'),list) or cpu_id not in product['compatible_cpu_ids']:reasons.append('exact CPU compatibility')
                if product.get('generation')!=generation:reasons.append('hardware generation compatibility')
            for key,spec in constraints.items():
                try:
                    if key not in properties or not _matches(properties[key],spec):reasons.append(key+' constraint')
                except (ValueError,TypeError):reasons.append(key+' value/unit evidence')
            if reasons:excluded.append({'article_number':article,'reasons':reasons})
            else:candidates.append(copy.deepcopy(product))
        candidates.sort(key=lambda p:(p['manufacturer'],p['article_number']))
        proposal={'role':role,'requirement_id':identifier,'quantity':quantity,'source':copy.deepcopy(item['source']),
                  'constraints':constraints,'candidates':candidates,'excluded':excluded,'review_status':'needs_engineering_review'}
        proposals.append(proposal)
        if not candidates:unresolved.append({'role':role,'missing':['source-backed compatible catalog candidate'],'reason':'Provide exact article data matching every constraint; inspect excluded reasons'})
    missing_roles=[role for role in ROLE_FACTS if role not in seen]
    for role in missing_roles:unresolved.append({'role':role,'missing':['applicability','quantity','source','role constraints'],'reason':'Decide whether this role applies; provide requirements or a sourced not-applicable reason'})
    return {'status':'blocked_missing_input' if unresolved else 'needs_engineering_decision','proposals':proposals,
            'unresolved':unresolved,'missing_roles':missing_roles,'derived':derived,
            'basis':'source-backed candidate matching and explicitly governed derivations; no safety, code, feeder, thermal or vendor-project certification'}
