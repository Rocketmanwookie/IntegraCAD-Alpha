"""Build a source Addon archive from tracked files, never runtime secrets/data."""
from pathlib import Path
import argparse
import json
import subprocess
from zipfile import ZipFile, ZIP_DEFLATED


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    if args.output.exists():raise SystemExit('Output exists; choose a new archive name')
    # BUILD_INFO names HEAD; never package different working-tree bytes or
    # silently omit new modules that have not been committed yet. Ignored build
    # outputs are intentionally excluded by Git's normal status rules.
    dirty=subprocess.check_output(['git','status','--porcelain=v1','-z','--untracked-files=all'],cwd=root)
    if dirty:raise SystemExit('Source tree is not clean; commit intended changes before packaging')
    required=['package.xml','LICENSE','freecad/IntegraCADAlpha/__init__.py','freecad/IntegraCADAlpha/init_gui.py','integracad/project.py']
    files=subprocess.check_output(['git','ls-files','-z'],cwd=root).decode().split('\0')
    files=[name for name in files if name]
    if not all(name in files for name in required):raise SystemExit('Commit the complete workbench sources before packaging')
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(args.output,'w',ZIP_DEFLATED) as archive:
        for name in files:
            if name in ('BUILD_INFO.json','CLAUDE.md','docs/reports/manufacturer-sources.pdf') or name.startswith(('.agents/','.github/')):continue
            path=root/name
            if not path.is_file() or path.is_symlink():raise SystemExit('Unexpected tracked entry: '+name)
            if path.suffix.lower() in ('.sqlite','.db','.fcstd','.pdf') or path.name=='.env':
                raise SystemExit('Runtime/private asset is not part of a source Addon: '+name)
            archive.write(path,'IntegraCADAlpha/'+name)
        archive.writestr('IntegraCADAlpha/BUILD_INFO.json',json.dumps({'commit':commit,'status':'development checkpoint; see docs/STATUS.md'},indent=2))
    with ZipFile(args.output) as archive:
        if archive.testzip():raise SystemExit('Archive validation failed')
        names=archive.namelist()
        if len(names)!=len(set(names)):raise SystemExit('Archive contains duplicate entries')
    print(args.output)
    print('Source commit:',commit)

if __name__=='__main__':main()
