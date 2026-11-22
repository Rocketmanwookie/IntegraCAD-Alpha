"""Per-document stores and reversible CAD/database edits.

Each FCStd embeds a project snapshot. Linked SQLite remains the live project;
reopening a diverged saved document requires explicit reconciliation.
"""
from contextlib import contextmanager
import json
import math
from pathlib import Path

_stores = {}
_busy = set()
_deleting = {}
_observer = None


def marker(doc):
    return doc.getObject('IntegraCADProjectState')


def equivalent_snapshots(left,right):
    """Compare design state semantically; serialization order is not a change."""
    def canonical(snapshot):
        return dict(snapshot,objects=sorted(snapshot['objects'],key=lambda r:r['id']),
                    connections=sorted(snapshot['connections'],key=lambda r:r['id']))
    return canonical(left)==canonical(right)


def ensure_observer():
    """Register the FreeCAD document observer once so direct FCStd opens stay synced."""
    global _observer
    import FreeCAD as App
    if _observer is None:
        _observer = Observer()
        App.addDocumentObserver(_observer)
    return _observer


def snapshot_diff(db_snapshot, embedded_snapshot):
    """Compare database and embedded FCStd snapshots for bounded divergence recovery."""
    db_objs = {r['id']: r for r in db_snapshot.get('objects', [])}
    emb_objs = {r['id']: r for r in embedded_snapshot.get('objects', [])}
    db_conns = {c['id']: c for c in db_snapshot.get('connections', [])}
    emb_conns = {c['id']: c for c in embedded_snapshot.get('connections', [])}
    return {
        'equivalent': equivalent_snapshots(db_snapshot, embedded_snapshot),
        'added_in_db': sorted(set(db_objs) - set(emb_objs)),
        'removed_in_db': sorted(set(emb_objs) - set(db_objs)),
        'modified_objects': sorted(k for k in set(db_objs).intersection(emb_objs) if db_objs[k] != emb_objs[k]),
        'added_connections_in_db': sorted(set(db_conns) - set(emb_conns)),
        'removed_connections_in_db': sorted(set(emb_conns) - set(db_conns)),
        'modified_connections': sorted(k for k in set(db_conns).intersection(emb_conns) if db_conns[k] != emb_conns[k]),
    }


def _resolve_db_candidate(doc, state):
    candidate = Path(state.DatabasePath)
    relocated = False
    if doc.FileName:
        local = Path(doc.FileName).parent / candidate.name
        if local.exists():
            if local != candidate:
                relocated = True
            candidate = local
    return candidate, relocated


def attach(doc, project_store):
    from integracad.portable import project_id
    project_id(project_store)
    _busy.add(doc.Name)
    try:
        state = marker(doc)
        if state is None:
            state = doc.addObject('App::FeaturePython','IntegraCADProjectState')
            state.Label = 'IntegraCAD Project State'
            state.addProperty('App::PropertyString','DatabasePath','IntegraCAD')
            state.addProperty('App::PropertyString','Snapshot','IntegraCAD')
        state.DatabasePath = str(project_store.path)
        state.Snapshot = json.dumps(project_store.snapshot(),sort_keys=True)
        if state.ViewObject is not None:
            state.ViewObject.Visibility = False
        _stores[doc.Name] = project_store
        doc.UndoMode = 1
        ensure_observer()
    finally:
        _busy.discard(doc.Name)


def store_for(doc):
    if doc is None:
        raise ValueError('Open an IntegraCAD project first')
    ensure_observer()
    if doc.Name in _stores:
        return _stores[doc.Name]
    state = marker(doc)
    if state is None:
        raise ValueError('This document is not linked to an IntegraCAD project')
    from integracad.project import ProjectStore
    candidate, relocated = _resolve_db_candidate(doc, state)
    embedded = json.loads(state.Snapshot)
    exists = candidate.exists()
    project_store = ProjectStore(candidate)
    if not exists:
        project_store.replace_snapshot(embedded)
    elif not equivalent_snapshots(project_store.snapshot(),embedded):
        project_store.close()
        raise ValueError('Saved CAD snapshot differs from its database. Open the project database explicitly to reconcile; no data was overwritten.')
    if relocated:
        _busy.add(doc.Name)
        try:
            state.DatabasePath = str(candidate)
        finally:
            _busy.discard(doc.Name)
    _stores[doc.Name] = project_store
    return project_store


def reconcile_restore_embedded(doc):
    """Backup the live SQLite database, then restore the document's embedded snapshot."""
    from datetime import datetime, timezone
    from integracad.project import ProjectStore
    state = marker(doc)
    if state is None:
        raise ValueError('This document is not linked to an IntegraCAD project')
    candidate, _ = _resolve_db_candidate(doc, state)
    embedded = json.loads(state.Snapshot)
    project_store = ProjectStore(candidate)
    backup_path = None
    if candidate.exists():
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        backup_path = candidate.parent / f'{candidate.stem}.pre-reconcile-{stamp}{candidate.suffix}'
        project_store.backup(backup_path)
    diff = snapshot_diff(project_store.snapshot(), embedded)
    project_store.replace_snapshot(embedded)
    project_store.set_metadata('last_reconciliation', {
        'mode': 'restore_embedded',
        'backup_path': str(backup_path) if backup_path else '',
        'diff': diff,
    })
    attach(doc, project_store)
    return {'mode': 'restore_embedded', 'backup_path': str(backup_path) if backup_path else '', 'diff': diff}


