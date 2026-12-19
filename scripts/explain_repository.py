"""Build a source-linked repository guide without importing application code.

Use --check to detect changed source, missing pages, or stale generated pages.
Only Git-visible files are included; generated guide pages are not recursive inputs.
"""
from __future__ import annotations

import argparse
import ast
from collections import defaultdict
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import tokenize
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path('docs/file-guide')
PYTHON = {'.py', '.FCMacro'}
TRY_NODES = (ast.Try,) + ((ast.TryStar,) if hasattr(ast, 'TryStar') else ())

# These descriptions explain responsibility, rather than infer it from a filename.
PURPOSES = {
    '.gitignore': 'Tells Git which local caches, databases, CAD documents, credentials, and build outputs to leave out of source control.',
    'AGENTS.md': 'Routes coding assistants to the project issue-tracker, triage-label, and domain-document rules.',
    'GLOSSARY.md': 'Defines the project vocabulary, including Actual I/O, Physical Channels, Network Data Points, and Controlled Loads.',
    'LICENSE': 'Records the MIT permissions and conditions for this project; external manufacturer assets retain their own terms.',
    'README.md': 'Introduces the workbench, its development status, review boundary, and starting documents.',
    'package.xml': 'Tells FreeCAD Addon Manager the package identity, workbench class, namespaced source directory, icons, and add-on dependencies.',
    'pyproject.toml': 'Configures Python packaging, Python-version requirements, package discovery, and included HTML/SVG resources.',
    'workflow.toml': 'Describes the intended ten-stage workflow, inputs, outputs, forms, and tree layout. It is a declarative design document; no TOML reader is assumed to execute these stages.',
    'integracad/project.py': 'Stores project objects, ownership, connections, audit history, and portable exchange state in SQLite. ProjectStore provides transactional changes and stable object IDs.',
    'integracad/intake.py': 'Builds and validates I/O intake records and translates declared Physical Channels into hardware requirements while keeping Network Data Points separate.',
    'integracad/engineering.py': 'Calculates source-governed hardware, wiring, load, layout, safety-documentation, branch, SCCR, and thermal proposals from records and explicit rule data.',
    'integracad/configurator.py': 'Coordinates I/O demand, Controlled Loads, Siemens hardware generation filtering, and panel subsystem proposals into one Configurator result.',
    'integracad/controlled_loads.py': 'Normalizes legacy and canonical Controlled Load records, validates Motor Plate data, and derives required branch and panel roles.',
    'integracad/panel_configurator.py': 'Matches sourced catalog items to explicit panel accessory and subsystem requirements and reports unresolved roles.',
    'integracad/catalog.py': 'Loads modular Sourced Hardware Catalog manifests or single-file JSON catalogs and validates provenance, units, generation segregation, and review-status invariants.',
    'integracad/calculations.py': 'Persists versioned calculation records, fingerprints their governing inputs, detects stale results, and guards local review dispositions.',
    'integracad/standards.py': 'Evaluates structured UL 508A, profile-isolation, safety-architecture, and hazardous-location guardrails from supplied evidence; it does not certify designs.',
    'integracad/infeed_proposal.py': 'Reads sourced infeed rules and proposes a preliminary conductor candidate or reports exactly which facts and rules are missing.',
    'integracad/parts.py': 'Defines the common physical-parts filter used to avoid duplicate or nonphysical entries in native and exported bills of materials.',
    'integracad/exports.py': 'Builds CSV schedules, framed SVG drawings, and review packages from record snapshots and calculation/standards findings.',
    'integracad/portable.py': 'Manages offline drafts, immutable requests, local reviews, and manually transferred responses tied to project identity.',
    'integracad/bundle.py': 'Exports portable project ZIP archives using a consistent database backup and validates imports before creating a new project directory.',
    'integracad/library.py': 'Publishes and imports shared part prototypes, geometry, and terminal metadata while creating independent project identities.',
    'integracad/terminals.py': 'Reads and validates terminal sidecars and Siemens EPLAN XML/EDZ data, hashes terminal maps, and constructs pitch-based terminal positions.',
    'freecad/IntegraCADAlpha/commands.py': 'Implements toolbar/menu actions and connects native dialogs, ProjectStore transactions, CAD placement, engineering calculations, and exports.',
    'freecad/IntegraCADAlpha/actual_io_dialog.py': 'Provides the current Actual I/O editor and an editable draft model, including Physical Channel and Network Data Point field changes.',
    'freecad/IntegraCADAlpha/project_intake_dialog.py': 'Collects project, supply, standards-edition, and owner-request facts without inventing unknown values.',
    'freecad/IntegraCADAlpha/managed_load_dialog.py': 'Collects Stage 3 Controlled Load and Motor Plate facts separately from controller I/O.',
    'freecad/IntegraCADAlpha/machine_placement_dialog.py': 'Collects optional machine drawing, placement, and wire-length estimate facts.',
    'freecad/IntegraCADAlpha/hardware_browser.py': 'Reads a catalog, filters products by category/search, and returns an explicit native Qt product selection.',
    'freecad/IntegraCADAlpha/terminal_placement.py': 'Maps selected part terminals from metadata or manual entry and preserves stable terminal identities during remapping.',
    'freecad/IntegraCADAlpha/contract.py': 'Validates data crossing into CAD, creates a physical conductor and its graph edge together, and exposes canonical report snapshots.',
    'freecad/IntegraCADAlpha/lifecycle.py': 'Keeps FreeCAD documents, embedded snapshots, and SQLite project stores synchronized across edits, save/reopen, undo/redo, and reconciliation.',
    'freecad/IntegraCADAlpha/objects.py': 'Binds persistent record IDs and ownership to native FreeCAD objects, proxies, terminal markers, and envelope geometry.',
    'freecad/IntegraCADAlpha/integrations.py': 'Adapts installed Cables, Fasteners, and Bill of Materials workbenches to route wires, create fasteners, and export native BOMs.',
    'freecad/IntegraCADAlpha/drawings.py': 'Creates native TechDraw sheets with geometry, editable dimensions, and paginated schedules.',
    'freecad/IntegraCADAlpha/preferences.py': 'Registers native preferences, reads explicitly sourced wire-rule profiles, and applies selected rules to physical wires.',
    'freecad/IntegraCADAlpha/collaboration.py': 'Provides native portable request/review dialogs and prepares local email attachment drafts.',
    'freecad/IntegraCADAlpha/init_gui.py': 'Registers the namespaced workbench with FreeCAD while keeping GUI imports out of the pure Python domain.',
    'freecad/IntegraCADAlpha/workbench.py': 'Declares the ordered Workflow and Designer toolbars/menus and initializes command registration.',
    'integracad_server/app.py': 'Implements the optional authenticated WSGI service, SQLite accounts/submissions, organization boundaries, review audit history, and trusted-proxy boundary.',
    'integracad_server/__main__.py': 'Exposes operator commands for the optional service, including account administration and consistent database backup.',
    'integracad_server/index.html': 'Provides the optional service browser UI for sign-in, private drafts, submission, designer review, and history through /api endpoints.',
    'scripts/install_workbench.py': 'Installs a symlink from a chosen FreeCAD Mod directory to this checkout, refusing to overwrite another installation.',
    'scripts/package_workbench.py': 'Builds a source add-on ZIP from a clean committed checkout and records its commit; refuses dirty source and runtime/private assets.',
    'scripts/explain_repository.py': 'Builds this file inventory and per-line companion pages by inspecting syntax, imports, literal paths, and source hashes without executing the workbench.',
    'scripts/templates/file_mindmap.html': 'Defines the standalone interactive mind-map page; the guide generator fills its file-data placeholder to produce docs/file-guide/MINDMAP.html.',
    'examples/siemens-g2-catalog.json': 'Supplies example Siemens G2 CPU/module catalog data and compatibility/source metadata used by catalog and Configurator checks.',
    'catalogs/index.json': 'Declares the modular Sourced Hardware Catalog manifest, subsystem slice order, and explicit open_catalog_gaps for unpopulated Control Panel Standard roles.',
    'catalogs/s7_1200_g2.json': 'Stores verified Siemens S7-1200 G2 CPU and local signal-module metadata with structured provenance and explicit unresolved UL/HazLoc review status.',
    'examples/terminal-metadata.json': 'Shows the terminal metadata interchange shape, including explicit pin positions, directions, and provenance.',
    'docs/BACKLOG.md': 'Records the owner’s broader priorities and deferred projects; it is planning context rather than executable IntegraCAD behavior.',
    'docs/FILE_CLEANUP_AUDIT.md': 'Records evidence-backed cleanup candidates, retained historical material, and checks required before any deletion.',
}

