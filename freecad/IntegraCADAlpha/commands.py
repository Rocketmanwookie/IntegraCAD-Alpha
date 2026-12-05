"""Workflow commands. Qt and FreeCAD are imported only in the adapter."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STEPS = [
 ('Project','Project Setup & Infeed','project'),
 ('Signal','Signal / I/O Definition','signal'),
 ('ManagedLoads','Managed Loads','managed_loads'),
 ('Hardware','S7-1200 Hardware Configuration','hardware'),
 ('PowerAnalysis','Power Analysis','power_analysis'),
 ('Terminal','Terminal Definition','terminal'),
 ('Import','CAD Import & Library','import_cad'),
 ('Panel','Control Panel Layout','panel'),
 ('DrawingGeneration','Generate Draft Drawings','draft_drawings'),
 ('MachinePlacement','Machine Placement','machine_placement'),
 ('Wiring','Field Wiring & Routing','wiring'),
 ('WireSchedule','Review Wire Schedule','review_wire_schedule'),
 ('Circuit','Circuit Resolution','circuit'),
 ('Safety','Safety Circuit Definition','safety'),
 ('Documents','Documentation & Export','documents'),
 ('BOM','Bill of materials','bom')]

WORKFLOW = ['IA_' + row[0] for row in STEPS]
SUPPORT = ['IA_Open','IA_Manager','IA_Forms','IA_Library','IA_Trace','IA_Remount','IA_TerminalMetadata','IA_PlaceTerminal','IA_Fasteners','IA_Preferences','IA_Ladder','IA_Edit','IA_Calculations','IA_GlobalLibrary']


def qt():
    from PySide import QtGui, QtCore
    try:
        from PySide import QtWidgets
    except ImportError:
        QtWidgets = QtGui
    return QtWidgets, QtCore


def store():
    import FreeCAD as App
    from .lifecycle import store_for
    if App.ActiveDocument is None:
        raise ValueError('Create or open an IntegraCAD project first')
    return store_for(App.ActiveDocument)

def choose_record(title, kinds=None):
    W, _ = qt()
    records = [r for r in store().list() if not kinds or r['kind'] in kinds]
    if not records:
        raise ValueError('Create the required ' + ', '.join(kinds or ['objects']) + ' first')
    labels = [r['label'] + ' [' + r['id'][:8] + ']' for r in records]
    chosen, ok = W.QInputDialog.getItem(None, title, 'Object', labels, 0, False)
    return records[labels.index(chosen)] if ok else None


def edit_json(title, defaults):
    """Typed native form with dropdowns; structured source data stays editable."""
    W, _ = qt()
    dialog = W.QDialog()
    dialog.setWindowTitle(title)
    dialog.resize(620, 640)
    layout = W.QVBoxLayout(dialog)
    scroll = W.QScrollArea()
    scroll.setWidgetResizable(True)
    body = W.QWidget()
    form = W.QFormLayout(body)
    choices = {
        'signal_type':['DI','DO','AI','AO','FDI','FDO'],
        'signal_class':['DI','DO','AI','AO','FDI','FDO'],
        'interface':['PNP','NPN','Dry contact','4-20mA','0-10V','RTD','Thermocouple'],
        'wires':['1','2','3'], 'phases':['1','3'],
        'electrical_profile':['US NFPA79 / UL508A'], 'naming_profile':['IEC'],
        'mounting':['DIN','Backplate','Door'], 'delta_wye':['Unspecified','Delta','Wye'],
        'review':['pending','verified'], 'engineering_review':['pending','verified'],
        'generation':['Classic S7-1200','S7-1200 G2'],
        'electrical_type':['AC','DC'], 'connection_type':['signal','power','safety'],
        'review_status':['unreviewed','needs_review','verified'],
        'device_role':['field_device','power_supply','circuit_breaker','disconnect','hmi','relay','contactor','safety_device','stack_light','horn','pushbutton','indicator','communication','signal_module'],
        'load_type':['motor','servo','heater','sensor','contactor','relay','conveyor','pump','hydraulic']}
    fields = {}
    for key,value in defaults.items():
        if isinstance(value,bool):
            widget = W.QCheckBox()
            widget.setChecked(value)
        elif key in choices:
            widget = W.QComboBox()
            values = choices[key]
            if value is not None and str(value) not in values:
                values = [str(value)] + values
            widget.addItems(values)
            if value is not None: widget.setCurrentText(str(value))
        elif isinstance(value,(dict,list)):
            widget = W.QPlainTextEdit(json.dumps(value,indent=2))
            widget.setMaximumHeight(110)
        else:
            widget = W.QLineEdit('' if value is None else str(value))
        form.addRow(key.replace('_',' ').capitalize(),widget)
        fields[key] = widget
    scroll.setWidget(body)
    layout.addWidget(scroll)
    buttons = W.QDialogButtonBox(W.QDialogButtonBox.Ok | W.QDialogButtonBox.Cancel)
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)
    layout.addWidget(buttons)
    if not dialog.exec_(): return None
    result = {}
    for key,widget in fields.items():
        original = defaults[key]
        if isinstance(widget,W.QCheckBox): value = widget.isChecked()
        elif isinstance(widget,W.QPlainTextEdit): value = json.loads(widget.toPlainText())
        else:
            text = widget.currentText() if isinstance(widget,W.QComboBox) else widget.text()
            if isinstance(original,int) and not isinstance(original,bool): value = int(text)
            elif isinstance(original,float): value = float(text)
            elif original is None:
                if not text.strip() or text == 'Unspecified': value = None
                else:
                    try: value = json.loads(text)
                    except ValueError: value = text
            else: value = text
        result[key] = value
    return result


def document():
    import FreeCAD as App
    return App.ActiveDocument or App.newDocument('IntegraCADAlpha')


def create_record(kind, label, defaults, parent_kinds=None, parent=None):
    from .objects import bind
    from .lifecycle import transaction
    data = edit_json(label, dict(label=label, **defaults))
    if data is None:
        return
    if kind=='CI_Device':
        parent_kinds=['CI_DINRail'] if data.get('mounting')=='DIN' else ['CI_Panel','CI_Backplate']
    if parent is None and parent_kinds:
        parent=choose_record('Mount / parent',parent_kinds)
        if not parent:return
    label = data.pop('label')
    if kind == 'CI_Terminal':
        from .contract import terminal_records
        data=terminal_records({'terminals':[data]})[0]
        existing=[r for r in store().list('CI_Terminal') if parent and r['parent_id']==parent['id'] and r['properties'].get('pin')==data['pin']]
        if existing:raise ValueError('Terminal pin already mapped on this part')
        label=data['pin']
    if data.get('electrical_type') == 'DC': data['phases']=None
    if kind == 'CI_Panel':
        data['width'],data['height']=data['width_mm'],data['height_mm']
    if 'width' in data:
        data['layout_plane']='XZ'
    if 'width' in data and kind not in ('CI_Panel','CI_Backplate'):
        data['layout']={'x':data['position'][0],'y':data['position'][2], 'width':data['width'],'height':data['height'],'clearance':0}
    with transaction(document(),'Create '+label) as project_store:
        record = project_store.create(kind, label, data, parent['id'] if parent else None)
        bind(document(), record)
    return record

def project():
    import FreeCAD as App
    from integracad.project import ProjectStore
    from .lifecycle import attach,transaction
    W, _ = qt()
    path, _ = W.QFileDialog.getSaveFileName(None, 'New project database', '', 'SQLite (*.sqlite)')
    if not path:return
    if Path(path).exists():
        raise ValueError('Use Open project for an existing database; choose a new path')
    from .project_intake_dialog import edit_project, project_defaults
    defaults = project_defaults()
    pref=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    defaults['spare_fraction']=max(.2,pref.GetFloat('Spare',.2))
    defaults['ul508a_enabled']=pref.GetBool('UL508AEnabled',False)
    defaults['standards_editions']={'NFPA79':pref.GetString('NFPA79Edition','2024'),
        'UL508A':pref.GetString('UL508AEdition','3 (revision 2025-06-26)') if defaults['ul508a_enabled'] else None}
    defaults['naming_profile']=pref.GetString('NamingProfile','IEC')
    data=edit_project(defaults)
    if data is None:return
    doc=App.newDocument('IntegraCADAlpha')
    attach(doc,ProjectStore(path))
    from .objects import bind
    with transaction(doc,'Create project') as project_store:
        bind(doc,project_store.create('CI_Project',data.pop('label'),data))

def open_project():
    import FreeCAD as App
    from integracad.project import ProjectStore
    from .objects import bind
    from .lifecycle import attach,transaction
    W,_=qt()
    path,_=W.QFileDialog.getOpenFileName(None,'Open project database','','SQLite (*.sqlite)')
    if not path:return
    doc=App.newDocument('IntegraCADAlpha')
    project_store=ProjectStore(path)
    attach(doc,project_store)
    with transaction(doc,'Open project'):
        pending=list(project_store.list())
        while pending:
            ready=[r for r in pending if not r.get('parent_id') or all(x['id']!=r['parent_id'] for x in pending)]
            if not ready:raise ValueError('Project contains a cyclic hierarchy')
            for record in ready:
                container=bind(doc,record)
                if record['properties'].get('asset_path'):_restore_asset_geometry(doc,store(),record,container)
                pending.remove(record)

def import_cad():
    from integracad.terminals import file_sha256
    W,_=qt()
    path,_=W.QFileDialog.getOpenFileName(None,'Import manufacturer CAD (prefer electro-enhanced)','','CAD (*.step *.stp *.iges *.igs *.FCStd)')
    if not path:return
    data=edit_json('Manufacturer and provenance',dict(label=Path(path).stem,manufacturer='',article_number='',generation='',source_url='',terminal_metadata='unverified'))
    if data is None:return
    managed=store().import_asset(path)
    data['asset_path']=managed
    data['asset_sha256']=file_sha256(store().path.parent/managed)
    _place_asset(data.pop('label'),data,'CI_LibraryPart')

def terminal():
    import FreeCADGui as Gui
    from .objects import find_object,bind
    from .lifecycle import transaction
    from .terminal_placement import apply_mapping,_ancestor_device
    project=store()
    parent=choose_record('Part containing terminal',['CI_Device','CI_LibraryPart','CI_SiemensS71200','CI_TerminalStrip'])
    if not parent:return
    defaults=dict(label=parent['label']+'.Terminal',pin='',position=[0,0,0],direction=[0,0,1],role='',mapping='manual')
    selection=Gui.Selection.getSelectionEx()
    for item in selection:
        owner=_ancestor_device(project,item.Object)
        if owner and owner['id']==parent['id'] and item.PickedPoints:
            obj=find_object(document(),parent['id'])
            if obj is None:raise ValueError('Part has no CAD object in this document')
            local=obj.getGlobalPlacement().inverse().multVec(item.PickedPoints[0])
            defaults['position']=[local.x,local.y,local.z]
            break
    data=edit_json('Terminal · '+parent['label'],defaults)
    if data is None:return
    label=data.pop('label')
    if label==parent['label']+'.Terminal' and data.get('pin'):
        label=parent['label']+'.'+str(data['pin'])
    with transaction(document(),'Create terminal') as project_store:
        record=apply_mapping(project_store,parent['id'],data,label=label)
        bind(document(),record)
    return record


def import_terminal_metadata_file(doc,project_store,parent_id,path,*,allow_hash_mismatch=False):
    """Import validated JSON or Siemens EPLAN XML/EDZ terminal metadata onto a part."""
    from integracad.terminals import load_terminal_metadata_file,validate_terminal_sidecar,file_sha256,terminal_map_digest
    from .contract import terminal_records
    from .objects import bind
    from .lifecycle import transaction
    parent=project_store.get(parent_id)
    raw=load_terminal_metadata_file(path)
    expected_hash=parent['properties'].get('asset_sha256')
    if not expected_hash and parent['properties'].get('asset_path'):
        candidate=project_store.path.parent/parent['properties']['asset_path']
        if candidate.is_file():expected_hash=file_sha256(candidate)
    validated=validate_terminal_sidecar(raw,expected_asset_sha256=expected_hash or None,allow_hash_mismatch=allow_hash_mismatch)
    items=terminal_records(validated,require_direction=True)
    existing={r['properties'].get('pin') for r in project_store.list('CI_Terminal') if r['parent_id']==parent_id}
    if existing.intersection(item['pin'] for item in items):
        raise ValueError('Metadata duplicates existing terminal pins; review mappings before import')
    managed_sidecar=None
    p_obj=Path(path)
    if p_obj.is_file():
        managed_sidecar=project_store.import_asset(p_obj)
    created=[]
    with transaction(doc,'Import terminal metadata') as store_tx:
        for item in items:
            tprops=dict(item)
            tprops.setdefault('mapping','metadata')
            tprops.setdefault('direction_basis','metadata_supplied')
            tprops.setdefault('review_status','needs_review')
            if managed_sidecar:
                tprops['sidecar_asset_path']=managed_sidecar
            else:
                tprops['source_name']=p_obj.name
            record=store_tx.create('CI_Terminal',item['pin'],tprops,parent_id)
            bind(doc,record)
            created.append(record)
        all_terms=[t['properties'] for t in store_tx.list('CI_Terminal') if t.get('parent_id')==parent_id]
        part_updates={'terminal_map_sha256':terminal_map_digest(all_terms),'terminal_metadata':validated.get('source_format','json_sidecar')}
        if managed_sidecar:part_updates['sidecar_asset_path']=managed_sidecar
        if expected_hash and not parent['properties'].get('asset_sha256'):part_updates['asset_sha256']=expected_hash
        store_tx.update(parent_id,part_updates)
    return created


def sync_instance_terminals(doc,project_store,library_part_id):
    """Propagate new or updated prototype terminals to placed instances without breaking wire IDs."""
    from .objects import bind
    from .lifecycle import transaction
    templates=[r for r in project_store.list('CI_Terminal') if r.get('parent_id')==library_part_id]
    instances=[r for r in project_store.list() if r['properties'].get('library_part_id')==library_part_id]
    updated_count=0
    added_count=0
    with transaction(doc,'Sync prototype terminals to instances') as store_tx:
        for inst in instances:
            existing_terms=[t for t in store_tx.list('CI_Terminal') if t.get('parent_id')==inst['id']]
            by_lib={t['properties'].get('library_terminal_id'):t for t in existing_terms if t['properties'].get('library_terminal_id')}
            by_pin={t['properties'].get('pin',t['label']):t for t in existing_terms}
            for tmpl in templates:
                tprops=dict(tmpl['properties'],library_terminal_id=tmpl['id'])
                target=by_lib.get(tmpl['id']) or by_pin.get(tmpl['properties'].get('pin',tmpl['label']))
                if target is not None:
                    updated=store_tx.update(target['id'],tprops)
                    bind(doc,updated)
                    updated_count+=1
                else:
                    daughter=store_tx.create('CI_Terminal',tmpl['label'],tprops,inst['id'])
                    bind(doc,daughter)
                    added_count+=1
    return {'instances':len(instances),'updated':updated_count,'added':added_count}


def terminal_metadata():
    from integracad.terminals import export_terminal_sidecar,generate_pitch_array_terminals
    from .objects import bind
    from .lifecycle import transaction
    from .terminal_placement import apply_mapping
    W,_=qt()
    action,ok=W.QInputDialog.getItem(
        None,'Terminal metadata',
        'Action',
        ['Import metadata (JSON / EPLAN XML / EDZ)','Export part terminals to sidecar JSON','Batch pitch-array manual pins','Sync prototype terminals to placed instances'],
        0,False,
    )
    if not ok:return
    if action=='Export part terminals to sidecar JSON':
        parent=choose_record('Part to export terminals from',['CI_LibraryPart','CI_Device','CI_SiemensS71200','CI_TerminalStrip'])
        if not parent:return
        out,_=W.QFileDialog.getSaveFileName(None,'Export terminal sidecar JSON',parent['label']+'.terminals.json','JSON (*.json)')
        if not out:return
        sidecar=export_terminal_sidecar(store(),parent['id'],out)
        show_result('Terminal sidecar exported',{'path':out,'terminals':len(sidecar['terminals']),'asset_sha256':sidecar['asset_sha256'],'terminal_map_sha256':sidecar['terminal_map_sha256']})
        return
    if action=='Sync prototype terminals to placed instances':
        parent=choose_record('Prototype to sync',['CI_LibraryPart'])
        if not parent:return
        summary=sync_instance_terminals(document(),store(),parent['id'])
        show_result('Prototype terminals synced',summary)
        return
    if action=='Batch pitch-array manual pins':
        parent=choose_record('Part for pitch-array terminals',['CI_LibraryPart','CI_Device','CI_SiemensS71200','CI_TerminalStrip'])
        if not parent:return
        data=edit_json('Batch pitch-array pins (local mm)',dict(
            pin_names='X1:1, X1:2, X1:3, X1:4',
            start_position=[0.0,0.0,0.0],
            end_position=[15.0,0.0,0.0],
            direction=[0.0,0.0,1.0],
            role='',
            terminal_class='',
            common_group='',
            voltage_domain='',
            pinout_source='',
        ))
        if data is None:return
        pins=[p.strip() for p in str(data['pin_names']).split(',') if p.strip()]
        entries=generate_pitch_array_terminals(
            pins,data['start_position'],data['end_position'],data['direction'],
            role=data['role'],terminal_class=data['terminal_class'],
            common_group=data['common_group'],voltage_domain=data['voltage_domain'],
            pinout_source=data['pinout_source'],
        )
        with transaction(document(),'Create pitch-array terminals') as project_store:
            for entry in entries:
                rec=apply_mapping(project_store,parent['id'],entry)
                bind(document(),rec)
        show_result('Pitch-array terminals created',{'part':parent['label'],'count':len(entries)})
        return
    parent=choose_record('Part for electrical metadata',['CI_LibraryPart','CI_Device','CI_SiemensS71200','CI_TerminalStrip'])
    if not parent:return
    path,_=W.QFileDialog.getOpenFileName(None,'Terminal metadata (JSON, Siemens EPLAN XML, or EDZ)','','Terminal metadata (*.json *.xml *.edz)')
    if not path:return
    import_terminal_metadata_file(document(),store(),parent['id'],path)


def actual_io_label(intake):
    """Name a direct I/O record without relying on the retired function page."""
    for item in intake.get('signals', []) if isinstance(intake, dict) else []:
        if isinstance(item, dict) and str(item.get('name', '')).strip():
            return str(item['name']).strip()
    return 'Actual I/O draft'


def actual_io_update(record, intake):
    """Build the shared record update for any Actual I/O edit entry point."""
    return actual_io_label(intake), dict(record['properties'], intake=intake)


def signal():
    """Create a direct Actual I/O intake with explicit channel requirements."""
    from .actual_io_dialog import edit_intake
    from .objects import bind
    from .lifecycle import transaction
    intake = edit_intake()
    if intake is None:
        return
    label = actual_io_label(intake)
    with transaction(document(), 'Create signal requirements') as project_store:
        record = project_store.create('CI_Signal', label, {'intake': intake})
        bind(document(), record)
    return record

def circuit():
    from .contract import form_defaults
    W,_=qt()
    action,ok=W.QInputDialog.getItem(None,'Circuit resolution','Action',['Define circuit','Run engineering calculations'],0,False)
    if not ok:return
    if action=='Run engineering calculations':return calculations()
    defaults=form_defaults('CI_Circuit')
    create_record('CI_Circuit','Circuit',defaults)


def managed_loads():
    """Create a Stage 3 load record for later hardware and power review."""
    from .managed_load_dialog import edit_managed_load
    from .objects import bind
    from .lifecycle import transaction
    data = edit_managed_load()
    if data is None:
        return
    data.update(current_a=data.pop('fla'), source=(data['datasheet_file'] if data['data_source'] == 'datasheet' else 'manual load entry'),
                electrical_type='AC', quantity=1, review_status='unreviewed')
    with transaction(document(), 'Create managed load') as project_store:
        record = project_store.create('CI_Circuit', data['tag'], data)
        bind(document(), record)
    return record


def power_analysis():
    """Show and persist recorded-FLA versus infeed-breaker planning review."""
    from integracad.engineering import infeed_power_review
    from integracad.calculations import record_calculation
    from .contract import snapshot_records
    from .lifecycle import transaction
    projects = store().list('CI_Project')
    if not projects:
        raise ValueError('Create a project intake before power analysis')
    records = snapshot_records(store())
    result = infeed_power_review(records, projects[0]['properties'])
    with transaction(document(), 'Persist power analysis') as project_store:
        saved = record_calculation(project_store, 'infeed_power_review', result, records=records)
    show_result('Power analysis', dict(result, calculation_id=saved['id'], calc_version=saved['properties']['calc_version']))
    return result

def safety():
    from .contract import form_defaults
    create_record('CI_SafetyCircuit','Safety function',form_defaults('CI_SafetyCircuit'))

def wiring():
    from .contract import create_wire
    from .objects import bind
    from .lifecycle import transaction
    W,_=qt()
    action,ok=W.QInputDialog.getItem(None,'Wiring','Action',['Connect terminal endpoints','Route physical wire with Cables','Open Cables Workbench'],0,False)
    if not ok:return
    if action=='Open Cables Workbench':return activate_addon('cable')
    if action=='Route physical wire with Cables':
        from .integrations import route_wire
        wire=choose_record('Wire to route',['CI_Wire','CI_Cable'])
        if not wire:return
        data=edit_json('Route waypoints (world mm)',{'waypoints_mm':wire['properties'].get('route_points_mm',[])[1:-1]})
        if data is not None:route_wire(document(),store(),wire['id'],data['waypoints_mm'])
        return
    source=choose_record('Source terminal',['CI_Terminal'])
    target=choose_record('Destination terminal',['CI_Terminal'])
    if not source or not target:return
    props=edit_json('Wire properties',dict(label='Wire',circuit_id='',connection_type='signal',length_m=None,
        wire_rule={'profile':'','source':'','color':'','size':None,'size_unit':'AWG'},review_status='unreviewed'))
    if props is None:return
    with transaction(document(),'Connect terminals') as project_store:
        wire=create_wire(project_store,source['id'],target['id'],props)
        bind(document(),wire)


def review_wire_schedule():
    """Show and persist the current source-governed wire schedule before BOM compilation."""
    from integracad.engineering import wire_schedule_review
    from integracad.calculations import record_calculation
    from .contract import snapshot_records
    from .lifecycle import transaction
    records = snapshot_records(store())
    result = wire_schedule_review(records)
    with transaction(document(), 'Persist wire schedule review') as project_store:
        saved = record_calculation(project_store, 'wire_schedule_review', result, records=records)
    show_result('Wire schedule review', dict(result, calculation_id=saved['id'], calc_version=saved['properties']['calc_version']))
    return result

def _library_match(records,article_number,manufacturer=''):
    """Require one unambiguous article/vendor match before borrowing geometry."""
    def vendor(value):
        key=''.join(c for c in str(value).casefold() if c.isalnum())
        return 'siemens' if key in ('siemens','siemensag') else key
    matches=[r for r in records if r['kind']=='CI_LibraryPart' and r['properties'].get('article_number')==article_number]
    if manufacturer:
        matches=[r for r in matches if vendor(r['properties'].get('manufacturer',''))==vendor(manufacturer)]
    return matches[0] if len(matches)==1 else None


def hardware():
    from .hardware_browser import HardwareBrowser
    browser=HardwareBrowser(store())
    if not browser.exec_():return
    if browser.action=='configure':return configure_hardware_from_io(browser.catalog)
    if browser.action=='place':return place_catalog_item(browser.selected,browser.source.text())


def _catalog_kind(product):
    """A CPU category alone conveys neither manufacturer nor hardware family."""
    roles=product.get('roles',[])
    role=product.get('kind') or (roles[0] if isinstance(roles,list) and roles else 'device')
    if role=='cpu':
        normalize=lambda value:''.join(c for c in str(value).casefold() if c.isalnum())
        vendor=normalize(product.get('manufacturer',''))
        families={normalize(product.get(key,'')) for key in ('family','generation','hardware_family')}
        known={'s71200','s71200g2','simatics71200','simatics71200g2'}
        return 'CI_SiemensS71200' if vendor in ('siemens','siemensag') and families.intersection(known) else 'CI_Device'
    return {'enclosure':'CI_Panel','backplate':'CI_Backplate','din_rail':'CI_DINRail','wire_duct':'CI_WireDuct','terminal_strip':'CI_TerminalStrip'}.get(role,'CI_Device')


def place_catalog_item(product,catalog_file=''):
    """Place an explicitly selected item; preserve source and actual model facts."""
    from .objects import bind
    from .lifecycle import transaction
    article=product.get('article_number',product.get('id',''))
    if not article:raise ValueError('The selected catalog item has no article identity')
    properties=dict(product.get('properties',{}))
    for key,value in product.items():
        if key!='properties':properties[key]=value
    mounting=properties.get('mounting','')
    data=edit_json('Place hardware item',dict(label=product.get('label',product.get('name',article)),mounting=mounting,position=[0,0,0]))
    if data is None:return
    if data['mounting'] not in ('DIN','Backplate','Door'):raise ValueError('Choose an actual supported mounting method')
    if mounting in ('DIN','Backplate','Door') and data['mounting']!=mounting:
        raise ValueError('Catalog specifies '+mounting+' mounting; a different mounting requires sourced adapter data')
    roles=product.get('roles',[])
    role=product.get('kind') or (roles[0] if isinstance(roles,list) and roles else 'device')
    kind=_catalog_kind(properties)
    parent=None if kind=='CI_Panel' else choose_record('Mount hardware item',['CI_DINRail'] if data['mounting']=='DIN' else ['CI_Panel','CI_Backplate'])
    if kind!='CI_Panel' and not parent:return
    properties.update(article_number=article,position=data['position'],mounting=data['mounting'],device_role=role,layout_plane='XZ',review_status='needs_review',catalog_file=catalog_file,catalog_item=product)
    asset=_library_match(store().list('CI_LibraryPart'),article,product.get('manufacturer',''))
    if asset:
        properties.update(asset_path=asset['properties']['asset_path'],library_part_id=asset['id'])
        return _place_asset(data['label'],properties,kind,parent)
    # Only source-provided dimensions can form a labeled envelope. No terminal
    # positions, manufacturer shapes or mounting dimensions are synthesized.
    with transaction(document(),'Place catalog hardware') as project_store:
        record=project_store.create(kind,data['label'],properties,parent['id'] if parent else None)
        bind(document(),record)
    return record


def place_terminal():
    from .terminal_placement import place_terminal as run
    return run()


def configure_hardware_from_io(catalog=None):
    import FreeCAD as App
    from integracad.configurator import run_s7_1200_configurator
    from integracad.engineering import BLOCKED
    from .lifecycle import transaction
    from .objects import bind
    W,_=qt()
    if catalog is None:
        path,_=W.QFileDialog.getOpenFileName(None,'Verified catalog JSON','','JSON (*.json)')
        if not path:return
        catalog=json.loads(Path(path).read_text())
    prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    spare=prefs.GetFloat('Spare',0.2)
    records=store().list()
    projects=[r for r in records if r['kind']=='CI_Project']
    if projects:spare=projects[0]['properties'].get('spare_fraction',spare)
    result=run_s7_1200_configurator(records,catalog,spare=spare)
    if projects:
        from integracad.infeed_proposal import design_constraints
        result['project_design_constraints']=design_constraints(projects[0]['properties'])
    show_result('Hardware proposal',result)
    station=result['plc_station']
    selected=station.get('selected')
    if not selected:return
    action,ok=W.QInputDialog.getItem(None,'Hardware proposal','Next action',['Keep proposal only','Place selected hardware candidate'],0,False)
    if not ok or action!='Place selected hardware candidate':return
    if result['status']==BLOCKED:
        W.QMessageBox.warning(None,'Configuration does not meet specifications',
            'This configuration does not meet the specifications. '
            'You may place the selected hardware, but unresolved findings still require review.\n\n'
            +'\n'.join(str(issue) for issue in result['issues']))
    rail=choose_record('DIN rail for the PLC and modules',['CI_DINRail'])
    if not rail:return
    products=catalog.get('products',[]) if isinstance(catalog,dict) else catalog
    by_id={str(p.get('id',p.get('article_number',''))):p for p in products}
    articles=[selected['cpu']]+selected['modules']
    library=[r for r in records if r['kind']=='CI_LibraryPart']
    station_id=None
    with transaction(document(),'Place hardware proposal') as project_store:
        for index,article in enumerate(articles):
            product=by_id[article]
            kind='CI_SiemensS71200' if index==0 else 'CI_Device'
            props=dict(product,mounting='DIN',article_number=article,source=product['source'],review_status='needs_review',station_id=station_id,device_role='cpu' if index==0 else 'signal_module',selection_basis=station['selection_basis'])
            label=product.get('label',article)
            asset=_library_match(library,article,product.get('manufacturer',''))
            if asset:
                props.update(asset['properties'])
                props.update(mounting='DIN',article_number=article,library_part_id=asset['id'],review_status='needs_review',station_id=station_id)
                record=_place_asset(label,props,kind,rail)
            else:
                record=project_store.create(kind,label,props,rail['id'])
                bind(document(),record)
            if index==0:station_id=record['id']
    show_result('Placed hardware candidate',{'articles':articles,'rail':rail['label'],'review_status':'needs_review','geometry':'Imported exact library assets where present; missing assets remain geometry-free records'})


def panel_layout_options():
    """Plain-language layout actions, mapped to their persisted record kinds."""
    return (
        ('Create enclosure / panel', 'CI_Panel'),
        ('Create backplate', 'CI_Backplate'),
        ('Place DIN rail', 'CI_DINRail'),
        ('Place wire duct', 'CI_WireDuct'),
        ('Place terminal strip', 'CI_TerminalStrip'),
        ('Place PLC station', 'CI_SiemensS71200'),
        ('Place device', 'CI_Device'),
    )


def panel():
    from .contract import form_defaults
    W,_=qt()
    options = panel_layout_options()
    labels = [f'{label} ({kind})' for label, kind in options]
    selected,ok=W.QInputDialog.getItem(None,'Panel layout','Action',labels,0,False)
    if not ok:return
    kind=dict(zip(labels, (kind for _, kind in options)))[str(selected)]
    defaults=form_defaults(kind)
    if kind=='CI_Panel':
        defaults.pop('width',None);defaults.pop('height',None)
        parents=None
    elif kind=='CI_Backplate':parents=['CI_Panel']
    elif kind in ('CI_DINRail','CI_WireDuct'):
        parents=['CI_Panel','CI_Backplate']
        defaults.update(width=500,height=35,depth=7.5)
    else:
        parents=['CI_DINRail']
        defaults.update(mounting='DIN')
        if kind=='CI_Device':defaults.update(device_role='field_device')
    create_record(kind,kind.removeprefix('CI_'),defaults,parents)


def draft_drawings():
    """Export available drawing views as drafts before final routing and BOM release."""
    from integracad.exports import draft_drawing_types, export_svg
    from .contract import snapshot_records
    W, _ = qt()
    directory = W.QFileDialog.getExistingDirectory(None, 'Draft drawing output')
    if not directory:
        return
    records = snapshot_records(store())
    paths = [export_svg(records, Path(directory) / f'{drawing}_draft.svg', drawing)
             for drawing in draft_drawing_types()]
    show_result('Draft drawings', {'paths': [str(path) for path in paths],
                                   'review_state': 'Draft drawings retain unresolved inputs and require review'})
    return paths


def machine_placement():
    """Record machine-drawing placement facts for a later wire schedule."""
    from .machine_placement_dialog import edit_machine_placement
    from integracad.engineering import wire_length_plan
    from .objects import bind
    from .lifecycle import transaction
    data = edit_machine_placement()
    if data is None:
        return
    records = store().list()
    data['wire_length_plan'] = wire_length_plan(
        data,
        field_devices=sum(1 for record in records if record['kind'] == 'CI_Signal'),
        managed_loads=sum(1 for record in records if record['kind'] == 'CI_Circuit'),
    )
    with transaction(document(), 'Record machine placement') as project_store:
        record = project_store.create('CI_MachinePlacement', 'Machine placement', data)
        bind(document(), record)
    return record

def remount():
    from .objects import bind
    from .lifecycle import transaction
    component=choose_record('Component to remount',['CI_Device','CI_TerminalStrip','CI_SiemensS71200'])
    rail=choose_record('Destination DIN rail',['CI_DINRail'])
    if component and rail:
        with transaction(document(),'Remount component') as project_store:
            project_store.reparent(component['id'],rail['id'])
            bind(document(),project_store.get(component['id']))

def documents():
    from integracad.exports import export_package
    from .contract import snapshot_records
    W,_=qt()
    directory=W.QFileDialog.getExistingDirectory(None,'Drawing package output')
    if directory:
        from .preferences import selected_wire_rules,populate_wire_profile
        from .lifecycle import transaction
        from .objects import bind
        rules=selected_wire_rules(store())
        if rules is not None:
            with transaction(document(),'Populate selected wire profile') as project_store:
                for record in populate_wire_profile(project_store,rules):bind(document(),record)
        records=snapshot_records(store())
        result=export_package(records,directory,rules=rules)
        from .drawings import create_drawings
        result['native_drawings']=create_drawings(document(),records,directory)
        show_result('Export results',result)

def show_result(title, data):
    W, _ = qt()
    dialog = W.QDialog()
    dialog.setWindowTitle(title)
    dialog.resize(800,600)
    layout = W.QVBoxLayout(dialog)
    view = W.QPlainTextEdit(json.dumps(data,indent=2,default=str))
    view.setReadOnly(True)
    layout.addWidget(view)
    close = W.QPushButton('Close')
    close.clicked.connect(dialog.accept)
    layout.addWidget(close)
    dialog.exec_()


def signal_manager_rows(records):
    """Flatten guided intake channels for the dock without losing owner IDs."""
    rows = []
    for record in records:
        intake = record.get('properties', {}).get('intake')
        if not isinstance(intake, dict):
            props = record.get('properties', {})
            rows.append((record, [props.get('function', record['label']), '',
                                  record['label'], props.get('plc_label', ''),
                                  props.get('signal_class', props.get('signal_type', '')),
                                  props.get('interface', ''), 'legacy',
                                  props.get('review_status', '')]))
            continue
        function = intake.get('function') or {}
        signals = intake.get('signals') or []
        if not signals:
            rows.append((record, [function.get('name') or record['label'],
                                  (intake.get('device') or {}).get('name', ''),
                                  'No channels entered', '', '', '', '', 'draft']))
        for signal in signals:
            rows.append((record, [function.get('name') or record['label'],
                                  signal.get('device_ref') or (intake.get('device') or {}).get('name', ''),
                                  signal.get('name') or 'Unnamed channel / data item',
                                  signal.get('plc_label', ''), signal.get('signal_class', ''), signal.get('interface', ''),
                                  signal.get('transport', ''), signal.get('review_status', '')]))
    return rows


def manager():
    """Show one visible row per actual I/O or network data item."""
    W, C = qt()
    import FreeCADGui as Gui
    main = Gui.getMainWindow()
    dock = main.findChild(W.QDockWidget, 'IntegraCADIOManager')
    if dock is not None:
        dock._integracad_refresh()
        dock.show()
        dock.raise_()
        return
    dock = W.QDockWidget('IntegraCAD Signal / I/O Manager', main)
    dock.setObjectName('IntegraCADIOManager')
    table = W.QTableWidget()
    rows = []
    table.setColumnCount(8)
    table.setHorizontalHeaderLabels(['Function', 'Device', 'Channel / data item',
                                     'PLC label', 'Class', 'Interface', 'Transport', 'Review'])
    table.setEditTriggers(W.QAbstractItemView.NoEditTriggers)
    table.setSelectionBehavior(W.QAbstractItemView.SelectRows)

    def refresh():
        rows[:] = signal_manager_rows(store().list('CI_Signal'))
        table.setRowCount(len(rows))
        for row, (_, values) in enumerate(rows):
            for col, value in enumerate(values):
                table.setItem(row, col, W.QTableWidgetItem(str(value)))
        table.resizeColumnsToContents()

    def edit_selected(row):
        from .lifecycle import transaction
        from .objects import bind
        record = rows[row][0]
        intake = record['properties'].get('intake')
        if isinstance(intake, dict):
            from .actual_io_dialog import edit_intake
            updated_intake = edit_intake(intake)
            if updated_intake is None:
                return
            label, data = actual_io_update(record, updated_intake)
        else:
            data = edit_json('Edit signal', record['properties'])
            if data is None:
                return
            label = record['label']
        with transaction(document(), 'Edit signal requirements') as project_store:
            if label != record['label']:
                project_store.rename(record['id'], label)
            bind(document(), project_store.update(record['id'], data))
        refresh()

    table.cellDoubleClicked.connect(lambda row, col: edit_selected(row))
    dock.setWidget(table)
    dock._integracad_refresh = refresh
    main.addDockWidget(C.Qt.RightDockWidgetArea, dock)
    refresh()
    dock.show()


def forms():
    from .collaboration import open_collaboration
    open_collaboration()


def library():
    part=choose_record('Place library part',['CI_LibraryPart'])
    if not part:return
    data=dict(part['properties'])
    data['library_part_id']=part['id']
    placement=edit_json('Place '+part['label'],dict(label=part['label']+' instance',mounting=data.get('library_mounting','DIN'),position=[0,0,0]))
    if placement is None:return
    label=placement.pop('label')
    data.update(placement)
    parent=choose_record('Mounting owner',['CI_DINRail'] if data.get('mounting')=='DIN' else ['CI_Panel','CI_Backplate'])
    if not parent:return
    _place_asset(label,data,'CI_Device',parent)

def global_library():
    """Publish or retrieve managed geometry/terminals without sharing live IDs."""
    import FreeCAD as App
    from integracad.library import publish_part,list_parts,import_part
    from .objects import bind
    from .lifecycle import transaction
    W,_=qt()
    prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    directory=W.QFileDialog.getExistingDirectory(None,'Shared parts library',prefs.GetString('GlobalLibraryPath',''))
    if not directory:return
    prefs.SetString('GlobalLibraryPath',directory)
    action,ok=W.QInputDialog.getItem(None,'Shared parts library','Action',['Publish project part','Publish & update shared terminals','Import shared part','Import & update local terminals'],0,False)
    if not ok:return
    if action in ('Publish project part','Publish & update shared terminals'):
        part=choose_record('Part to publish',['CI_LibraryPart'])
        if part:
            shared=publish_part(store(),part['id'],directory,update_terminals=(action=='Publish & update shared terminals'))
            show_result('Part published',{'label':shared['label'],'shared_id':shared['id'],'library':directory,'terminal_map_version':shared['properties'].get('terminal_map_version',1)})
        return
    parts=list_parts(directory)
    if not parts:raise ValueError('The shared library contains no parts')
    labels=[p['label']+' ['+p['id'][:8]+']' for p in parts]
    selected,ok=W.QInputDialog.getItem(None,'Shared part','Part',labels,0,False)
    if not ok:return
    source=parts[labels.index(selected)]
    with transaction(document(),'Import shared library part') as project_store:
        record=import_part(project_store,directory,source['id'],update_terminals=(action=='Import & update local terminals'))
        container=bind(document(),record)
        if not any(getattr(obj,'IntegraAsset','') for obj in container.Group):
            _restore_asset_geometry(document(),project_store,record,container)
        for terminal in project_store.list('CI_Terminal'):
            if terminal['parent_id']==record['id']:bind(document(),terminal)
    show_result('Shared part imported',{'label':record['label'],'project_id':record['id'],'terminal_map_version':record['properties'].get('terminal_map_version',1),'next':'Place this prototype through Parts library'})


def _is_unbounded_construction(obj):
    """Detect unbounded datum/construction Part shapes without touching App::Origin axes/planes."""
    type_id = getattr(obj, 'TypeId', '')
    if type_id in ('App::Origin', 'App::Line', 'App::Plane'):
        return False
    if any(getattr(p, 'TypeId', '') == 'App::Origin' for p in getattr(obj, 'InList', [])):
        return False
    shape = getattr(obj, 'Shape', None)
    if shape is None or shape.isNull():
        return False
    bb = getattr(shape, 'BoundBox', None)
    if bb is None:
        return False
    try:
        return max(bb.XLength, bb.YLength, bb.ZLength) >= 1e6
    except Exception:
        return False


def _has_importable_geometry(objects):
    for obj in objects:
        shape = getattr(obj, 'Shape', None)
        if shape is not None and not shape.isNull() and not _is_unbounded_construction(obj):
            return True
    return False


def _is_iges_header(asset):
    try:
        with asset.open('rb') as stream:
            head = stream.read(4096)
    except OSError:
        return False
    line = head.splitlines()[0] if head else b''
    return len(line) >= 73 and line[72:73] in (b'S', b'G') and b'\0' not in line


def _import_asset_objects(doc,asset):
    """Import geometry while keeping source FCStd identities outside host ownership."""
    suffix=asset.suffix.lower()
    if suffix not in ('.step','.stp','.iges','.igs','.fcstd'):
        raise ValueError('Unsupported CAD asset format: '+suffix)
    before={o.Name for o in doc.Objects}
    if suffix=='.fcstd':
        doc.mergeProject(str(asset))
    elif suffix in ('.iges','.igs'):
        # FreeCAD 1.1.4 / OCCT 7.9 Import.insert silently drops valid IGES solids
        # and segfaults in Import::ReaderIges::read on invalid IGES input.
        if not _is_iges_header(asset):
            raise ValueError('File contents do not identify a valid IGES document')
        import Part
        Part.insert(str(asset),doc.Name)
    else:
        import Import
        Import.insert(str(asset),doc.Name)
    imported=[o for o in doc.Objects if o.Name not in before]
    for obj in list(imported):
        if obj.Name.startswith('IntegraCADProjectState') and hasattr(obj,'DatabasePath') and hasattr(obj,'Snapshot'):
            doc.removeObject(obj.Name);imported.remove(obj);continue
        if _is_unbounded_construction(obj):
            doc.removeObject(obj.Name);imported.remove(obj);continue
        for prop in ('IntegraID','IntegraKind','IntegraProperties'):
            if prop in obj.PropertiesList:obj.removeProperty(prop)
    if imported and not _has_importable_geometry(imported):
        for obj in list(imported):
            if doc.getObject(obj.Name):doc.removeObject(obj.Name)
        return []
    return [obj for obj in imported if not any(parent in imported for parent in obj.InList)]


def _restore_asset_geometry(doc,project_store,record,container):
    """Restore one managed asset into its existing stable native identity."""
    relative=project_store.relative_asset(record['properties']['asset_path'])
    asset=project_store.path.parent/relative
    if not asset.is_file():raise ValueError('Managed library asset missing: '+str(asset))
    # bind may have created a clearly labeled envelope; actual imported geometry
    # replaces it rather than leaving duplicate physical geometry in the part.
    for child in list(container.Group):
        if type(getattr(child,'Proxy',None)).__name__=='EnvelopeProxy':doc.removeObject(child.Name)
    roots=_import_asset_objects(doc,asset)
    if not roots:raise ValueError('Managed CAD asset contains no importable objects')
    for obj in roots:
        container.addObject(obj)
        if 'IntegraAsset' not in obj.PropertiesList:obj.addProperty('App::PropertyString','IntegraAsset','IntegraCAD')
        obj.IntegraAsset=relative
    return container


def _place_asset(label,data,kind,parent=None):
    data=dict(data,layout_plane='XZ')
    from .objects import bind
    from .lifecycle import transaction
    doc=document()
    with transaction(doc,'Place library geometry') as project_store:
        record=project_store.create(kind,label,data,parent['id'] if parent else None)
        container=bind(doc,record)
        _restore_asset_geometry(doc,project_store,record,container)
        if data.get('library_part_id'):
            templates=[r for r in project_store.list('CI_Terminal') if r.get('parent_id')==data['library_part_id']]
            for terminal in templates:
                terminal_data=dict(terminal['properties'],library_terminal_id=terminal['id'])
                daughter=project_store.create('CI_Terminal',terminal['label'],terminal_data,record['id'])
                bind(doc,daughter)
        doc.recompute()
    return record


def edit_record():
    from .objects import bind
    from .lifecycle import transaction
    record=choose_record('Edit project object')
    if not record:return
    if record['kind'] == 'CI_Project':
        from .project_intake_dialog import edit_project
        data = edit_project(dict(label=record['label'], **record['properties']))
        if data is None:
            return
        label = data.pop('label')
        with transaction(document(), 'Edit project intake') as project_store:
            project_store.rename(record['id'], label)
            bind(document(), project_store.update(record['id'], data))
        return
    if record['kind'] == 'CI_Signal' and isinstance(record['properties'].get('intake'), dict):
        from .actual_io_dialog import edit_intake
        intake = edit_intake(record['properties']['intake'])
        if intake is None:
            return
        label, properties = actual_io_update(record, intake)
        with transaction(document(), 'Edit signal requirements') as project_store:
            project_store.rename(record['id'], label)
            bind(document(), project_store.update(record['id'], properties))
        return
    if record['kind'] == 'CI_Terminal' and record.get('parent_id'):
        from .terminal_placement import apply_mapping
        data = edit_json('Edit terminal · ' + record['label'], dict(label=record['label'], **record['properties']))
        if data is None:
            return
        label = data.pop('label')
        with transaction(document(), 'Edit terminal ' + label) as project_store:
            updated = apply_mapping(project_store, record['parent_id'], data, existing_id=record['id'], label=label)
            bind(document(), updated)
        return
    data=edit_json('Edit '+record['label'],dict(label=record['label'],**record['properties']))
    if data is None:return
    label=data.pop('label')
    with transaction(document(),'Edit '+label) as project_store:
        project_store.rename(record['id'],label)
        updated=project_store.update(record['id'],data)
        bind(document(),updated)


def calculations():
    from integracad import engineering as E
    from integracad.calculations import record_calculation,evaluate_staleness
    from .contract import snapshot_records
    from .lifecycle import transaction
    W,_=qt()
    action,ok=W.QInputDialog.getItem(
        None,'Engineering calculations','Calculation',
        ['Load totals','Operating cases','Branch selection','Conductor sizing','SCCR evidence','Thermal budget','Safety summary','Panel fit','Panel system suggestions','Persisted calculation history'],
        0,False,
    )
    if not ok:return
    records=snapshot_records(store())
    if action=='Persisted calculation history':
        calcs=[r for r in store().list('CI_Calculation')]
        summary=[dict(id=r['id'],label=r['label'],calc_type=r['properties'].get('calc_type'),calc_version=r['properties'].get('calc_version'),calc_status=r['properties'].get('calc_status'),review_disposition=r['properties'].get('review_disposition'),reviewer=r['properties'].get('reviewer',''),**evaluate_staleness(r,records,all_calc_records=calcs)) for r in calcs]
        show_result('Persisted calculations',{'count':len(summary),'calculations':summary})
        return
    calc_map={
        'Load totals':'load_totals',
        'Operating cases':'operating_cases',
        'Branch selection':'branch_proposals',
        'Conductor sizing':'conductor_sizing',
        'SCCR evidence':'sccr_report',
        'Thermal budget':'thermal_budget',
        'Safety summary':'safety_summary',
        'Panel fit':'layout_fit',
    }
    rule_snapshot=None
    rule_asset_path=None
    if action=='Load totals':result=E.load_totals(records)
    elif action=='Safety summary':result=E.safety_summary(records)
    elif action=='Panel fit':result=E.layout_fit(records)
    else:
        path,_=W.QFileDialog.getOpenFileName(None,'Source-backed rule / calculation JSON','','JSON (*.json)')
        if not path:return
        config=json.loads(Path(path).read_text())
        rule_snapshot=config
        rule_asset_path=store().import_asset(path)
        if action=='Panel system suggestions':
            return panel_system_suggestions(records,config,rule_asset_path=rule_asset_path)
        if action=='Operating cases':result=E.operating_cases(records,config.get('cases',[]))
        elif action=='Branch selection':result=E.branch_proposals(records,config.get('catalog',{}),config.get('rules',{}))
        elif action=='Conductor sizing':result=E.conductor_sizing(records,config)
        elif action=='SCCR evidence':result=E.sccr_report(records,config)
        else:result=E.thermal_budget(records,config)
    with transaction(document(),'Persist '+str(action)) as project_store:
        saved=record_calculation(
            project_store,calc_map[action],result,
            records=records,rule_snapshot=rule_snapshot,rule_asset_path=rule_asset_path,
        )
    show_result(str(action),dict(result,calculation_id=saved['id'],calc_version=saved['properties']['calc_version'],persisted=True))


def panel_system_suggestions(records,config,*,rule_asset_path=None):
    """Explain catalog-constrained proposals and optionally place one chosen item.

    The JSON input is {catalog: {products: [...]}, requirements: {items: [...]}}.
    Every product and requirement carries its source. Property constraints and
    candidate compatibility are evaluated by the pure panel configurator.
    No vendor product, mounting method, or geometry is supplied by this dialog.
    """
    from integracad.panel_configurator import recommend_system
    from integracad.calculations import record_calculation
    from .objects import bind
    from .lifecycle import transaction
    W,_=qt()
    result=recommend_system(records,config.get('catalog',{}),config.get('requirements',{}))
    project_record=next((r for r in records if r.get('kind')=='CI_Project'),None)
    if project_record:
        from integracad.infeed_proposal import design_constraints
        result['project_design_constraints']=design_constraints(project_record.get('properties',{}))
    with transaction(document(),'Persist panel system suggestions') as project_store:
        record_calculation(project_store,'panel_system_suggestions',result,records=records,rule_snapshot=config,rule_asset_path=rule_asset_path)
    show_result('Panel system suggestions',result)
    choices=[]
    for proposal in result.get('proposals',[]):
        for candidate in proposal.get('candidates',[]):choices.append((proposal,candidate))
    if not choices:return
    action,ok=W.QInputDialog.getItem(None,'Panel system suggestions','Next action',['Keep suggestions only','Place a sourced candidate'],0,False)
    if not ok or action!='Place a sourced candidate':return
    labels=[str(index+1)+'. '+str(proposal['role'])+' — '+str(candidate['article_number'])+' (quantity '+str(proposal['quantity'])+')' for index,(proposal,candidate) in enumerate(choices)]
    selected,ok=W.QInputDialog.getItem(None,'Panel candidate','Candidate',labels,0,False)
    if not ok:return
    proposal,candidate=choices[labels.index(selected)]
    if not candidate.get('source'):raise ValueError('The selected candidate lacks a technical source')
    data=edit_json('Place sourced '+str(proposal['role']),dict(label=str(candidate['article_number']),mounting=candidate.get('mounting') or '',quantity=int(proposal['quantity']),position=[0,0,0]))
    if data is None:return
    if data['mounting'] not in ('DIN','Backplate','Door'):raise ValueError('Choose a mounting method supported by the actual part')
    if candidate.get('mounting') in ('DIN','Backplate','Door') and data['mounting']!=candidate['mounting']:
        raise ValueError('Selected candidate is catalogued for '+candidate['mounting']+' mounting; provide a sourced adapter for a different mounting method')
    quantity=data['quantity']
    if isinstance(quantity,bool) or not isinstance(quantity,int) or quantity<=0:raise ValueError('Placement quantity must be a positive whole number')
    kinds={'enclosure':'CI_Panel','backplate':'CI_Backplate','din_rail':'CI_DINRail','wire_duct':'CI_WireDuct','terminal_strip':'CI_TerminalStrip','cpu':'CI_SiemensS71200'}
    kind=kinds.get(proposal['role'],'CI_Device')
    if kind=='CI_Panel':parent=None
    else:
        allowed=['CI_DINRail'] if data['mounting']=='DIN' else ['CI_Panel'] if kind=='CI_Backplate' else ['CI_Backplate','CI_Panel']
        parent=choose_record('Mount selected candidate',allowed)
        if not parent:return
    asset=_library_match(store().list('CI_LibraryPart'),candidate['article_number'],candidate.get('manufacturer',''))
    created=[]
    with transaction(document(),'Place sourced panel candidate') as project_store:
        for index in range(quantity):
            properties=dict(candidate.get('properties',{}))
            if asset:properties.update(asset['properties'])
            properties.update(layout_plane='XZ',article_number=candidate['article_number'],manufacturer=candidate.get('manufacturer',''),source=candidate['source'],
                panel_role=proposal['role'],requirement_id=proposal.get('requirement_id',proposal['role']),device_role=proposal['role'],mounting=data['mounting'],quantity=1,
                position=list(data['position']),review_status='needs_review',recommended_quantity=proposal['quantity'],
                requirements_source=proposal.get('requirements_source',proposal.get('source')),proposal_constraints=proposal.get('constraints',{}))
            label=data['label']+(' '+str(index+1) if quantity>1 else '')
            if asset:
                properties['library_part_id']=asset['id']
                record=_place_asset(label,properties,kind,parent)
            else:
                # A missing vendor model stays a geometry-free identity-bearing
                # record. Physical dimensions remain catalog metadata only.
                for name in ('width','height','depth'):properties.pop(name,None)
                record=project_store.create(kind,label,properties,parent['id'] if parent else None)
                bind(document(),record)
            created.append(record['id'])
    show_result('Placed panel candidates',{'created_ids':created,'role':proposal['role'],'review_status':'needs_review','geometry':'Exact matching library models where available; missing models remain geometry-free','unresolved':result.get('unresolved',[])})


def ladder():
    """Author ordered printable rungs with native contact/coil controls."""
    from .lifecycle import transaction
    W,_=qt()
    dialog=W.QDialog();dialog.setWindowTitle('Printable ladder authoring');dialog.resize(780,500)
    layout=W.QVBoxLayout(dialog)
    layout.addWidget(W.QLabel('Each row is one rung. Contact names are comma-separated, in series.'))
    title=W.QLineEdit('Machine ladder');layout.addWidget(title)
    table=W.QTableWidget(0,5)
    table.setHorizontalHeaderLabels(['Contact labels (comma-separated)','Contact type','Coil label','Coil type','Comment'])
    layout.addWidget(table)
    def add():
        row=table.rowCount();table.insertRow(row)
        for col in (0,2,4):table.setItem(row,col,W.QTableWidgetItem(''))
        for col,values in [(1,['NO','NC']),(3,['COIL','SET','RESET'])]:
            combo=W.QComboBox();combo.addItems(values);table.setCellWidget(row,col,combo)
    buttons=W.QHBoxLayout();add_button=W.QPushButton('Add rung');add_button.clicked.connect(add);buttons.addWidget(add_button)
    remove=W.QPushButton('Remove selected rung');remove.clicked.connect(lambda:table.removeRow(table.currentRow()) if table.currentRow()>=0 else None);buttons.addWidget(remove);layout.addLayout(buttons)
    footer=W.QDialogButtonBox(W.QDialogButtonBox.Ok|W.QDialogButtonBox.Cancel);footer.accepted.connect(dialog.accept);footer.rejected.connect(dialog.reject);layout.addWidget(footer);add()
    if not dialog.exec_():return
    rungs=[]
    for row in range(table.rowCount()):
        coil=table.item(row,2).text().strip()
        if not coil:raise ValueError('Each rung requires a coil label')
        rungs.append({'contacts':[{'label':x.strip(),'type':table.cellWidget(row,1).currentText()} for x in table.item(row,0).text().split(',') if x.strip()], 'coil':{'label':coil,'type':table.cellWidget(row,3).currentText()},'comment':table.item(row,4).text()})
    from .objects import bind
    with transaction(document(),'Author ladder') as project_store:
        record=project_store.create('ladder',title.text(),{'rungs':rungs,'review_status':'unreviewed'})
        bind(document(),record)


def trace():
    record = choose_record('Trace signal endpoints')
    if record:
        show_result('Trace from '+record['label'],store().trace(record['id']))


def preferences():
    from .preferences import PreferencesPage
    W,_=qt()
    page=PreferencesPage()
    dialog=W.QDialog();dialog.setWindowTitle('IntegraCAD Alpha preferences')
    layout=W.QVBoxLayout(dialog);layout.addWidget(page.form)
    buttons=W.QDialogButtonBox(W.QDialogButtonBox.Ok|W.QDialogButtonBox.Cancel)
    def save():
        try:page.saveSettings()
        except Exception as exc:
            W.QMessageBox.warning(dialog,'Invalid preferences',str(exc));return
        dialog.accept()
    buttons.accepted.connect(save);buttons.rejected.connect(dialog.reject);layout.addWidget(buttons)
    dialog.exec_()


def fasteners():
    from .integrations import create_fastener
    parent=choose_record('Mounting container',['CI_Panel','CI_Backplate','CI_DINRail','CI_Device','CI_SiemensS71200'])
    if not parent:return
    data=edit_json('Fasteners Workbench hardware',dict(standard='ISO4762',diameter='M4',length='12',position=[0,0,0]))
    if data is not None:
        create_fastener(document(),store(),parent['id'],data['standard'],data['diameter'],data['length'],data['position'])


def bom():
    from .integrations import create_bom
    sheet=create_bom(document(),store())
    show_result('Bill of materials',{'spreadsheet':sheet.Name,'source':'Installed BillOfMaterials Workbench'})


def activate_addon(fragment):
    import FreeCADGui as Gui
    matches = [name for name in Gui.listWorkbenches() if fragment.lower() in name.lower()]
    if not matches:
        raise ValueError('Install a compatible '+fragment+' workbench through Tools → Addon Manager')
    Gui.activateWorkbench(matches[0])

class Command:
    def __init__(self,label,function,identifier=''):
        self.label,self.function,self.identifier = label,function,identifier
    def GetResources(self):
        special={'IA_TerminalMetadata':'terminal_metadata','IA_GlobalLibrary':'global_library','IA_PlaceTerminal':'place_terminal','IA_ManagedLoads':'circuit','IA_PowerAnalysis':'calculations','IA_DrawingGeneration':'documents','IA_MachinePlacement':'panel','IA_WireSchedule':'wiring'}
        name=special.get(self.identifier,self.identifier.removeprefix('IA_').lower())
        icon=Path(__file__).parent/'resources/icons'/(name+'.svg')
        if not icon.is_file():icon=Path(__file__).parent/'resources/icons/integracad.svg'
        return dict(Pixmap=str(icon),MenuText=self.label,ToolTip=self.label)
    def IsActive(self):
        if self.identifier in ('IA_Project','IA_Open','IA_Preferences'):return True
        import FreeCAD as App
        doc=App.ActiveDocument
        return doc is not None and doc.getObject('IntegraCADProjectState') is not None
    def Activated(self):
        try:
            self.function()
        except Exception as exc:
            W,_ = qt()
            W.QMessageBox.warning(None,'IntegraCAD Alpha',str(exc))


def register():
    import FreeCADGui as Gui
    for name,label,handler in STEPS:
        Gui.addCommand('IA_'+name,Command(label,globals()[handler],'IA_'+name))
    handlers = [('Open','Open project',open_project),('Manager','Signal / I/O Manager',manager),('Forms','Forms and approvals',forms),('Library','Parts library',library),('Trace','Trace connections',trace),('Remount','Remount on DIN rail',remount),('TerminalMetadata','Import electrical terminal metadata',terminal_metadata),('PlaceTerminal','Place Terminal',place_terminal),('Fasteners','Mounting hardware',fasteners),('BOM','Bill of materials',bom),('Preferences','Preferences',preferences),('Ladder','Author printable ladder',ladder),('Edit','Edit object',edit_record),('Calculations','Engineering calculations',calculations),('GlobalLibrary','Shared parts library',global_library)]
    for name,label,handler in handlers:
        Gui.addCommand('IA_'+name,Command(label,handler,'IA_'+name))
