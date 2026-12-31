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

    def test_login_rejects_non_post_with_405(self):
        self.assertEqual(self.request('GET','/api/login')[0],405)

    def test_application_caches_instance_and_enables_wal_mode(self):
        import os, sqlite3
        from unittest.mock import patch
        from integracad_server import app as server_app
        server_app._CACHED_APP.clear()
        with patch.dict(os.environ, {'INTEGRACAD_SERVICE_DB': self.accounts.path, 'INTEGRACAD_TRUSTED_PROXY_NETWORKS': '127.0.0.1/32'}):
            statuses = []
            def start(status, headers): statuses.append(int(status.split()[0]))
            server_app.application({'PATH_INFO': '/health', 'REQUEST_METHOD': 'GET', 'REMOTE_ADDR': '127.0.0.1'}, start)
            first = server_app._CACHED_APP[(self.accounts.path, '127.0.0.1/32')]
            server_app.application({'PATH_INFO': '/health', 'REQUEST_METHOD': 'GET', 'REMOTE_ADDR': '127.0.0.1'}, start)
            second = server_app._CACHED_APP[(self.accounts.path, '127.0.0.1/32')]
            self.assertEqual(statuses, [200, 200])
            self.assertIs(first, second)
        with closing(sqlite3.connect(self.accounts.path)) as db:
            self.assertEqual(db.execute('PRAGMA journal_mode').fetchone()[0].lower(), 'wal')

    def _valid_actual_io_fields(self, *, network=False):
        if network:
            signal = {
                'id': 'net-1',
                'name': 'VFD Status Word',
                'device_type': '',
                'signal_class': 'unknown',
                'direction': 'none',
                'transport': 'network',
                'interface': 'unknown',
                'network': {'protocol': 'PROFINET', 'interface': 'Telegram 1'},
            }
        else:
            signal = {
                'id': 'phys-1',
                'name': 'Start Pushbutton',
                'device_type': 'Pushbutton',
                'signal_class': 'DI',
                'direction': 'input',
                'transport': 'local',
                'interface': 'dry_contact',
                'wire_count': 2,
                'supply': {'voltage_v': 24},
                'measurement': {},
                'network': {},
            }
        return {
            'kind': 'CI_Signal',
            'label': 'Conveyor I/O',
            'properties': {
                'intake': {
                    'schema_version': 2,
                    'signals': [signal],
                    'io_scope_confirmed': True,
                    'safety_function_id': None,
                    'review_status': 'unreviewed',
                },
            },
        }

    def _valid_controlled_load_fields(self, **overrides):
        props = {
            'tag': 'M1',
            'branch_category': 'vfd_motor',
            'load_type': 'motor',
            'drive_method': 'vfd',
            'data_source': 'manual',
            'datasheet_file': '',
            'voltage_v': 480,
            'phases': 3,
            'fla': 14.2,
            'continuous': True,
            'switching_method': 'contactor',
            'multi_motor_on_drive': False,
            'reversing': False,
            'motor_plate': {
                'source_basis': 'vendor_datasheet',
                'source_document': 'SEW-123',
                'manufacturer': 'SEW',
                'model_number': 'DRE100',
                'supply_type': 'AC',
                'phases': 3,
                'connected_voltage_v': 480,
                'frequency_hz': 60,
                'nameplate_fla_a': 14.2,
                'embedded_thermal_sensor': 'none',
                'has_holding_brake': False,
                'feedback_device': 'none',
            },
        }
        props.update(overrides)
        return {
            'kind': 'CI_ControlledLoad',
            'label': props['tag'],
            'properties': props,
        }

    def test_valid_v2_actual_io_physical_and_network_submissions_create_and_edit(self):
        sales = self.login('sales')
        phys_fields = self._valid_actual_io_fields(network=False)
        status, item = self.request(
            'POST',
            '/api/submissions',
            {'project': 'line-1', 'title': 'Start PB', 'fields': phys_fields, 'status': 'draft'},
            sales,
        )
        self.assertEqual(status, 201, item)
        self.assertEqual(item['fields']['properties']['intake']['schema_version'], 2)

        net_fields = self._valid_actual_io_fields(network=True)
        status, updated = self.request(
            'PATCH',
            '/api/submissions/' + item['id'],
            {'version': 1, 'title': 'VFD Status', 'fields': net_fields},
            sales,
        )
        self.assertEqual(status, 200, updated)
        self.assertEqual(updated['fields']['properties']['intake']['signals'][0]['transport'], 'network')

    def test_valid_controlled_load_and_motor_plate_submissions_create_and_edit(self):
        sales = self.login('sales')
        fields = self._valid_controlled_load_fields()
        status, item = self.request(
            'POST',
            '/api/submissions',
            {'project': 'line-1', 'title': 'Main Conveyor M1', 'fields': fields, 'status': 'draft'},
            sales,
        )
        self.assertEqual(status, 201, item)

        edited_fields = self._valid_controlled_load_fields(
            tag='M1-SERVO',
            branch_category='servo_axis',
        )
        edited_fields['properties']['motor_plate'].update(
            has_holding_brake=True,
            brake_voltage_v=24,
            brake_current_a=0.8,
        )
        status, updated = self.request(
            'PATCH',
            '/api/submissions/' + item['id'],
            {'version': 1, 'title': 'Servo Axis M1', 'fields': edited_fields},
            sales,
        )
        self.assertEqual(status, 200, updated)
        self.assertEqual(updated['fields']['properties']['branch_category'], 'servo_axis')

    def test_malformed_actual_io_payloads_rejected_with_400_on_create_and_edit(self):
        sales = self.login('sales')
        valid = self._valid_actual_io_fields(network=False)
        status, draft = self.request(
            'POST',
            '/api/submissions',
            {'project': 'line-1', 'title': 'Valid IO', 'fields': valid, 'status': 'draft'},
            sales,
        )
        self.assertEqual(status, 201)

        bad_network = self._valid_actual_io_fields(network=True)
        bad_network['properties']['intake']['signals'][0]['network']['protocol'] = ''

        bad_interface = self._valid_actual_io_fields(network=False)
        bad_interface['properties']['intake']['signals'][0]['interface'] = 'current_loop'

        unconfirmed = self._valid_actual_io_fields(network=False)
        unconfirmed['properties']['intake']['io_scope_confirmed'] = False

        bad_schema = {'kind': 'CI_Signal', 'label': 'Bad', 'properties': {'intake': {'schema_version': 99}}}
        missing_intake = {'kind': 'CI_Signal', 'label': 'Missing', 'properties': {}}

        for bad in (bad_network, bad_interface, unconfirmed, bad_schema, missing_intake):
            with self.subTest(bad=bad):
                c_status, c_body = self.request(
                    'POST',
                    '/api/submissions',
                    {'project': 'line-1', 'title': 'Bad IO', 'fields': bad, 'status': 'draft'},
                    sales,
                )
                self.assertEqual(c_status, 400, c_body)
                e_status, e_body = self.request(
                    'PATCH',
                    '/api/submissions/' + draft['id'],
                    {'version': draft['version'], 'fields': bad},
                    sales,
                )
                self.assertEqual(e_status, 400, e_body)

    def test_malformed_controlled_load_payloads_rejected_with_400_on_create_and_edit(self):
        sales = self.login('sales')
        valid = self._valid_controlled_load_fields()
        status, draft = self.request(
            'POST',
            '/api/submissions',
            {'project': 'line-1', 'title': 'Valid Load', 'fields': valid, 'status': 'draft'},
            sales,
        )
        self.assertEqual(status, 201)

        missing_fla = self._valid_controlled_load_fields(fla=None)
        missing_fla['properties']['motor_plate']['nameplate_fla_a'] = None

        missing_tag = self._valid_controlled_load_fields(tag='')
        missing_tag['label'] = ''

        bad_phases = self._valid_controlled_load_fields(phases=2)
        bad_phases['properties']['motor_plate']['phases'] = 2

        missing_brake = self._valid_controlled_load_fields(branch_category='servo_axis')
        missing_brake['properties']['motor_plate']['has_holding_brake'] = True

        missing_nec_source = self._valid_controlled_load_fields(branch_category='dol_motor')
        missing_nec_source['properties']['motor_plate']['nec_table_flc_a'] = 14.0

        for bad in (missing_fla, missing_tag, bad_phases, missing_brake, missing_nec_source):
            with self.subTest(bad=bad):
                c_status, c_body = self.request(
                    'POST',
                    '/api/submissions',
                    {'project': 'line-1', 'title': 'Bad Load', 'fields': bad, 'status': 'draft'},
                    sales,
                )
                self.assertEqual(c_status, 400, c_body)
                e_status, e_body = self.request(
                    'PATCH',
                    '/api/submissions/' + draft['id'],
                    {'version': draft['version'], 'fields': bad},
                    sales,
                )
                self.assertEqual(e_status, 400, e_body)

    def test_server_module_has_no_freecad_or_pyside_imports(self):
        import ast
        from pathlib import Path
        forbidden = {'FreeCAD', 'FreeCADGui', 'PySide', 'PySide6', 'PySide2'}
        root = Path(__file__).resolve().parents[1]
        for pkg in ('integracad', 'integracad_server'):
            for path in sorted((root / pkg).rglob('*.py')):
                tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            self.assertNotIn(alias.name.split('.')[0], forbidden, f'{pkg}/{path.name}')
                    elif isinstance(node, ast.ImportFrom) and node.module:
                        self.assertNotIn(node.module.split('.')[0], forbidden, f'{pkg}/{path.name}')

    def test_index_html_exposes_v2_actual_io_and_controlled_load_controls(self):
        status_out = []
        body = b''.join(self.app({'REQUEST_METHOD': 'GET', 'PATH_INFO': '/'}, lambda s, h: status_out.append(s))).decode()
        self.assertTrue(status_out[0].startswith('200'))
        for marker in ('CI_ControlledLoad', 'Physical Channel', 'Network Data Point', 'branch_category', 'motor_plate'):
            self.assertIn(marker, body)

    def test_legacy_v1_records_read_and_metadata_only_patch(self):
        sales = self.login('sales')
        _, me = self.request('GET', '/api/me', token=sales)
        legacy_records = [
            ('legacy-sig-1', 'Legacy Start PB', {'kind': 'CI_Signal', 'label': 'Start PB', 'properties': {'signal_type': 'DI', 'interface': 'Dry contact', 'wires': '2'}}),
            ('legacy-cir-1', 'Legacy Motor', {'kind': 'CI_Circuit', 'label': 'M1', 'properties': {'load_type': 'motor', 'power_kw': 3.0}}),
            ('legacy-ml-1', 'Legacy Heater', {'kind': 'CI_ManagedLoad', 'label': 'H1', 'properties': {'load_type': 'heater', 'voltage_v': 480, 'fla': 12.0}}),
        ]
        with self.accounts.db() as db:
            for rec_id, title, fields in legacy_records:
                db.execute(
                    'INSERT INTO submissions VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (rec_id, 'org1', 'line-legacy', title, json.dumps(fields), 'draft', me['id'], 1, '2026-01-01T00:00:00+00:00', None, None),
                )

        status, items = self.request('GET', '/api/submissions', token=sales)
        self.assertEqual(status, 200)
        self.assertEqual({item['id'] for item in items}, {'legacy-sig-1', 'legacy-cir-1', 'legacy-ml-1'})

        for rec_id, title, fields in legacy_records:
            g_status, g_item = self.request('GET', '/api/submissions/' + rec_id, token=sales)
            self.assertEqual(g_status, 200)
            self.assertEqual(g_item['title'], title)
            self.assertEqual(g_item['fields'], fields)

        # Metadata-only PATCH on legacy v1 CI_Signal succeeds without re-validating stored fields
        p_status, updated = self.request(
            'PATCH',
            '/api/submissions/legacy-sig-1',
            {'version': 1, 'project': 'line-legacy-v2', 'title': 'Renamed Legacy PB'},
            sales,
        )
        self.assertEqual(p_status, 200, updated)
        self.assertEqual(updated['project'], 'line-legacy-v2')
        self.assertEqual(updated['title'], 'Renamed Legacy PB')
        self.assertEqual(updated['version'], 2)
        self.assertEqual(updated['fields'], legacy_records[0][2])

        # Metadata-only PATCH still validates project/title bounds
        bad_status, _ = self.request(
            'PATCH',
            '/api/submissions/legacy-sig-1',
            {'version': 2, 'project': 'line-legacy-v2', 'title': '   '},
            sales,
        )
        self.assertEqual(bad_status, 400)

    def test_index_html_review_guardrails(self):
        status_out = []
        body = b''.join(self.app({'REQUEST_METHOD': 'GET', 'PATH_INFO': '/'}, lambda s, h: status_out.append(s))).decode()
        self.assertTrue(status_out[0].startswith('200'))
        # #ioScopeConfirmed defaults unchecked in HTML and clearEditor()
        self.assertIn('<input id="ioScopeConfirmed" type="checkbox">', body)
        self.assertNotIn('<input id="ioScopeConfirmed" type="checkbox" checked>', body)
        self.assertIn("el('ioScopeConfirmed').checked=false", body)
        # Canonical Physical Channel / Network Data Point wording on #ioScopeConfirmed label
        self.assertIn('Confirm that every required Physical Channel and Network Data Point has been entered', body)
        self.assertNotIn('physical I/O', body)
        # No DC supply selector in #mpSupplyType or #clPhases
        self.assertNotIn('<option value="DC">', body)
        self.assertNotIn('N/A (DC)', body)
        # DO legacy interface mappings in editRequest ifMap
        for mapping in ("Relay:'relay'", "Sourcing:'sourcing'", "Sinking:'sinking'"):
            self.assertIn(mapping, body)
        # motor_plate.source_basis derived from clDataSource
        self.assertIn("el('clDataSource').value==='datasheet'?'vendor_datasheet':'nameplate_manual'", body)