HTML_NOTES = {
    1: 'Declares an English HTML page, UTF-8 encoding, a responsive viewport, and the project-intake browser title.',
    2: 'Styles the page, forms, buttons, request cards, status text, and hidden sections; this changes appearance rather than server behavior.',
    3: 'Displays the application heading and starts the main page content.',
    4: 'Creates the live status region; JavaScript writes progress and error messages here for both visual users and screen readers.',
    5: 'Creates the required username/password sign-in form, with browser autocomplete hints.',
    6: 'Creates the initially hidden signed-in workspace, user identity display, and sign-out button.',
    7: 'Begins the design-request editor with project/title fields and a record-kind selector for signal, circuit, device, or safety records.',
    8: 'Defines signal class, electrical interface, and wire-count inputs for CI_Signal requests.',
    9: 'Defines the initially hidden load/circuit form with ratings, drive method, and braking requirements.',
    10: 'Defines the initially hidden safety form with device type, hazard, safe state, reset, and performance-evidence fields.',
    11: 'Adds shared requirements/source fields and buttons to save a draft, submit for review, or begin a new request.',
    12: 'Adds the request/review list and refresh button, then closes the workspace and main content.',
    13: 'Starts the embedded JavaScript program.',
    14: 'Enables strict JavaScript and initializes the in-memory login token, current user, and currently edited request.',
    15: 'Defines element lookup and status-display helpers; textContent displays text without interpreting HTML.',
    16: 'Defines api: fetches /api/ routes with JSON headers, an optional bearer token and request body, decodes JSON, and throws server errors.',
    17: 'Defines node: creates a DOM element and assigns textContent rather than inserting untrusted HTML.',
    18: 'Defines button: disables it while an asynchronous action runs, displays errors, and re-enables it in finally.',
    19: 'Shows only the signal, load, or safety fieldset matching the selected record kind.',
    20: 'Clears the edited-request reference, resets form values/title, and updates visible kind-specific fields.',
    21: 'Loads an existing request into the editor, maps stored properties to input IDs, displays its revision, and scrolls to the editor.',
    22: 'Fetches submissions and builds request cards. Authors may edit/submit drafts or rejected requests; designers/admins get edit/review controls for submitted requests; all cards offer history. Mutations include revision numbers for conflict detection.',
    23: 'Handles sign-in without a page reload, stores the returned token/user in memory, clears the password, switches visible sections, and loads requests; failures go to the status region.',
    24: 'Handles draft/submit: disables buttons, preserves shared properties, removes old kind-specific values, builds the selected record shape, PATCHes an edit or POSTs a new draft, optionally submits its returned version, then refreshes. Errors retain entered values; finally restores buttons.',
    25: 'Connects kind-change, reset, refresh, and logout handlers. Logout requests token invalidation then clears local identity/editor/request state; the final call initializes visible fieldsets.',
    26: 'Closes the script and HTML document.',
}


def source_paths():
    """Include tracked and unignored new files; never descend into guide output."""
    raw = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT
    ).decode()
    paths = {Path(name) for name in raw.split('\0') if name}
    # docs/cad holds manufacturer CAD binaries (tens of MB). They stay in Git but are not
    # copied into the guide; the terminal maps beside them are the reviewable data.
    return sorted(path for path in paths
                  if not path.is_relative_to(OUTPUT)
                  and not path.is_relative_to(Path('docs/cad'))
                  and (ROOT / path).is_file())


def code(value):
    escaped = html.escape(str(value)).replace('|', '&#124;').replace('\n', ' ↵ ')
    return '<code>' + escaped.replace(' ', '&#160;').replace('\t', '&#160;' * 4) + '</code>'


def link(label, target, origin, fragment=''):
    relative = os.path.relpath(target, origin.parent).replace(os.sep, '/')
    return '[' + label.replace('[', '\\[').replace(']', '\\]') + '](' + quote(relative, safe='/.-_') + fragment + ')'


def companion(path):
    return OUTPUT / 'files' / (str(path) + '.md')


def short(text, limit=190):
    text = ' '.join(text.split())
    return text if len(text) <= limit else text[:limit - 1] + '…'


def module_name(path):
    if path.suffix != '.py':
        return None
    parts = list(path.with_suffix('').parts)
    if parts[-1] == '__init__':
        parts.pop()
    return '.'.join(parts)


