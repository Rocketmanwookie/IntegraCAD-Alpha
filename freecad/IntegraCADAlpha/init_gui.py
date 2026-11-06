"""Register lazily so importing the domain never requires FreeCAD."""
from .workbench import IntegraCADWorkbench
import FreeCADGui
FreeCADGui.addWorkbench(IntegraCADWorkbench())
