"""Install a link to this checkout without replacing another workbench."""
from pathlib import Path
import argparse

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--mod-directory',type=Path,default=Path.home()/'.local/share/FreeCAD/Mod')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    target=args.mod_directory/'IntegraCADAlpha'
    if target.is_symlink() and target.resolve()==root:
        print('Already installed:',target)
        return
    if target.exists() or target.is_symlink():
        raise SystemExit('Existing path preserved; choose a different Mod directory: '+str(target))
    args.mod_directory.mkdir(parents=True,exist_ok=True)
    target.symlink_to(root,target_is_directory=True)
    print('Installed:',target)
    print('Select IntegraCAD Alpha after the next FreeCAD launch.')
if __name__=='__main__':main()
