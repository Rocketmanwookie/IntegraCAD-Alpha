"""Pure-stdlib Sourced Hardware Catalog loader and integrity validator.

Reads either a modular catalog manifest (merging subsystem JSON slices
deterministically in manifest order) or a single-file JSON catalog. Never
invents ratings, never mixes Siemens S7-1200 Classic with G2 hardware, and
enforces provenance and unresolved-review boundaries.
"""
from __future__ import annotations

import copy
import json
import math
from pathlib import Path
from typing import Any

from .panel_configurator import EXTENDED_ROLE_FACTS, _CPU_ROLES, _source

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG_MANIFEST = REPO_ROOT / 'catalogs' / 'index.json'
LEGACY_SAMPLE_CATALOG = REPO_ROOT / 'examples' / 'siemens-g2-catalog.json'

VALID_UL_STATUSES = frozenset({'UL_Listed', 'UL_Recognized', 'Unlisted', 'Unverified'})
VALID_HAZLOC_RATINGS = frozenset({'ordinary', 'Class_Div', 'Zone', 'associated_apparatus_IS', 'Unverified'})
VALID_REVIEW_STATUSES = frozenset({'needs_review', 'engineer_approved', 'blocked'})
_CAPACITY_KEYS = frozenset({'capacities', 'channel_capacity'})
_MEASUREMENT_KEYS = frozenset({'value', 'min', 'max', 'unit'})
_EXPLICIT_S7_1200_GENERATIONS = frozenset({'s7-1200 g2', 's7-1200 classic'})


class CatalogValidationError(ValueError):
    """Raised when a catalog manifest or product record violates catalog invariants."""

    def __init__(self, errors: str | list[str]):
        if isinstance(errors, str):
            self.errors = [errors]
        else:
            self.errors = list(errors)
        super().__init__('; '.join(self.errors))


def default_catalog_path() -> Path:
    """Return the default modular manifest path if present, else the legacy sample."""
    if DEFAULT_CATALOG_MANIFEST.is_file():
        return DEFAULT_CATALOG_MANIFEST
    return LEGACY_SAMPLE_CATALOG


def _reject_nonfinite(token: str) -> None:
    raise ValueError(f'Non-finite JSON constant in catalog: {token}')


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding='utf-8'), parse_constant=_reject_nonfinite)


def _check_duplicate_keys(products: list[dict[str, Any]]) -> list[str]:
    seen: dict[tuple[str, str], int] = {}
    errors: list[str] = []
    for index, product in enumerate(products):
        if not isinstance(product, dict):
            continue
        manufacturer = product.get('manufacturer')
        article = product.get('article_number', product.get('id'))
        if (
            isinstance(manufacturer, str)
            and manufacturer.strip()
            and isinstance(article, str)
            and article.strip()
        ):
            key = (manufacturer.strip().casefold(), article.strip().casefold())
            if key in seen:
                errors.append(
                    f"Duplicate product collision for ({manufacturer.strip()!r}, {article.strip()!r}) "
                    f"at index {index} (first seen at index {seen[key]})"
                )
            else:
                seen[key] = index
    return errors


def _extract_slice_products(data: Any, source_label: str) -> list[dict[str, Any]]:
    if isinstance(data, dict):
        products = data.get('products')
    elif isinstance(data, list):
        products = data
    else:
        raise CatalogValidationError(f'{source_label}: catalog payload must be an object or product list')
    if not isinstance(products, list):
        raise CatalogValidationError(f"{source_label}: 'products' must be a list")
    for idx, entry in enumerate(products):
        if not isinstance(entry, dict):
            raise CatalogValidationError(f'{source_label}: product at index {idx} must be an object')
    return products


