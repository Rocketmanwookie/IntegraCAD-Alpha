import io
from contextlib import closing
import json
import tempfile
import unittest
from pathlib import Path
from integracad_server.app import Application, Accounts

class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.accounts=Accounts(Path(self.tmp.name)/'service.sqlite')
        self.accounts.add_user('designer','correct horse battery staple','designer','org1')
        self.accounts.add_user('sales','correct horse battery staple','submitter','org1')
        self.accounts.add_user('other','correct horse battery staple','designer','org2')
        self.app=Application(self.accounts)
    def tearDown(self): self.tmp.cleanup()
    def request(self,method,path,data=None,token=None,address='test'):
        raw=json.dumps(data or {}).encode(); result=[]
        env={'REQUEST_METHOD':method,'PATH_INFO':path,'CONTENT_LENGTH':str(len(raw)), 'wsgi.input':io.BytesIO(raw),'REMOTE_ADDR':address}
        if token: env['HTTP_AUTHORIZATION']='Bearer '+token
        body=b''.join(self.app(env,lambda status,headers:result.append(status)))
        return int(result[0].split()[0]),json.loads(body)
    def login(self,user):
        status,data=self.request('POST','/api/login',{'username':user,'password':'correct horse battery staple'})
        self.assertEqual(status,200)
        return data['token']
    def test_authentication_and_cross_organization_access(self):
        self.assertEqual(self.request('GET','/api/submissions')[0],401)
        sales=self.login('sales'); other=self.login('other')
        status,item=self.request('POST','/api/submissions',{'project':'conveyor','title':'Motor','fields':{'load_type':'motor'}},sales)
        self.assertEqual(status,201)
        self.assertEqual(self.request('GET','/api/submissions/'+item['id'],token=other)[0],404)
    def test_sales_cannot_approve_and_review_is_versioned(self):
        sales=self.login('sales'); designer=self.login('designer')
        _,item=self.request('POST','/api/submissions',{'project':'p','title':'Signal','fields':{}},sales)
        path='/api/submissions/'+item['id']+'/review'
        self.assertEqual(self.request('POST',path,{'decision':'approved','version':1},sales)[0],403)
        self.assertEqual(self.request('POST',path,{'decision':'approved','version':1},designer)[0],200)
        self.assertEqual(self.request('POST',path,{'decision':'rejected','version':1},designer)[0],409)
    def test_login_does_not_disclose_missing_username(self):
        a=self.request('POST','/api/login',{'username':'missing','password':'wrong'})
        b=self.request('POST','/api/login',{'username':'sales','password':'wrong'})
        self.assertEqual(a,b)
    def test_invalid_json_and_body_limit(self):
        env={'REQUEST_METHOD':'POST','PATH_INFO':'/api/login','CONTENT_LENGTH':'99999999','wsgi.input':io.BytesIO(b'')}
        status=[]
        body=b''.join(self.app(env,lambda s,h:status.append(s)))
        self.assertTrue(status[0].startswith('413'))

    def test_account_throttle_survives_address_rotation(self):
        for index in range(5):
            self.assertEqual(self.request('POST','/api/login',{'username':'sales','password':'wrong'},address=str(index))[0],401)
        self.assertEqual(self.request('POST','/api/login',{'username':'sales','password':'wrong'},address='next')[0],429)

    def test_address_throttle_survives_username_rotation(self):
        for index in range(20):
            self.assertEqual(self.request('POST','/api/login',{'username':'missing'+str(index),'password':'wrong'})[0],401)
        self.assertEqual(self.request('POST','/api/login',{'username':'another','password':'wrong'})[0],429)

    def test_expired_and_logged_out_tokens_are_rejected(self):
        token=self.login('sales')
        self.assertEqual(self.request('POST','/api/logout',token=token)[0],200)
        self.assertEqual(self.request('GET','/api/me',token=token)[0],401)
        token=self.login('sales')
        with self.accounts.db() as db: db.execute('UPDATE sessions SET expires=0')
        self.assertEqual(self.request('GET','/api/me',token=token)[0],401)

    def test_login_rejects_nonstring_and_oversized_credentials(self):
        for data in [{'username':{},'password':'wrong'}, {'username':'sales','password':['wrong']}, {'username':'x'*257,'password':'wrong'}, {'username':'sales','password':'x'*1025}]:
            self.assertEqual(self.request('POST','/api/login',data)[0],400)

    def test_nonfinite_json_is_rejected_at_boundary(self):
        raw=b'{"username":"sales","password":"wrong","unused":NaN}'
        env={'REQUEST_METHOD':'POST','PATH_INFO':'/api/login','CONTENT_LENGTH':str(len(raw)),'wsgi.input':io.BytesIO(raw)}
        status=[]
        b''.join(self.app(env,lambda s,h:status.append(s)))
        self.assertTrue(status[0].startswith('400'))

    def test_concurrent_attempts_cannot_lose_failure_counts(self):
        from concurrent.futures import ThreadPoolExecutor
        def attempt(index):
            return self.request('POST','/api/login',{'username':'sales','password':'wrong'},address='parallel'+str(index))[0]
        with ThreadPoolExecutor(max_workers=6) as pool:
            statuses=list(pool.map(attempt,range(8)))
        self.assertEqual(statuses.count(401),5)
        self.assertEqual(statuses.count(429),3)

    def test_draft_owner_edit_submit_reject_and_resubmit(self):
        sales=self.login('sales'); designer=self.login('designer')
        _,item=self.request('POST','/api/submissions',{'project':'p','title':'Motor','fields':{'kind':'CI_Circuit'},'status':'draft'},sales)
        self.assertEqual(item['status'],'draft')
        base='/api/submissions/'+item['id']
        status,item=self.request('PATCH',base,{'version':1,'title':'Pump','fields':{'kind':'CI_Circuit','power_kw':3}},sales)
        self.assertEqual(status,200); self.assertEqual(item['version'],2)
        self.assertEqual(self.request('PATCH',base,{'version':1,'fields':{}},sales)[0],409)
        status,item=self.request('POST',base+'/submit',{'version':2},sales)
        self.assertEqual(status,200); self.assertEqual(item['status'],'submitted')
        self.assertEqual(self.request('PATCH',base,{'version':3,'fields':{}},sales)[0],409)
        status,item=self.request('POST',base+'/review',{'version':3,'decision':'rejected','note':'Add nameplate'},designer)
        self.assertEqual(status,200)
        status,item=self.request('PATCH',base,{'version':4,'fields':{'power_kw':4}},sales)
        self.assertEqual(status,200); self.assertEqual(item['status'],'draft')
        self.assertIsNone(item['reviewer'])
        status,item=self.request('POST',base+'/submit',{'version':5},sales)
        self.assertEqual(status,200); self.assertEqual(item['version'],6)
        with self.accounts.db() as db:
            actions=[r['action'] for r in db.execute('SELECT action FROM audit WHERE entity=? ORDER BY id',(item['id'],))]
        self.assertEqual(actions,['draft','edit','submit','rejected','edit','resubmit'])

    def test_submitter_cannot_edit_others_and_designer_can_amend_submitted(self):
        self.accounts.add_user('sales2','correct horse battery staple','submitter','org1')
        sales=self.login('sales'); sales2=self.login('sales2'); designer=self.login('designer')
        _,draft=self.request('POST','/api/submissions',{'project':'p','title':'Draft','fields':{},'status':'draft'},sales)
        base='/api/submissions/'+draft['id']
        self.assertEqual(self.request('PATCH',base,{'version':1,'fields':{}},sales2)[0],403)
        self.assertEqual(self.request('POST',base+'/submit',{'version':1},sales2)[0],403)
        self.assertEqual(self.request('GET',base,token=sales2)[0],404)
        self.request('POST',base+'/submit',{'version':1},sales)
        status,amended=self.request('PATCH',base,{'version':2,'fields':{'checked':True}},designer)
        self.assertEqual(status,200); self.assertEqual(amended['status'],'submitted')
        _,approved=self.request('POST',base+'/review',{'version':3,'decision':'approved'},designer)
        self.assertEqual(approved['fields'],{'checked':True})
        self.assertEqual(self.request('PATCH',base,{'version':4,'fields':{}},designer)[0],409)
        self.assertEqual(self.request('POST',base+'/submit',{'version':4},sales)[0],409)

    def test_drafts_are_private_and_invalid_transitions_have_no_audit(self):
        sales=self.login('sales'); designer=self.login('designer')
        _,draft=self.request('POST','/api/submissions',{'project':'p','title':'Private draft','fields':{},'status':'draft'},sales)
        self.assertEqual(self.request('GET','/api/submissions',token=designer)[1],[])
        base='/api/submissions/'+draft['id']
        self.assertEqual(self.request('POST',base+'/review',{'version':1,'decision':'approved'},designer)[0],404)
        self.assertEqual(self.request('POST','/api/submissions',{'project':'p','title':'Bad','fields':{},'status':'approved'},sales)[0],400)
        self.assertEqual(self.request('PATCH',base,{'version':True,'fields':{}},sales)[0],400)
        with self.accounts.db() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM audit WHERE entity=?',(draft['id'],)).fetchone()[0],1)

    def test_concurrent_edits_have_one_winner(self):
        from concurrent.futures import ThreadPoolExecutor
        sales=self.login('sales')
        _,item=self.request('POST','/api/submissions',{'project':'p','title':'Draft','fields':{},'status':'draft'},sales)
        def edit(index):
            return self.request('PATCH','/api/submissions/'+item['id'],{'version':1,'fields':{'value':index}},sales)[0]
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(sorted(pool.map(edit,range(2))),[200,409])

    def test_cross_tenant_mutations_and_history_are_hidden(self):
        sales=self.login('sales'); other=self.login('other')
        _,item=self.request('POST','/api/submissions',{'project':'p','title':'Draft','fields':{},'status':'draft'},sales)
        path='/api/submissions/'+item['id']
        for method,route in [('PATCH',path),('POST',path+'/submit'),('GET',path+'/history')]:
            self.assertEqual(self.request(method,route,{'version':1,'fields':{}},other)[0],404)

    def test_proxy_address_is_only_replaced_for_explicit_trusted_peer(self):
        from integracad_server.app import TrustedProxyAddress
        observed=[]
        wrapped=TrustedProxyAddress(lambda env,start: observed.append(env['REMOTE_ADDR']),['172.30.0.2/32'])
        wrapped({'REMOTE_ADDR':'198.51.100.8','HTTP_X_REAL_IP':'203.0.113.5'},None)
        wrapped({'REMOTE_ADDR':'172.30.0.2','HTTP_X_REAL_IP':'203.0.113.5'},None)
        wrapped({'REMOTE_ADDR':'172.30.0.2','HTTP_X_REAL_IP':'forged, chain'},None)
        self.assertEqual(observed,['198.51.100.8','203.0.113.5','172.30.0.2'])

    def test_backup_command_produces_consistent_database(self):
        from integracad_server.__main__ import backup_database
        destination=Path(self.tmp.name)/'backup.sqlite'
        backup_database(self.accounts.path,destination)
        import sqlite3
        with closing(sqlite3.connect(destination)) as db:
            self.assertEqual(db.execute('PRAGMA integrity_check').fetchone()[0],'ok')
            self.assertEqual(db.execute('SELECT COUNT(*) FROM users').fetchone()[0],3)
        with self.assertRaises(ValueError): backup_database(self.accounts.path,self.accounts.path)
