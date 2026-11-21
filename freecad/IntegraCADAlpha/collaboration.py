"""Portable email attachments and explicitly recorded local designer review.

No messages are sent. Packet author/reviewer names are attribution, not proof of
identity; incoming responses require a separate local confirmation.
"""
from email.message import EmailMessage
import json
from pathlib import Path


def email_draft(packet_path, recipient=''):
    packet_path=Path(packet_path)
    packet=json.loads(packet_path.read_text(encoding='utf-8'))
    message=EmailMessage()
    if recipient:message['To']=recipient
    message['Subject']='IntegraCAD Alpha '+packet['type']+' — '+packet['payload']['label']
    message['X-Unsent']='1'
    message.set_content('Please review the attached IntegraCAD Alpha '+packet['type']+' packet.\n\nProject: '+packet['project_id']+'\nRequest: '+packet['request_id']+'\n\nOpen the attachment through IntegraCAD Forms and approvals. Reviewer names are attribution; verify the sender through your normal project process.\n')
    message.add_attachment(packet_path.read_bytes(),maintype='application',subtype='json',filename=packet_path.name)
    target=packet_path.with_suffix('.eml')
    if target.exists():raise ValueError('Email draft already exists; choose a new attachment filename')
    target.write_bytes(message.as_bytes())
    return target


def _name(W,title):
    value,ok=W.QInputDialog.getText(None,title,'Your name / review attribution')
    return value.strip() if ok else ''


def _new_request(W):
    """Three-page guided intake; direct designers keep the normal editor."""
    from .commands import edit_json
    from .contract import form_defaults
    wizard=W.QWizard()
    wizard.setWindowTitle('IntegraCAD guided request')
    wizard.resize(650,480)
    page=W.QWizardPage();page.setTitle('Project request')
    form=W.QFormLayout(page)
    author=W.QLineEdit();label=W.QLineEdit();kind=W.QComboBox()
    types={'Signal / I/O':'CI_Signal','Motor or load circuit':'CI_Circuit','Field device':'CI_Device','Safety function':'CI_SafetyCircuit'}
    kind.addItems(list(types))
    form.addRow('Your name',author);form.addRow('Device / function label',label);form.addRow('Request type',kind)
    page.registerField('author*',author);page.registerField('label*',label)
    wizard.addPage(page)
    page=W.QWizardPage();page.setTitle('Machine and function')
    form=W.QFormLayout(page)
    machine=W.QLineEdit();function=W.QPlainTextEdit();source=W.QPlainTextEdit()
    form.addRow('Machine / location',machine);form.addRow('What should it sense or control?',function);form.addRow('Manufacturer, nameplate and reference facts',source)
    wizard.addPage(page)
    page=W.QWizardPage();page.setTitle('Review handoff')
    layout=W.QVBoxLayout(page)
    layout.addWidget(W.QLabel('Next, complete the type-specific engineering fields.\nThe result is a portable request for designer review.\nSaving a request does not add approved hardware or wiring.'))
    wizard.addPage(page)
    if not wizard.exec_():return None
    object_kind=types[kind.currentText()]
    fields=edit_json('Engineering request fields',form_defaults(object_kind))
    if fields is None:return None
    fields.update(machine_location=machine.text(),function=function.toPlainText(),source_notes=source.toPlainText(),review_status='unreviewed')
    return {'kind':object_kind,'label':label.text().strip(),'properties':fields},author.text().strip()


