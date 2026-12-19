"""Native document ownership and stable links to the project database."""
import json
import math

class ObjectProxy:
    def __init__(self, obj):
        obj.Proxy = self
    def execute(self, obj):
        pass
    def dumps(self):
        return {}
    def loads(self, state):
        pass

class ViewProvider:
    def __init__(self, obj):
        obj.Proxy = self
    def attach(self, obj):
        pass
    def getIcon(self):
        from pathlib import Path
        return str(Path(__file__).parent/'resources/icons/integracad.svg')
    def dumps(self):
        return {}
    def loads(self, state):
        pass


def find_object(doc, record_id):
    return next((o for o in doc.Objects if getattr(o, 'IntegraID', None) == record_id), None)


def validate_record_geometry(props):
    """Reject malformed geometry inputs before any native object is modified."""
    for name,count in (('position',3),('rotation',4)):
        if name in props:
            values=props[name]
            if not isinstance(values,(list,tuple)) or len(values)!=count or not all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in values):
                raise ValueError(name+' requires '+str(count)+' finite coordinates')
            if name=='rotation' and not any(values):
                raise ValueError('A rotation quaternion cannot be zero')
    dimensions=('width','height','depth')
    if any(key in props for key in dimensions):
        if not all(key in props for key in dimensions):
            raise ValueError('Envelope requires width, height and depth together')
        if not all(isinstance(props[key],(int,float)) and not isinstance(props[key],bool) and math.isfinite(props[key]) and props[key]>0 for key in dimensions):
            raise ValueError('Envelope dimensions must be positive finite numbers')


def _terminal_marker_shape(props):
    """Render terminal contact sphere plus a directional wire-entry arrow when known."""
    import FreeCAD as App
    import Part
    sphere = Part.makeSphere(1.5)
    direction = props.get('direction')
    if isinstance(direction, (list, tuple)) and len(direction) == 3:
        try:
            vec = App.Vector(float(direction[0]), float(direction[1]), float(direction[2]))
            if vec.Length > 1e-9:
                vec.normalize()
                stem = Part.makeCylinder(0.45, 3.5, App.Vector(0, 0, 0), vec)
                tip = Part.makeCone(1.1, 0.0, 2.2, vec * 3.5, vec)
                return sphere.fuse(stem).fuse(tip)
        except Exception:
            pass
    return sphere


def bind(doc, record, obj=None):
    validate_record_geometry(record['properties'])
    if obj is not None and obj.Document is not doc:
        raise ValueError('Cannot bind an object from a different FreeCAD document')
    import FreeCAD as App
    parent_id = record.get('parent_id')
    parent = find_object(doc, parent_id) if parent_id else None
    if parent_id and (parent is None or not hasattr(parent, 'addObject')):
        raise ValueError('Create a native parent container before its children')
    obj = obj or find_object(doc, record['id'])
    if obj is not None and getattr(obj,'IntegraID',record['id']) != record['id']:
        raise ValueError('Cannot replace another object identity while binding')
    if obj is None:
        obj = doc.addObject('App::Part', 'IA_' + record['id'].replace('-', ''))
    for name in ('IntegraID', 'IntegraKind', 'IntegraProperties'):
        if name not in obj.PropertiesList:
            obj.addProperty('App::PropertyString', name, 'IntegraCAD')
    obj.IntegraID, obj.IntegraKind = record['id'], record['kind']
    obj.IntegraProperties = json.dumps(record['properties'], sort_keys=True)
    obj.Label = record['label']
    parent_id = record.get('parent_id')
    if parent_id:
        parent = find_object(doc, parent_id)
        if parent is None:
            raise ValueError('Create the parent CAD object before its children')
        if not hasattr(parent, 'addObject'):
            raise ValueError('Mounting parent must be a native container')
        parent.addObject(obj)
    else:
        for previous in list(obj.InList):
            if getattr(previous,'IntegraID',None) and hasattr(previous,'Group') and obj in previous.Group:
                previous.removeObject(obj)
    props = record['properties']
    if 'position' in props:
        obj.Placement.Base = App.Vector(*props['position'])
    if 'rotation' in props:
        obj.Placement.Rotation = App.Rotation(*props['rotation'])
    if hasattr(obj, 'Group') and not obj.Group and all(k in props for k in ('width', 'height', 'depth')):
        import Part
        feature = doc.addObject('PartDesign::FeaturePython', 'Geometry')
        feature.Label = record['label'] + ' envelope (not vendor geometry)'
        feature.Shape = Part.makeBox(float(props['width']), float(props['depth']), float(props['height']))
        obj.addObject(feature)
        EnvelopeProxy(feature)
        if feature.ViewObject is not None:
            ViewProvider(feature.ViewObject)
    if record['kind'] == 'CI_Terminal' and hasattr(obj, 'Group'):
        marker = next((c for c in obj.Group if c.Name.startswith('TerminalMarker')), None)
        if marker is None and not obj.Group:
            marker = doc.addObject('PartDesign::FeaturePython', 'TerminalMarker')
            obj.addObject(marker)
        if marker is not None:
            marker.Shape = _terminal_marker_shape(props)
            if marker.ViewObject is not None:
                marker.ViewObject.ShapeColor = (0.9, 0.1, 0.1)
    doc.recompute()
    return obj


class EnvelopeProxy:
    def __init__(self,obj): obj.Proxy = self
    def execute(self,obj):
        import Part
        parents = [p for p in obj.InList if hasattr(p,'IntegraProperties')]
        if not parents: return
        props = json.loads(parents[0].IntegraProperties)
        if all(k in props for k in ('width','height','depth')):
            obj.Shape = Part.makeBox(float(props['width']),float(props['depth']),float(props['height']))
    def dumps(self): return {}
    def loads(self,state): pass