def reconcile_use_database(doc):
    """Bind the authoritative SQLite database and return its snapshot for CAD rebuild."""
    from integracad.project import ProjectStore
    state = marker(doc)
    if state is None:
        raise ValueError('This document is not linked to an IntegraCAD project')
    candidate, _ = _resolve_db_candidate(doc, state)
    if not candidate.exists():
        raise ValueError('Project database not found: ' + str(candidate))
    embedded = json.loads(state.Snapshot)
    project_store = ProjectStore(candidate)
    diff = snapshot_diff(project_store.snapshot(), embedded)
    attach(doc, project_store)
    return {'mode': 'use_database', 'database_path': str(candidate), 'diff': diff, 'store': project_store}


def _deleted_descendants(records, deleted):
    """Use database ownership, including domain-only descendants."""
    removed = set() if deleted is None else {deleted}
    changed = True
    while changed:
        changed = False
        for record in records:
            if record.get('parent_id') in removed and record['id'] not in removed:
                removed.add(record['id'])
                changed = True
    return removed


def _route_properties(doc,props):
    """Read actual Cables points in world millimetres without wiping persisted routes."""
    name=props.get('cables_object')
    if not name:return {}
    route=doc.getObject(name)
    if route is None:
        # Preserve persisted route coordinates across DB-only reopens or missing addon.
        if props.get('route_points_mm'):
            return dict(
                route_status='unrebuilt_missing_cad_route',
                route_points_mm=props['route_points_mm'],
                length_m=props.get('length_m'),
            )
        return dict(route_status='unresolved_missing_route',route_points_mm=[],length_m=None)
    if not hasattr(route,'Points') or not hasattr(route,'getGlobalPlacement'):
        raise ValueError('Linked Cables route lacks editable route-point geometry')
    placement=route.getGlobalPlacement()
    points=[]
    for point in route.Points:
        world=placement.multVec(point)
        values=[float(world.x),float(world.y),float(world.z)]
        if not all(math.isfinite(value) for value in values):
            raise ValueError('Cables route coordinates must be finite')
        points.append(values)
    if len(points)<2:raise ValueError('Cables routes require at least two points')
    from .integrations import route_length_mm
    return dict(route_points_mm=points,length_m=route_length_mm(points)/1000,route_status='routed')


def _cad_snapshot(doc, project_store, deleted=None):
    snapshot = project_store.snapshot()
    original = {r['id']:r for r in snapshot['objects']}
    removed = _deleted_descendants(snapshot['objects'],deleted)
    removed.update(_deleting.get(getattr(doc,'Name',''),set()))
    # Signals, circuits and other domain records need not have CAD objects.
    # Only an explicit native deletion removes them, never absence in doc.Objects.
    records = {key:value for key,value in original.items() if key not in removed}
    seen = set()
    for obj in doc.Objects:
        identity = getattr(obj,'IntegraID',None)
        if not identity or identity in removed:
            continue
        if identity in seen:
            raise ValueError('Multiple CAD objects have the same IntegraCAD identity')
        seen.add(identity)
        if identity not in original:
            raise ValueError('CAD identity is not present in the linked project database')
        props = json.loads(obj.IntegraProperties)
        if obj.IntegraKind in ('CI_Wire','CI_Cable'):
            props.update(_route_properties(doc,props))
        if hasattr(obj,'Placement'):
            pos = obj.Placement.Base
            props['position'] = [pos.x,pos.y,pos.z]
            props['rotation'] = list(obj.Placement.Rotation.Q)
        parents = [p for p in obj.InList if getattr(p,'IntegraID',None) and hasattr(p,'Group') and obj in p.Group]
        if len(parents)>1:
            raise ValueError('A CAD object cannot have multiple mounting parents')
        parent_id = parents[0].IntegraID if parents else None
        records[identity] = dict(id=identity,kind=obj.IntegraKind,label=obj.Label,properties=props,parent_id=parent_id)
    ids = set(records)
    snapshot['objects'] = list(records.values())
    snapshot['connections'] = [c for c in snapshot['connections'] if c['source_id'] in ids and c['target_id'] in ids]
    for connection in snapshot['connections']:
        wire=records.get(connection['properties'].get('wire_id'))
        if wire and wire['properties'].get('cables_object'):
            for key in ('cables_object','route_points_mm','length_m','route_status'):
                if key in wire['properties']:connection['properties'][key]=wire['properties'][key]
    return snapshot


