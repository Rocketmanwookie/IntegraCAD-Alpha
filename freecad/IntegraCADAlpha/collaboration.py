"""Authenticated service client; credentials/tokens remain in memory only."""
import json
from urllib.request import Request, urlopen
from urllib.parse import urlsplit
from uuid import uuid4


def request(base,path,method='GET',data=None,token=None):
    parsed=urlsplit(base)
    if parsed.scheme!='https' and not (parsed.scheme=='http' and parsed.hostname in ('localhost','127.0.0.1','::1')):
        raise ValueError('Use HTTPS for the hosted service')
    headers={'Accept':'application/json','Content-Type':'application/json'}
    if token: headers['Authorization']='Bearer '+token
    body=json.dumps(data).encode() if data is not None else None
    with urlopen(Request(base.rstrip('/')+'/api/'+path,data=body,headers=headers,method=method),timeout=20) as response:
        return json.load(response)


def open_collaboration():
    import FreeCAD as App
    from .commands import qt,store,show_result,choose_record
    from .objects import bind
    W,_=qt()
    prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
    base=prefs.GetString('ServiceURL','')
    if not base: raise ValueError('Set the hosted service URL in IntegraCAD Preferences')
    username,ok=W.QInputDialog.getText(None,'Collaboration sign in','Username')
    if not ok:return
    password,ok=W.QInputDialog.getText(None,'Collaboration sign in','Password',W.QLineEdit.Password)
    if not ok:return
    session=request(base,'login','POST',{'username':username,'password':password})
    password=''
    token=session['token']
    try:
        action,ok=W.QInputDialog.getItem(None,'Forms and approvals','Action',['Open hosted guided intake','Import approved submissions'],0,False)
        if not ok:return
        if action=='Open hosted guided intake':
            import webbrowser
            webbrowser.open(base)
            return
        if session['user']['role'] not in ('designer','admin'):
            raise ValueError('Designer approval permissions required to commit approved requests')
        project,ok=W.QInputDialog.getText(None,'Project submissions','Project identifier')
        if not ok or not project.strip():return
        items=[i for i in request(base,'submissions',token=token) if i['project']==project and i['status']=='approved']
        imported=[]
        existing={r['properties'].get('submission_id') for r in store().list()}
        for item in items:
            if item['id'] in existing: continue
            fields=item['fields']
            properties=dict(fields.get('properties',{}),submission_id=item['id'],submission_version=item['version'],reviewer=item['reviewer'],review='designer_approved')
            kind=fields.get('kind','CI_FormSubmission')
            allowed={'CI_Signal','CI_Circuit','CI_Device','CI_SafetyCircuit','CI_FormSubmission'}
            if kind not in allowed:raise ValueError('Unsupported approved object kind: '+kind)
            parent=None
            if properties.get('mounting')=='DIN':
                parent=choose_record('DIN rail for '+item['title'],['CI_DINRail'])
                if not parent:continue
            record=store().create(kind,fields.get('label',item['title']),properties,parent['id'] if parent else None)
            bind(App.ActiveDocument or App.newDocument('IntegraCADAlpha'),record)
            imported.append(record['label'])
        show_result('Committed approved submissions',{'imported':imported,'already_imported_skipped':True})
    finally:
        request(base,'logout','POST',{},token)
