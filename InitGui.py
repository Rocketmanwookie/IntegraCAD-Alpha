"""FreeCAD Addon Manager entry point."""
from pathlib import Path
import sys
import freecad
_root = Path(__file__).resolve().parent
if str(_root) not in sys.path:
    sys.path.insert(0, str(_root))
if str(_root / 'freecad') not in freecad.__path__:
    freecad.__path__.append(str(_root / 'freecad'))
from freecad.IntegraCADAlpha.init_gui import *
