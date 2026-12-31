"""WSGI application with durable identities, tenant boundaries and audit trails.

Deploy behind HTTPS. The built-in runner binds loopback for local development.
Accounts are provisioned by the operator; there is no public self-registration.
"""
from contextlib import contextmanager
from datetime import datetime, timezone
from hashlib import scrypt, sha256
import hmac
from ipaddress import ip_address, ip_network
import json
import os
from pathlib import Path
import secrets
import sqlite3
import time
from uuid import uuid4

from integracad.controlled_loads import validate_controlled_load
from integracad.intake import validate_intake


def reject_constant(value):
    raise ValueError('Non-finite JSON numeric constant: '+value)


def now():
    return datetime.now(timezone.utc).isoformat()


def password_hash(password, salt):
    return scrypt(password.encode(), salt=bytes.fromhex(salt), n=16384, r=8, p=1).hex()

class HTTPError(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message

class Accounts:
    def __init__(self, path):
        self.path = str(path)
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with self.db() as db:
            db.execute('PRAGMA journal_mode=WAL')
            db.executescript('''
            CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY, username TEXT UNIQUE NOT NULL, salt TEXT NOT NULL, hash TEXT NOT NULL, role TEXT NOT NULL, organization TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS sessions(hash TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id), expires REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS failures(key TEXT PRIMARY KEY, count INTEGER NOT NULL, until REAL NOT NULL);
            CREATE TABLE IF NOT EXISTS submissions(id TEXT PRIMARY KEY, organization TEXT NOT NULL, project TEXT NOT NULL, title TEXT NOT NULL, fields TEXT NOT NULL, status TEXT NOT NULL, author TEXT NOT NULL, version INTEGER NOT NULL, updated TEXT NOT NULL, reviewer TEXT, note TEXT);
            CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, actor TEXT NOT NULL, action TEXT NOT NULL, entity TEXT NOT NULL, at TEXT NOT NULL, detail TEXT NOT NULL);
            ''')
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass

    @contextmanager
    def db(self):
        db = sqlite3.connect(self.path, timeout=15)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        try:
            with db:
                yield db
        finally:
            db.close()

    def add_user(self, username, password, role, organization):
        if role not in ('admin','designer','submitter'):
            raise ValueError('Unknown role')
        if len(password) < 12 or not username.strip() or not organization.strip():
            raise ValueError('Require username, organization and a password of at least 12 characters')
        salt = secrets.token_hex(16)
        identifier = str(uuid4())
        with self.db() as db:
            db.execute('INSERT INTO users VALUES(?,?,?,?,?,?)',(identifier,username,salt,password_hash(password,salt),role,organization))
        return identifier

    def login(self, username, password, address):
        if (not isinstance(username,str) or not isinstance(password,str)
                or not username or len(username)>256 or len(password)>1024):
            raise HTTPError(400,'Username and password must be bounded strings')
        # Separate account and address budgets prevent rotating one dimension
        # from bypassing the other. REMOTE_ADDR must be supplied by the trusted
        # WSGI proxy configuration; never trust a client X-Forwarded-For header.
        keys = [(sha256(('account|'+username).encode()).hexdigest(),5),
                (sha256(('address|'+address).encode()).hexdigest(),20)]
        valid = False
        with self.db() as db:
            # Serialize count/check/increment, including concurrent processes.
            db.execute('BEGIN IMMEDIATE')
            timestamp = time.time()
            db.execute('DELETE FROM failures WHERE until<=?',(timestamp,))
            for key,limit in keys:
                failure = db.execute('SELECT count FROM failures WHERE key=?',(key,)).fetchone()
                if failure and failure['count']>=limit:
                    raise HTTPError(429,'Too many attempts; retry later')
            user = db.execute('SELECT * FROM users WHERE username=?',(username,)).fetchone()
            # Constant-cost derivation even for an unknown username.
            actual = password_hash(password,user['salt'] if user else '00'*16)
            valid = user is not None and hmac.compare_digest(actual,user['hash'])
            if valid:
                db.execute('DELETE FROM failures WHERE key=?',(keys[0][0],))
                token = secrets.token_urlsafe(32)
                db.execute('DELETE FROM sessions WHERE expires<?',(timestamp,))
                db.execute('INSERT INTO sessions VALUES(?,?,?)',(sha256(token.encode()).hexdigest(),user['id'],timestamp+3600))
                db.execute('INSERT INTO audit(actor,action,entity,at,detail) VALUES(?,?,?,?,?)',(user['id'],'login',user['id'],now(),'{}'))
                return dict(token=token,expires_in=3600,user={k:user[k] for k in ('id','username','role','organization')})
            for key,_ in keys:
                db.execute('INSERT INTO failures VALUES(?,1,?) ON CONFLICT(key) DO UPDATE SET count=count+1',
                           (key,timestamp+900))
        # Raise after committing the counters rather than rolling them back.
        raise HTTPError(401,'Invalid username or password')

    def authenticate(self, header):
        if not header.startswith('Bearer '):
            raise HTTPError(401,'Authentication required')
        digest = sha256(header[7:].encode()).hexdigest()
        with self.db() as db:
            user = db.execute('SELECT u.id,u.username,u.role,u.organization FROM users u JOIN sessions s ON s.user_id=u.id WHERE s.hash=? AND s.expires>?',(digest,time.time())).fetchone()
        if not user:
            raise HTTPError(401,'Session expired or invalid')
        return dict(user)


def unpack(row):
    item = dict(row)
    item['fields'] = json.loads(item['fields'])
    return item

class Application:
    def __init__(self, accounts):
        self.accounts = accounts

    def __call__(self, environ, start_response):
        status = 200
        html = False
        try:
            path, method = environ.get('PATH_INFO','/'),environ.get('REQUEST_METHOD','GET')
            if path == '/' and method == 'GET':
                body = (Path(__file__).parent/'index.html').read_bytes()
                html = True
            elif path == '/health' and method == 'GET':
                with self.accounts.db() as db:
                    db.execute('SELECT 1 FROM users LIMIT 1').fetchone()
                body = json.dumps({'status':'ok'}).encode()
            else:
                try:
                    length = int(environ.get('CONTENT_LENGTH','0') or 0)
                except ValueError:
                    raise HTTPError(400,'Invalid content length')
                if length < 0 or length > 1024*1024:
                    raise HTTPError(413,'Request exceeds 1 MiB')
                try:
                    data = json.loads(environ['wsgi.input'].read(length), parse_constant=reject_constant) if length else {}
                except (ValueError,UnicodeError):
                    raise HTTPError(400,'Invalid JSON')
                if not isinstance(data,dict):
                    raise HTTPError(400,'Expected JSON object')
                status, result = self.route(method,path,data,environ)
                body = json.dumps(result,allow_nan=False).encode()
        except HTTPError as exc:
            status,body = exc.status,json.dumps({'error':exc.message}).encode()
        except (ValueError,TypeError,KeyError) as exc:
            status,body = 400,json.dumps({'error':'Invalid request: '+str(exc)}).encode()
        except Exception:
            status,body = 500,b'{"error":"Internal service error"}'
        reasons = {200:'OK',201:'Created',400:'Bad Request',401:'Unauthorized',403:'Forbidden',404:'Not Found',405:'Method Not Allowed',409:'Conflict',413:'Content Too Large',429:'Too Many Requests',500:'Internal Server Error'}
        headers = [('Content-Type','text/html; charset=utf-8' if html else 'application/json'),('Content-Length',str(len(body))),('Cache-Control','no-store'),('X-Content-Type-Options','nosniff'),('Referrer-Policy','no-referrer'),('X-Frame-Options','DENY'),('Content-Security-Policy',"default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")]
        start_response(str(status)+' '+reasons[status],headers)
        return [body]

    def route(self, method, path, data, env):
        if path == '/api/login':
            if method != 'POST':
                raise HTTPError(405,'Method not allowed')
            return 200,self.accounts.login(data.get('username',''),data.get('password',''),env.get('REMOTE_ADDR',''))
        user = self.accounts.authenticate(env.get('HTTP_AUTHORIZATION',''))
        if path == '/api/me' and method == 'GET':
            return 200,user
        if path == '/api/logout' and method == 'POST':
            digest = sha256(env['HTTP_AUTHORIZATION'][7:].encode()).hexdigest()
            with self.accounts.db() as db:
                db.execute('DELETE FROM sessions WHERE hash=?',(digest,))
            return 200,{'status':'signed_out'}
        if path == '/api/submissions':
            with self.accounts.db() as db:
                if method == 'GET':
                    rows = db.execute("SELECT * FROM submissions WHERE organization=? AND (status!='draft' OR author=?) ORDER BY updated DESC",(user['organization'],user['id']))
                    return 200,[unpack(r) for r in rows]
                if method == 'POST':
                    self.validate_submission(data)
                    state = data.get('status','submitted')
                    if state not in ('draft','submitted'):
                        raise HTTPError(400,'New requests must be draft or submitted')
                    identifier = str(uuid4())
                    db.execute('INSERT INTO submissions VALUES(?,?,?,?,?,?,?,?,?,?,?)',(identifier,user['organization'],data['project'].strip(),data['title'].strip(),json.dumps(data['fields'],allow_nan=False),state,user['id'],1,now(),None,None))
                    self.audit(db,user,'draft' if state=='draft' else 'submit',identifier,{'version':1,'project':data['project'],'title':data['title'],'fields':data['fields']})
                    return 201,unpack(db.execute('SELECT * FROM submissions WHERE id=?',(identifier,)).fetchone())
            raise HTTPError(405,'Method not allowed')
        pieces = path.strip('/').split('/')
        if len(pieces) in (3,4) and pieces[:2] == ['api','submissions']:
            identifier = pieces[2]
            with self.accounts.db() as db:
                db.execute('BEGIN IMMEDIATE')
                row = db.execute('SELECT * FROM submissions WHERE id=? AND organization=?',(identifier,user['organization'])).fetchone()
                if row is None:
                    raise HTTPError(404,'Submission not found')
                owner = row['author']==user['id']
                designer = user['role'] in ('designer','admin')
                if row['status']=='draft' and not owner:
                    # Drafts are not yet shared with the organization.
                    if method in ('PATCH',) or (method=='POST' and pieces[-1]=='submit'):
                        raise HTTPError(403,'Only the author may edit or submit a draft')
                    raise HTTPError(404,'Submission not found')
                if method == 'GET' and len(pieces)==3:
                    return 200,unpack(row)
                if method == 'GET' and len(pieces)==4 and pieces[3]=='history':
                    events=db.execute('SELECT actor,action,at,detail FROM audit WHERE entity=? ORDER BY id',(identifier,))
                    return 200,[dict(event,detail=json.loads(event['detail'])) for event in events]
                if (method=='PATCH' and len(pieces)==3) or (method=='POST' and len(pieces)==4 and pieces[3] in ('submit','review')):
                    if type(data.get('version')) is not int or data['version']<1:
                        raise HTTPError(400,'A positive integer version is required')
                    if data['version']!=row['version']:
                        raise HTTPError(409,'Request changed; refresh before saving')
                if method=='PATCH' and len(pieces)==3:
                    if not owner and not designer:
                        raise HTTPError(403,'Author or designer role required')
                    if row['status']=='approved' or (row['status']=='submitted' and not designer):
                        raise HTTPError(409,'This request cannot be edited in its current state')
                    values={key:data.get(key,json.loads(row[key]) if key=='fields' else row[key]) for key in ('project','title','fields')}
                    self.validate_submission(values, validate_fields='fields' in data)
                    state='draft' if row['status']=='rejected' else row['status']
                    db.execute('UPDATE submissions SET project=?,title=?,fields=?,status=?,version=version+1,reviewer=NULL,note=NULL,updated=? WHERE id=?',(values['project'].strip(),values['title'].strip(),json.dumps(values['fields'],allow_nan=False),state,now(),identifier))
                    self.audit(db,user,'edit',identifier,{'previous_version':row['version'],'previous_fields':json.loads(row['fields']),'fields':values['fields'],'previous_title':row['title'],'title':values['title'],'previous_project':row['project'],'project':values['project']})
                    return 200,unpack(db.execute('SELECT * FROM submissions WHERE id=?',(identifier,)).fetchone())
                if method=='POST' and len(pieces)==4 and pieces[3]=='submit':
                    if not owner:
                        raise HTTPError(403,'Only the author may submit this request')
                    if row['status'] not in ('draft','rejected'):
                        raise HTTPError(409,'Only drafts or rejected requests may be submitted')
                    rejected=db.execute("SELECT 1 FROM audit WHERE entity=? AND action='rejected' LIMIT 1",(identifier,)).fetchone()
                    db.execute("UPDATE submissions SET status='submitted',version=version+1,reviewer=NULL,note=NULL,updated=? WHERE id=?",(now(),identifier))
                    self.audit(db,user,'resubmit' if rejected else 'submit',identifier,{'previous_version':row['version'],'fields':json.loads(row['fields'])})
                    return 200,unpack(db.execute('SELECT * FROM submissions WHERE id=?',(identifier,)).fetchone())
                if method=='POST' and len(pieces)==4 and pieces[3]=='review':
                    if not designer:
                        raise HTTPError(403,'Designer role required')
                    if row['status']!='submitted':
                        raise HTTPError(409,'Only submitted requests may be reviewed')
                    decision=data.get('decision')
                    if decision not in ('approved','rejected'):
                        raise HTTPError(400,'Decision must be approved or rejected')
                    fields=data.get('fields',json.loads(row['fields']))
                    if not isinstance(fields,dict):
                        raise HTTPError(400,'Fields must be an object')
                    if 'fields' in data:
                        self.validate_submission({'project':row['project'],'title':row['title'],'fields':fields})
                    note=data.get('note','')
                    if not isinstance(note,str) or len(note)>10000:
                        raise HTTPError(400,'Review note must be a bounded string')
                    db.execute('UPDATE submissions SET status=?,fields=?,version=version+1,reviewer=?,note=?,updated=? WHERE id=?',(decision,json.dumps(fields,allow_nan=False),user['id'],note,now(),identifier))
                    self.audit(db,user,decision,identifier,{'previous_version':row['version'],'note':note,'previous_fields':json.loads(row['fields']),'fields':fields})
                    return 200,unpack(db.execute('SELECT * FROM submissions WHERE id=?',(identifier,)).fetchone())
            raise HTTPError(405,'Method not allowed')
        raise HTTPError(404,'Not found')

    @staticmethod
    def _extract_intake_payload(fields, props):
        if props is not None and 'intake' in props:
            return props['intake']
        if 'schema_version' in fields or 'signals' in fields:
            return fields
        if fields.get('kind') == 'CI_Signal':
            raise HTTPError(400, 'CI_Signal submission requires an Actual I/O intake payload')
        return None

    @staticmethod
    def validate_submission(data, *, validate_fields=True):
        if (not isinstance(data.get('project'),str) or not data['project'].strip() or len(data['project'])>256
                or not isinstance(data.get('title'),str) or not data['title'].strip() or len(data['title'])>500
                or not isinstance(data.get('fields'),dict)):
            raise HTTPError(400,'Require bounded project/title strings and a fields object')
        if not validate_fields:
            return
        fields = data['fields']
        props = fields.get('properties') if isinstance(fields.get('properties'), dict) else None
        kind = fields.get('kind')
        intake_payload = Application._extract_intake_payload(fields, props)
        if intake_payload is not None:
            result = validate_intake(intake_payload)
            if result['issues']:
                raise HTTPError(400, '; '.join(result['issues']))
            return

        is_controlled_load = (
            kind in ('CI_ControlledLoad', 'CI_ManagedLoad')
            or (kind == 'CI_Circuit' and props is not None)
            or 'branch_category' in fields
            or 'motor_plate' in fields
            or (props is not None and any(k in props for k in ('branch_category', 'motor_plate', 'tag', 'load_type')))
        )
        if is_controlled_load:
            result = validate_controlled_load(fields)
            if result['issues']:
                raise HTTPError(400, '; '.join(result['issues']))

    def audit(self,db,user,action,entity,detail):
        db.execute('INSERT INTO audit(actor,action,entity,at,detail) VALUES(?,?,?,?,?)',(user['id'],action,entity,now(),json.dumps(detail)))


_CACHED_APP = {}


def application(environ,start_response):
    path = os.environ.get('INTEGRACAD_SERVICE_DB')
    if not path:
        start_response('503 Service Unavailable',[('Content-Type','application/json')])
        return [b'{"error":"Operator must configure INTEGRACAD_SERVICE_DB"}']
    networks_raw = os.environ.get('INTEGRACAD_TRUSTED_PROXY_NETWORKS','')
    key = (path, networks_raw)
    app = _CACHED_APP.get(key)
    if app is None:
        app = TrustedProxyAddress(Application(Accounts(path)), networks_raw.split(','))
        _CACHED_APP[key] = app
    return app(environ,start_response)


class TrustedProxyAddress:
    """Restore client IP only from an explicitly trusted, header-overwriting proxy.

    The public reverse proxy MUST replace X-Real-IP with its direct peer address.
    It must not derive that value from an untrusted forwarding header. Direct
    backend ingress is forbidden by the deployment network configuration.
    """
    def __init__(self, app, networks):
        self.app=app
        self.networks=tuple(ip_network(value.strip()) for value in networks if value.strip())

    def __call__(self, env, start_response):
        try:
            peer=ip_address(env.get('REMOTE_ADDR',''))
            if any(peer in network for network in self.networks):
                client=ip_address(env.get('HTTP_X_REAL_IP',''))
                env=dict(env,REMOTE_ADDR=str(client))
        except ValueError:
            pass
        return self.app(env,start_response)


def create_application():
    """Gunicorn factory: refuse startup without an operator-selected database."""
    path=os.environ.get('INTEGRACAD_SERVICE_DB')
    if not path:
        raise RuntimeError('INTEGRACAD_SERVICE_DB is required')
    networks=os.environ.get('INTEGRACAD_TRUSTED_PROXY_NETWORKS','').split(',')
    return TrustedProxyAddress(Application(Accounts(path)),networks)