def _remove_deleted_children(doc, identities, deleting):
    """Remove owned descendants and their anonymous geometry, leaves first."""
    by_name = {}
    def visit(obj):
        if obj.Name in by_name:
            return
        by_name[obj.Name] = obj
        for child in getattr(obj,'Group',[]):
            visit(child)
    for obj in list(doc.Objects):
        if getattr(obj,'IntegraID',None) in identities:
            visit(obj)
    # Discovery is parent-first; reverse order preserves native ownership until
    # each child has been removed and includes generated envelope/marker shapes.
    for name,obj in reversed(list(by_name.items())):
        if getattr(obj,'IntegraID',None) != deleting and doc.getObject(name):
            doc.removeObject(name)


def synchronize(doc, deleted=None, refresh_endpoints=False):
    if doc.Name in _busy or not marker(doc) or getattr(doc,'Transacting',False) or getattr(doc,'Restoring',False): return
    project_store = store_for(doc)
    _busy.add(doc.Name)
    try:
        if deleted:
            _deleting.setdefault(doc.Name,set()).update(_deleted_descendants(project_store.list(),deleted))
        elif doc.Name in _deleting:
            visible={getattr(obj,'IntegraID',None) for obj in doc.Objects}
            _deleting[doc.Name].intersection_update(visible)
        if refresh_endpoints:
            from .integrations import refresh_route_endpoints
            refresh_route_endpoints(doc,project_store)
        snapshot = _cad_snapshot(doc,project_store,deleted)
        if deleted:
            removed = _deleted_descendants(project_store.list(),deleted)
            _remove_deleted_children(doc,removed,deleted)
        project_store.replace_snapshot(snapshot)
        marker(doc).Snapshot = json.dumps(project_store.snapshot(),sort_keys=True)
    finally:
        _busy.discard(doc.Name)


@contextmanager
def transaction(doc,label='IntegraCAD change'):
    project_store = store_for(doc)
    if doc.Name in _busy:
        yield project_store
        return
    _busy.add(doc.Name)
    doc.openTransaction(label)
    committed = False
    try:
        with project_store.transaction():
            yield project_store
            # Database is authoritative during a commanded change. Update
            # the snapshot within the same FreeCAD undo transaction.
            marker(doc).Snapshot = json.dumps(project_store.snapshot(),sort_keys=True)
            doc.recompute()
            doc.commitTransaction()
            committed = True
    except BaseException:
        if committed:
            doc.undo()
        else:
            doc.abortTransaction()
        raise
    finally:
        _busy.discard(doc.Name)

class Observer:
    def slotChangedObject(self,obj,prop):
        doc=obj.Document
        if prop not in ('Placement','Points','Label','Group','IntegraProperties') or doc.Name in _busy or getattr(doc,'Restoring',False):
            return
        managed=bool(getattr(obj,'IntegraID',None))
        if not managed and prop in ('Placement','Points') and marker(doc):
            try:
                managed=any(record['kind'] in ('CI_Wire','CI_Cable') and
                            record['properties'].get('cables_object')==obj.Name
                            for record in store_for(doc).list())
            except Exception as exc:
                import FreeCAD as App
                App.Console.PrintError('IntegraCAD route lookup: '+str(exc)+'\n')
        if managed:
            try:
                refresh=(prop=='Placement' and bool(getattr(obj,'IntegraID',None)) and
                         getattr(obj,'IntegraKind',None) not in ('CI_Wire','CI_Cable'))
                synchronize(doc,refresh_endpoints=refresh)
            except Exception as exc:
                import FreeCAD as App
                App.Console.PrintError('IntegraCAD synchronization: '+str(exc)+'\n')
    def slotDeletedObject(self,obj):
        if getattr(obj.Document,'Transacting',False) or getattr(obj.Document,'Restoring',False): return
        if getattr(obj,'IntegraID',None):
            try: synchronize(obj.Document,obj.IntegraID)
            except Exception as exc:
                import FreeCAD as App
                App.Console.PrintError('IntegraCAD deletion synchronization: '+str(exc)+'\n')
    def _restore(self,doc):
        if doc.Name in _busy or not marker(doc): return
        _busy.add(doc.Name)
        try:
            _deleting.pop(doc.Name,None)
            project_store = _stores.get(doc.Name)
            if project_store:
                project_store.replace_snapshot(json.loads(marker(doc).Snapshot))
        finally:
            _busy.discard(doc.Name)
    def slotUndoDocument(self,doc): self._restore(doc)
    def slotRedoDocument(self,doc): self._restore(doc)
    def _auto_attach(self,doc):
        if doc is None or getattr(doc,'Restoring',False) or doc.Name in _stores or doc.Name in _busy:
            return
        if marker(doc):
            try:
                store_for(doc)
            except Exception as exc:
                import FreeCAD as App
                App.Console.PrintError('IntegraCAD document restore: '+str(exc)+'\n')
    def slotStartSaveDocument(self,doc,filename):
        if marker(doc): synchronize(doc)
    def slotActivateDocument(self,doc):
        self._auto_attach(doc)
    def slotRecomputedDocument(self,doc):
        self._auto_attach(doc)
    def slotDeletedDocument(self,doc):
        _deleting.pop(doc.Name,None)
        project_store = _stores.pop(doc.Name,None)
        if project_store: project_store.close()