def read_sources(paths):
    sources = {}
    for path in paths:
        data = (ROOT / path).read_bytes()
        try:
            text = data.decode('utf-8') if b'\x00' not in data else None
        except UnicodeDecodeError:
            text = None
        tree = ast.parse(text, filename=str(path)) if path.suffix in PYTHON and text is not None else None
        sources[path] = {'data': data, 'text': text, 'tree': tree,
                         'sha256': hashlib.sha256(data).hexdigest()}
    return sources


def purpose(path, source):
    if str(path) in PURPOSES:
        return PURPOSES[str(path)]
    tree, text = source['tree'], source['text']
    if path.name == '__init__.py':
        return (ast.get_docstring(tree) or 'Marks this directory as a Python package.') + ' This is a package entry point, not a standalone application.'
    if path.parts[:2] == ('tests', 'freecad'):
        detail = ast.get_docstring(tree) or path.stem.replace('integracad_', '').replace('_', ' ')
        return 'Native FreeCAD acceptance macro: ' + detail + ' Run inside the documented FreeCAD environment; it may create documents and evidence files.'
    if tree is not None:
        detail = ast.get_docstring(tree)
        if path.parts[0] == 'tests':
            return 'Automated regression tests for ' + path.stem.removeprefix('test_').replace('_', ' ') + '. ' + (detail or 'The test methods below specify the individual success and failure cases.')
        return detail or 'Python definitions and executable statements described in the symbol list and line walkthrough below.'
    if path.suffix == '.svg':
        return 'Vector artwork for the ' + path.stem.replace('_', ' ') + ' icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.'
    if path.suffix == '.png':
        return 'Saved visual evidence: ' + path.stem.replace('-', ' ') + '. It documents a captured rendering, rather than a live test result.'
    if path.parts[:4] == ('docs', 'agent_inventory', 'agents', 'roles'):
        return 'Standing responsibility profile for ' + path.stem.replace('_', ' ') + '; documents a role, not proof of an active agent.'
    if path.parts[:4] == ('docs', 'agent_inventory', 'agents', 'runtime'):
        return 'Historical collaboration-thread profile for ' + path.stem.replace('_', ' ') + '; records a dated report, not current running-agent state.'
    if path.suffix == '.json':
        if path.parts[:2] == ('docs', 'evidence'):
            return 'Saved machine-readable acceptance evidence for ' + path.stem.removeprefix('integracad_').replace('_', ' ') + '. Recorded results apply to their captured run, not automatically to this checkout.'
        if '.schema.' in path.name:
            return 'JSON Schema describing the permitted structure and required fields of the agent inventory.'
        return 'Structured project data for ' + path.stem.replace('_', ' ') + '; keys and values are explained in the line walkthrough.'
    if path.suffix == '.md' and text:
        heading = next((line.lstrip('# ').strip() for line in text.splitlines() if line.startswith('#')), path.stem)
        category = 'Project document'
        if 'adr' in path.parts:
            category = 'Architecture decision record'
        elif 'plans' in path.parts:
            category = 'Implementation plan'
        elif 'specs' in path.parts:
            category = 'Product/design specification'
        elif 'evidence' in path.parts or 'logs' in path.parts:
            category = 'Historical activity or verification record'
        elif path.parts[:2] == ('docs', 'agents'):
            category = 'Agent workflow instructions'
        return category + ': ' + heading + '. The companion lists its sections and direct file references.'
    return 'Repository text/configuration file; its original content and line explanations follow.'


def connections(sources):
    """Record evidence, not guessed runtime calls or bare-name matches."""
    modules = {module_name(path): path for path in sources if module_name(path)}
    outgoing = {path: defaultdict(set) for path in sources}
    external = {path: set() for path in sources}
    for path, source in sources.items():
        tree, text = source['tree'], source['text']
        if text is None:
            continue
        if tree:
            package = module_name(path) or ''
            if path.name != '__init__.py':
                package = package.rpartition('.')[0]
            for node in ast.walk(tree):
                imports = []
                if isinstance(node, ast.Import):
                    imports = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    prefix = node.module or ''
                    if node.level:
                        parts = package.split('.') if package else []
                        prefix = '.'.join(parts[:len(parts) - node.level + 1] + ([prefix] if prefix else []))
                    imports = [prefix] + [prefix + '.' + alias.name for alias in node.names]
                for name in imports:
                    if name in modules:
                        target = modules[name]
                        if target != path:
                            outgoing[path][target].add(f'import on line {node.lineno}')
                    elif isinstance(node, ast.Import) or name == imports[0]:
                        if name and not any(name == mod or name.startswith(mod + '.') for mod in modules):
                            external[path].add(name)
        # Literal full repository paths and resolvable relative Markdown/code paths.
        # Require boundaries so an annotation of foo.py does not match foo.py.md.
        for target in sources:
            if target == path:
                continue
            candidates = {target.as_posix(), os.path.relpath(target, path.parent).replace(os.sep, '/')}
            target_module = module_name(target)
            if target_module:
                candidates.add(target_module)
            for candidate in sorted(candidates):
                if candidate not in text:
                    continue
                pattern = r'(?<![\w./-])' + re.escape(candidate) + r'(?![\w./-])'
                match = re.search(pattern, text)
                if match:
                    line = text.count('\n', 0, match.start()) + 1
                    outgoing[path][target].add(f'literal reference on line {line}')
                    break
    # Command.GetResources assembles icon paths from command IDs, so literal
    # path matching alone misses most actual toolbar resource dependencies.
    commands = Path('freecad/IntegraCADAlpha/commands.py')
    command_tree = sources.get(commands, {}).get('tree')
    if command_tree:
        special = {}
        identifiers = set()
        for node in ast.walk(command_tree):
            if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == 'special' for target in node.targets):
                special = ast.literal_eval(node.value)
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.fullmatch(r'IA_[A-Za-z]+', node.value):
                identifiers.add(node.value)
        for identifier in sorted(identifiers):
            icon = special.get(identifier, identifier.removeprefix('IA_').lower())
            target = Path('freecad/IntegraCADAlpha/resources/icons') / (icon + '.svg')
            if target not in sources:
                target = target.with_name('integracad.svg')
            if target in sources:
                outgoing[commands][target].add('Command.GetResources icon-name rule for ' + identifier)
    incoming = {path: defaultdict(set) for path in sources}
    for path, edges in outgoing.items():
        for target, evidence in edges.items():
            incoming[target][path].update(evidence)
    return outgoing, incoming, external


