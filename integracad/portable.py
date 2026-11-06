"""Portable, explicitly reviewed project requests and responses.

Packets may be attached to email by a person. SHA-256 detects accidental
corruption only: it is not a digital signature or proof of the named author's
identity. A response never authorizes its own application to the project.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import tempfile
from uuid import UUID, uuid4, uuid5, NAMESPACE_URL

MAX_BYTES = 1024 * 1024
_KEY = 'portable_exchange_v1'
_COMMON = {'version','type','project_id','request_id','created_at','digest'}
_REQUEST = _COMMON | {'submitter','payload'}
_RESPONSE = _COMMON | {'reviewer','decision','note','payload','request_digest'}


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',',':'), allow_nan=False).encode('utf-8')


def _digest(packet):
    return hashlib.sha256(_canonical({k:v for k,v in packet.items() if k!='digest'})).hexdigest()


def _text(value, name, limit=256):
    if not isinstance(value,str) or not value.strip() or len(value)>limit:
        raise ValueError(name+' must be a bounded nonempty string')


def _uuid(value, name):
    _text(value,name,36)
    try:
        if str(UUID(value)) != value:
            raise ValueError('Noncanonical UUID')
    except (ValueError,AttributeError) as exc:
        raise ValueError(name+' must be a canonical UUID') from exc


def _tree(value, depth=0):
    if depth>32:
        raise ValueError('Packet nesting exceeds 32 levels')
    if isinstance(value,dict):
        if len(value)>4096 or not all(isinstance(k,str) and len(k)<=256 for k in value):
            raise ValueError('Invalid object keys')
        for child in value.values():_tree(child,depth+1)
    elif isinstance(value,list):
        if len(value)>10000:raise ValueError('Packet list too large')
        for child in value:_tree(child,depth+1)
    elif value is not None and not isinstance(value,(str,int,float,bool)):
        raise ValueError('Unsupported JSON value')


def _payload(payload):
    if not isinstance(payload,dict) or set(payload)-{'kind','label','properties','parent_id'} or not {'kind','label','properties'}<=set(payload):
        raise ValueError('Payload requires kind, label, properties and optional parent_id')
    _text(payload['kind'],'kind',128)
    if not payload['kind'].startswith('CI_'):
        raise ValueError('Payload kind must be an IntegraCAD object kind')
    _text(payload['label'],'label')
    if not isinstance(payload['properties'],dict):raise ValueError('Payload properties must be an object')
    if payload.get('parent_id') is not None:_uuid(payload['parent_id'],'parent_id')
    _tree(payload)
    _canonical(payload)


def _validate(packet, expected):
    if not isinstance(packet,dict) or set(packet)!=(_REQUEST if expected=='request' else _RESPONSE):
        raise ValueError('Packet schema fields are invalid')
    if type(packet['version']) is not int or packet['version']!=1 or packet['type']!=expected:
        raise ValueError('Unsupported packet version or type')
    _uuid(packet['project_id'],'project_id');_uuid(packet['request_id'],'request_id')
    _text(packet['created_at'],'created_at',64)
    try:
        parsed=datetime.fromisoformat(packet['created_at'])
        if parsed.tzinfo is None:raise ValueError('Timezone required')
    except ValueError as exc:raise ValueError('Invalid packet timestamp') from exc
    _payload(packet['payload'])
    if expected=='request':
        _text(packet['submitter'],'submitter')
    else:
        _text(packet['reviewer'],'reviewer')
        if packet['decision'] not in ('approved','rejected'):raise ValueError('Invalid review decision')
        if not isinstance(packet['note'],str) or len(packet['note'])>4000:raise ValueError('Review note exceeds 4000 characters')
        if not isinstance(packet['request_digest'],str) or len(packet['request_digest'])!=64:raise ValueError('Invalid request digest')
    _tree(packet)
    try:
        encoded=_canonical(packet)
    except (ValueError,TypeError,OverflowError) as exc:raise ValueError('Invalid JSON values') from exc
    if len(encoded)>MAX_BYTES:raise ValueError('Packet exceeds 1 MiB')
    if not isinstance(packet['digest'],str) or packet['digest']!=_digest(packet):
        raise ValueError('Packet corruption digest does not match; it is not an authentication signature')
    return packet


def _pairs(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError('Duplicate JSON key')
        result[key]=value
    return result


def _constant(value):
    raise ValueError('Non-finite JSON constant '+value)


def _read(path, expected):
    path=Path(path)
    if not path.is_file() or path.is_symlink():raise ValueError('Packet must be a regular file')
    with path.open('rb') as stream:raw=stream.read(MAX_BYTES+1)
    if len(raw)>MAX_BYTES:raise ValueError('Packet exceeds 1 MiB')
    try:
        packet=json.loads(raw,object_pairs_hook=_pairs,parse_constant=_constant)
    except (ValueError,UnicodeError,RecursionError) as exc:raise ValueError('Invalid packet JSON') from exc
    return _validate(packet,expected)


def _write(path, packet):
    _validate(packet,packet['type'])
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    temporary=None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent,prefix='.packet-',delete=False) as stream:
            temporary=Path(stream.name)
            stream.write(_canonical(packet)+b'\n');stream.flush();os.fsync(stream.fileno())
        os.replace(temporary,path)
    finally:
        if temporary is not None:temporary.unlink(missing_ok=True)


def project_id(store):
    """Persistent project identity; copies of a project retain this UUID."""
    value=store.get_metadata('project_uuid')
    if value is None:
        value=str(uuid4());store.set_metadata('project_uuid',value)
    _uuid(value,'project_uuid')
    return value


def _require_project(store,packet):
    if store.get_metadata('project_uuid')!=packet['project_id']:
        raise ValueError('Packet belongs to another project; use the matching project database copy')


def _ledger(store):
    current=store.get_exchange(_KEY)
    if current is None:
        current=store.get_metadata(_KEY,{'requests':{},'responses':{},'accepted':{}})
        store.set_exchange(_KEY,current)
    return current


def save_draft(store,payload,submitter,draft_id=None):
    """Save editable local intake; drafts never grant approval or create parts."""
    _payload(payload);_text(submitter,'submitter')
    with store.transaction():
        ledger=_ledger(store);drafts=ledger.setdefault('drafts',{})
        if draft_id is not None and draft_id not in drafts:
            raise ValueError('Unknown saved draft ID')
        identifier=draft_id or str(uuid4())
        draft={'id':identifier,'payload':json.loads(_canonical(payload)),
               'submitter':submitter,'updated_at':datetime.now(timezone.utc).isoformat()}
        if len(_canonical(draft))>MAX_BYTES:raise ValueError('Draft exceeds 1 MiB')
        drafts[identifier]=draft;store.set_exchange(_KEY,ledger)
    return json.loads(_canonical(draft))


def list_drafts(store):
    """Return copies of saved, unsubmitted forms."""
    return json.loads(_canonical(list(_ledger(store).get('drafts',{}).values())))


def delete_draft(store,id):
    """Delete a local draft; return false if it was already deleted."""
    with store.transaction():
        ledger=_ledger(store);drafts=ledger.setdefault('drafts',{})
        if id not in drafts:return False
        del drafts[id];store.set_exchange(_KEY,ledger)
    return True


def list_requests(store):
    """Public review queue; returns copied values, never journal internals."""
    ledger=_ledger(store);result=[]
    for request_id,entry in ledger['requests'].items():
        submission=store.submission(entry.get('review_submission_id',entry['submission_id']))
        response=ledger['responses'].get(request_id)
        receipt=ledger['accepted'].get(request_id)
        result.append({'request_id':request_id,'payload':response['payload'] if response else entry['packet']['payload'],
            'submitter':entry['packet']['submitter'],'status':receipt['status'] if receipt else submission['status'],
            'direction':entry['direction'],'response_recorded':response is not None,
            'applied':receipt is not None,'reviewer':response['reviewer'] if response else submission.get('reviewer')})
    return json.loads(_canonical(result))


def initialize_blank_project(store,shared_project_id,confirm=False):
    """Explicitly join a shared UUID only before creating records or requests.

    Share this identity through the team's trusted channel or use a project DB
    copy. This does not establish a person's identity or authenticate a packet.
    """
    if confirm is not True:raise ValueError('Explicit project-identity confirmation required')
    _uuid(shared_project_id,'shared_project_id')
    with store.transaction():
        ledger=_ledger(store)
        if store.list() or store.connections() or store.submissions() or any(ledger.values()):
            raise ValueError('Only a blank project can adopt a shared project identity')
        store.set_metadata('project_uuid',shared_project_id)
    return shared_project_id


def _new(packet_type,project,request):
    return {'version':1,'type':packet_type,'project_id':project,'request_id':request,
            'created_at':datetime.now(timezone.utc).isoformat()}


def export_request(store,payload,submitter,path):
    """Create an immutable request and local submission; no network operation."""
    _payload(payload);_text(submitter,'submitter')
    payload=json.loads(_canonical(payload))
    with store.transaction():
        submission=store.submit(payload,submitter)
        packet=dict(_new('request',project_id(store),submission['id']),submitter=submitter,payload=payload)
        packet['digest']=_digest(packet)
        ledger=_ledger(store)
        ledger['requests'][packet['request_id']]={'packet':packet,'submission_id':submission['id'],'direction':'outgoing'}
        store.set_exchange(_KEY,ledger)
        _write(path,packet)
    return packet


def import_request(store,path):
    """Validate and stage a request; never approve or create live domain objects."""
    packet=_read(path,'request');_require_project(store,packet)
    with store.transaction():
        ledger=_ledger(store);existing=ledger['requests'].get(packet['request_id'])
        if existing:
            if existing['packet']['digest']!=packet['digest']:raise ValueError('Request ID was reused with different contents')
            return dict(store.submission(existing['submission_id']),request_id=packet['request_id'])
        submission=store.submit(packet['payload'],packet['submitter'])
        ledger['requests'][packet['request_id']]={'packet':packet,'submission_id':submission['id'],'direction':'incoming'}
        store.set_exchange(_KEY,ledger)
    return dict(submission,request_id=packet['request_id'])


def review_request(store,request_id,reviewer,decision,amended_payload=None,note=''):
    """Record a local review; an amended request has a separately audited submission.

    Original packet bytes and payload stay immutable. When amended, the original
    submission is rejected as superseded and the amended revision is reviewed.
    """
    _text(reviewer,'reviewer')
    if decision not in ('approved','rejected'):raise ValueError('Decision must be approved or rejected')
    if not isinstance(note,str) or len(note)>4000:raise ValueError('Review note exceeds 4000 characters')
    with store.transaction():
        ledger=_ledger(store);entry=ledger['requests'].get(request_id)
        if not entry:raise ValueError('Unknown request ID')
        payload=entry['packet']['payload'] if amended_payload is None else amended_payload
        _payload(payload);payload=json.loads(_canonical(payload))
        previous=ledger['responses'].get(request_id)
        if previous:
            if previous['decision']!=decision or previous['payload']!=payload or previous['reviewer']!=reviewer or previous['note']!=note:
                raise ValueError('Request already reviewed; create a new request revision')
            return previous
        submission_id=entry['submission_id']
        if payload!=entry['packet']['payload']:
            revised=store.submit(payload,entry['packet']['submitter'])
            store.reject(submission_id,reviewer,'Superseded by reviewed amendment '+revised['id'])
            submission_id=revised['id']
            entry['review_submission_id']=submission_id
        method=store.approve if decision=='approved' else store.reject
        method(submission_id,reviewer,note)
        packet=dict(_new('response',entry['packet']['project_id'],request_id),
            request_digest=entry['packet']['digest'],reviewer=reviewer,decision=decision,note=note,payload=payload)
        packet['digest']=_digest(packet);_validate(packet,'response')
        ledger['responses'][request_id]=packet;store.set_exchange(_KEY,ledger)
    return packet


def export_response(store,request_id,path):
    """Export a locally recorded review response for manual transfer."""
    packet=_ledger(store)['responses'].get(request_id)
    if not packet:raise ValueError('Request has not been reviewed locally')
    _write(path,packet)
    return packet


def inspect_response(store,path):
    """Validate project and original-request linkage without changing records."""
    packet=_read(path,'response');_require_project(store,packet)
    entry=_ledger(store)['requests'].get(packet['request_id'])
    if not entry or entry['packet']['digest']!=packet['request_digest']:
        raise ValueError('Response is not linked to a registered original request')
    return packet


def accept_response(store,path,reviewer,confirm=False):
    """Apply a response only after explicit local designer confirmation.

    Reviewer/submitter names are attribution, not authenticated identities. A
    packet digest can be recomputed by anyone and cannot confer approval rights.
    """
    if confirm is not True:raise ValueError('Explicit local designer confirmation is required')
    _text(reviewer,'local reviewer')
    packet=inspect_response(store,path)
    with store.transaction():
        ledger=_ledger(store);request_id=packet['request_id']
        accepted=ledger['accepted'].get(request_id)
        if accepted:
            if accepted['digest']!=packet['digest']:raise ValueError('A different response for this request was already accepted')
            if accepted.get('record_id'):
                try:return store.get(accepted['record_id'])
                except KeyError:
                    return dict(accepted,status='previously_applied_but_removed_or_undone',request_id=request_id)
            return dict(accepted)
        entry=ledger['requests'][request_id]
        original=store.submission(entry.get('review_submission_id',entry['submission_id']))
        local_response=ledger['responses'].get(request_id)
        locally_reviewed=(local_response is not None and local_response['digest']==packet['digest']
                          and original['status']==packet['decision'])
        if original['status']!='submitted' and not locally_reviewed:
            raise ValueError('Original request was withdrawn, superseded or already reviewed locally')
        note=json.dumps({'portable_request':request_id,'source_reviewer':packet['reviewer'],
                         'response_digest':packet['digest'],'reviewed_payload':packet['payload'],'note':packet['note']},allow_nan=False)
        if original['payload']==packet['payload']:
            local=original
        else:
            local=store.submit(packet['payload'],'portable response '+packet['reviewer'])
            if original['status']=='submitted':
                store.reject(original['id'],reviewer,'Superseded by locally reviewed response '+local['id'])
            entry['review_submission_id']=local['id']
        method=store.approve if packet['decision']=='approved' else store.reject
        method(local['id'],reviewer,note)
        if packet['decision']=='approved':
            payload=packet['payload']
            record=store.create(payload['kind'],payload['label'],payload['properties'],payload.get('parent_id'))
            receipt={'digest':packet['digest'],'status':'approved','record_id':record['id'],'local_submission_id':local['id'],'reviewer':reviewer}
        else:
            record=None
            receipt={'digest':packet['digest'],'status':'rejected','request_id':request_id,'local_submission_id':local['id'],'reviewer':reviewer}
        receipt.update(response_packet=json.loads(_canonical(packet)),accepted_at=datetime.now(timezone.utc).isoformat())
        ledger['accepted'][request_id]=receipt;store.set_exchange(_KEY,ledger)
    return record if record else dict(receipt)


_APPROVAL_SCOPE = ('Form content review only; not engineering or safety verification. '
                   'Reviewer names are attribution, not authenticated identities.')


def form_records(store):
    """Read-only, deterministic form/audit projection for project deliverables.

    The submission table and immutable exchange journal remain authoritative.
    These records are report views, not new CAD objects or new approvals. Each
    portable request appears once, retaining original and amended payloads plus
    links to local submission revisions and any explicitly accepted target.
    Local nonportable submissions are also included. No timestamps or reviewer
    authentication are inferred when historical receipts lack that information.
    """
    with store.transaction():
        ledger=store.get_exchange(_KEY)
        if ledger is None:
            ledger=store.get_metadata(_KEY,{'requests':{},'responses':{},'accepted':{}})
        submissions={item['id']:item for item in store.submissions()}
        revisions=store.revisions()
        live={record['id']:record for record in store.list()}
        namespace=store.get_metadata('project_uuid','')
        result=[];represented=set()
        for request_id,entry in sorted(ledger.get('requests',{}).items()):
            packet=entry['packet'];receipt=ledger.get('accepted',{}).get(request_id)
            response=(receipt or {}).get('response_packet') or ledger.get('responses',{}).get(request_id)
            ids={entry['submission_id']}
            if entry.get('review_submission_id'):ids.add(entry['review_submission_id'])
            if receipt and receipt.get('local_submission_id'):ids.add(receipt['local_submission_id'])
            represented.update(ids)
            original=submissions.get(entry['submission_id'],{})
            reviewed=submissions.get((receipt or {}).get('local_submission_id') or entry.get('review_submission_id') or entry['submission_id'],{})
            # Legacy accepted responses recorded source attribution and payload
            # in a local review note but did not retain the response timestamp.
            note={}
            try:
                candidate=json.loads(reviewed.get('note',''))
                if isinstance(candidate,dict) and candidate.get('portable_request')==request_id:note=candidate
            except (ValueError,TypeError):pass
            reviewed_payload=(response or {}).get('payload') or note.get('reviewed_payload') or reviewed.get('payload') or packet['payload']
            target_id=(receipt or {}).get('record_id');target=live.get(target_id)
            if receipt:
                workflow='accepted' if receipt['status']=='approved' else 'rejected'
                if target_id and target is None:workflow='accepted_record_removed_or_undone'
            elif response:workflow='reviewed_'+response['decision']
            else:workflow=reviewed.get('status','submitted')
            live_state='not_applied';extra=[]
            if target_id and target is None:live_state='removed_or_undone'
            elif target is not None:
                expected=reviewed_payload
                matches=(target['kind']==expected.get('kind') and target['label']==expected.get('label')
                         and target.get('parent_id')==expected.get('parent_id')
                         and all(key in target['properties'] and target['properties'][key]==value
                                 for key,value in expected.get('properties',{}).items()))
                live_state='matches_reviewed_fields' if matches else 'changed_since_acceptance'
                extra=sorted(set(target['properties'])-set(expected.get('properties',{})))
            props={
                'project_id':packet.get('project_id',namespace),'request_id':request_id,
                'submission_id':entry['submission_id'],'submission_ids':sorted(ids),
                'transport':'portable_file','direction':entry.get('direction',''),
                'submitted_by':packet.get('submitter',original.get('submitter','')),
                'submitted_at':packet.get('created_at',original.get('created_at','')),
                'request_digest':packet.get('digest',''),'original_payload':packet['payload'],
                'reviewed_payload':reviewed_payload,
                'source_reviewer':(response or {}).get('reviewer',note.get('source_reviewer','')),
                'source_reviewed_at':(response or {}).get('created_at',''),
                'response_digest':(response or {}).get('digest',(receipt or {}).get('digest',note.get('response_digest',''))),
                'local_reviewer':(receipt or {}).get('reviewer',''),
                'local_reviewed_at':reviewed.get('reviewed_at','') or '',
                'accepted_at':(receipt or {}).get('accepted_at',''),
                'workflow_status':workflow,'review_status':workflow,
                'note':(response or {}).get('note',note.get('note',reviewed.get('note',''))),
                'record_id':target_id,'target_record_present':target is not None,
                'live_record_state':live_state,'unreviewed_additional_fields':extra,
                'reviewer_authenticated':False,'approval_scope':_APPROVAL_SCOPE,
                'source':{'document':'Project submission and portable exchange journal','locator':'request '+request_id},
                'audit_events':[event for event in revisions if event.get('object_id') in ids or (target_id and event.get('object_id')==target_id)],
            }
            result.append({'id':str(uuid5(NAMESPACE_URL,'urn:integracad:form-request:'+request_id)),
                           'kind':'CI_FormSubmission','label':reviewed_payload.get('label',packet['payload'].get('label','Form request')),
                           'parent_id':None,'properties':props})
        for identity,submission in sorted(submissions.items()):
            if identity in represented:continue
            payload=submission['payload']
            props={'project_id':namespace,'request_id':'','submission_id':identity,'submission_ids':[identity],
                   'transport':'local','direction':'local','submitted_by':submission['submitter'],
                   'submitted_at':submission['created_at'],'original_payload':payload,'reviewed_payload':payload,
                   'source_reviewer':'','local_reviewer':submission.get('reviewer') or '',
                   'local_reviewed_at':submission.get('reviewed_at') or '',
                   'workflow_status':submission['status'],'review_status':submission['status'],
                   'note':submission.get('note',''),'record_id':None,'target_record_present':False,
                   'live_record_state':'not_applied','reviewer_authenticated':False,'approval_scope':_APPROVAL_SCOPE,
                   'source':{'document':'Project submission journal','locator':'submission '+identity},
                   'audit_events':[event for event in revisions if event.get('object_id')==identity]}
            result.append({'id':str(uuid5(NAMESPACE_URL,'urn:integracad:local-form:'+identity)),
                           'kind':'CI_FormSubmission','label':payload.get('label','Local form submission'),
                           'parent_id':None,'properties':props})
        return json.loads(_canonical(sorted(result,key=lambda record:record['id'])))
