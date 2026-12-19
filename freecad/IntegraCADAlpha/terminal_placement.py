"""Metadata-backed terminal placement with stable remapping and manual fallback."""
from .contract import terminal_records

DEVICE_KINDS={'CI_Device','CI_LibraryPart','CI_SiemensS71200','CI_TerminalStrip'}


def pin_options(device,records):
    """Existing mappings win over metadata; no pins are inferred from I/O counts."""
    result=[];seen=set()
    for record in records:
        if record['kind']!='CI_Terminal' or record.get('parent_id')!=device['id']:continue
        props=dict(record['properties']);pin=str(props.get('pin','')).strip()
        if not pin:continue
        result.append({'pin':pin,'existing_id':record['id'],'label':record['label'],'has_position':props.get('position') is not None,'properties':props})
        seen.add(pin)
    props=device['properties'];metadata=props.get('terminal_metadata')
    if isinstance(metadata,dict):
        units=metadata.get('units','mm');raw=metadata.get('terminals',[])
    else:units=props.get('terminal_units','mm');raw=props.get('terminals',[])
    if not isinstance(raw,list):return result
    if raw and units!='mm':raise ValueError('Terminal metadata coordinates must explicitly use millimetres')
    metadata_by_pin={}
    for item in raw:
        if not isinstance(item,dict):raise ValueError('Each terminal metadata entry must be an object')
        pin=str(item.get('pin','')).strip()
        if not pin:raise ValueError('Terminal metadata requires pin identifiers')
        data=dict(item,pin=pin)
        # Validate supplied vectors without promoting a marker-display default
        # to manufacturer electrical orientation.
        has_position=item.get('position') is not None
        has_direction=item.get('direction') is not None
        if has_position or has_direction:
            check=dict(item,position=item.get('position') if has_position else [0,0,0],
                       direction=item.get('direction') if has_direction else [0,0,1])
            validated=terminal_records({'units':units,'terminals':[check]})[0]
            if has_position:data['position']=validated['position']
            if has_direction:data['direction']=validated['direction']
        if not has_direction:
            data.update(direction=None,direction_basis='unknown',metadata_direction_missing=True,
                        direction_requires_confirmation=True,direction_confirmed=False)
        else:
            data.update(direction_basis='metadata_supplied',direction_requires_confirmation=False)
        previous=metadata_by_pin.get(pin)
        if previous is not None:
            if previous.get('position')!=data.get('position') or previous.get('direction')!=data.get('direction'):
                raise ValueError('Conflicting terminal metadata for pin '+pin+'; review source positions/directions')
            continue
        metadata_by_pin[pin]=data
    for pin,data in metadata_by_pin.items():
        if pin in seen:continue
        result.append({'pin':pin,'existing_id':None,'label':pin,'has_position':data.get('position') is not None,'properties':data})
        seen.add(pin)
    return result


def metadata_changed(before,after):
    """Changing a sourced pin, position or direction makes its mapping manual."""
    return (str(before.get('pin',''))!=str(after.get('pin','')) or before.get('position')!=after.get('position')
        or before.get('direction')!=after.get('direction'))


def apply_mapping(project,device_id,properties,existing_id=None,label=None):
    """Create or remap one pin while preserving IDs and direction provenance.

    A source with no direction needs an explicit manual vector and confirmation.
    Existing terminal updates retain connection references through their stable ID.
    """
    device=project.get(device_id)
    if device['kind'] not in DEVICE_KINDS:raise ValueError('Choose a project device or terminal strip')
    properties=dict(properties)
    missing_direction=properties.get('direction') is None
    needs_confirmation=(properties.get('direction_requires_confirmation') is True
                        or properties.get('direction_basis')=='unknown'
                        or (properties.get('mapping')=='metadata' and missing_direction))
    if needs_confirmation:
        if missing_direction or properties.get('direction_confirmed') is not True:
            raise ValueError('Metadata has no confirmed direction: enter a direction and explicitly confirm manual mapping')
        properties.update(mapping='manual',direction_basis='manual_confirmed',
                          metadata_direction_missing=True,direction_requires_confirmation=False)
    elif properties.get('mapping')=='metadata':
        properties.setdefault('direction_basis','metadata_supplied')
    else:
        properties.setdefault('direction_basis','manual_default_unconfirmed' if missing_direction else 'manual_entered')
    data=terminal_records({'terminals':[properties]})[0]
    for other in project.list('CI_Terminal'):
        if other['parent_id']==device_id and other['id']!=existing_id and other['properties'].get('pin')==data['pin']:
            raise ValueError('Terminal pin already mapped on this device: '+data['pin'])
    with project.transaction():
        if existing_id:
            current=project.get(existing_id)
            if current['kind']!='CI_Terminal' or current['parent_id']!=device_id:
                raise ValueError('Existing terminal belongs to another device')
            if current['properties'].get('mapping')=='metadata' and metadata_changed(current['properties'],data):
                data['mapping']='manual'
                if data.get('direction_basis')=='metadata_supplied':data['direction_basis']='manual_entered'
            record=project.update(existing_id,dict(data,review_status='needs_review'))
            if label and label!=record['label']:project.rename(existing_id,label);record=project.get(existing_id)
            return record
        return project.create('CI_Terminal',label or device['label']+'.'+data['pin'],dict(data,review_status='needs_review'),device_id)


