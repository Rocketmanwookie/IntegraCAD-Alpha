"""Runtime adapters for installed workbenches; no third-party code is copied.

Capabilities are verified against installed APIs, and absence is explicit.
"""
from pathlib import Path
import importlib
import math
import sys


def _addon_path(name):
    import FreeCAD as App
    candidates=[Path(App.getUserAppDataDir())/'Mod'/name,Path.home()/'.local/share/FreeCAD/Mod'/name]
    candidate=next((p for p in candidates if p.is_dir()),None)
    if candidate is None:raise ValueError('Install '+name+' through FreeCAD Addon Manager')
    return candidate


def _module(name,addon):
    directory=_addon_path(addon)
    if str(directory) not in sys.path:sys.path.append(str(directory))
    if addon=='Cables':
        import freecad
        package=directory/'freecad'
        if str(package) not in freecad.__path__:freecad.__path__.append(str(package))
    try:return importlib.import_module(name)
    except ImportError as exc:
        raise ValueError('Installed '+addon+' API could not load: '+str(exc)) from exc


def route_points(start,end,waypoints=None):
    result=[]
    for point in [start]+list(waypoints or [])+[end]:
        values=[float(v) for v in point]
        if len(values)!=3 or not all(math.isfinite(v) for v in values):
            raise ValueError('Routing points require three finite millimetre coordinates')
        if not result or any(abs(a-b)>1e-9 for a,b in zip(values,result[-1])):result.append(values)
    if len(result)<2:raise ValueError('Routing requires distinct endpoints')
    return result


def route_length_mm(points):
    return sum(math.sqrt(sum((b-a)**2 for a,b in zip(p,q))) for p,q in zip(points,points[1:]))


from integracad.parts import bom_candidates


def route_wire(doc,project,wire_id,waypoints=None):
    """Create an editable Cables WireFlex between real terminal world positions."""
    import FreeCAD as App
    from .objects import find_object,bind
    from .lifecycle import transaction
    module=_module('freecad.cables.wireFlex','Cables')
    if not hasattr(module,'make_wireflex_from_vectors'):
        raise ValueError('Cables version lacks make_wireflex_from_vectors')
    record=project.get(wire_id)
    if record['kind'] not in ('CI_Wire','CI_Cable'):raise ValueError('Choose a physical wire or cable')
    props=record['properties']
    a,b=(find_object(doc,props.get(key)) for key in ('from_id','to_id'))
    if a is None or b is None:raise ValueError('Both wire endpoints require mapped CAD terminals')
    start,end=a.getGlobalPlacement().Base,b.getGlobalPlacement().Base
    points=route_points([start.x,start.y,start.z],[end.x,end.y,end.z],waypoints)
    with transaction(doc,'Route wire through Cables'):
        container=bind(doc,record)
        old=doc.getObject(props.get('cables_object',''))
        if old is not None:
            if old not in container.Group:raise ValueError('Existing Cables route is not owned by this wire')
            doc.removeObject(old.Name)
        route=module.make_wireflex_from_vectors([App.Vector(*p) for p in points])
        if route is None:raise ValueError('Cables did not create a route')
        route.Label=record['label']+' route'
        container.addObject(route)
        updated=project.update(wire_id,dict(cables_object=route.Name,route_points_mm=points,length_m=route_length_mm(points)/1000,route_source='Cables Workbench WireFlex'))
        bind(doc,updated)
        doc.recompute()
    return route


def create_fastener(doc,project,parent_id,standard='ISO4762',diameter='M4',length='12',position=None):
    """Construct actual Fasteners geometry and keep its own editable proxy."""
    import FreeCAD as App
    from .objects import bind,find_object
    from .lifecycle import transaction
    module=_module('FastenersCmd','fasteners')
    if standard not in module.FSScrewCommandTable:
        raise ValueError('Fasteners Workbench does not support '+standard)
    parent=find_object(doc,parent_id)
    if parent is None or not hasattr(parent,'addObject'):raise ValueError('Choose a native mounting container')
    with transaction(doc,'Create mounting fastener'):
        obj=doc.addObject('Part::FeaturePython','IntegraCADFastener')
        module.FSScrewObject(obj,standard,None)
        if diameter not in obj.getEnumerationsOfProperty('Diameter'):
            raise ValueError('Unsupported diameter for this standard: '+diameter)
        obj.Diameter=diameter
        if hasattr(obj,'Length'):
            if str(length) not in obj.getEnumerationsOfProperty('Length'):
                raise ValueError('Unsupported length for this fastener: '+str(length))
            obj.Length=str(length)
        if hasattr(module,'FSViewProviderTree'):module.FSViewProviderTree(obj.ViewObject)
        label=standard+' '+diameter+('x'+str(length) if hasattr(obj,'Length') else '')
        properties=dict(standard=standard,diameter=diameter,article_number=label,source='Fasteners Workbench '+standard,position=position or [0,0,0],mounting='Backplate',include_in_bom=True)
        if hasattr(obj,'Length'):properties['length_mm']=float(length)
        record=project.create('CI_Fastener',label,properties,parent_id)
        bind(doc,record,obj)
        doc.recompute()
        if obj.Shape.isNull():raise ValueError('Fasteners produced empty geometry')
    return obj


