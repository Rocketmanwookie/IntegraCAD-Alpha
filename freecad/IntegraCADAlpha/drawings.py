"""Native TechDraw sheets with framed real geometry and embedded schedules."""
from pathlib import Path
import html
import json
import math
import textwrap


def _e(value): return html.escape(str(value),quote=True)


def template(path,title,number,total_sheets=None,banner='ACCEPTANCE DOCUMENTATION PACKAGE - FOR QUALIFIED ENGINEER REVIEW ONLY'):
    sheet_label=f'Sheet {number} of {total_sheets}' if total_sheets else f'Sheet {number}'
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:freecad="http://www.freecadweb.org/wiki/index.php?title=Svg_Namespace" width="420mm" height="297mm" viewBox="0 0 420 297">
<g id="Border" fill="none" stroke="black" stroke-width="0.3"><rect x="10" y="10" width="400" height="277"/><rect x="15" y="28" width="120" height="170"/><rect x="140" y="28" width="120" height="170"/><rect x="265" y="28" width="140" height="170"/><path d="M10 265H410 M300 265V287"/></g>
<g font-family="sans-serif" font-size="4"><text x="16" y="22">FRONT</text><text x="141" y="22">SIDE</text><text x="266" y="22">TOP</text><text x="16" y="273">{_e(title)}</text><text x="16" y="282" font-size="2.6">{_e(banner)} | Not certified by software</text><text x="305" y="273">{_e(sheet_label)}</text><text x="305" y="282">Dimensions in mm</text></g></svg>'''
    Path(path).write_text(svg,encoding='utf-8')


def _schedule_symbols(doc,page,records,page_number):
    """Native symbols retain schedules in the editable drawing document."""
    from integracad.exports import acceptance_documentation_summary, schedule_rows
    from integracad.standards import ul508a_gate_for_records
    standard_fields=('label','quantity','part_number','plc_label','from_id','to_id','color','size','size_unit')
    summary=acceptance_documentation_summary(records)
    ul508a=ul508a_gate_for_records(records)
    bom_fields=('label','quantity','part_number','ul_status','ul_ccn','ul_file_number') if ul508a['enabled'] else standard_fields
    sections = [('Acceptance Documentation Package', [{'banner': summary['banner'], 'disclaimer': summary['disclaimer']}], ('banner', 'disclaimer')),
                ('BOM',schedule_rows(records,'bom'),bom_fields),
                ('I/O',schedule_rows(records,'signals'),('label','function','device','plc_label','signal_class','interface','transport','station_id','wire_count','review_status')),
                ('Terminals',schedule_rows(records,'terminals'),standard_fields),
                ('Wires',schedule_rows(records,'wires'),standard_fields)]
    if ul508a['enabled']:
        sections.append(('UL 508A Component Audit - ' + ul508a['banner'], ul508a['rows'],
                         ('label','article_number','ul_status','ul_ccn','ul_file_number','coa_status','gate_status')))
    if summary['blockers']:
        sections.append(('Acceptance Blockers', summary['blockers'], ('source', 'code', 'message')))
    forms=schedule_rows(records,'forms')
    if forms:
        sections.append(('Form review traceability',forms,
                         ('label','request_id','workflow_status','source_reviewer','local_reviewer','record_id','approval_scope')))
    lines = []

    def append_wrapped(value):
        for paragraph in value.splitlines() or ['']:
            lines.extend(textwrap.wrap(paragraph, width=130, break_long_words=True,
                                       break_on_hyphens=False, replace_whitespace=False,
                                       drop_whitespace=False) or [''])

    for heading,rows,fields in sections:
        append_wrapped(heading)
        for row in rows:
            line=' | '.join(str(row.get(k,'')) for k in fields if row.get(k) is not None and row.get(k)!='')
            # Preserve every value across wrapped lines; the common chunking
            # below creates further sheets rather than omitting review links.
            append_wrapped(line)
    chunks = [lines[i:i+14] for i in range(0,len(lines),14)] or [[]]
    for index,chunk in enumerate(chunks):
        if index:
            # Further pages use same real-geometry view frames and a different
            # table segment; no rows disappear because a drawing is full.
            yield chunk
        else:
            yield chunk


def validate_schedule_pagination(records, max_line_width=130, max_lines_per_sheet=14):
    """Verify multi-page schedule pagination loses zero rows and stays within frame bounds."""
    chunks = list(_schedule_symbols(None, None, records, 0))
    all_lines = [line for chunk in chunks for line in chunk]
    max_observed_len = max((len(line) for line in all_lines), default=0)
    max_observed_chunk = max((len(chunk) for chunk in chunks), default=0)
    return {
        'sheet_count': len(chunks),
        'total_lines': len(all_lines),
        'max_line_length': max_observed_len,
        'max_lines_on_sheet': max_observed_chunk,
        'within_width_bound': max_observed_len <= max_line_width,
        'within_sheet_bound': max_observed_chunk <= max_lines_per_sheet,
        'chunks': chunks,
    }


def _prototype_geometry(obj):
    """Library masters are storage, not placed panel components."""
    pending=list(obj.InList)
    seen=set()
    while pending:
        parent=pending.pop()
        if parent.Name in seen:continue
        seen.add(parent.Name)
        if getattr(parent,'IntegraKind','')=='CI_LibraryPart':return True
        pending.extend(parent.InList)
    return False


def _add_dimensions(doc,page):
    """Native editable reference dimensions on the longest axis-aligned edges."""
    for view in list(page.Views):
        if view.TypeId!='TechDraw::DrawViewPart':continue
        edges=view.getVisibleEdges()
        for axis,kind,offset in [('X','DistanceX',(0,-70)),('Y','DistanceY',(50,0))]:
            candidates=[]
            for index,edge in enumerate(edges):
                b=edge.BoundBox
                along=getattr(b,axis+'Length')
                across=b.YLength if axis=='X' else b.XLength
                if along>1e-6 and across<1e-6:
                    candidates.append((along,index))
            if not candidates:continue
            _,index=max(candidates)
            dim=doc.addObject('TechDraw::DrawViewDimension','IA_ReferenceDimension')
            page.addView(dim)
            dim.Type=kind
            dim.MeasureType='Projected'
            dim.References2D=[(view,'Edge'+str(index))]
            span_x=max(e.BoundBox.XMax for e in edges)-min(e.BoundBox.XMin for e in edges)
            span_y=max(e.BoundBox.YMax for e in edges)-min(e.BoundBox.YMin for e in edges)
            dim.X=0 if axis=='X' else span_x/2+8
            dim.Y=-span_y/2-8 if axis=='X' else 0
            dim.Label=view.Label+' reference '+axis
    doc.recompute()


def create_drawings(doc,records,directory,title='Control panel',include_enclosure=False):
    import FreeCAD as App
    import TechDraw
    import TechDrawGui
    import FreeCADGui as Gui
    from PySide import QtCore
    import time
    out=Path(directory)
    out.mkdir(parents=True,exist_ok=True)
    # Datum axes/planes have infinite extent and App::Part aggregates would
    # duplicate their children. Project only finite physical leaf features.
    shapes=[o for o in doc.Objects if o.isDerivedFrom('Part::Feature')
            and not o.Shape.isNull()
            and math.isfinite(o.Shape.BoundBox.DiagonalLength)
            and 0 < o.Shape.BoundBox.DiagonalLength < 1e7
            and not _prototype_geometry(o)
            and (include_enclosure or not any(getattr(p,'IntegraKind','') in ('CI_Panel','IA_Panel') for p in o.InList))]
    if not shapes:
        raise ValueError('No actual CAD geometry to project. Import or create the panel components first.')
    # Default general-arrangement sheets omit enclosure solids so internal
    # devices are visible. Callers can request enclosure views separately.
    box=shapes[0].Shape.BoundBox
    # Native view bounding uses global placements internally; scale conservatively
    # from source global envelopes to fit all three drawing frames.
    widths=[];heights=[]
    for o in shapes:
        b=o.Shape.BoundBox
        widths.append(max(b.XLength,b.YLength));heights.append(b.ZLength)
    extent=max(max(widths or [1]),max(heights or [1]),1)
    # Panel properties provide a more conservative assembly envelope.
    for r in records:
        if r['kind'] in ('CI_Panel','IA_Panel'):
            p=r['properties'];extent=max(extent,float(p.get('width_mm',p.get('width',1))),float(p.get('height_mm',p.get('height',1))))
    scale=min(1.,110./extent)
    from integracad.exports import acceptance_documentation_summary
    summary=acceptance_documentation_summary(records)
    chunks=list(_schedule_symbols(doc,None,records,0))
    total_sheets=len(chunks)
    pages=[]
    for i,lines in enumerate(chunks,1):
        page=doc.addObject('TechDraw::DrawPage','IA_Drawing')
        page.Label=f'{title} — {i}'
        tpl=doc.addObject('TechDraw::DrawSVGTemplate','IA_Template')
        path=out/f'sheet-{i:03d}-template.svg'
        template(path,title,i,total_sheets=total_sheets,banner=summary['banner'])
        tpl.Template=str(path)
        page.Template=tpl
        for name,direction,x,y in [('Front',(0,-1,0),75,184),('Side',(1,0,0),200,184),('Top',(0,0,1),335,184)]:
            view=doc.addObject('TechDraw::DrawViewPart','IA_'+name)
            view.Source=shapes
            view.Direction=App.Vector(*direction)
            if name == 'Side': view.XDirection=App.Vector(0,1,0)
            view.ScaleType='Custom'
            view.Scale=scale
            page.addView(view)
            view.X=x;view.Y=y
        symbol=doc.addObject('TechDraw::DrawViewSymbol','IA_Schedules')
        texts=''.join(f'<text x="0" y="{(j+1)*3.7}" font-size="2.8">{_e(line)}</text>' for j,line in enumerate(lines))
        symbol.Symbol=f'<svg xmlns="http://www.w3.org/2000/svg" width="385mm" height="55mm" viewBox="0 0 385 55"><g font-family="sans-serif" fill="black">{texts}</g></svg>'
        page.addView(symbol);symbol.X=210;symbol.Y=64
        doc.recompute()
        Gui.activeDocument().getObject(page.Name).show()
        # TechDraw computes hidden-line removal asynchronously. Process GUI
        # events until projection work has settled before exporting the scene.
        for _ in range(200):
            Gui.updateGui()
            QtCore.QCoreApplication.processEvents()
            time.sleep(0.05)
            if all(len(v.getVisibleEdges()) > 0 for v in page.Views if v.TypeId == "TechDraw::DrawViewPart"):
                break
        if any(len(v.getVisibleEdges()) == 0 for v in page.Views if v.TypeId == "TechDraw::DrawViewPart"):
            raise RuntimeError("TechDraw projection produced no edges; drawing was not exported")
        _add_dimensions(doc,page)
        Gui.updateGui()
        QtCore.QCoreApplication.processEvents()
        svg=out/f'panel-{i:03d}.svg';pdf=out/f'panel-{i:03d}.pdf'
        TechDrawGui.exportPageAsSvg(page,str(svg))
        TechDrawGui.exportPageAsPdf(page,str(pdf))
        pages.append({'page':page.Name,'svg':str(svg),'pdf':str(pdf),'scale':scale})
    return pages
