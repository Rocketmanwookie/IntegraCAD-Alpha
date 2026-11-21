import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from integracad.project import ProjectStore
from integracad.portable import project_id, export_request, import_request, review_request, export_response, inspect_response, accept_response, list_requests, initialize_blank_project, save_draft, list_drafts, delete_draft, form_records

class PortableTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)
        self.sales=ProjectStore(self.base/'sales.sqlite');self.designer=ProjectStore(self.base/'designer.sqlite')
        self.designer.set_metadata('project_uuid',project_id(self.sales))
        self.request=self.base/'request.json';self.response=self.base/'response.json'
        self.payload={'kind':'CI_Signal','label':'Sensor','properties':{'signal_type':'DI'}}
    def tearDown(self):
        self.sales.close();self.designer.close();self.temp.cleanup()
    def exchange(self,decision='approved',amended=None):
        packet=export_request(self.sales,self.payload,'sales',self.request)
        import_request(self.designer,self.request)
        review_request(self.designer,packet['request_id'],'designer',decision,amended_payload=amended)
        export_response(self.designer,packet['request_id'],self.response)
        return packet
    def test_approved_response_requires_explicit_local_confirmation(self):
        self.exchange()
        self.assertEqual(inspect_response(self.sales,self.response)['decision'],'approved')
        with self.assertRaises(ValueError):accept_response(self.sales,self.response,'local designer')
        self.assertEqual(self.sales.list(),[])
        result=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(result['label'],'Sensor')
        self.assertEqual(accept_response(self.sales,self.response,'local designer',confirm=True),result)
        self.assertEqual(len(self.sales.list()),1)
    def test_amendment_is_explicit_and_original_request_stays_immutable(self):
        amended=copy.deepcopy(self.payload);amended['label']='Reviewed sensor'
        self.exchange(amended=amended)
        self.assertEqual(json.loads(self.request.read_text())['payload']['label'],'Sensor')
        result=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(result['label'],'Reviewed sensor')
        statuses=[r['status'] for r in self.designer.submissions()]
        self.assertEqual(statuses,['rejected','approved'])
    def test_rejected_response_never_creates_domain_record(self):
        self.exchange('rejected')
        receipt=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(receipt['status'],'rejected')
        self.assertEqual(self.sales.list(),[])
    def test_duplicate_request_import_is_idempotent(self):
        export_request(self.sales,self.payload,'sales',self.request)
        first=import_request(self.designer,self.request)
        self.assertEqual(import_request(self.designer,self.request),first)
        self.assertEqual(len(self.designer.submissions()),1)
    def test_corrupt_wrong_project_and_unregistered_responses_are_rejected(self):
        self.exchange()
        wrong=ProjectStore(self.base/'wrong.sqlite')
        try:
            with self.assertRaises(ValueError):import_request(wrong,self.request)
            with self.assertRaises(ValueError):inspect_response(wrong,self.response)
        finally:wrong.close()
        data=json.loads(self.response.read_text());data['payload']['label']='altered';self.response.write_text(json.dumps(data))
        with self.assertRaises(ValueError):inspect_response(self.sales,self.response)
    def test_self_authorizing_fields_invalid_schema_nonfinite_and_oversize(self):
        packet=export_request(self.sales,self.payload,'sales',self.request)
        for body in [b'{"version":NaN}',b'{"version":1,"version":1}',b'x'*(1024*1024+1)]:
            self.request.write_bytes(body)
            with self.assertRaises(ValueError):import_request(self.designer,self.request)
        packet['confirm']=True;self.request.write_text(json.dumps(packet))
        with self.assertRaises(ValueError):import_request(self.designer,self.request)
    def test_recomputed_corruption_digest_does_not_bypass_local_confirmation(self):
        self.exchange()
        data=json.loads(self.response.read_text());data['payload']['label']='Untrusted amended value'
        content={k:v for k,v in data.items() if k!='digest'}
        data['digest']=hashlib.sha256(json.dumps(content,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
        self.response.write_text(json.dumps(data))
        with self.assertRaises(ValueError):accept_response(self.sales,self.response,'local reviewer')
        self.assertEqual(self.sales.list(),[])
    def test_invalid_mounting_rolls_back_explicit_acceptance(self):
        invalid={'kind':'CI_Device','label':'PLC','properties':{'mounting':'DIN'}}
        self.exchange(amended=invalid)
        with self.assertRaises(ValueError):accept_response(self.sales,self.response,'local reviewer',confirm=True)
        self.assertEqual(self.sales.list(),[])
    def test_conflicting_request_id_and_review_outcome_are_rejected(self):
        packet=export_request(self.sales,self.payload,'sales',self.request)
        import_request(self.designer,self.request)
        packet['payload']['label']='Different request';packet['digest']=self.digest(packet)
        self.request.write_text(json.dumps(packet))
        with self.assertRaises(ValueError):import_request(self.designer,self.request)
        review_request(self.designer,packet['request_id'],'designer','approved')
        with self.assertRaises(ValueError):review_request(self.designer,packet['request_id'],'designer','rejected')
    def test_unknown_response_rejected_even_in_matching_project(self):
        self.exchange()
        unregistered=ProjectStore(self.base/'unregistered.sqlite')
        unregistered.set_metadata('project_uuid',project_id(self.sales))
        try:
            with self.assertRaises(ValueError):inspect_response(unregistered,self.response)
        finally:unregistered.close()
    def test_exchange_journal_survives_cad_snapshot_undo_without_reapplying(self):
        before_source=self.sales.snapshot();before_designer=self.designer.snapshot()
        packet=self.exchange()
        staged=import_request(self.designer,self.request)
        applied=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.sales.replace_snapshot(before_source)
        self.designer.replace_snapshot(before_designer)
        self.assertEqual(import_request(self.designer,self.request)['id'],staged['id'])
        self.assertEqual(len(self.designer.submissions()),1)
        receipt=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(receipt['status'],'previously_applied_but_removed_or_undone')
        self.assertEqual(receipt['record_id'],applied['id'])
        self.assertEqual(self.sales.list(),[])
        self.assertEqual(inspect_response(self.sales,self.response)['request_id'],packet['request_id'])

    def test_withdrawn_source_request_cannot_accept_delayed_approval(self):
        packet=self.exchange()
        self.sales.reject(packet['request_id'],'local designer','Withdrawn before approval arrived')
        with self.assertRaises(ValueError):accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(self.sales.list(),[])

    def test_applied_response_resolves_original_local_submission(self):
        packet=self.exchange()
        accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(self.sales.submission(packet['request_id'])['status'],'approved')
        self.assertEqual(list_requests(self.sales)[0]['request_id'],packet['request_id'])
        self.assertTrue(list_requests(self.sales)[0]['applied'])
        self.assertEqual(list_requests(self.designer)[0]['status'],'approved')

    def test_locally_reviewed_request_can_apply_with_explicit_local_confirmation(self):
        packet=export_request(self.sales,self.payload,'sales',self.request)
        review_request(self.sales,packet['request_id'],'designer','approved')
        export_response(self.sales,packet['request_id'],self.response)
        record=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.assertEqual(record['label'],'Sensor')

    def test_project_bootstrap_is_explicit_and_empty_only(self):
        blank=ProjectStore(self.base/'blank.sqlite')
        try:
            with self.assertRaises(ValueError):initialize_blank_project(blank,project_id(self.sales))
            initialize_blank_project(blank,project_id(self.sales),confirm=True)
            self.assertEqual(project_id(blank),project_id(self.sales))
            blank.create('CI_Device','Existing',{})
            with self.assertRaises(ValueError):initialize_blank_project(blank,project_id(self.designer),confirm=True)
        finally:blank.close()

    def test_saved_draft_reopens_edits_and_does_not_authorize_or_create_records(self):
        draft=save_draft(self.sales,self.payload,'sales')
        self.assertEqual(self.sales.list(),[]);self.assertEqual(self.sales.submissions(),[])
        other=ProjectStore(self.sales.path)
        try:
            self.assertEqual(list_drafts(other)[0]['id'],draft['id'])
            amended=copy.deepcopy(self.payload);amended['label']='Edited draft'
            edited=save_draft(other,amended,'sales',draft_id=draft['id'])
            self.assertEqual(edited['id'],draft['id'])
            self.assertEqual(list_drafts(self.sales)[0]['payload']['label'],'Edited draft')
            self.assertEqual(self.sales.list(),[])
            self.assertTrue(delete_draft(other,draft['id']))
            self.assertFalse(delete_draft(other,draft['id']))
            self.assertEqual(list_drafts(self.sales),[])
        finally:other.close()

    def test_unknown_draft_update_and_self_authorization_fields_rejected(self):
        with self.assertRaises(ValueError):save_draft(self.sales,self.payload,'sales',draft_id='unknown')
        invalid=copy.deepcopy(self.payload);invalid['approved']=True
        with self.assertRaises(ValueError):save_draft(self.sales,invalid,'sales')
        self.assertEqual(list_drafts(self.sales),[])

    def test_form_projection_traces_immutable_request_amendment_and_local_acceptance(self):
        amended=copy.deepcopy(self.payload);amended['label']='Reviewed sensor'
        packet=self.exchange(amended=amended)
        target=accept_response(self.sales,self.response,'local designer',confirm=True)
        before=self.sales.snapshot();audit=self.sales.revisions()
        records=form_records(self.sales)
        self.assertEqual(len(records),1)
        form=records[0];props=form['properties']
        self.assertEqual(form['kind'],'CI_FormSubmission')
        self.assertEqual(props['request_id'],packet['request_id'])
        self.assertEqual(props['request_digest'],packet['digest'])
        self.assertEqual(props['original_payload']['label'],'Sensor')
        self.assertEqual(props['reviewed_payload']['label'],'Reviewed sensor')
        self.assertEqual(props['source_reviewer'],'designer')
        self.assertEqual(props['local_reviewer'],'local designer')
        self.assertEqual(props['record_id'],target['id'])
        self.assertEqual(props['workflow_status'],'accepted')
        self.assertTrue(props['response_digest']);self.assertTrue(props['accepted_at'])
        self.assertIn('not engineering',props['approval_scope'])
        self.assertFalse(props['reviewer_authenticated'])
        self.assertTrue(props['audit_events'])
        self.assertEqual(form_records(self.sales),records)
        self.assertEqual(self.sales.snapshot(),before);self.assertEqual(self.sales.revisions(),audit)

    def test_form_projection_keeps_pending_reviewed_and_rejected_states_distinct(self):
        packet=export_request(self.sales,self.payload,'sales',self.request)
        self.assertEqual(form_records(self.sales)[0]['properties']['workflow_status'],'submitted')
        import_request(self.designer,self.request)
        review_request(self.designer,packet['request_id'],'designer','rejected',note='Wrong device')
        self.assertEqual(form_records(self.designer)[0]['properties']['workflow_status'],'reviewed_rejected')
        export_response(self.designer,packet['request_id'],self.response)
        accept_response(self.sales,self.response,'local designer',confirm=True)
        props=form_records(self.sales)[0]['properties']
        self.assertEqual(props['workflow_status'],'rejected')
        self.assertIsNone(props['record_id'])
        self.assertEqual(self.sales.list(),[])

    def test_form_projection_reports_post_acceptance_edits_and_removed_records(self):
        self.exchange();target=accept_response(self.sales,self.response,'local designer',confirm=True)
        self.sales.update(target['id'],{'signal_type':'DO'})
        self.assertEqual(form_records(self.sales)[0]['properties']['live_record_state'],'changed_since_acceptance')
        self.sales.delete(target['id'])
        props=form_records(self.sales)[0]['properties']
        self.assertEqual(props['workflow_status'],'accepted_record_removed_or_undone')
        self.assertEqual(props['live_record_state'],'removed_or_undone')

    def test_form_projection_legacy_receipt_uses_recorded_attribution_without_inventing_dates(self):
        self.exchange();accept_response(self.sales,self.response,'local designer',confirm=True)
        ledger=self.sales.get_exchange('portable_exchange_v1')
        for receipt in ledger['accepted'].values():
            receipt.pop('response_packet',None);receipt.pop('accepted_at',None)
        self.sales.set_exchange('portable_exchange_v1',ledger)
        props=form_records(self.sales)[0]['properties']
        self.assertEqual(props['source_reviewer'],'designer')
        self.assertEqual(props['accepted_at'],'')
        self.assertEqual(props['source_reviewed_at'],'')

    def test_form_projection_includes_local_nonportable_submissions(self):
        submission=self.sales.submit(self.payload,'local sales')
        props=form_records(self.sales)[0]['properties']
        self.assertEqual(props['submission_id'],submission['id'])
        self.assertEqual(props['submission_ids'],[submission['id']])
        self.assertEqual(props['workflow_status'],'submitted')
        self.assertEqual(props['transport'],'local')

    @staticmethod
    def digest(packet):
        return hashlib.sha256(json.dumps({k:v for k,v in packet.items() if k!='digest'},ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
