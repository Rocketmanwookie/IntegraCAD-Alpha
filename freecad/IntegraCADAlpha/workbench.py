"""One coherent workflow toolbar, plus project and designer commands."""
from pathlib import Path
import FreeCADGui as Gui

class IntegraCADWorkbench(Gui.Workbench):
    MenuText = 'IntegraCAD Alpha'
    ToolTip = 'Traceable controls design from machine terminal to panel'
    Icon = str(Path(__file__).parent/'resources/icons/integracad.svg')

    def Initialize(self):
        from .commands import register, WORKFLOW, SUPPORT
        register()
        from .preferences import register_preferences
        register_preferences()
        from .lifecycle import ensure_observer
        ensure_observer()
        self.appendToolbar('IntegraCAD Workflow', WORKFLOW)
        self.appendMenu('IntegraCAD Alpha', WORKFLOW + ['Separator'] + SUPPORT)
        self.appendToolbar('IntegraCAD Designer', SUPPORT)
    def Activated(self):
        pass
    def Deactivated(self):
        pass
    def GetClassName(self):
        return 'Gui::PythonWorkbench'
