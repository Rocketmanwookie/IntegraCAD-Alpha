"""Register lazily so importing the domain never requires FreeCAD."""
from .workbench import IntegraCADWorkbench
import FreeCADGui
if 'IntegraCADWorkbench' not in FreeCADGui.listWorkbenches():
    FreeCADGui.addWorkbench(IntegraCADWorkbench())
