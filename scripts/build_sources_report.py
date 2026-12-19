"""Build docs/reports/manufacturer-sources.pdf for any project.

Usage: python3 scripts/build_sources_report.py [--root PATH]

Reads every catalogs/*.json under the project root and lists each manufacturer
source: a local copy in docs/datasheets (linked on the project's GitHub) or
the manufacturer page. Renders HTML and prints it to PDF with headless
Chromium (or the binary named by $CHROMIUM).
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def github_blob_base(root: Path, branch: str = 'main') -> str:
    url = subprocess.run(['git', '-C', str(root), 'remote', 'get-url', 'origin'],
                         capture_output=True, text=True, check=True).stdout.strip()
    m = re.search(r'github\.com[:/](.+?)(?:\.git)?$', url)
    if not m:
        raise SystemExit(f'origin is not a GitHub remote: {url}')
    return f'https://github.com/{m.group(1)}/blob/{branch}/'


def collect(root: Path):
    local_pdfs = {p.name for p in (root / 'docs/datasheets').glob('*.pdf')}
    rows = []
    for f in sorted((root / 'catalogs').glob('*.json')):
        if f.name == 'index.json':
            continue
        for p in json.loads(f.read_text())['products']:
            src = p.get('source', {})
            document = src.get('document', '')
            m = re.search(r'local copy: ([^)]+)\)', document)
            local = m.group(1).split('/')[-1] if m else ''
            if local not in local_pdfs:
                local = ''
            rows.append({
                'catalog': f.name,
                'manufacturer': p.get('manufacturer', ''),
                'article': p.get('article_number', ''),
                'label': p.get('label', ''),
                'document': re.sub(r'\s*\(local copy:.*$', '', document) or document,
                'local': local,
                'url': src.get('url', ''),
                'checked': src.get('checked_date', ''),
                'locator': src.get('locator', ''),
            })
    return rows


def render(root: Path, rows, base: str) -> str:
    by_doc = {}
    for r in rows:
        by_doc.setdefault((r['manufacturer'], r['document'], r['local'], r['url']), []).append(r)
    cad = ('No manufacturer CAD models (STEP, DWG, etc.) are stored in or referenced by '
           'this project.')
    out = [
        '<!doctype html><html><head><meta charset="utf-8"><title>Manufacturer sources</title>',
        '<style>body{font-family:sans-serif;font-size:10pt;margin:24px}'
        'table{border-collapse:collapse;width:100%}td,th{border:1px solid #999;padding:4px;vertical-align:top}'
        'th{background:#eee;text-align:left}h1{font-size:16pt}h2{font-size:12pt;margin-top:18px}</style></head><body>',
        f'<h1>{html.escape(root.name)}: manufacturer sources</h1>',
        f'<p>{len(rows)} product records, {len(by_doc)} distinct sources. Each source links to its local copy '
        'in docs/datasheets or to the manufacturer page.</p>',
        f'<p><b>CAD:</b> {html.escape(cad)}</p>',
        '<h2>Sources</h2><table><tr><th>Manufacturer</th><th>Document</th><th>Link</th>'
        '<th>Products</th><th>Checked</th></tr>',
    ]
    for (manu, doc, local, url), recs in sorted(by_doc.items()):
        links = []
        if local:
            links.append(f'<a href="{html.escape(base + "docs/datasheets/" + local)}">local PDF</a>')
        if url:
            links.append(f'<a href="{html.escape(url)}">manufacturer page</a>')
        articles = ', '.join(sorted({r['article'] for r in recs}))
        checked = ', '.join(sorted({r['checked'] for r in recs if r['checked']}))
        out.append(f'<tr><td>{html.escape(manu)}</td><td>{html.escape(doc)}</td>'
                   f'<td>{" | ".join(links) or "none"}</td><td>{html.escape(articles)}</td>'
                   f'<td>{html.escape(checked)}</td></tr>')
    out.append('</table><h2>Product records</h2><table><tr><th>Catalog</th><th>Article</th>'
               '<th>Label</th><th>Source</th><th>Locator</th></tr>')
    for r in sorted(rows, key=lambda r: (r['catalog'], r['article'])):
        out.append(f'<tr><td>{html.escape(r["catalog"])}</td><td>{html.escape(r["article"])}</td>'
                   f'<td>{html.escape(r["label"])}</td><td>{html.escape(r["document"])}</td>'
                   f'<td>{html.escape(r["locator"])}</td></tr>')
    out.append('</table></body></html>')
    return '\n'.join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=None, help='project root (default: parent of this script)')
    args = ap.parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parent.parent
    base = github_blob_base(root)
    rows = collect(root)
    out_dir = root / 'docs/reports'
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / 'manufacturer-sources.html'
    pdf_path = out_dir / 'manufacturer-sources.pdf'
    html_path.write_text(render(root, rows, base))
    chromium = os.environ.get('CHROMIUM') or shutil.which('chromium') or shutil.which('chromium-browser')
    if not chromium:
        raise SystemExit('Chromium not found; set CHROMIUM=/path/to/chromium')
    subprocess.run([chromium, '--headless', '--no-sandbox', '--disable-gpu',
                    f'--print-to-pdf={pdf_path}', '--no-pdf-header-footer',
                    html_path.as_uri()], check=True, capture_output=True)
    html_path.unlink()
    print(f'records {len(rows)} -> {pdf_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