def open_collaboration():
    from integracad import portable as P
    from .commands import qt,store,document,show_result,edit_json
    from .objects import bind
    from .lifecycle import transaction
    W,_=qt()
    project_store=store()
    actions=['Create email request','Import received request','Review request and export response','Inspect and accept received response','Show project identity','Join shared project identity (empty project only)','Save request draft','Edit saved draft / export request','Export portable project bundle','Import portable project bundle']
    action,ok=W.QInputDialog.getItem(None,'Portable forms and approvals','Action',actions,0,False)
    if not ok:return
    if action==actions[0]:
        entry=_new_request(W)
        if entry is None:return
        payload,author=entry
        path,_=W.QFileDialog.getSaveFileName(None,'Save request attachment','','IntegraCAD request (*.json)')
        if not path:return
        packet=P.export_request(project_store,payload,author,path)
        draft=email_draft(path)
        show_result('Request ready to email',{'request_id':packet['request_id'],'attachment':path,'email_draft':str(draft),'sent':False,'instructions':'Attach JSON or open the EML draft in your email application. Use a copy of the same project database on the reviewing computer.'})
    elif action==actions[1]:
        path,_=W.QFileDialog.getOpenFileName(None,'Received request attachment','','JSON (*.json)')
        if path:show_result('Staged for local review',P.import_request(project_store,path))
    elif action==actions[2]:
        entries=P.list_requests(project_store)
        pending=[r for r in entries if r['status']=='submitted']
        if not pending:raise ValueError('No unreviewed portable requests. Import or create a request first.')
        labels=[r['payload']['label']+' ['+r['request_id'][:8]+']' for r in pending]
        choice,ok=W.QInputDialog.getItem(None,'Review request','Request',labels,0,False)
        if not ok:return
        item=pending[labels.index(choice)]
        reviewer=_name(W,'Local designer review')
        if not reviewer:return
        payload=edit_json('Review request',dict(item['payload']))
        if payload is None:return
        decision,ok=W.QInputDialog.getItem(None,'Review outcome','Decision',['approved','rejected'],0,False)
        if not ok:return
        note,ok=W.QInputDialog.getMultiLineText(None,'Review explanation','Note')
        if not ok:return
        path,_=W.QFileDialog.getSaveFileName(None,'Save response attachment','','IntegraCAD response (*.json)')
        if not path:return
        packet=P.review_request(project_store,item['request_id'],reviewer,str(decision),payload,str(note))
        P.export_response(project_store,item['request_id'],path)
        draft=email_draft(path)
        show_result('Response ready to email',{'decision':packet['decision'],'attachment':path,'email_draft':str(draft),'sent':False})
    elif action==actions[3]:
        path,_=W.QFileDialog.getOpenFileName(None,'Received response attachment','','JSON (*.json)')
        if not path:return
        packet=P.inspect_response(project_store,path)
        show_result('Incoming response — verify sender and contents',packet)
        reviewer=_name(W,'Record local designer acceptance')
        if not reviewer:return
        answer=W.QMessageBox.question(None,'Accept reviewed response?','Record your local acceptance of this response?\nApproved content will be added to the project.\nA packet digest does not authenticate its sender.',W.QMessageBox.Yes|W.QMessageBox.No,W.QMessageBox.No)
        if answer!=W.QMessageBox.Yes:return
        with transaction(document(),'Accept portable response'):
            result=P.accept_response(project_store,path,reviewer,confirm=True)
            if result.get('kind'):bind(document(),result)
        show_result('Response accepted',result)
    elif action==actions[8]:
        from integracad.bundle import export_bundle
        path,_=W.QFileDialog.getSaveFileName(None,'Export portable project bundle','','ZIP (*.zip)')
        if not path:return
        doc=document()
        files=[]
        if doc.FileName:
            source=Path(doc.FileName).resolve()
            try:source.relative_to(project_store.path.parent)
            except ValueError:pass
            else:
                doc.save()
                files.append(source)
        exported=export_bundle(project_store,path,files)
        show_result('Portable project bundle ready',{'path':str(exported),'includes':'Database, review history and referenced managed CAD assets','saved_native_document_included':bool(files),'sent':False})
    elif action==actions[9]:
        from integracad.bundle import import_bundle
        path,_=W.QFileDialog.getOpenFileName(None,'Portable project bundle','','ZIP (*.zip)')
        if not path:return
        parent=W.QFileDialog.getExistingDirectory(None,'Parent folder for restored project')
        if not parent:return
        name,ok=W.QInputDialog.getText(None,'New project folder','Folder name (must not exist)')
        if not ok:return
        if not name or Path(name).name!=name or name in ('.','..'):raise ValueError('Use one new folder name')
        restored=import_bundle(path,Path(parent)/name)
        show_result('Project restored',{'database':str(restored),'next_step':'Use Open project to open this restored database or its saved FCStd.'})
    elif action==actions[6]:
        entry=_new_request(W)
        if entry is not None:
            payload,author=entry
            show_result('Draft saved',P.save_draft(project_store,payload,author))
    elif action==actions[7]:
        drafts=P.list_drafts(project_store)
        if not drafts:raise ValueError('No saved drafts')
        labels=[d['payload']['label']+' ['+d['id'][:8]+']' for d in drafts]
        choice,ok=W.QInputDialog.getItem(None,'Saved request drafts','Draft',labels,0,False)
        if not ok:return
        draft=drafts[labels.index(choice)]
        payload=dict(draft['payload'])
        fields=edit_json('Edit draft engineering fields',payload['properties'])
        if fields is None:return
        payload['properties']=fields
        outcome,ok=W.QInputDialog.getItem(None,'Save or export','Action',['Save draft','Export email request'],0,False)
        if not ok:return
        P.save_draft(project_store,payload,draft['submitter'],draft['id'])
        if outcome=='Export email request':
            path,_=W.QFileDialog.getSaveFileName(None,'Save request attachment','','IntegraCAD request (*.json)')
            if not path:return
            packet=P.export_request(project_store,payload,draft['submitter'],path)
            email=email_draft(path)
            P.delete_draft(project_store,draft['id'])
            show_result('Request ready to email',{'request_id':packet['request_id'],'attachment':path,'email_draft':str(email),'sent':False})
    elif action==actions[5]:
        identifier,ok=W.QInputDialog.getText(None,'Join shared project','Project UUID supplied by project owner')
        if not ok:return
        answer=W.QMessageBox.question(None,'Set shared project identity?','Only an empty project can join. Continue?',W.QMessageBox.Yes|W.QMessageBox.No,W.QMessageBox.No)
        if answer!=W.QMessageBox.Yes:return
        with transaction(document(),'Join shared project identity'):
            joined=P.initialize_blank_project(project_store,identifier.strip(),confirm=True)
        show_result('Project identity',{'project_id':joined})
    else:
        show_result('Portable project identity',{'project_id':P.project_id(project_store),'database':str(project_store.path),'sharing':'Give collaborators a copy of this project folder/database so request and response identities match. Packets are manually exchanged; this application sends no email.'})
