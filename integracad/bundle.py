"""Complete portable project ZIPs with explicit local assets and safe extraction.

Exports only the project database, referenced project assets, and files explicitly
selected by the caller. It never sweeps home directories or reference libraries.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path,PurePosixPath
import shutil
import sqlite3
import stat
import tempfile
from zipfile import ZipFile,ZIP_DEFLATED,BadZipFile

from .portable import project_id

MANIFEST='integracad-project.json'
MAX_FILES=10000
MAX_TOTAL=2*1024*1024*1024
MAX_FILE=512*1024*1024


def _name(value):
    if not isinstance(value,str) or not value or '\\' in value or ':' in value or '\x00' in value:
        raise ValueError('Unsafe bundle path')
    path=PurePosixPath(value)
    if not path.parts or path.is_absolute() or any(p in ('..','.') for p in path.parts) or path.as_posix()!=value:
        raise ValueError('Unsafe bundle path')
    return value


def _local_file(base,value):
    value=Path(value)
    candidate=value if value.is_absolute() else base/value
    try:relative=candidate.relative_to(base).as_posix()
    except ValueError as exc:raise ValueError('Bundle files must be within the project directory') from exc
    _name(relative)
    if any(p.is_symlink() for p in (candidate,*candidate.parents)) or not candidate.is_file():
        raise ValueError('Bundle files must be regular files without symlink paths')
    return relative,candidate


def export_bundle(store,path,files=()):
    """Create a new ZIP from an online database backup and selected local files.

    Save the FCStd document before calling so its embedded state matches the live
    database. files may include that saved FCStd and other explicit project-local
    drawings. Referenced asset_path values are included automatically.
    """
    path=Path(path).absolute()
    if path.exists() or path.is_symlink():raise ValueError('Bundle destination must be a new file')
    base=store.path.parent
    selected={}
    for value in files:
        name,source=_local_file(base,value);selected[name]=source
    for record in store.list():
        props=record.get('properties',{})
        for key,value in props.items():
            if (key=='asset_path' or key.endswith('_asset_path')) and isinstance(value,str) and value:
                name,source=_local_file(base,value);selected[name]=source
    database_name=_name(store.path.name)
    if database_name==MANIFEST or MANIFEST in selected or database_name in selected:
        raise ValueError('Selected files collide with the project database or manifest')
    identity=project_id(store)
    path.parent.mkdir(parents=True,exist_ok=True)
    staging=None
    try:
        with tempfile.TemporaryDirectory(prefix='integracad-bundle-') as temporary:
            backup=store.backup(Path(temporary)/database_name)
            selected[database_name]=backup
            if len(selected)>MAX_FILES or sum(p.stat().st_size for p in selected.values())>MAX_TOTAL:
                raise ValueError('Project bundle exceeds supported size limits')
            fd,name=tempfile.mkstemp(dir=path.parent,prefix='.project-bundle-')
            os.close(fd);staging=Path(name)
            entries=[];total=0
            with ZipFile(staging,'w',compression=ZIP_DEFLATED,allowZip64=True) as archive:
                for name,source in sorted(selected.items()):
                    if source.stat().st_size>MAX_FILE:raise ValueError('Individual bundle file exceeds 512 MiB')
                    checksum=hashlib.sha256();size=0
                    with source.open('rb') as reader,archive.open(name,'w') as writer:
                        for block in iter(lambda:reader.read(1024*1024),b''):
                            size+=len(block);total+=len(block)
                            if size>MAX_FILE or total>MAX_TOTAL:raise ValueError('Project bundle exceeds supported size limits')
                            checksum.update(block);writer.write(block)
                    entries.append({'path':name,'size':size,'sha256':checksum.hexdigest()})
                manifest={'format':'IntegraCADProjectBundle','version':1,'database':database_name,'project_id':identity,'files':entries}
                archive.writestr(MANIFEST,json.dumps(manifest,sort_keys=True,allow_nan=False))
            with staging.open('rb') as stream:os.fsync(stream.fileno())
            try:os.link(staging,path)
            except FileExistsError as exc:raise ValueError('Bundle destination already exists') from exc
        return path
    finally:
        if staging is not None:staging.unlink(missing_ok=True)


def import_bundle(path,destination):
    """Validate completely, then create a new project directory; never execute CAD."""
    path=Path(path)
    if not path.is_file() or path.is_symlink():raise ValueError('Bundle must be a regular ZIP file')
    destination=Path(destination).absolute()
    if destination.exists() or destination.is_symlink():raise ValueError('Import destination must not exist')
    destination.parent.mkdir(parents=True,exist_ok=True)
    temporary=None
    try:
        with ZipFile(path) as archive:
            entries=archive.infolist();names=[item.filename for item in entries]
            if len(entries)>MAX_FILES+1 or len(set(names))!=len(names):raise ValueError('Duplicate or excessive bundle entries')
            if MANIFEST not in names:raise ValueError('Project manifest missing')
            total=0
            for item in entries:
                _name(item.filename)
                mode=(item.external_attr>>16)&0xffff
                if item.is_dir() or stat.S_ISLNK(mode) or (stat.S_IFMT(mode) not in (0,stat.S_IFREG)):
                    raise ValueError('Bundle entries must be regular files, not links or directories')
                if item.flag_bits&1:raise ValueError('Encrypted project bundles are unsupported')
                if item.file_size>MAX_FILE:raise ValueError('Individual bundle file exceeds 512 MiB')
                total+=item.file_size
            if total>MAX_TOTAL:raise ValueError('Project bundle exceeds 2 GiB')
            manifest_info=archive.getinfo(MANIFEST)
            if manifest_info.file_size>1024*1024:raise ValueError('Manifest exceeds 1 MiB')
            from .portable import _pairs,_constant
            manifest=json.loads(archive.read(MANIFEST),object_pairs_hook=_pairs,parse_constant=_constant)
            if not isinstance(manifest,dict) or set(manifest)!={'format','version','database','project_id','files'}:
                raise ValueError('Invalid bundle manifest')
            if manifest['format']!='IntegraCADProjectBundle' or type(manifest['version']) is not int or manifest['version']!=1:
                raise ValueError('Unsupported project bundle')
            from .portable import _uuid
            _uuid(manifest['project_id'],'project_id')
            database_name=_name(manifest['database'])
            if '/' in database_name or database_name==MANIFEST:raise ValueError('Invalid project database path')
            if not isinstance(manifest['files'],list):raise ValueError('Invalid bundle file inventory')
            declared={}
            for item in manifest['files']:
                if not isinstance(item,dict) or set(item)!={'path','size','sha256'}:raise ValueError('Invalid bundle inventory entry')
                name=_name(item['path'])
                if name in declared or type(item['size']) is not int or item['size']<0 or not isinstance(item['sha256'],str) or len(item['sha256'])!=64:
                    raise ValueError('Invalid or duplicate inventory entry')
                declared[name]=item
            if set(declared)!=set(names)-{MANIFEST} or database_name not in declared:
                raise ValueError('Archive and manifest inventory disagree')
            temporary=Path(tempfile.mkdtemp(dir=destination.parent,prefix='.integracad-import-'))
            for name,item in declared.items():
                target=temporary/name;target.parent.mkdir(parents=True,exist_ok=True)
                checksum=hashlib.sha256();size=0
                with archive.open(name) as reader,target.open('xb') as writer:
                    for block in iter(lambda:reader.read(1024*1024),b''):
                        size+=len(block)
                        if size>item['size'] or size>MAX_FILE:raise ValueError('Extracted file exceeds declared size')
                        checksum.update(block);writer.write(block)
                if size!=item['size'] or checksum.hexdigest()!=item['sha256']:
                    raise ValueError('Bundle file corruption detected: '+name)
            database=temporary/database_name
            connection=sqlite3.connect(database.as_uri()+'?mode=ro',uri=True)
            try:
                connection.execute('PRAGMA trusted_schema=OFF')
                if connection.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise ValueError('Project database integrity failed')
                schema=connection.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
                identity=connection.execute("SELECT value FROM metadata WHERE key='project_uuid'").fetchone()
                if not schema or json.loads(schema[0])!=1 or not identity or json.loads(identity[0])!=manifest['project_id']:
                    raise ValueError('Project database does not match the manifest')
            finally:connection.close()
            # os.rename refuses a nonempty existing directory; exclusive creation
            # first also protects empty pre-existing user directories from replacement.
            destination.mkdir(exist_ok=False)
            try:
                for child in temporary.iterdir():os.rename(child,destination/child.name)
            except BaseException:
                shutil.rmtree(destination)
                raise
            temporary.rmdir();temporary=None
            return destination/database_name
    except (BadZipFile,KeyError,TypeError,sqlite3.Error,UnicodeError,RecursionError) as exc:
        raise ValueError('Invalid portable project bundle') from exc
    finally:
        if temporary is not None:shutil.rmtree(temporary)
