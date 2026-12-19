"""Shared CAD prototypes with project-local assets and independent identities.

Publishing copies an explicitly selected CAD file; it never moves the original
or executes/imports its contents. Terminals remain in the part coordinate frame.
A content/manufacturer/article key makes repeated transfers idempotent. Publish
new revisions deliberately: matching keys retain the first published metadata.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from .project import ProjectStore
from .terminals import terminal_map_digest

_ALLOWED = {'.step', '.stp', '.iges', '.igs', '.fcstd'}


def _safe_path(path: Path) -> Path:
    """Refuse symlink traversal before resolving an operator-chosen path."""
    path = path.absolute()
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise ValueError('Library paths must not traverse symlinks')
    return path


def _directory(value) -> Path:
    path = _safe_path(Path(value))
    if path.exists() and not path.is_dir():
        raise ValueError('Choose a library directory, not a file')
    _safe_path(path / 'library.sqlite')
    return path


def _asset(store, properties) -> Path:
    value = properties.get('asset_path')
    if not isinstance(value, str) or not value:
        raise ValueError('Part has no managed CAD asset')
    relative = Path(value)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('CAD asset must use a project-relative path')
    path = _safe_path(store.path.parent / relative)
    if not path.is_file() or path.suffix.lower() not in _ALLOWED:
        raise ValueError('Require a regular STEP, IGES or FCStd asset')
    # Reject mislabeled documents/executables before any destination is made.
    with path.open('rb') as stream:
        head = stream.read(4096)
    if path.suffix.lower() in ('.step', '.stp'):
        valid = b'ISO-10303-21;' in head[:256].upper()
    elif path.suffix.lower() in ('.iges', '.igs'):
        line = head.splitlines()[0] if head else b''
        valid = len(line) >= 73 and line[72:73] in (b'S', b'G') and b'\0' not in line
    else:
        try:
            with ZipFile(path) as archive:
                valid = 'Document.xml' in archive.namelist()
        except (BadZipFile, OSError):
            valid = False
    if not valid:
        raise ValueError('File contents do not identify the selected CAD format')
    return path


def _hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def _terminals(store, part_id):
    result, pins = [], set()
    for record in store.list('CI_Terminal'):
        if record['parent_id'] != part_id:
            continue
        props = json.loads(json.dumps(record['properties'], allow_nan=False))
        pin = props.get('pin', record['label'])
        if not isinstance(pin, str) or not pin.strip() or pin in pins:
            raise ValueError('Library terminal pins must be nonempty and unique')
        pins.add(pin)
        props['pin'] = pin
        for name, default in [('position', None), ('direction', [0, 0, 1])]:
            value = props.get(name, default)
            if (not isinstance(value, (list, tuple)) or len(value) != 3
                    or not all(isinstance(x, (int, float)) and not isinstance(x, bool)
                               and math.isfinite(x) for x in value)):
                raise ValueError('Terminal ' + name + ' requires three finite coordinates')
            props[name] = [float(x) for x in value]
        length = math.sqrt(sum(x*x for x in props['direction']))
        if length == 0:
            raise ValueError('Terminal direction cannot be zero')
        props['direction'] = [x/length for x in props['direction']]
        # Old template/instance IDs are not new-project references.
        for key in ('library_terminal_id', 'terminal_id', 'source_path'):
            props.pop(key, None)
        result.append((record['label'], props))
    return result


def _transfer(source, part_id, target, *, update_terminals: bool = False):
    part = source.get(part_id)
    if part['kind'] != 'CI_LibraryPart':
        raise ValueError('Choose a CI_LibraryPart prototype to transfer')
    asset = _asset(source, part['properties'])
    terminals = _terminals(source, part_id)
    terminal_sha = terminal_map_digest([props for _, props in terminals])
    checksum = _hash(asset)
    identity = json.dumps([checksum, part['properties'].get('manufacturer', ''),
                           part['properties'].get('article_number', part['properties'].get('part_number', ''))],
                          ensure_ascii=False, sort_keys=True)
    key = hashlib.sha256(identity.encode()).hexdigest()
    with target.transaction():
        existing = next((item for item in target.list('CI_LibraryPart')
                         if item['properties'].get('global_library_key') == key), None)
        if existing:
            # An idempotent transfer must not claim success for a missing asset.
            existing_asset = _asset(target, existing['properties'])
            if _hash(existing_asset) != checksum:
                raise ValueError('Existing managed library asset was modified; restore or publish a new revision')
            existing_terms = [t for t in target.list('CI_Terminal') if t.get('parent_id') == existing['id']]
            existing_sha = terminal_map_digest([t['properties'] for t in existing_terms])
            if not update_terminals or existing_sha == terminal_sha:
                return existing
            # Explicitly update prototype terminals while preserving IDs for matching pins.
            by_pin = {t['properties'].get('pin', t['label']): t for t in existing_terms}
            incoming_pins = set()
            for label, props in terminals:
                pin = props['pin']
                incoming_pins.add(pin)
                if pin in by_pin:
                    target.update(by_pin[pin]['id'], props)
                    if label != by_pin[pin]['label']:
                        target.rename(by_pin[pin]['id'], label)
                else:
                    target.create('CI_Terminal', label, props, existing['id'])
            for pin, old in by_pin.items():
                if pin not in incoming_pins:
                    target.delete(old['id'])
            next_version = int(existing['properties'].get('terminal_map_version', 1)) + 1
            return target.update(existing['id'], {
                'terminal_map_sha256': terminal_sha,
                'terminal_map_version': next_version,
            })
        properties = json.loads(json.dumps(part['properties'], allow_nan=False))
        for field in ('asset_path', 'position', 'rotation', 'layout', 'library_part_id'):
            properties.pop(field, None)
        if 'mounting' in properties:
            properties['library_mounting'] = properties.pop('mounting')
        properties['asset_path'] = target.import_asset(asset)
        if _hash(target.path.parent / properties['asset_path']) != checksum:
            raise ValueError('CAD source changed during transfer; retry with a stable file')
        properties.update(
            global_library_key=key,
            asset_sha256=checksum,
            terminal_map_sha256=terminal_sha,
            terminal_map_version=1,
        )
        created = target.create('CI_LibraryPart', part['label'], properties)
        for label, props in terminals:
            target.create('CI_Terminal', label, props, created['id'])
        return created


def _validated_part(project, part_id):
    part = project.get(part_id)
    if part['kind'] != 'CI_LibraryPart':
        raise ValueError('Choose a CI_LibraryPart prototype to transfer')
    _asset(project, part['properties'])
    _terminals(project, part_id)
    return part


def publish_part(project, part_id, library_directory, *, update_terminals: bool = False):
    """Copy a project prototype and terminal metadata into the chosen library."""
    _validated_part(project, part_id)
    directory = _directory(library_directory)
    if directory / 'library.sqlite' == project.path:
        return project.get(part_id)
    with ProjectStore(directory / 'library.sqlite') as library:
        return _transfer(project, part_id, library, update_terminals=update_terminals)


def list_parts(library_directory):
    """List shared prototypes; a nonexistent library is empty, not created."""
    directory = _directory(library_directory)
    if not (directory / 'library.sqlite').is_file():
        return []
    with ProjectStore(directory / 'library.sqlite') as library:
        return library.list('CI_LibraryPart')


def import_part(project, library_directory, part_id, *, update_terminals: bool = False):
    """Copy a shared prototype into a portable project; never share live UUIDs."""
    directory = _directory(library_directory)
    database = directory / 'library.sqlite'
    if not database.is_file():
        raise ValueError('Selected global library has no library.sqlite')
    if database == project.path:
        return _validated_part(project, part_id)
    with ProjectStore(database) as library:
        return _transfer(library, part_id, project, update_terminals=update_terminals)