def _ancestor_device(project,obj):
    """Resolve selected imported geometry to its owning project device."""
    pending=[obj];seen=set()
    while pending:
        current=pending.pop(0);key=(current.Document.Name,current.Name)
        if key in seen:continue
        seen.add(key)
        identity=getattr(current,'IntegraID',None)
        if identity:
            try:record=project.get(identity)
            except KeyError:record=None
            if record and record['kind'] in DEVICE_KINDS:return record
        pending.extend(current.InList)
    return None


def place_terminal():
    """Run the native selection, metadata/manual mapping and remap interaction."""
    from . import commands as C
    from .objects import bind,find_object
    from .lifecycle import transaction
    import FreeCADGui as Gui
    W,_=C.qt();project=C.store();selection=Gui.Selection.getSelectionEx()
    selected={}
    for item in selection:
        record=_ancestor_device(project,item.Object)
        if record:selected[record['id']]=record
    device=next(iter(selected.values())) if len(selected)==1 else C.choose_record('Place Terminal on device',list(DEVICE_KINDS))
    if not device:return
    try:options=pin_options(device,project.list())
    except ValueError as exc:
        W.QMessageBox.warning(None,'Terminal metadata requires review',str(exc)+'\nManual placement remains available.')
        options=[]
    labels=[entry['pin']+(' · mapped (preserves wiring)' if entry['existing_id'] else ' · metadata' if entry['has_position'] else ' · pin name; coordinates needed') for entry in options]
    labels.append('Manual coordinates / picked point')
    selected_label,ok=W.QInputDialog.getItem(None,'Place Terminal','Device: '+device['label']+' — terminal pin',labels,0,False)
    if not ok:return
    chosen=options[labels.index(selected_label)] if labels.index(selected_label)<len(options) else None
    defaults=dict(pin='',position=[0,0,0],direction=[0,0,1],role='',mapping='manual')
    if chosen:defaults.update(chosen['properties'])
    if not chosen or not chosen['has_position']:
        for item in selection:
            owner=_ancestor_device(project,item.Object)
            if owner and owner['id']==device['id'] and item.PickedPoints:
                parent=find_object(C.document(),device['id']);point=parent.getGlobalPlacement().inverse().multVec(item.PickedPoints[0])
                defaults['position']=[point.x,point.y,point.z];break
        defaults['mapping']='manual'
    elif not chosen['existing_id']:defaults['mapping']='metadata'
    defaults['label']=chosen['label'] if chosen and chosen['existing_id'] else device['label']+'.'+defaults['pin'] if defaults['pin'] else 'New terminal'
    if defaults.get('direction_requires_confirmation'):
        W.QMessageBox.information(None,'Terminal direction is unknown',
            'The source provides no terminal direction. Enter an explicit direction vector and check Direction confirmed. The placement will be recorded as manual, not manufacturer metadata.')
    data=C.edit_json('Place Terminal · '+device['label'],defaults)
    if data is None:return
    if chosen and chosen['has_position'] and metadata_changed(chosen['properties'],data):
        data['mapping']='manual'
    label=data.pop('label')
    if chosen and str(data.get('pin',''))!=chosen['pin'] and label==defaults['label']:
        label=device['label']+'.'+str(data['pin'])
    if label=='New terminal':label=device['label']+'.'+str(data.get('pin',''))
    with transaction(C.document(),'Place / map terminal'):
        record=apply_mapping(project,device['id'],data,chosen['existing_id'] if chosen else None,label)
        obj=bind(C.document(),record)
    Gui.Selection.clearSelection();Gui.Selection.addSelection(obj)
    return record