def load_catalog(path: str | Path | None = None) -> dict[str, Any]:
    """Load a modular catalog manifest or a single-file JSON catalog.

    Returns a unified dict with at least ``description``, ``scope``, and
    ``products``. Rejects non-finite JSON constants and duplicate
    ``(manufacturer, article_number)`` collisions.
    """
    target = Path(path) if path is not None else default_catalog_path()
    data = _read_json(target)

    if isinstance(data, dict) and ('manifest_version' in data or ('files' in data and 'products' not in data)):
        version = data.get('manifest_version')
        if isinstance(version, bool) or version != 1:
            raise CatalogValidationError(f'{target}: unsupported manifest_version {version!r} (expected 1)')
        files = data.get('files')
        if not isinstance(files, list) or not files:
            raise CatalogValidationError(f"{target}: manifest 'files' must be a non-empty list of paths")

        merged: list[dict[str, Any]] = []
        seen_files: set[Path] = set()
        manifest_dir = target.resolve().parent
        for rel in files:
            if not isinstance(rel, str) or not rel.strip():
                raise CatalogValidationError(f'{target}: manifest file entry must be a non-empty string')
            slice_path = (manifest_dir / rel).resolve()
            if slice_path in seen_files:
                raise CatalogValidationError(f'{target}: duplicate manifest file entry {rel!r}')
            seen_files.add(slice_path)
            slice_data = _read_json(slice_path)
            merged.extend(copy.deepcopy(_extract_slice_products(slice_data, str(rel))))

        dup_errors = _check_duplicate_keys(merged)
        if dup_errors:
            raise CatalogValidationError(dup_errors)

        return {
            'manifest_version': version,
            'description': data.get('description', ''),
            'scope': copy.deepcopy(data.get('scope', {})) if isinstance(data.get('scope'), dict) else {},
            'source_files': list(files),
            'products': merged,
        }

    products = copy.deepcopy(_extract_slice_products(data, str(target)))
    dup_errors = _check_duplicate_keys(products)
    if dup_errors:
        raise CatalogValidationError(dup_errors)

    if isinstance(data, dict):
        result = copy.deepcopy(data)
        result.setdefault('description', '')
        result.setdefault('scope', {})
        result['products'] = products
        return result

    return {
        'description': '',
        'scope': {},
        'products': products,
    }


def _is_finite_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _check_finite_recursive(value: Any, path: str, errors: list[str]) -> None:
    if isinstance(value, bool) or value is None or isinstance(value, str):
        return
    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            errors.append(f'{path}: non-finite number {value!r}')
        return
    if isinstance(value, list):
        for idx, item in enumerate(value):
            _check_finite_recursive(item, f'{path}[{idx}]', errors)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            _check_finite_recursive(item, f'{path}.{key}', errors)


def _validate_measurement_dict(value: dict[str, Any], path: str, errors: list[str]) -> None:
    unit = value.get('unit')
    if not isinstance(unit, str) or not unit.strip():
        errors.append(f'{path}: measurement requires a non-empty unit string')
    has_value = 'value' in value
    has_min = 'min' in value
    has_max = 'max' in value
    if has_value and (has_min or has_max):
        errors.append(f'{path}: measurement must use either value or min/max interval, not both')
        return
    if has_value:
        if not _is_finite_number(value['value']):
            errors.append(f'{path}: measurement value must be a finite number')
        return
    if has_min or has_max:
        if not (has_min and has_max):
            errors.append(f'{path}: interval measurement requires both min and max')
            return
        if not (_is_finite_number(value['min']) and _is_finite_number(value['max'])):
            errors.append(f'{path}: interval min and max must be finite numbers')
            return
        if value['min'] > value['max']:
            errors.append(f'{path}: interval min ({value["min"]}) exceeds max ({value["max"]})')
        return
    errors.append(f'{path}: measurement object requires value or min/max')


def _validate_properties(props: dict[str, Any], prefix: str, errors: list[str]) -> None:
    for key, value in props.items():
        field_path = f'{prefix}.properties.{key}'
        if value is None or isinstance(value, (bool, str)):
            continue
        if isinstance(value, (int, float)):
            errors.append(
                f'{field_path}: unitless numeric rating ({value!r}) is prohibited; '
                'use {value, unit} or {min, max, unit}'
            )
            continue
        if isinstance(value, dict):
            if key in _CAPACITY_KEYS:
                if not value:
                    errors.append(f'{field_path}: capacity map must not be empty')
                for cap_key, count in value.items():
                    if not isinstance(cap_key, str) or not cap_key.strip():
                        errors.append(f'{field_path}: capacity keys must be non-empty strings')
                    if not _is_finite_number(count) or not float(count).is_integer() or count < 0:
                        errors.append(f'{field_path}.{cap_key}: channel count must be a non-negative whole number')
            elif any(k in value for k in _MEASUREMENT_KEYS):
                _validate_measurement_dict(value, field_path, errors)
            continue
        if isinstance(value, list):
            for idx, item in enumerate(value):
                item_path = f'{field_path}[{idx}]'
                if isinstance(item, (int, float)) and not isinstance(item, bool):
                    errors.append(
                        f'{item_path}: unitless numeric element ({item!r}) is prohibited; use {{value, unit}}'
                    )
                elif isinstance(item, dict) and any(k in item for k in _MEASUREMENT_KEYS):
                    _validate_measurement_dict(item, item_path, errors)


def _ul_containers(product: dict[str, Any]) -> list[dict[str, Any]]:
    containers: list[dict[str, Any]] = [product]
    if isinstance(product.get('certification'), dict):
        containers.append(product['certification'])
    props = product.get('properties')
    if isinstance(props, dict):
        containers.append(props)
        if isinstance(props.get('certification'), dict):
            containers.append(props['certification'])
    return containers


