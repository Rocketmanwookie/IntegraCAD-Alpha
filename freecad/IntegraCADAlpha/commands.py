"""Workflow commands. Qt and FreeCAD are imported only in the adapter."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STEPS = [
 ('Project','Project Setup & Infeed','project'),
 ('Import','CAD Import & Library','import_cad'),
 ('Terminal','Terminal Definition','terminal'),
 ('Signal','Signal / I/O Definition','signal'),
 ('Circuit','Circuit Resolution','circuit'),
 ('Safety','Safety Circuit Definition','safety'),
 ('Wiring','Field Wiring & Routing','wiring'),
 ('Hardware','S7-1200 Hardware Configuration','hardware'),
 ('Panel','Control Panel Layout','panel'),
 ('Documents','Documentation & Export','documents')]
WORKFLOW = ['IA_' + row[0] for row in STEPS]
SUPPORT = ['IA_Open','IA_Manager','IA_Forms','IA_Library','IA_Trace','IA_Remount','IA_TerminalMetadata','IA_Fasteners','IA_BOM','IA_Preferences','IA_Ladder','IA_Edit','IA_Calculations']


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
    if 'width' in data and kind not in ('CI_Panel','CI_Backplate'):
        data['layout']={'x':data['position'][0],'y':data['position'][1], 'width':data['width'],'height':data['height'],'clearance':0}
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
    defaults = dict(label='Controls project', voltage_v=480, electrical_type='AC',phases=3, frequency_hz=60,
        amps=None, grounding=None, delta_wye=None, distance_m=None, conduit=None,
        electrical_profile='US NFPA79 / UL508A', naming_profile='IEC',
        standards_editions={'NFPA79':'2024','UL508A':None}, ul508a_enabled=False, spare_fraction=0.2, engineering_review='pending')
    data=edit_json('Project and infeed',defaults)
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
                bind(doc,record)
                pending.remove(record)

def import_cad():
    W,_=qt()
    path,_=W.QFileDialog.getOpenFileName(None,'Import manufacturer CAD (prefer electro-enhanced)','','CAD (*.step *.stp *.iges *.igs *.FCStd)')
    if not path:return
    data=edit_json('Manufacturer and provenance',dict(label=Path(path).stem,manufacturer='',article_number='',generation='',source_url='',terminal_metadata='unverified'))
    if data is None:return
    managed=store().import_asset(path)
    data['asset_path']=managed
    _place_asset(data.pop('label'),data,'CI_LibraryPart')

def terminal():
    import FreeCADGui as Gui
    from .objects import find_object
    parent=choose_record('Part containing terminal',['CI_Device','CI_LibraryPart','CI_SiemensS71200','CI_TerminalStrip'])
    if not parent:return
    defaults=dict(pin='',position=[0,0,0],direction=[0,0,1],role='',mapping='manual')
    selection=Gui.Selection.getSelectionEx()
    if selection and selection[0].PickedPoints:
        point=selection[0].PickedPoints[0]
        obj=find_object(document(),parent['id'])
        if obj is None:raise ValueError('Part has no CAD object in this document')
        local=obj.getGlobalPlacement().inverse().multVec(point)
        defaults['position']=[local.x,local.y,local.z]
    record=create_record('CI_Terminal','Terminal',defaults,parent=parent)
    return record

def terminal_metadata():
    from .contract import terminal_records
    from .objects import bind
    from .lifecycle import transaction
    W,_=qt()
    parent=choose_record('Part for electrical metadata',['CI_LibraryPart','CI_Device','CI_SiemensS71200'])
    if not parent:return
    path,_=W.QFileDialog.getOpenFileName(None,'Terminal metadata JSON (mm, part coordinates)','','JSON (*.json)')
    if not path:return
    items=terminal_records(json.loads(Path(path).read_text()))
    existing={r['properties'].get('pin') for r in store().list('CI_Terminal') if r['parent_id']==parent['id']}
    if existing.intersection(item['pin'] for item in items):
        raise ValueError('Metadata duplicates existing terminal pins; review mappings before import')
    with transaction(document(),'Import terminal metadata') as project_store:
        for item in items:
            record=project_store.create('CI_Terminal',item['pin'],dict(item,mapping='metadata',source_path=path),parent['id'])
            bind(document(),record)

def signal():
    from .contract import form_defaults
    create_record('CI_Signal','Signal',form_defaults('CI_Signal'))

def circuit():
    from .contract import form_defaults
    W,_=qt()
    action,ok=W.QInputDialog.getItem(None,'Circuit resolution','Action',['Define circuit','Run engineering calculations'],0,False)
    if not ok:return
    if action=='Run engineering calculations':return calculations()
    defaults=form_defaults('CI_Circuit')
    create_record('CI_Circuit','Circuit',defaults)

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

def hardware():
    import FreeCAD as App
    from integracad.engineering import configure_hardware
    from .lifecycle import transaction
    from .objects import bind
    W,_=qt()
    path,_=W.QFileDialog.getOpenFileName(None,'Verified catalog JSON','','JSON (*.json)')
    if not path:return
    catalog=json.loads(Path(path).read_text())
    prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    spare=prefs.GetFloat('Spare',0.2)
    projects=store().list('CI_Project')
    if projects:spare=projects[0]['properties'].get('spare_fraction',spare)
    result=configure_hardware(store().list(),catalog,spare=spare)
    show_result('Hardware proposal',result)
    selected=result.get('selected')
    if not selected:return
    action,ok=W.QInputDialog.getItem(None,'Hardware proposal','Next action',['Keep proposal only','Place selected hardware candidate'],0,False)
    if not ok or action!='Place selected hardware candidate':return
    rail=choose_record('DIN rail for the PLC and modules',['CI_DINRail'])
    if not rail:return
    products=catalog.get('products',[]) if isinstance(catalog,dict) else catalog
    by_id={str(p.get('id',p.get('article_number',''))):p for p in products}
    articles=[selected['cpu']]+selected['modules']
    library={r['properties'].get('article_number'):r for r in store().list('CI_LibraryPart')}
    station_id=None
    with transaction(document(),'Place hardware proposal') as project_store:
        for index,article in enumerate(articles):
            product=by_id[article]
            kind='CI_SiemensS71200' if index==0 else 'CI_Device'
            props=dict(product,mounting='DIN',article_number=article,source=product['source'],review_status='needs_review',station_id=station_id,device_role='cpu' if index==0 else 'signal_module',selection_basis=result['selection_basis'])
            label=product.get('label',article)
            asset=library.get(article)
            if asset:
                props.update(asset['properties'])
                props.update(mounting='DIN',article_number=article,library_part_id=asset['id'],review_status='needs_review',station_id=station_id)
                record=_place_asset(label,props,kind,rail)
            else:
                record=project_store.create(kind,label,props,rail['id'])
                bind(document(),record)
            if index==0:station_id=record['id']
    show_result('Placed hardware candidate',{'articles':articles,'rail':rail['label'],'review_status':'needs_review','geometry':'Imported exact library assets where present; missing assets remain geometry-free records'})


def panel():
    from .contract import form_defaults
    W,_=qt()
    kind,ok=W.QInputDialog.getItem(None,'Panel layout','Object',['CI_Panel','CI_Backplate','CI_DINRail','CI_WireDuct','CI_TerminalStrip','CI_SiemensS71200','CI_Device'],0,False)
    if not ok:return
    kind=str(kind)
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
        records=snapshot_records(store())
        result=export_package(records,directory)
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


def manager():
    W, C = qt()
    import FreeCADGui as Gui
    dock = W.QDockWidget('IntegraCAD Signal / I/O Manager',Gui.getMainWindow())
    dock.setObjectName('IntegraCADIOManager')
    table = W.QTableWidget()
    records = store().list('CI_Signal')
    table.setColumnCount(4)
    table.setHorizontalHeaderLabels(['Label','PLC label','Type','Function'])
    table.setRowCount(len(records))
    for row,r in enumerate(records):
        for col,value in enumerate([r['label'],r['properties'].get('plc_label',''),r['properties'].get('signal_class',r['properties'].get('signal_type','')),r['properties'].get('function','')]):
            table.setItem(row,col,W.QTableWidgetItem(str(value)))
    table.setEditTriggers(W.QAbstractItemView.NoEditTriggers)
    def edit_selected():
        row=table.currentRow()
        if row<0:return
        from .lifecycle import transaction
        from .objects import bind
        record=records[row]
        data=edit_json('Edit signal',record['properties'])
        if data is not None:
            with transaction(document(),'Edit signal') as project_store:
                bind(document(),project_store.update(record['id'],data))
            dock.close()
            manager()
    table.cellDoubleClicked.connect(lambda row,col:edit_selected())
    dock.setWidget(table)
    Gui.getMainWindow().addDockWidget(C.Qt.RightDockWidgetArea,dock)
    dock.show()


def forms():
    from .collaboration import open_collaboration
    open_collaboration()


def library():
    part=choose_record('Place library part',['CI_LibraryPart'])
    if not part:return
    data=dict(part['properties'])
    data['library_part_id']=part['id']
    placement=edit_json('Place '+part['label'],dict(label=part['label']+' instance',mounting='DIN',position=[0,0,0]))
    if placement is None:return
    label=placement.pop('label')
    data.update(placement)
    parent=choose_record('Mounting rail',['CI_DINRail']) if data.get('mounting')=='DIN' else None
    if data.get('mounting')=='DIN' and not parent:return
    _place_asset(label,data,'CI_Device',parent)

def _place_asset(label,data,kind,parent=None):
    import Import
    from .objects import bind
    from .lifecycle import transaction
    doc=document()
    asset=Path(store().path).parent/data['asset_path']
    if not asset.is_file():raise ValueError('Library asset missing: '+str(asset))
    with transaction(doc,'Place library geometry') as project_store:
        before={o.Name for o in doc.Objects}
        if asset.suffix.lower()=='.fcstd':doc.mergeProject(str(asset))
        else:Import.insert(str(asset),doc.Name)
        imported=[o for o in doc.Objects if o.Name not in before]
        record=project_store.create(kind,label,data,parent['id'] if parent else None)
        container=bind(doc,record)
        for obj in imported:
            if not any(p in imported for p in obj.InList):container.addObject(obj)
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
    data=edit_json('Edit '+record['label'],dict(label=record['label'],**record['properties']))
    if data is None:return
    label=data.pop('label')
    with transaction(document(),'Edit '+label) as project_store:
        project_store.rename(record['id'],label)
        updated=project_store.update(record['id'],data)
        bind(document(),updated)


def calculations():
    from integracad import engineering as E
    from .contract import snapshot_records
    W,_=qt()
    action,ok=W.QInputDialog.getItem(None,'Engineering calculations','Calculation',['Load totals','Operating cases','Branch selection','Conductor sizing','SCCR evidence','Thermal budget','Safety summary','Panel fit'],0,False)
    if not ok:return
    records=snapshot_records(store())
    if action=='Load totals':result=E.load_totals(records)
    elif action=='Safety summary':result=E.safety_summary(records)
    elif action=='Panel fit':result=E.layout_fit(records)
    else:
        path,_=W.QFileDialog.getOpenFileName(None,'Source-backed rule / calculation JSON','','JSON (*.json)')
        if not path:return
        config=json.loads(Path(path).read_text())
        if action=='Operating cases':result=E.operating_cases(records,config.get('cases',[]))
        elif action=='Branch selection':result=E.branch_proposals(records,config.get('catalog',{}),config.get('rules',{}))
        elif action=='Conductor sizing':result=E.conductor_sizing(records,config)
        elif action=='SCCR evidence':result=E.sccr_report(records,config)
        else:result=E.thermal_budget(records,config)
    show_result(str(action),result)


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
    W, _ = qt()
    import FreeCAD as App
    prefs = App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    data = edit_json('IntegraCAD preferences',dict(spare_fraction=prefs.GetFloat('Spare',0.2),electrical_profile='US NFPA79 / UL508A',naming_profile='IEC',nfpa79_edition='2024',ul508a_enabled=prefs.GetBool('UL508AEnabled',False),ul508a_edition='3 (revision 2025-06-26)'))
    if data:
        prefs.SetFloat('Spare',float(data['spare_fraction']))
        prefs.SetBool('UL508AEnabled',data['ul508a_enabled'])
        prefs.SetString('NFPA79Edition',data['nfpa79_edition'])
        prefs.SetString('UL508AEdition',data['ul508a_edition'])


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
    def __init__(self,label,function):
        self.label,self.function = label,function
    def GetResources(self):
        return dict(Pixmap=str(Path(__file__).parent/'resources/icons/integracad.svg'),MenuText=self.label,ToolTip=self.label)
    def IsActive(self):
        return True
    def Activated(self):
        try:
            self.function()
        except Exception as exc:
            W,_ = qt()
            W.QMessageBox.warning(None,'IntegraCAD Alpha',str(exc))


def register():
    import FreeCADGui as Gui
    for name,label,handler in STEPS:
        Gui.addCommand('IA_'+name,Command(label,globals()[handler]))
    handlers = [('Open','Open project',open_project),('Manager','Signal / I/O Manager',manager),('Forms','Forms and approvals',forms),('Library','Parts library',library),('Trace','Trace connections',trace),('Remount','Remount on DIN rail',remount),('TerminalMetadata','Import electrical terminal metadata',terminal_metadata),('Fasteners','Mounting hardware',fasteners),('BOM','Bill of materials',bom),('Preferences','Preferences',preferences),('Ladder','Author printable ladder',ladder),('Edit','Edit object',edit_record),('Calculations','Engineering calculations',calculations)]
    for name,label,handler in handlers:
        Gui.addCommand('IA_'+name,Command(label,handler))
