import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from integracad.project import ProjectStore
from integracad.portable import project_id, export_request, import_request, review_request, export_response, inspect_response, accept_response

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

    @staticmethod
    def digest(packet):
        return hashlib.sha256(json.dumps({k:v for k,v in packet.items() if k!='digest'},ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