def expr(node):
    """Explain common Python expressions in ordinary language, retaining names."""
    if node is None:
        return 'no value'
    if isinstance(node, ast.Constant):
        if node.value is None:
            return 'None (no supplied value)'
        if node.value is True or node.value is False:
            return str(node.value)
        return repr(short(node.value, 110)) if isinstance(node.value, str) else repr(node.value)
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return short(ast.unparse(node), 120)
    if isinstance(node, ast.Subscript):
        return expr(node.value) + '[' + short(ast.unparse(node.slice), 80) + ']'
    if isinstance(node, ast.Call):
        name = ast.unparse(node.func)
        args = [expr(arg) for arg in node.args[:3]]
        args += [f'{arg.arg or "**"}={expr(arg.value)}' for arg in node.keywords[:3]]
        if len(node.args) > 3 or len(node.keywords) > 3:
            args.append('…')
        arguments = short(', '.join(args), 180)
        special = {'len': 'the number of items in', 'str': 'the text form of',
                   'int': 'the integer form of', 'float': 'the floating-point form of',
                   'bool': 'the truth value of', 'list': 'a list made from',
                   'tuple': 'a tuple made from', 'set': 'a set of unique values from',
                   'dict': 'a dictionary made from', 'sorted': 'a sorted copy of',
                   'deepcopy': 'an independent nested copy of', 'enumerate': 'index/value pairs from',
                   'range': 'an integer sequence for', 'isinstance': 'whether the value has the specified type:',
                   'any': 'whether any supplied item is true in', 'all': 'whether every supplied item is true in'}
        if name in special:
            return special[name] + ' ' + arguments
        return 'the result of ' + name + '(' + arguments + ')'
    if isinstance(node, ast.Compare):
        operators = {ast.Eq: 'equals', ast.NotEq: 'does not equal', ast.Is: 'is the same object as',
                     ast.IsNot: 'is not the same object as', ast.In: 'is in', ast.NotIn: 'is not in',
                     ast.Lt: 'is less than', ast.Gt: 'is greater than', ast.LtE: 'is at most', ast.GtE: 'is at least'}
        parts = [expr(node.left)]
        for operator, right in zip(node.ops, node.comparators):
            parts += [operators[type(operator)], expr(right)]
        return short(' '.join(parts), 220)
    if isinstance(node, ast.BoolOp):
        separator = ' and ' if isinstance(node.op, ast.And) else ' or '
        return short(separator.join('(' + expr(value) + ')' for value in node.values), 300)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        return 'not (' + expr(node.operand) + ')'
    if isinstance(node, ast.IfExp):
        return short(expr(node.body) + ' if ' + expr(node.test) + '; otherwise ' + expr(node.orelse), 230)
    if isinstance(node, ast.Dict):
        keys = [ast.unparse(key) if key is not None else '**unpacked mapping' for key in node.keys]
        return 'a dictionary with keys ' + short(', '.join(keys), 170) if keys else 'an empty dictionary'
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        kind = {ast.List: 'list', ast.Tuple: 'tuple', ast.Set: 'set'}[type(node)]
        return 'a ' + kind + ' containing ' + short(', '.join(expr(item) for item in node.elts), 190) if node.elts else 'an empty ' + kind
    if isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
        generators = '; '.join('for ' + ast.unparse(gen.target) + ' in ' + expr(gen.iter) + ''.join(' when ' + expr(test) for test in gen.ifs) for gen in node.generators)
        item = expr(node.key) + ': ' + expr(node.value) if isinstance(node, ast.DictComp) else expr(node.elt)
        return 'values built from ' + short(item + ', ' + generators, 230)
    if isinstance(node, ast.JoinedStr):
        return 'formatted text ' + short(ast.unparse(node), 200)
    if isinstance(node, ast.Lambda):
        return 'a small function returning ' + expr(node.body)
    if isinstance(node, ast.BinOp):
        operators = {ast.Add: 'plus', ast.Sub: 'minus', ast.Mult: 'multiplied by', ast.Div: 'divided by',
                     ast.FloorDiv: 'integer-divided by', ast.Mod: 'modulo / formatted with', ast.Pow: 'raised to',
                     ast.BitOr: 'combined with |', ast.BitAnd: 'combined with &', ast.LShift: 'shifted left by', ast.RShift: 'shifted right by'}
        return short(expr(node.left) + ' ' + operators.get(type(node.op), ast.unparse(node.op)) + ' ' + expr(node.right), 220)
    return short(ast.unparse(node), 230)