def create_bom(doc,project):
    """Pass physical identity-bearing native parts to the installed BOM writer."""
    from .objects import find_object
    from .lifecycle import transaction
    module=_module('General_BOM_Functions','BillOfMaterials')
    records=bom_candidates(project.list())
    if not records:raise ValueError('No physical parts available for the BOM')
    rows=[]
    with transaction(doc,'Generate BOM through BillOfMaterials'):
        for record in records:
            obj=find_object(doc,record['id'])
            if obj is None:raise ValueError('Physical part missing from CAD: '+record['label'])
            values={'ArticleNumber':record['properties'].get('article_number',''),'Manufacturer':record['properties'].get('manufacturer',''),'IntegraIdentity':record['id']}
            for name,value in values.items():
                if name not in obj.PropertiesList:obj.addProperty('App::PropertyString',name,'IntegraCAD BOM')
                setattr(obj,name,str(value))
            quantity=record['properties'].get('quantity',1)
            if isinstance(quantity,bool) or int(quantity)!=quantity or quantity<=0:raise ValueError('BOM quantities must be positive whole numbers')
            rows.append(dict(ItemNumber=len(rows)+1,Qty=int(quantity),ObjectLabel=obj.Label,Type=record['kind'],DocumentObject=obj))
        existing=doc.getObject('BoM')
        if existing is not None:
            if not getattr(existing,'IntegraBOM',False):raise ValueError('An unrelated BoM object exists; rename it before generating the IntegraCAD BOM')
            existing.Label='BoM'
        previous=module.customHeaders
        try:
            module.customHeaders='Number;Qty;Label;Description;Parent;Remarks;ArticleNumber;Manufacturer;IntegraIdentity'
            module.createBoMSpreadsheet(mainList=rows,Summary=False,AssemblyType='IntegraCAD Alpha')
        finally:module.customHeaders=previous
        sheet=doc.getObject('BoM')
        if sheet is None:raise ValueError('BOM Workbench did not create its spreadsheet')
        if 'IntegraBOM' not in sheet.PropertiesList:sheet.addProperty('App::PropertyBool','IntegraBOM','IntegraCAD')
        sheet.IntegraBOM=True
        sheet.Label='IntegraCAD Bill of Materials'
        doc.recompute()
    return sheet


def refresh_route_endpoints(doc,project):
    """Keep routed endpoints on their mapped terminals after device/rail moves.

    The lifecycle observer calls this under its reentrancy guard for mapped
    object Placement changes. Interior Cables waypoints remain editable.
    Returns updated wire IDs; no route is created or silently repaired here.
    """
    from .objects import find_object,bind
    changed=[]
    for record in project.list():
        props=record['properties']
        if record['kind'] not in ('CI_Wire','CI_Cable') or not props.get('cables_object'):continue
        route=doc.getObject(props['cables_object'])
        if route is None or not hasattr(route,'Points') or len(route.Points)<2:continue
        a,b=(find_object(doc,props.get(key)) for key in ('from_id','to_id'))
        if a is None or b is None:continue
        placement=route.getGlobalPlacement()
        points=[placement.multVec(point) for point in route.Points]
        start,end=a.getGlobalPlacement().Base,b.getGlobalPlacement().Base
        if (points[0]-start).Length<1e-7 and (points[-1]-end).Length<1e-7:continue
        points[0],points[-1]=start,end
        route.Points=[placement.inverse().multVec(point) for point in points]
        values=[[p.x,p.y,p.z] for p in points]
        updated=project.update(record['id'],dict(route_points_mm=values,length_m=route_length_mm(values)/1000))
        bind(doc,updated)
        changed.append(record['id'])
    if changed:doc.recompute()
    return changed