def _first_present(containers: list[dict[str, Any]], keys: tuple[str, ...]) -> tuple[bool, Any]:
    for container in containers:
        for key in keys:
            if key in container and container[key] is not None:
                return True, container[key]
    return False, None


def _any_true(containers: list[dict[str, Any]], key: str) -> bool:
    return any(container.get(key) is True for container in containers)


def _is_ambiguous_s7_1200_generation(generation: str) -> bool:
    norm = ' '.join(generation.strip().casefold().split())
    return 's7-1200' in norm and norm not in _EXPLICIT_S7_1200_GENERATIONS


def validate_catalog(catalog: Any, *, repo_seed: bool = True) -> list[str]:
    """Validate a Sourced Hardware Catalog against unified schema and governance invariants.

    Returns a list of human-readable error strings (empty when valid).
    """
    errors: list[str] = []
    if not isinstance(catalog, dict) or not isinstance(catalog.get('products'), list):
        return ["Catalog must be an object containing a 'products' list"]

    products = catalog['products']
    if not products:
        return ["Catalog 'products' list must not be empty"]

    errors.extend(_check_duplicate_keys(products))

    by_id: dict[str, dict[str, Any]] = {}
    for product in products:
        if not isinstance(product, dict):
            continue
        for key in ('article_number', 'id'):
            val = product.get(key)
            if isinstance(val, str) and val.strip():
                by_id.setdefault(val.strip(), product)

    for index, product in enumerate(products):
        if not isinstance(product, dict):
            errors.append(f'products[{index}]: product entry must be an object')
            continue

        article = product.get('article_number')
        label_id = article.strip() if isinstance(article, str) and article.strip() else f'index-{index}'
        prefix = f'products[{index}] ({label_id})'

        _check_finite_recursive(product, prefix, errors)

        if not isinstance(article, str) or not article.strip():
            errors.append(f'{prefix}: missing non-empty article_number')
        if 'id' in product:
            pid = product.get('id')
            if not isinstance(pid, str) or not pid.strip():
                errors.append(f'{prefix}: id must be a non-empty string matching article_number')
            elif isinstance(article, str) and article.strip() and pid.strip() != article.strip():
                errors.append(f'{prefix}: id ({pid!r}) must match article_number ({article!r})')

        manufacturer = product.get('manufacturer')
        if not isinstance(manufacturer, str) or not manufacturer.strip():
            errors.append(f'{prefix}: missing non-empty manufacturer')

        if not _source(product.get('source')):
            errors.append(
                f'{prefix}: structured source provenance requires non-empty url/document/title '
                'and revision/locator/checked_date'
            )

        roles = product.get('roles')
        valid_roles: list[str] = []
        if not isinstance(roles, list) or not roles:
            errors.append(f'{prefix}: roles must be a non-empty list of canonical Control Panel Standard roles')
        else:
            seen_roles: set[str] = set()
            for role in roles:
                if not isinstance(role, str) or role not in EXTENDED_ROLE_FACTS:
                    errors.append(f'{prefix}: unknown or non-canonical role {role!r}')
                elif role in seen_roles:
                    errors.append(f'{prefix}: duplicate role {role!r}')
                else:
                    seen_roles.add(role)
                    valid_roles.append(role)

        # Top-level CAD dimensional envelope consistency (matching objects.py).
        dims = ('width', 'height', 'depth')
        if any(k in product for k in dims):
            if not all(k in product for k in dims):
                errors.append(f'{prefix}: dimensional envelope requires width, height, and depth together')
            else:
                for k in dims:
                    if not _is_finite_number(product[k]) or product[k] <= 0:
                        errors.append(f'{prefix}.{k}: envelope dimension must be a positive finite number')

        props = product.get('properties')
        if not isinstance(props, dict):
            errors.append(f'{prefix}: properties must be an object')
        else:
            _validate_properties(props, prefix, errors)
            for role in valid_roles:
                for fact in EXTENDED_ROLE_FACTS[role]:
                    if fact not in props:
                        errors.append(
                            f'{prefix}: missing required property {fact!r} for role {role!r} '
                            '(use explicit null when uncited in datasheet)'
                        )

        # Generation consistency and strict S7-1200 G2 vs. Classic segregation.
        top_gen = product.get('generation')
        prop_gen = props.get('generation') if isinstance(props, dict) else None
        if top_gen is not None and (not isinstance(top_gen, str) or not top_gen.strip()):
            errors.append(f'{prefix}: generation must be a non-empty string when provided')
        if isinstance(top_gen, str) and top_gen.strip():
            if _is_ambiguous_s7_1200_generation(top_gen):
                errors.append(
                    f'{prefix}: ambiguous Siemens generation {top_gen!r}; '
                    "use explicit 'S7-1200 G2' or 'S7-1200 Classic'"
                )
            if isinstance(prop_gen, str) and prop_gen.strip() and prop_gen.strip().casefold() != top_gen.strip().casefold():
                errors.append(
                    f'{prefix}: generation ({top_gen!r}) disagrees with properties.generation ({prop_gen!r})'
                )

        if any(r in _CPU_ROLES for r in valid_roles):
            if not isinstance(top_gen, str) or not top_gen.strip():
                errors.append(f'{prefix}: CPU-dependent role requires explicit generation')
            compat = product.get('compatible_cpu_ids')
            if not isinstance(compat, list) or not compat or not all(isinstance(c, str) and c.strip() for c in compat):
                errors.append(f'{prefix}: CPU-dependent role requires non-empty compatible_cpu_ids list')

        if isinstance(product.get('supported_modules'), list):
            for mod_id in product['supported_modules']:
                if not isinstance(mod_id, str) or not mod_id.strip():
                    errors.append(f'{prefix}: supported_modules entries must be non-empty strings')
                    continue
                mod = by_id.get(mod_id.strip())
                if mod:
                    mod_gen = mod.get('generation')
                    if isinstance(top_gen, str) and top_gen.strip() and isinstance(mod_gen, str) and mod_gen.strip():
                        if top_gen.strip().casefold() != mod_gen.strip().casefold():
                            errors.append(
                                f'{prefix}: cross-generation supported_modules conflict: '
                                f'{label_id} ({top_gen}) references {mod_id} ({mod_gen})'
                            )

        if isinstance(product.get('compatible_cpu_ids'), list):
            for cpu_id in product['compatible_cpu_ids']:
                if not isinstance(cpu_id, str) or not cpu_id.strip():
                    errors.append(f'{prefix}: compatible_cpu_ids entries must be non-empty strings')
                    continue
                cpu = by_id.get(cpu_id.strip())
                if cpu:
                    cpu_gen = cpu.get('generation')
                    if isinstance(top_gen, str) and top_gen.strip() and isinstance(cpu_gen, str) and cpu_gen.strip():
                        if top_gen.strip().casefold() != cpu_gen.strip().casefold():
                            errors.append(
                                f'{prefix}: cross-generation compatible_cpu_ids conflict: '
                                f'{label_id} ({top_gen}) references CPU {cpu_id} ({cpu_gen})'
                            )

        # Governance invariants: review_status, UL status/COA, and HazLoc rating.
        containers = _ul_containers(product)
        review_status = product.get('review_status')
        has_ul, ul_status = _first_present(containers, ('ul_status', 'ul508a_status'))
        has_coa, coa_reviewed = _first_present(containers, ('coa_reviewed',))
        has_hazloc, hazloc_rating = _first_present(
            [product] + ([props] if isinstance(props, dict) else []),
            ('hazloc_rating',),
        )

        if repo_seed:
            if review_status != 'needs_review':
                errors.append(
                    f"{prefix}: repo seed product must have review_status='needs_review' (found {review_status!r})"
                )
            if not has_ul or ul_status not in VALID_UL_STATUSES:
                errors.append(
                    f'{prefix}: repo seed product requires explicit ul_status in {sorted(VALID_UL_STATUSES)} '
                    f'(found {ul_status!r})'
                )
            if _any_true(containers, 'coa_reviewed'):
                errors.append(f'{prefix}: repo seed product must never ship with coa_reviewed=True')
            if ul_status == 'UL_Recognized' and (not has_coa or coa_reviewed is not False):
                errors.append(
                    f'{prefix}: repo seed UL_Recognized product must explicitly declare coa_reviewed=False'
                )
            if not has_hazloc or hazloc_rating not in VALID_HAZLOC_RATINGS:
                errors.append(
                    f'{prefix}: repo seed product requires explicit hazloc_rating in {sorted(VALID_HAZLOC_RATINGS)} '
                    f'(found {hazloc_rating!r})'
                )
        else:
            if review_status is not None and review_status not in VALID_REVIEW_STATUSES:
                errors.append(f'{prefix}: invalid review_status {review_status!r}')
            if has_ul and ul_status not in VALID_UL_STATUSES:
                errors.append(f'{prefix}: invalid ul_status {ul_status!r}')
            if has_hazloc and hazloc_rating not in VALID_HAZLOC_RATINGS:
                errors.append(f'{prefix}: invalid hazloc_rating {hazloc_rating!r}')

    return errors


def require_valid_catalog(catalog: Any, *, repo_seed: bool = True) -> dict[str, Any]:
    """Validate a catalog and raise CatalogValidationError if any invariant fails."""
    errors = validate_catalog(catalog, repo_seed=repo_seed)
    if errors:
        raise CatalogValidationError(errors)
    return catalog