def statement(node):
    """Describe the operation; statement nesting is preserved by the source column."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        args = ast.unparse(node.args)
        detail = ast.get_docstring(node)
        message = f'Defines {node.name}({short(args, 180)}); its body runs when called.'
        if detail:
            message += ' Purpose: ' + short(detail, 260)
        return message
    if isinstance(node, ast.ClassDef):
        bases = ', '.join(ast.unparse(base) for base in node.bases)
        return f'Defines the {node.name} class' + (f', based on {bases}' if bases else '') + '. ' + short(ast.get_docstring(node) or 'Its methods and attributes are defined below.', 240)
    if isinstance(node, ast.Import):
        return 'Imports ' + ', '.join(alias.name + (f' as {alias.asname}' if alias.asname else '') for alias in node.names) + ' so this scope can use those modules.'
    if isinstance(node, ast.ImportFrom):
        names = ', '.join(alias.name + (f' as {alias.asname}' if alias.asname else '') for alias in node.names)
        return f'Imports {names} from {"." * node.level}{node.module or ""}. Leading dots refer to the current package.' if node.level else f'Imports {names} from {node.module}.'
    if isinstance(node, ast.Assign):
        return 'Assigns ' + expr(node.value) + ' to ' + ', '.join(ast.unparse(target) for target in node.targets) + '.'
    if isinstance(node, ast.AnnAssign):
        message = f'Declares {ast.unparse(node.target)} with type {ast.unparse(node.annotation)}'
        return message + (' and assigns ' + expr(node.value) if node.value else '; no value is assigned here') + '.'
    if isinstance(node, ast.AugAssign):
        return f'Updates {ast.unparse(node.target)} using {type(node.op).__name__} and {expr(node.value)}; stores the result back in the target.'
    if isinstance(node, ast.Return):
        return 'Returns ' + expr(node.value) + ' to the caller and leaves this function.'
    if isinstance(node, ast.Raise):
        return ('Raises ' + expr(node.exc) + (' with the recorded cause ' + expr(node.cause) if node.cause else '') + '; normal execution stops here unless handled.' if node.exc else 'Re-raises the exception currently being handled.')
    if isinstance(node, ast.If):
        return 'Checks whether ' + expr(node.test) + '; runs this branch only when true.'
    if isinstance(node, (ast.For, ast.AsyncFor)):
        return 'Loops through ' + expr(node.iter) + ', assigning each item to ' + ast.unparse(node.target) + '.'
    if isinstance(node, ast.While):
        return 'Repeats this block while ' + expr(node.test) + '.'
    if isinstance(node, (ast.With, ast.AsyncWith)):
        return 'Enters ' + '; '.join(expr(item.context_expr) + (' as ' + ast.unparse(item.optional_vars) if item.optional_vars else '') for item in node.items) + '; the context manager handles exit, including exceptions.'
    if isinstance(node, TRY_NODES):
        return 'Starts a protected block; the following except/else/finally clauses control error handling and cleanup.'
    if isinstance(node, ast.ExceptHandler):
        return 'Handles ' + (ast.unparse(node.type) if node.type else 'any exception') + (f' as {node.name}' if node.name else '') + ' raised by the protected block.'
    if isinstance(node, ast.Assert):
        return 'Checks ' + expr(node.test) + '; raises AssertionError if false' + (', with message ' + expr(node.msg) if node.msg else '') + '. Assertions can be disabled by optimized Python.'
    if isinstance(node, ast.Delete):
        return 'Deletes ' + ', '.join(ast.unparse(target) for target in node.targets) + ' from its containing scope or collection.'
    if isinstance(node, ast.Global):
        return 'Uses module-level bindings for ' + ', '.join(node.names) + ' within this function.'
    if isinstance(node, ast.Nonlocal):
        return 'Uses enclosing-function bindings for ' + ', '.join(node.names) + '.'
    if isinstance(node, ast.Break):
        return 'Leaves the nearest enclosing loop immediately.'
    if isinstance(node, ast.Continue):
        return 'Skips the rest of this loop iteration and starts the next one.'
    if isinstance(node, ast.Pass):
        return 'Does nothing; supplies a syntactically valid empty body.'
    if isinstance(node, ast.Expr):
        value = node.value
        if isinstance(value, (ast.Yield, ast.YieldFrom)):
            return 'Yields ' + expr(value.value) + ' to the caller; execution can resume here later.'
        if isinstance(value, ast.Call):
            name = ast.unparse(value.func)
            if name.startswith(('self.assert', 'unittest.')):
                return 'Runs the test check ' + short(ast.unparse(value), 260) + '; a failed assertion marks the test as failed.'
            arguments = [expr(arg) for arg in value.args]
            arguments += [(arg.arg + '=' if arg.arg else '**') + expr(arg.value) for arg in value.keywords]
            return 'Calls ' + name + (' with ' + short('; '.join(arguments), 340) if arguments else ' without arguments') + '; its implementation determines the effects.'
        return 'Evaluates ' + expr(value) + '.'
    return 'Executes the ' + type(node).__name__ + ' construct shown in the source column.'


def python_notes(text, tree):
    lines = text.splitlines()
    starts = defaultdict(list)
    spans = []
    fragments = defaultdict(list)
    literal_lines = {}
    for parent in ast.walk(tree):
        if isinstance(parent, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            body = parent.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                for number in range(body[0].lineno, body[0].end_lineno + 1):
                    literal_lines[number] = 'Documentation string: describes ' + (getattr(parent, 'name', 'this module')) + '; it supplies documentation rather than performing the described action.'
        if isinstance(parent, (ast.stmt, ast.ExceptHandler)):
            starts[parent.lineno].append(parent)
            spans.append(parent)
        if isinstance(parent, ast.Dict):
            for key, value in zip(parent.keys, parent.values):
                number = key.lineno if key is not None else value.lineno
                fragments[number].append('Adds dictionary entry ' + expr(key) + ' → ' + expr(value) + '.' if key is not None else 'Unpacks dictionary entries from ' + expr(value) + '.')
        elif isinstance(parent, ast.keyword):
            fragments[parent.lineno].append('Supplies named argument ' + (parent.arg or '**unpacked keywords') + ' with ' + expr(parent.value) + '.')
        if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for decorator in parent.decorator_list:
                for number in range(decorator.lineno, decorator.end_lineno + 1):
                    literal_lines[number] = 'Applies decorator ' + ast.unparse(decorator) + ' to ' + parent.name + ' when the definition is created.'
    # Multiline SQL/templates are data; never describe their interior as Python.
    strings = {}
    comments = set()
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type == tokenize.STRING and token.end[0] > token.start[0]:
            for number in range(token.start[0] + 1, token.end[0] + 1):
                strings[number] = token.start[0]
        if token.type == tokenize.COMMENT:
            comments.add(token.start[0])
    # Find the smallest enclosing statement once rather than repeatedly walking ASTs.
    owners = {}
    for node in sorted(spans, key=lambda item: item.end_lineno - item.lineno, reverse=True):
        for number in range(node.lineno + 1, node.end_lineno + 1):
            owners[number] = node
    results = []
    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if number in literal_lines:
            note = literal_lines[number]
        elif not stripped:
            note = 'Blank separator; no executable instruction.'
        elif stripped.startswith('#'):
            note = 'Comment for the reader; Python does not execute it.'
        elif number in starts:
            note = ' '.join(statement(node) for node in starts[number])
        elif number in strings:
            start = strings[number]
            table = re.match(r'CREATE TABLE IF NOT EXISTS (\w+)', stripped, re.I)
            index = re.match(r'CREATE INDEX IF NOT EXISTS (\w+) ON ([\w()]+)', stripped, re.I)
            column = re.match(r'(\w+)\s+(TEXT|INTEGER|REAL|BLOB)\b', stripped, re.I)
            if table:
                note = f'SQL schema data: creates the {table[1]} table if absent when the enclosing SQL script runs.'
            elif index:
                note = f'SQL schema data: creates the {index[1]} index on {index[2]} to support lookups.'
            elif column:
                note = f'SQL column definition for {column[1]} using {column[2]} storage.'
                if 'PRIMARY KEY' in stripped:
                    note += ' PRIMARY KEY identifies rows uniquely.'
                if 'NOT NULL' in stripped:
                    note += ' NOT NULL requires a value.'
                if 'REFERENCES' in stripped:
                    note += ' REFERENCES links the row to another table; ON DELETE CASCADE propagates deletion where specified.'
                if 'CHECK' in stripped:
                    note += ' CHECK restricts allowed values.'
                note += ' Other comma-separated column definitions on this line belong to the same SQL table.'
            else:
                note = f'Continues/closes the multiline string beginning on line {start}; this is literal data passed to its enclosing operation.'
        elif stripped.startswith('else:'):
            owner = owners.get(number)
            if isinstance(owner, (ast.For, ast.While)):
                note = 'Runs this loop’s else block only when the loop finishes without break.'
            elif isinstance(owner, TRY_NODES):
                note = 'Runs this try statement’s else block after the protected block succeeds.'
            else:
                note = 'Runs the alternative branch when the preceding if/elif conditions did not match.'
        elif stripped.startswith('finally:'):
            note = 'Starts cleanup that runs whether the protected operation succeeds or raises.'
        else:
            owner = owners.get(number)
            if owner:
                if number in fragments:
                    note = f'Part of the operation begun on line {owner.lineno}. ' + ' '.join(fragments[number])
                elif stripped.startswith((')', ']', '}')):
                    note = f'Closes or continues the expression begun on line {owner.lineno}: ' + statement(owner)
                else:
                    note = f'Continues the operation begun on line {owner.lineno}: ' + statement(owner)
            else:
                raise ValueError(f'Unexplained Python line {number}: {line}')
        if number in comments and not stripped.startswith('#'):
            note += ' The trailing # comment is explanatory text.'
        results.append(note)
    return results


def text_notes(path, text):
    """Explain the formats that are data/documentation rather than Python code."""
    results = []
    table = 'top level'
    in_fence = False
    json_stack = []
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped:
            note = 'Blank separator; adds visual spacing without supplying a value or instruction.'
        elif str(path) == 'integracad_server/index.html':
            note = HTML_NOTES[number]
        elif str(path) == 'scripts/templates/file_mindmap.html':
            annotation = re.search(r'(?:<!--|//|/\*) guide: (.*?)(?: -->| \*/)?$', stripped)
            if not annotation:
                raise ValueError(f'Mind-map template line {number} needs a guide annotation')
            note = annotation[1]
        elif path.suffix == '.md' or path.name == 'LICENSE':
            if stripped.startswith('```'):
                in_fence = not in_fence
                note = 'Opens a literal example/code block.' if in_fence else 'Closes the literal example/code block.'
            elif in_fence:
                note = 'Literal example or diagram in the document; it is not executed by reading this file.'
            elif stripped.startswith('#'):
                note = 'Starts the section “' + stripped.lstrip('# ').strip() + '”.'
            elif stripped.startswith('|'):
                note = 'Markdown table row; its cells associate the values shown in the source column.'
            elif stripped.startswith('<!--'):
                note = 'HTML/Markdown comment retained in the source, normally hidden when rendered.'
            elif stripped.startswith(('- ', '* ')) or re.match(r'\d+\. ', stripped):
                note = 'Records the listed instruction, fact, or reference; this is documentation rather than executable code.'
            else:
                note = 'Prose recording the explanation or constraint shown here; links and code-formatted names refer to the described materials.'
        elif path.name == '.gitignore':
            note = ('Git ignore comment.' if stripped.startswith('#') else
                    'Excludes paths matching ' + stripped + ' from normal Git discovery; this does not delete files or untrack files already committed.')
        elif path.suffix == '.toml':
            if stripped.startswith('#'):
                note = 'TOML comment explaining the adjacent configuration; not a setting.'
            elif stripped.startswith('['):
                table = stripped.split('#', 1)[0].strip().strip('[]')
                note = ('Starts another record in the ' if stripped.startswith('[[') else 'Selects the ') + table + (' array of tables.' if stripped.startswith('[[') else ' settings table.')
            elif '=' in stripped:
                key, value = stripped.split('=', 1)
                note = 'Sets ' + key.strip() + ' in ' + table + ' to ' + value.strip() + '. This is declarative data; its consumer decides how it is used.'
            else:
                note = 'Continues the TOML value opened on a preceding line.'
        elif path.suffix == '.json':
            match = re.match(r'"((?:[^"\\]|\\.)*)"\s*:\s*(.*)', stripped)
            if match:
                key, value = match.groups()
                location = '.'.join(json_stack) or 'root'
                note = f'Defines the {key} field under {location}' + (': starts a nested object.' if value == '{' else ': starts a list of values/records.' if value == '[' else ' with the literal value shown here.')
                if value in ('{', '['):
                    json_stack.append(key)
            elif stripped in ('}', '},', ']', '],'):
                note = 'Closes the current JSON ' + ('object' if '}' in stripped else 'array') + '; a trailing comma separates it from the next entry.'
                if json_stack:
                    json_stack.pop()
            elif stripped in ('{', '['):
                json_stack.append('item')
                note = 'Starts a JSON ' + ('object (named fields).' if stripped == '{' else 'array (ordered entries).')
            else:
                note = 'Adds the literal value shown here to the current JSON array; JSON stores data and executes no functions.'
        elif path.suffix in ('.svg', '.xml'):
            tags = re.findall(r'<(?![!?/])([\w:-]+)', stripped)
            if path.suffix == '.svg':
                meanings = {'svg': 'the coordinate system/root', 'defs': 'reusable definitions', 'linearGradient': 'a color gradient',
                            'stop': 'a gradient color stop', 'path': 'a vector path', 'rect': 'a rectangle', 'circle': 'a circle',
                            'line': 'a straight line', 'polyline': 'joined line segments', 'polygon': 'a closed polygon',
                            'g': 'a group of shapes', 'text': 'a text label', 'ellipse': 'an ellipse'}
                note = 'SVG markup ' + (': defines ' + ', '.join(dict.fromkeys(meanings.get(tag, tag + ' markup') for tag in tags)) if tags else 'closing the current element') + '. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer.'
            else:
                note = 'XML package metadata ' + (': defines ' + ', '.join(tags) if tags else 'closing the current element') + '; FreeCAD reads these values to discover and describe the add-on.'
        else:
            note = 'Literal repository text; its content is preserved in the source column.'
        results.append(note)
    return results


def symbol_rows(source):
    tree = source['tree']
    if tree is None:
        return []
    rows = []
    def visit(body, prefix=''):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = prefix + node.name
                detail = ast.get_docstring(node)
                if not detail and node.name.startswith('test_'):
                    detail = 'Regression scenario: ' + node.name.removeprefix('test_').replace('_', ' ') + '. Read the assertions for the exact expected result.'
                rows.append((name, node.lineno, short(detail or statement(node), 350)))
                visit(node.body, name + '.')
    visit(tree.body)
    return rows


def edge_list(edges, origin):
    if not edges:
        return ['No direct reference found within the scanned source set. This does not prove the file is unused.']
    return ['- ' + link(str(target), companion(target), origin) + ' — ' + '; '.join(sorted(evidence)) + '.' for target, evidence in sorted(edges.items())]


def page_for(path, source, outgoing, incoming, external):
    origin = companion(path)
    lines = ['# ' + str(path), '',
             link('Original file', path, origin) + ' · ' + link('All files', OUTPUT / 'FILE_GUIDE.md', origin), '',
             '## What it is and what it does', '', purpose(path, source), '',
             f'Source SHA-256: `{source["sha256"]}`. Size: {len(source["data"]):,} bytes.', '',
             '## What it connects to', '',
             'Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):', '',
             *edge_list(outgoing, origin), '',
             'Incoming imports and literal references from other scanned files:', '',
             *edge_list(incoming, origin), '']
    if external:
        lines += ['Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):', '',
                  ', '.join('`' + name + '`' for name in sorted(external)) + '.', '']
    symbols = symbol_rows(source)
    if symbols:
        lines += ['## Definitions to know', '', '| Definition | Starts at line | Responsibility |', '| --- | ---: | --- |']
        for name, number, detail in symbols:
            lines.append(f'| {code(name)} | [L{number}](#L{number}) | {html.escape(detail).replace("|", "&#124;")} |')
        lines.append('')
    if source['text'] is None:
        data = source['data']
        lines += ['## Binary contents', '', 'This file has no source-code lines to explain.']
        if data.startswith(b'\x89PNG\r\n\x1a\n'):
            width, height = struct.unpack('>II', data[16:24])
            lines += ['', f'PNG image: {width} × {height} pixels. ' + link('View image', path, origin) + '.']
    else:
        text = source['text']
        if path.suffix == '.md':
            headings = [line for line in text.splitlines() if line.startswith('#')]
            if headings:
                lines += ['## Document sections', '', *['- ' + heading.lstrip('# ') for heading in headings], '']
        notes = python_notes(text, source['tree']) if source['tree'] is not None else text_notes(path, text)
        source_lines = text.splitlines()
        if len(notes) != len(source_lines):
            raise ValueError('Line coverage mismatch: ' + str(path))
        lines += ['## Line-by-line walkthrough', '',
                  'Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. ' +
                  'Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.', '',
                  '| Line | Original source | Explanation |', '| ---: | --- | --- |']
        for number, (original, note) in enumerate(zip(source_lines, notes), 1):
            escaped = html.escape(note).replace('|', '&#124;').replace('\n', ' ')
            lines.append(f'| <a id="L{number}"></a>{number} | {code(original)} | {escaped} |')
    return '\n'.join(lines) + '\n'


def overview(sources, outgoing, incoming):
    origin = OUTPUT / 'FILE_GUIDE.md'
    text_count = sum(source['text'] is not None for source in sources.values())
    total_lines = sum(len(source['text'].splitlines()) for source in sources.values() if source['text'] is not None)
    lines = ['# Every-file guide to IntegraCAD Alpha', '',
             f'This snapshot covers **{len(sources)} project files**, **{text_count} text files**, and **{total_lines:,} physical text lines**. '
             'Every listed file has a companion page with its purpose, direct connections, source hash, and line walkthrough (or binary-image details).', '',
             link('Interactive file mind map', OUTPUT / 'MINDMAP.html', origin) + ' · ' + link('How to read and refresh this guide', OUTPUT / 'README.md', origin) + ' · ' + link('Unnecessary-file and location audit', Path('docs/FILE_CLEANUP_AUDIT.md'), origin), '',
             '## How the application fits together', '',
             'FreeCAD discovers `package.xml` and the namespaced `init_gui.py`. The workbench registers toolbars whose commands open dialogs and call domain services. '
             '`ProjectStore` owns SQLite identities, ownership and electrical connections. The lifecycle adapter synchronizes those records with native CAD objects. '
             'Engineering services read record snapshots and explicit catalogs/rules; export and TechDraw adapters turn those results into review documents. '
             'The optional WSGI service has its own accounts/submissions store and browser UI. Tests exercise domain and adapter behavior; native `.FCMacro` files exercise installed FreeCAD.', '',
             '```mermaid', 'flowchart TD', '  Metadata[package.xml and init_gui.py] --> Workbench[Workbench toolbars]',
             '  Workbench --> Commands[commands.py and dialogs]', '  Commands --> Domain[intake / Configurator / engineering]',
             '  Commands --> Store[ProjectStore / SQLite]', '  Commands --> CAD[lifecycle / objects / integrations]',
             '  CAD <--> Store', '  Domain --> Reports[exports / TechDraw]', '  Store --> Reports',
             '  Browser[Optional browser UI] --> Service[Optional WSGI service]',
             '  Service --> Accounts[Service accounts and submissions SQLite]', '```', '',
             '## Suggested reading order', '',
             '1. `README.md` and `GLOSSARY.md`: purpose and domain vocabulary.',
             '2. `integracad/project.py`: persistent records and stable identities.',
             '3. `integracad/intake.py`, `controlled_loads.py`, `configurator.py`, and `engineering.py`: data and decisions.',
             '4. `freecad/IntegraCADAlpha/workbench.py`, `commands.py`, and the dialogs: user actions.',
             '5. `lifecycle.py`, `objects.py`, and `integrations.py`: native CAD and persistence.',
             '6. `exports.py`, `drawings.py`, and relevant tests: outputs and demonstrated behavior.', '',
             '## What a connection means', '',
             'Connections below are statically found Python imports and exact file/module references with source line evidence, plus the inspected toolbar icon-name rule. '
             'They include optional and test imports. They are not a runtime call graph. Dynamic command names, shared database record kinds, '
             'paths assembled from fragments, FreeCAD callbacks, external callers and external documentation can connect files without an edge here. '
             'A file with no incoming edge is a review candidate, never automatic evidence that it can be removed.', '']
    groups = defaultdict(list)
    for path in sources:
        group = path.parts[0] if len(path.parts) > 1 else 'Repository root'
        groups[group].append(path)
    for group, paths in sorted(groups.items()):
        lines += [f'## {group} ({len(paths)} files)', '']
        for path in paths:
            lines += ['### ' + str(path), '',
                      link('Source', path, origin) + ' · ' + link('Explanation and every line', companion(path), origin), '',
                      purpose(path, sources[path]), '',
                      '**Connects to:** ' + (', '.join(link(str(target), companion(target), origin) for target in sorted(outgoing[path])) or 'No direct scanned reference found.') + '', '',
                      '**Referenced by:** ' + (', '.join(link(str(target), companion(target), origin) for target in sorted(incoming[path])) or 'No direct scanned reference found; entry points and external consumers may still use it.') + '', '']
    return '\n'.join(lines) + '\n'


GUIDE_README = '''# Reading the source explanations

Start with [the every-file guide](FILE_GUIDE.md). It explains the architecture,
then lists every Git-visible project file with a purpose, connections, and a
link to its companion. For example, the companion to `integracad/project.py`
is [files/integracad/project.py.md](files/integracad/project.py.md).
The folder structure mirrors the repository, so identical basenames stay distinct.

Open [the interactive mind map](MINDMAP.html) in a browser to explore the folder
tree. Expand folders, search a full or partial path, and select a file to see its
purpose, direct references in both directions, source link, and companion page.
The map works offline and shares the guide’s source inventory. Its curved
branches mean folder containment; selected-file colors identify reference
directions. Connections are listed in the side panel rather than drawn as
hundreds of overlapping arrows.

## Read a companion

1. Read **What it is and what it does** for the file’s responsibility.
2. Follow **What it connects to** to see dependencies and incoming references.
3. Use **Definitions to know** to jump to a class, function, or test.
4. Read the source and explanation columns together, one physical line at a time.

Python reading reminders: `=` assigns a value; `==` compares values. `None`
means no supplied value. Dictionaries associate keys with values; lists are
ordered collections. `self` is the current object. An import makes another
module’s definitions available. A function definition creates a callable;
its body runs when called. Indentation groups branches and function bodies.
`and`/`or` evaluate left to right and stop early: `or` returns the first truthy
operand (or the last operand), while `and` returns the first falsey operand
(or the last). A truthy value behaves as true in a condition; empty collections,
empty text, zero, `False`, and `None` behave as false. Parentheses in explanations
preserve nested condition grouping. A `try` block pairs operations with
exception handling and cleanup.

The explanations are a generated reading aid. For Python, they explain actual
syntax, conditions, assignments, calls, and multiline statements using the AST
(Python’s parsed representation), existing docstrings, and hand-written file
responsibilities. Names are retained so you can find them in the real code.
They do not infer the hidden implementation of called functions, establish that
a test passed, or prove engineering correctness. Follow the dependency links
and tests for that evidence. Existing docstrings and test names describe intent;
the source and assertions determine behavior.

Text configuration, examples, documentation, XML, and SVG get a row for each
line as well. Prose rows identify document structure; they do not reinterpret
the author’s entire paragraph. SVG rows explain drawing elements. The compact
HTML/JavaScript UI has hand-written per-line behavior notes. Binary PNGs have
format/dimension notes instead of invented source lines.

## Coverage boundary

- Inputs: all tracked files still present plus unignored new project files
  reported by Git, including tests, macros, examples, icons, and historical docs.
- Excluded: `.git` internals and ignored runtime/cache/build files.
- This generated folder is excluded from its own inputs to avoid an infinite
  chain of explanation-of-explanation pages. This README explains the guide
  outputs themselves; `manifest.json` is the machine-readable coverage/hash list.
  `MINDMAP.html` is the interactive view, built from the annotated template at
  `scripts/templates/file_mindmap.html` and the same source records.
- Connections: imports and exact literal file/module paths with line evidence,
  plus the inspected `Command.GetResources` toolbar icon-name rule.
  Dynamic names, computed paths, shared record formats, and outside callers may
  add relationships. Absence of a reference is not proof of dead code.
- Snapshot: source hashes and line numbers reflect the working-tree bytes at
  generation time. They become stale when a source file changes.

## Refresh and verify

From the repository root, run:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/explain_repository.py --check
```

Generation reads source without importing FreeCAD, Qt, the service, or the
application modules. It writes only this guide folder. The check command
rebuilds expected content in memory and fails for missing, changed, or obsolete
pages. Neither command deletes files. Obsolete pages are reported for manual
review after a source rename/removal.

If you add another hand-written reference here, update the generator’s output
rules so the check recognizes it. Keep new project source outside this generated
folder. Update hand-written responsibility/HTML notes in the generator when
their behavior changes; hashes catch stale output, not inaccurate prose.

## Cleanup findings

See [the unnecessary-file audit](../FILE_CLEANUP_AUDIT.md). The audit distinguishes
runtime candidates from useful tests, evidence, and historical planning records.
No file is deleted as part of creating this guide.
'''


def build(sources):
    outgoing, incoming, external = connections(sources)
    generated = {
        OUTPUT / 'README.md': GUIDE_README,
        OUTPUT / 'FILE_GUIDE.md': overview(sources, outgoing, incoming),
    }
    entries = []
    for path, source in sources.items():
        generated[companion(path)] = page_for(path, source, outgoing[path], incoming[path], external[path])
        entries.append({'source': str(path), 'companion': str(companion(path)),
                        'sha256': source['sha256'], 'bytes': len(source['data']),
                        'lines': len(source['text'].splitlines()) if source['text'] is not None else None,
                        'python': source['tree'] is not None,
                        'outgoing': [str(target) for target in sorted(outgoing[path])]})
    manifest = {'format': 1, 'scope': 'Git-visible project files excluding docs/file-guide',
                'files': entries}
    generated[OUTPUT / 'manifest.json'] = json.dumps(manifest, indent=2, ensure_ascii=False) + '\n'
    map_entries = [dict(entry, purpose=purpose(Path(entry['source']), sources[Path(entry['source'])]))
                   for entry in entries]
    template = sources[Path('scripts/templates/file_mindmap.html')]['text']
    data = json.dumps(map_entries, ensure_ascii=False).replace('<', '\\u003c')
    generated[OUTPUT / 'MINDMAP.html'] = template.replace('__DATA__', data)
    return generated


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='report stale/missing/obsolete output without writing')
    args = parser.parse_args()
    sources = read_sources(source_paths())
    generated = build(sources)
    unexpected = sorted(path.relative_to(ROOT) for path in (ROOT / OUTPUT).rglob('*')
                        if path.is_file() and path.relative_to(ROOT) not in generated)
    errors = []
    for path, content in generated.items():
        target = ROOT / path
        if args.check:
            if not target.exists() or target.read_text(encoding='utf-8') != content:
                errors.append('Missing or stale: ' + str(path))
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding='utf-8')
    errors += ['Obsolete/unrecognized guide file (not deleted): ' + str(path) for path in unexpected]
    for error in errors:
        print(error)
    print(f'{len(sources)} source files; {len(generated)} guide outputs; {len(errors)} problems.')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
