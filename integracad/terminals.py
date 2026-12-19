"""Terminal sidecar interchange, Siemens EPLAN XML/EDZ parsing, and batch pitch helpers.

Coordinates are always millimetres in the owning component's local coordinate frame.
Structured vendor metadata (such as EPLAN Data Portal connectionpoints.xml + part.xml)
retains explicit manufacturer provenance; manually generated or edited mappings are
always labeled manual and require engineering review.
"""
from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile

SIDECAR_FORMAT = 'IntegraCADTerminalMap'
SIDECAR_VERSION = 1

OPTIONAL_TERMINAL_FIELDS = (
    'role',
    'connector',
    'pin_number',
    'terminal_class',
    'common_group',
    'voltage_domain',
    'max_current_a',
    'conductor_range',
    'min_cross_section_mm2',
    'max_cross_section_mm2',
    'min_awg',
    'max_awg',
    'stripping_length_mm',
    'max_wire_count',
    'pinout_source',
    'mapping',
    'direction_basis',
    'review_status',
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _unit_vector(values, field='direction') -> list[float]:
    if not isinstance(values, (list, tuple)) or len(values) != 3:
        raise ValueError(f'{field} requires three finite coordinates')
    floats = [float(v) for v in values]
    if any(isinstance(v, bool) for v in values) or not all(math.isfinite(v) for v in floats):
        raise ValueError(f'{field} requires three finite coordinates')
    length = math.sqrt(sum(v * v for v in floats))
    if length == 0.0:
        raise ValueError(f'{field} cannot be zero')
    return [v / length for v in floats]


def _point3(values, field='position') -> list[float]:
    if not isinstance(values, (list, tuple)) or len(values) != 3:
        raise ValueError(f'{field} requires three finite coordinates')
    if any(isinstance(v, bool) for v in values):
        raise ValueError(f'{field} requires three finite coordinates')
    floats = [float(v) for v in values]
    if not all(math.isfinite(v) for v in floats):
        raise ValueError(f'{field} requires three finite coordinates')
    return floats


def terminal_map_digest(terminals: list[dict]) -> str:
    """Deterministic SHA-256 over normalized pin/position/direction/role list."""
    canonical = []
    for item in terminals:
        pin = str(item.get('pin', '')).strip()
        pos = [round(float(v), 6) for v in item['position']]
        direction = [round(float(v), 6) for v in _unit_vector(item.get('direction', [0.0, 0.0, 1.0]))]
        canonical.append({
            'pin': pin,
            'position': pos,
            'direction': direction,
            'role': str(item.get('role', '')),
            'terminal_class': str(item.get('terminal_class', '')),
            'common_group': str(item.get('common_group', '')),
            'voltage_domain': str(item.get('voltage_domain', '')),
        })
    canonical.sort(key=lambda entry: entry['pin'])
    payload = json.dumps(canonical, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()


def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def export_terminal_sidecar(project, part_id: str, path: str | Path | None = None) -> dict:
    """Export all CI_Terminal children of a part into a hash-bound sidecar payload."""
    part = project.get(part_id)
    props = part.get('properties', {})
    asset_sha256 = props.get('asset_sha256', '')
    if not asset_sha256 and props.get('asset_path'):
        candidate = project.path.parent / props['asset_path']
        if candidate.is_file():
            asset_sha256 = file_sha256(candidate)

    terminals = []
    seen = set()
    for record in project.list('CI_Terminal'):
        if record.get('parent_id') != part_id:
            continue
        tprops = record.get('properties', {})
        pin = str(tprops.get('pin', record.get('label', ''))).strip()
        if not pin or pin in seen:
            raise ValueError('Part terminals must have nonempty unique pin identifiers')
        seen.add(pin)
        entry = {
            'pin': pin,
            'position': _point3(tprops['position']),
            'direction': _unit_vector(tprops.get('direction', [0.0, 0.0, 1.0])),
        }
        for key in OPTIONAL_TERMINAL_FIELDS:
            if key in tprops and tprops[key] not in (None, ''):
                entry[key] = tprops[key]
        entry.setdefault('mapping', 'manual')
        entry.setdefault('direction_basis', 'manual_entered')
        entry.setdefault('review_status', 'needs_review')
        terminals.append(entry)
    terminals.sort(key=lambda item: item['pin'])

    sidecar = {
        'format': SIDECAR_FORMAT,
        'version': SIDECAR_VERSION,
        'units': 'mm',
        'coordinate_frame': 'part_local',
        'asset_sha256': asset_sha256,
        'manufacturer': str(props.get('manufacturer', '')),
        'article_number': str(props.get('article_number', props.get('part_number', ''))),
        'part_label': str(part.get('label', '')),
        'exported_at': _now(),
        'terminal_map_sha256': terminal_map_digest(terminals),
        'terminals': terminals,
    }
    if path is not None:
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(sidecar, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')
    return sidecar


def validate_terminal_sidecar(
    data: dict,
    *,
    expected_asset_sha256: str | None = None,
    allow_hash_mismatch: bool = False,
) -> dict:
    """Validate a sidecar payload and enforce optional CAD asset hash binding."""
    if not isinstance(data, dict):
        raise ValueError('Terminal metadata payload must be a JSON object')
    if data.get('units', 'mm') != 'mm':
        raise ValueError('Terminal metadata coordinates must be millimetres')
    if 'format' in data and data['format'] != SIDECAR_FORMAT:
        raise ValueError('Unsupported terminal sidecar format: ' + str(data['format']))
    if 'version' in data and data['version'] != SIDECAR_VERSION:
        raise ValueError('Unsupported terminal sidecar version: ' + str(data['version']))

    declared_hash = str(data.get('asset_sha256', '') or '').strip().lower()
    hash_mismatched = False
    if expected_asset_sha256 and declared_hash:
        if declared_hash != expected_asset_sha256.strip().lower():
            if not allow_hash_mismatch:
                raise ValueError(
                    'Terminal sidecar asset_sha256 does not match the target part CAD file; '
                    'confirm the exact part revision before importing'
                )
            hash_mismatched = True

    terminals = []
    seen = set()
    for item in data.get('terminals', []):
        if not isinstance(item, dict):
            raise ValueError('Each terminal entry must be an object')
        pin = str(item.get('pin', '')).strip()
        if not pin or pin in seen:
            raise ValueError('Terminal pin identifiers must be nonempty and unique')
        if item.get('direction') is None:
            raise ValueError('Source terminal ' + pin + ' has no direction; use Place Terminal to confirm a manual direction')
        pos = _point3(item['position'])
        direction = _unit_vector(item['direction'])
        entry = dict(item, pin=pin, position=pos, direction=direction)
        if hash_mismatched:
            entry['review_status'] = 'needs_review'
            entry['hash_mismatch_override'] = True
        terminals.append(entry)
        seen.add(pin)

    result = dict(data)
    result['units'] = 'mm'
    result['terminals'] = terminals
    result['terminal_map_sha256'] = terminal_map_digest(terminals)
    result['hash_mismatched'] = hash_mismatched
    return result


def _parse_optional_float(value: str | None) -> float | None:
    if value is None or str(value).strip() == '':
        return None
    n = float(value)
    return n if math.isfinite(n) else None


def _parse_eplan_xml_bytes(cp_bytes: bytes, part_bytes: bytes | None = None, *, source_name: str = '') -> dict:
    """Parse EPLAN PartsManagement connectionpoints.xml (+ optional part.xml)."""
    cp_root = ET.fromstring(cp_bytes)
    units = (cp_root.attrib.get('length-unit') or 'mm').strip().lower()
    if units != 'mm':
        raise ValueError(f'EPLAN connectionpoints length-unit must be mm, got {units!r}')

    term_node = cp_root.find('.//terminal')
    cp_name = term_node.attrib.get('P_PART_TERMINAL_NAME', '') if term_node is not None else ''
    cp_changed = term_node.attrib.get('P_PART_TERMINAL_LASTCHANGE', '') if term_node is not None else ''

    func_lookup: dict[tuple[str, str], dict] = {}
    manufacturer = ''
    article_number = ''
    part_label = cp_name
    if part_bytes:
        pt_root = ET.fromstring(part_bytes)
        part_el = pt_root.find('.//part')
        if part_el is not None:
            manufacturer = part_el.attrib.get('P_ARTICLE_MANUFACTURER', '') or ''
            article_number = (
                part_el.attrib.get('P_ARTICLE_ORDERNR', '')
                or part_el.attrib.get('P_ARTICLE_TYPENR', '')
                or part_el.attrib.get('P_ARTICLE_PARTNR', '').removeprefix('SIE.')
            )
            part_label = part_el.attrib.get('P_ARTICLE_TYPENR', '') or article_number or part_label
        for ft in pt_root.findall('.//functiontemplate'):
            tnr = (ft.attrib.get('terminalNr') or '').strip()
            cdes = (ft.attrib.get('connectionDesignation') or '').strip()
            desc = (ft.attrib.get('connectiondescription') or '').strip()
            if tnr or cdes:
                func_lookup[(tnr, cdes)] = {
                    'description': desc,
                    'safety_relevant': ft.attrib.get('safetyrelevant') == '1',
                }

    positions = cp_root.findall('.//terminalPosition')
    if not positions:
        raise ValueError('No <terminalPosition> entries found in EPLAN connectionpoints XML')

    terminals = []
    seen = set()
    for pos_el in positions:
        a = pos_el.attrib
        tag = (a.get('devicetag') or '').strip()
        name = (a.get('name') or '').strip()
        pin = f'{tag}:{name}' if tag and name else (name or tag)
        if not pin:
            raise ValueError('EPLAN terminalPosition is missing pin name/devicetag')
        if pin in seen:
            raise ValueError(f'Duplicate EPLAN terminal pin identifier: {pin}')
        seen.add(pin)

        xyz = _point3([float(a['xpos']), float(a['ypos']), float(a['zpos'])])
        vec = _unit_vector([float(a['xdir']), float(a['ydir']), float(a['zdir'])])

        fn_info = func_lookup.get((tag, name), {})
        role = fn_info.get('description', '')
        min_mm2 = _parse_optional_float(a.get('mincrosssection'))
        max_mm2 = _parse_optional_float(a.get('maxcrosssection'))
        min_awg = (a.get('mincrosssectionawg') or '').strip()
        max_awg = (a.get('maxcrosssectionawg') or '').strip()
        strip_mm = _parse_optional_float(a.get('strippinglength'))
        max_wires = int(a['maxwirecount']) if a.get('maxwirecount') and a['maxwirecount'].isdigit() else None

        conductor_range = {}
        if min_mm2 is not None:
            conductor_range['min_mm2'] = min_mm2
        if max_mm2 is not None:
            conductor_range['max_mm2'] = max_mm2
        if min_awg:
            conductor_range['min_awg'] = min_awg
        if max_awg:
            conductor_range['max_awg'] = max_awg
        if strip_mm is not None:
            conductor_range['stripping_length_mm'] = strip_mm
        if max_wires is not None:
            conductor_range['max_wire_count'] = max_wires

        entry = {
            'pin': pin,
            'connector': tag,
            'pin_number': name,
            'position': xyz,
            'direction': vec,
            'role': role,
            'mapping': 'metadata',
            'direction_basis': 'metadata_supplied',
            'review_status': 'needs_review',
            'pinout_source': {
                'format': 'EPLAN.PartsManagement',
                'source': source_name or cp_name,
                'last_change': cp_changed,
            },
        }
        if conductor_range:
            entry['conductor_range'] = conductor_range
        if min_mm2 is not None:
            entry['min_cross_section_mm2'] = min_mm2
        if max_mm2 is not None:
            entry['max_cross_section_mm2'] = max_mm2
        if min_awg:
            entry['min_awg'] = min_awg
        if max_awg:
            entry['max_awg'] = max_awg
        if strip_mm is not None:
            entry['stripping_length_mm'] = strip_mm
        if max_wires is not None:
            entry['max_wire_count'] = max_wires
        if fn_info.get('safety_relevant'):
            entry['terminal_class'] = 'safety'
        terminals.append(entry)

    return {
        'format': SIDECAR_FORMAT,
        'version': SIDECAR_VERSION,
        'units': 'mm',
        'coordinate_frame': 'part_local',
        'source_format': 'eplan_partxml',
        'manufacturer': manufacturer or ('Siemens' if cp_name.startswith('SIE.') else ''),
        'article_number': article_number,
        'part_label': part_label,
        'source_revision': cp_changed,
        'terminal_map_sha256': terminal_map_digest(terminals),
        'terminals': terminals,
    }


def parse_eplan_partxml(connectionpoints_path: str | Path, part_xml_path: str | Path | None = None) -> dict:
    """Parse an unpacked EPLAN connectionpoints.xml (auto-detecting sibling *.part.xml)."""
    cp_path = Path(connectionpoints_path)
    if cp_path.is_dir():
        matches = sorted(cp_path.rglob('*.connectionpoints.xml'))
        if not matches:
            raise ValueError('No *.connectionpoints.xml found in directory: ' + str(cp_path))
        cp_path = matches[0]
    if not cp_path.is_file():
        raise ValueError('EPLAN connectionpoints XML file not found: ' + str(cp_path))

    part_bytes = None
    if part_xml_path is not None:
        pt_path = Path(part_xml_path)
        if not pt_path.is_file():
            raise ValueError('EPLAN part XML file not found: ' + str(pt_path))
        part_bytes = pt_path.read_bytes()
    else:
        siblings = sorted(cp_path.parent.glob('*.part.xml'))
        if len(siblings) == 1:
            part_bytes = siblings[0].read_bytes()
        elif len(siblings) > 1:
            # Prefer a sibling matching the prefix before '.connectionpoints.xml'
            prefix = cp_path.name.split('.')[0:2]
            matched = next((s for s in siblings if s.name.startswith('.'.join(prefix)[:11])), siblings[0])
            part_bytes = matched.read_bytes()

    return _parse_eplan_xml_bytes(cp_path.read_bytes(), part_bytes, source_name=cp_path.name)


def parse_eplan_edz(edz_path: str | Path) -> dict:
    """Parse a zipped EPLAN Data Portal .edz archive containing connectionpoints.xml."""
    path = Path(edz_path)
    if not path.is_file():
        raise ValueError('EPLAN .edz archive not found: ' + str(path))
    try:
        with ZipFile(path) as archive:
            names = archive.namelist()
            cp_names = sorted(n for n in names if n.lower().endswith('.connectionpoints.xml'))
            if not cp_names:
                raise ValueError('EPLAN .edz archive contains no *.connectionpoints.xml')
            pt_names = sorted(n for n in names if n.lower().endswith('.part.xml'))
            cp_bytes = archive.read(cp_names[0])
            pt_bytes = archive.read(pt_names[0]) if pt_names else None
            return _parse_eplan_xml_bytes(cp_bytes, pt_bytes, source_name=f'{path.name}:{cp_names[0]}')
    except BadZipFile as exc:
        raise ValueError('Invalid EPLAN .edz ZIP archive') from exc


def load_terminal_metadata_file(path: str | Path) -> dict:
    """Load terminal metadata from IntegraCAD JSON, EPLAN XML, or EPLAN .edz archive."""
    p = Path(path)
    low = p.name.lower()
    if p.is_dir() or low.endswith('.xml'):
        return parse_eplan_partxml(p)
    if low.endswith('.edz'):
        return parse_eplan_edz(p)
    if low.endswith('.json'):
        return json.loads(p.read_text(encoding='utf-8'))
    raise ValueError('Unsupported terminal metadata file format (expected .json, .xml, or .edz): ' + p.name)


def generate_pitch_array_terminals(
    pin_names: list[str],
    start_position: list[float],
    end_position: list[float],
    direction: list[float],
    *,
    role: str = '',
    terminal_class: str = '',
    common_group: str = '',
    voltage_domain: str = '',
    pinout_source: str = '',
) -> list[dict]:
    """Generate linearly interpolated local-frame mm coordinates across a pin row.

    Useful for manual mapping of terminal strips, PLC removable terminal blocks,
    and contactor rows without opening one modal dialog per pin.
    """
    cleaned = [str(p).strip() for p in pin_names if str(p).strip()]
    if not cleaned:
        raise ValueError('Provide at least one nonempty pin name')
    if len(set(cleaned)) != len(cleaned):
        raise ValueError('Pitch-array pin names must be unique')
    p0 = _point3(start_position, 'start_position')
    p1 = _point3(end_position, 'end_position')
    vec = _unit_vector(direction, 'direction')
    count = len(cleaned)
    result = []
    for index, pin in enumerate(cleaned):
        t = 0.0 if count == 1 else index / (count - 1)
        pos = [round(p0[i] + t * (p1[i] - p0[i]), 4) for i in range(3)]
        entry = {
            'pin': pin,
            'position': pos,
            'direction': list(vec),
            'role': role,
            'mapping': 'manual',
            'direction_basis': 'manual_entered',
            'review_status': 'needs_review',
        }
        if terminal_class:
            entry['terminal_class'] = terminal_class
        if common_group:
            entry['common_group'] = common_group
        if voltage_domain:
            entry['voltage_domain'] = voltage_domain
        if pinout_source:
            entry['pinout_source'] = pinout_source
        result.append(entry)
    return result
