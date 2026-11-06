"""Transactional project records with stable CAD identities.

A ProjectStore represents one portable project directory. User strings in local
review records are attribution, not authentication: hosted authorization must be
enforced by the service before calling these methods.
"""
from __future__ import annotations

from contextlib import contextmanager
from datetime import datetime, timezone
import json
import hashlib
import os
import re
import stat
import tempfile
from pathlib import Path
import sqlite3
from typing import Any, Iterator
from uuid import uuid4

Record = dict[str, Any]


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class ProjectStore:
    """SQLite unit of work; each public mutation is atomic and audited."""

    def __init__(self, path: str | Path):
        self.path = Path(path).resolve()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(str(self.path), isolation_level=None)
        self._db.row_factory = sqlite3.Row
        self._db.execute('PRAGMA foreign_keys=ON')
        self._db.execute('PRAGMA busy_timeout=5000')
        self._depth = 0
        self._db.executescript('''
        CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS portable_exchange (key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS objects (
            id TEXT PRIMARY KEY, kind TEXT NOT NULL, label TEXT NOT NULL,
            properties TEXT NOT NULL,
            parent_id TEXT REFERENCES objects(id) ON DELETE CASCADE);
        CREATE INDEX IF NOT EXISTS objects_parent ON objects(parent_id);
        CREATE TABLE IF NOT EXISTS connections (
            id TEXT PRIMARY KEY,
            source_id TEXT NOT NULL REFERENCES objects(id) ON DELETE CASCADE,
            target_id TEXT NOT NULL REFERENCES objects(id) ON DELETE CASCADE,
            properties TEXT NOT NULL);
        CREATE INDEX IF NOT EXISTS connection_source ON connections(source_id);
        CREATE TABLE IF NOT EXISTS revisions (
            revision INTEGER PRIMARY KEY AUTOINCREMENT, timestamp TEXT NOT NULL,
            action TEXT NOT NULL, object_id TEXT, data TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS submissions (
            id TEXT PRIMARY KEY, payload TEXT NOT NULL, submitter TEXT NOT NULL,
            status TEXT NOT NULL CHECK(status IN ('submitted','approved','rejected')),
            reviewer TEXT, note TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL,
            reviewed_at TEXT);
        ''')
        version = self.get_metadata('schema_version')
        if version not in (None, 1):
            self.close()
            raise ValueError(f'Unsupported project schema version: {version}')
        if version is None:
            self.set_metadata('schema_version', 1)

    def backup(self, path: str | Path) -> Path:
        """Consistent online SQLite copy, including audit and exchange journal.

        Refuses an existing destination and active caller transaction. The
        database API captures committed pages consistently even with other
        readers/writers; raw copying of a live SQLite file is not equivalent.
        """
        if self._depth:
            raise ValueError('Finish the project transaction before backing up')
        target=Path(path).absolute()
        if target.resolve()==self.path or target.exists() or target.is_symlink():
            raise ValueError('Backup destination must be a new file')
        target.parent.mkdir(parents=True,exist_ok=True)
        temporary=None
        try:
            with tempfile.NamedTemporaryFile(dir=target.parent,prefix='.project-backup-',delete=False) as stream:
                temporary=Path(stream.name)
            connection=sqlite3.connect(str(temporary))
            try:self._db.backup(connection)
            finally:connection.close()
            os.chmod(temporary,0o600)
            with temporary.open('rb') as stream:os.fsync(stream.fileno())
            try:os.link(temporary,target)
            except FileExistsError as exc:raise ValueError('Backup destination already exists') from exc
            return target
        finally:
            if temporary is not None:temporary.unlink(missing_ok=True)

    def close(self) -> None:
        self._db.close()

    def __enter__(self) -> ProjectStore:
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    @contextmanager
    def transaction(self) -> Iterator[ProjectStore]:
        """Nested savepoints make caller and method transactions composable."""
        depth = self._depth
        name = f'unit_{depth}'
        self._db.execute(f'SAVEPOINT {name}')
        self._depth += 1
        try:
            yield self
        except BaseException:
            self._db.execute(f'ROLLBACK TO SAVEPOINT {name}')
            self._db.execute(f'RELEASE SAVEPOINT {name}')
            raise
        else:
            self._db.execute(f'RELEASE SAVEPOINT {name}')
        finally:
            self._depth -= 1

    @staticmethod
    def _record(row: sqlite3.Row) -> Record:
        result = dict(row)
        result['properties'] = json.loads(result['properties'])
        return result

    def _audit(self, action: str, object_id: str | None, data: Any) -> None:
        self._db.execute('INSERT INTO revisions(timestamp,action,object_id,data) VALUES(?,?,?,?)',
                         (_now(), action, object_id, _json(data)))

    def get(self, id: str) -> Record:
        row = self._db.execute('SELECT * FROM objects WHERE id=?', (id,)).fetchone()
        if row is None:
            raise KeyError(id)
        return self._record(row)

    def list(self, kind: str | None = None) -> list[Record]:
        rows = self._db.execute('SELECT * FROM objects ORDER BY rowid' if kind is None else
                                'SELECT * FROM objects WHERE kind=? ORDER BY rowid',
                                () if kind is None else (kind,)).fetchall()
        return [self._record(row) for row in rows]

    def _validate_parent(self, kind: str, properties: Record, parent_id: str | None,
                         record_id: str | None = None) -> None:
        parent = self.get(parent_id) if parent_id is not None else None
        if properties.get('mounting') == 'DIN' or kind == 'CI_DINComponent':
            if not parent or parent['kind'] != 'CI_DINRail':
                raise ValueError('DIN-mounted components require a CI_DINRail parent')
        current = parent
        while current:
            if current['id'] == record_id:
                raise ValueError('A record cannot be its own descendant')
            current = self.get(current['parent_id']) if current['parent_id'] else None

    def create(self, kind: str, label: str, properties: Record,
               parent_id: str | None = None) -> Record:
        if not isinstance(kind, str) or not kind.strip():
            raise ValueError('kind must be nonempty')
        if not isinstance(label, str) or not label.strip():
            raise ValueError('label must be nonempty')
        if not isinstance(properties, dict):
            raise ValueError('properties must be a dictionary')
        id = str(uuid4())
        with self.transaction():
            self._validate_parent(kind, properties, parent_id)
            self._db.execute('INSERT INTO objects VALUES(?,?,?,?,?)',
                             (id, kind, label, _json(properties), parent_id))
            self._audit('create', id, self.get(id))
        return self.get(id)

    def update(self, id: str, properties: Record) -> Record:
        if not isinstance(properties, dict):
            raise ValueError('properties must be a dictionary')
        with self.transaction():
            record = self.get(id)
            merged = dict(record['properties'], **properties)
            self._validate_parent(record['kind'], merged, record['parent_id'], id)
            self._db.execute('UPDATE objects SET properties=? WHERE id=?', (_json(merged), id))
            self._audit('update', id, self.get(id))
        return self.get(id)

    def rename(self, id: str, label: str) -> Record:
        if not isinstance(label, str) or not label.strip():
            raise ValueError('label must be nonempty')
        with self.transaction():
            self.get(id)
            self._db.execute('UPDATE objects SET label=? WHERE id=?', (label, id))
            self._audit('rename', id, {'label': label})
        return self.get(id)

    def reparent(self, id: str, parent_id: str | None) -> Record:
        with self.transaction():
            record = self.get(id)
            self._validate_parent(record['kind'], record['properties'], parent_id, id)
            self._db.execute('UPDATE objects SET parent_id=? WHERE id=?', (parent_id, id))
            self._audit('reparent', id, {'parent_id': parent_id})
        return self.get(id)

    def delete(self, id: str) -> None:
        with self.transaction():
            record = self.get(id)
            self._audit('delete', id, record)
            self._db.execute('DELETE FROM objects WHERE id=?', (id,))

    def connect(self, source_id: str, target_id: str, properties: Record) -> Record:
        if not isinstance(properties, dict):
            raise ValueError('properties must be a dictionary')
        id = str(uuid4())
        with self.transaction():
            self.get(source_id)
            self.get(target_id)
            record = dict(id=id, source_id=source_id, target_id=target_id, properties=properties)
            self._db.execute('INSERT INTO connections VALUES(?,?,?,?)',
                             (id, source_id, target_id, _json(properties)))
            self._audit('connect', id, record)
        return next(item for item in self.connections() if item['id'] == id)

    def connections(self) -> list[Record]:
        return [self._record(row) for row in
                self._db.execute('SELECT * FROM connections ORDER BY rowid').fetchall()]

    def trace(self, start_id: str) -> list[Record]:
        """Return directed reachable objects once each, including the start."""
        self.get(start_id)
        links: dict[str, list[str]] = {}
        for link in self.connections():
            links.setdefault(link['source_id'], []).append(link['target_id'])
        result, seen, pending = [], set(), [start_id]
        while pending:
            id = pending.pop(0)
            if id in seen:
                continue
            seen.add(id)
            result.append(self.get(id))
            pending.extend(links.get(id, ()))
        return result

    def set_metadata(self, key: str, value: Any) -> None:
        self._db.execute('INSERT INTO metadata VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',
                         (key, _json(value)))

    def get_metadata(self, key: str, default: Any = None) -> Any:
        row = self._db.execute('SELECT value FROM metadata WHERE key=?', (key,)).fetchone()
        return json.loads(row['value']) if row else default

    def get_exchange(self, key: str, default: Any = None) -> Any:
        """Read exchange history, which is intentionally outside CAD snapshots."""
        row=self._db.execute('SELECT value FROM portable_exchange WHERE key=?',(key,)).fetchone()
        return json.loads(row['value']) if row else default

    def set_exchange(self, key: str, value: Any) -> None:
        """Write exchange history within the caller's current transaction."""
        self._db.execute('INSERT INTO portable_exchange VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',
                         (key,_json(value)))

    def revisions(self) -> list[Record]:
        return [dict(row, data=json.loads(row['data'])) for row in
                self._db.execute('SELECT * FROM revisions ORDER BY revision').fetchall()]

    def relative_asset(self, path: str | Path) -> str:
        """Return an in-project path; refuse external files and escaping paths."""
        path = Path(path)
        candidate = (path if path.is_absolute() else self.path.parent/path).resolve()
        try:
            return candidate.relative_to(self.path.parent).as_posix()
        except ValueError as exc:
            raise ValueError('Assets must be inside the project directory') from exc

    def snapshot(self) -> Record:
        """Copy undoable design state; audit and reviews are deliberately external."""
        with self.transaction():
            metadata = {row['key']: json.loads(row['value']) for row in
                        self._db.execute('SELECT key,value FROM metadata ORDER BY key')}
            return {'objects': sorted(self.list(),key=lambda r:r['id']), 'connections': sorted(self.connections(),key=lambda r:r['id']),
                    'metadata': metadata}

    def replace_snapshot(self, snapshot: Record) -> None:
        """Atomically restore IDs and design state without erasing review history."""
        if not isinstance(snapshot, dict) or set(snapshot) != {'objects','connections','metadata'}:
            raise ValueError('Snapshot requires objects, connections and metadata')
        # Roundtrip isolates the caller's data and rejects non-finite JSON.
        snapshot = json.loads(_json(snapshot))
        objects, connections, metadata = (snapshot[k] for k in ('objects','connections','metadata'))
        if not isinstance(objects,list) or not isinstance(connections,list) or not isinstance(metadata,dict):
            raise ValueError('Invalid snapshot collection types')
        if metadata.get('schema_version') != 1:
            raise ValueError('Snapshot schema_version must be 1')
        by_id = {}
        for record in objects:
            if not isinstance(record,dict) or set(record) != {'id','kind','label','properties','parent_id'}:
                raise ValueError('Invalid object record')
            if any(not isinstance(record[k],str) or not record[k].strip() for k in ('id','kind','label')):
                raise ValueError('Object id, kind and label must be nonempty strings')
            if not isinstance(record['properties'],dict) or record['id'] in by_id:
                raise ValueError('Object properties must be a dict and IDs unique')
            if record['parent_id'] is not None and not isinstance(record['parent_id'],str):
                raise ValueError('Invalid parent identifier')
            by_id[record['id']] = record
        # Topological insertion both verifies all parents and detects cycles.
        pending = list(objects)
        ordered, inserted = [], set()
        while pending:
            ready = [record for record in pending if record['parent_id'] is None or record['parent_id'] in inserted]
            if not ready:
                raise ValueError('Snapshot hierarchy contains missing parents or cycles')
            for record in ready:
                parent = by_id.get(record['parent_id'])
                if record['properties'].get('mounting') == 'DIN' or record['kind'] == 'CI_DINComponent':
                    if not parent or parent['kind'] != 'CI_DINRail':
                        raise ValueError('DIN-mounted components require a CI_DINRail parent')
                ordered.append(record)
                inserted.add(record['id'])
                pending.remove(record)
        link_ids = set()
        for link in connections:
            if not isinstance(link,dict) or set(link) != {'id','source_id','target_id','properties'}:
                raise ValueError('Invalid connection record')
            if not isinstance(link['id'],str) or not link['id'] or link['id'] in link_ids:
                raise ValueError('Connection IDs must be nonempty and unique')
            if not isinstance(link['properties'],dict):
                raise ValueError('Connection properties must be a dict')
            if not isinstance(link['source_id'],str) or not isinstance(link['target_id'],str):
                raise ValueError('Connection endpoints must be identifiers')
            if link['source_id'] not in by_id or link['target_id'] not in by_id:
                raise ValueError('Connection endpoint is absent from snapshot')
            link_ids.add(link['id'])
        with self.transaction():
            self._db.execute('DELETE FROM connections')
            self._db.execute('DELETE FROM objects')
            self._db.execute('DELETE FROM metadata')
            for record in ordered:
                self._db.execute('INSERT INTO objects VALUES(?,?,?,?,?)',
                    (record['id'],record['kind'],record['label'],_json(record['properties']),record['parent_id']))
            for link in connections:
                self._db.execute('INSERT INTO connections VALUES(?,?,?,?)',
                    (link['id'],link['source_id'],link['target_id'],_json(link['properties'])))
            for key,value in metadata.items():
                self.set_metadata(key,value)
            self._audit('restore_snapshot',None,{'objects':len(objects),'connections':len(connections)})

    def import_asset(self, source: str | Path) -> str:
        """Copy an explicit regular file into content-addressed project assets.

        Source and destination directory symlinks are refused. Originals are
        opened read-only and never modified. Repeated content reuses its first
        stable project filename even if a later source has a different name.
        """
        source = Path(source).absolute()
        if any(part.is_symlink() for part in (source,*source.parents)):
            raise ValueError('Asset source must not traverse symlinks')
        if not source.is_file():
            raise ValueError('Asset source must be a regular file')
        assets = self.path.parent/'assets'
        if assets.is_symlink():
            raise ValueError('Project assets directory cannot be a symlink')
        assets.mkdir(exist_ok=True)
        flags = os.O_RDONLY | getattr(os,'O_NOFOLLOW',0) | getattr(os,'O_NONBLOCK',0)
        try:
            descriptor = os.open(source,flags)
        except OSError as exc:
            raise ValueError('Cannot safely open asset source') from exc
        temporary = None
        try:
            with os.fdopen(descriptor,'rb') as stream:
                if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                    raise ValueError('Asset source must be a regular file')
                with tempfile.NamedTemporaryFile(dir=assets,prefix='.import-',delete=False) as target:
                    temporary = Path(target.name)
                    digest = hashlib.sha256()
                    for block in iter(lambda: stream.read(1024*1024),b''):
                        digest.update(block)
                        target.write(block)
                    target.flush()
                    os.fsync(target.fileno())
            checksum = digest.hexdigest()
            for existing in sorted(assets.glob(checksum+'_*')):
                if existing.is_symlink() or not existing.is_file():
                    raise ValueError('Unsafe existing asset entry')
                actual = hashlib.sha256()
                with existing.open('rb') as stream:
                    for block in iter(lambda:stream.read(1024*1024),b''):
                        actual.update(block)
                if actual.hexdigest() == checksum:
                    return existing.relative_to(self.path.parent).as_posix()
            # Repeated project/library transfers must not grow hash prefixes
            # until truncation removes the CAD extension.
            base = re.sub(r'^(?:[0-9a-f]{64}_)+', '', source.name)
            base = re.sub(r'[^A-Za-z0-9._-]', '_', base) or 'asset'
            suffix = Path(base).suffix[:16]
            stem = Path(base).stem[:max(1,120-len(suffix))] or 'asset'
            name = stem + suffix
            destination = assets/(checksum+'_'+name)
            if destination.exists() or destination.is_symlink():
                raise ValueError('Asset filename already exists with different content')
            # Link is atomic and never overwrites a concurrently imported asset.
            try:
                os.link(temporary,destination)
            except FileExistsError:
                return self.import_asset(source)
            return destination.relative_to(self.path.parent).as_posix()
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def submit(self, payload: Record, submitter: str) -> Record:
        if not isinstance(payload, dict) or not submitter.strip():
            raise ValueError('A dictionary payload and attributed submitter are required')
        id = str(uuid4())
        with self.transaction():
            self._db.execute('INSERT INTO submissions(id,payload,submitter,status,created_at) VALUES(?,?,?,?,?)',
                             (id, _json(payload), submitter, 'submitted', _now()))
            self._audit('submit', id, payload)
        return self.submission(id)

    @staticmethod
    def _submission(row: sqlite3.Row) -> Record:
        return dict(row, payload=json.loads(row['payload']))

    def submission(self, id: str) -> Record:
        row = self._db.execute('SELECT * FROM submissions WHERE id=?', (id,)).fetchone()
        if row is None:
            raise KeyError(id)
        return self._submission(row)

    def submissions(self, status: str | None = None) -> list[Record]:
        rows = self._db.execute('SELECT * FROM submissions ORDER BY rowid' if status is None else
                                'SELECT * FROM submissions WHERE status=? ORDER BY rowid',
                                () if status is None else (status,)).fetchall()
        return [self._submission(row) for row in rows]

    def _review(self, id: str, reviewer: str, status: str, note: str) -> Record:
        if not reviewer.strip():
            raise ValueError('Reviewer is required')
        with self.transaction():
            existing = self.submission(id)
            if existing['status'] == status:
                return existing
            if existing['status'] != 'submitted':
                raise ValueError('A reviewed submission cannot change outcome; submit a revision')
            self._db.execute('UPDATE submissions SET status=?,reviewer=?,note=?,reviewed_at=? WHERE id=?',
                             (status, reviewer, note, _now(), id))
            self._audit(status, id, {'reviewer': reviewer, 'note': note})
        return self.submission(id)

    def approve(self, id: str, reviewer: str, note: str = '') -> Record:
        return self._review(id, reviewer, 'approved', note)

    def reject(self, id: str, reviewer: str, note: str = '') -> Record:
        return self._review(id, reviewer, 'rejected', note)
