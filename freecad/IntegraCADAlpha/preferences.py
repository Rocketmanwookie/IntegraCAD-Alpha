"""Native FreeCAD preferences and explicitly sourced wire-rule profiles.

Registration follows FreeCAD's shipped Python PreferencesPage API. Engineering
rule contents come from the selected project profile, not standards titles.
"""
import json
import math
from pathlib import Path

PARAMETER_PATH='User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha'
_registered=False


def read_wire_profile(path):
    """Validate structure/source and retain user-provided rules exactly."""
    def reject(value):raise ValueError('Nonfinite JSON value: '+value)
    data=json.loads(Path(path).read_text(encoding='utf-8'),parse_constant=reject)
    if not isinstance(data,dict) or not isinstance(data.get('circuits'),dict):
        raise ValueError('Wire profile requires a circuits object keyed by circuit identity')
    for circuit,rule in data['circuits'].items():
        if not isinstance(rule,dict) or any(not rule.get(key) for key in ('profile','source','color','size_unit')):
            raise ValueError('Circuit '+str(circuit)+' requires profile, source, color and size_unit')
        value=rule.get('size')
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or value<=0:
            raise ValueError('Circuit '+str(circuit)+' requires a positive finite wire size')
        if rule['size_unit'] not in ('AWG','mm2'):raise ValueError('Wire size_unit must be AWG or mm2')
    return data


def selected_wire_rules(project=None):
    import FreeCAD as App
    filename=App.ParamGet(PARAMETER_PATH).GetString('WireRuleProfile','').strip()
    if not filename:return None
    path=Path(filename).expanduser()
    if not path.is_absolute():
        if project is None:raise ValueError('Relative wire profile paths require an open project')
        path=project.path.parent/path
    return read_wire_profile(path)


class PreferencesPage:
    def __init__(self,parent=None):
        from .commands import qt
        W,_=qt()
        self.form=W.QWidget(parent)
        self.form.setWindowTitle('Standards and wiring')
        layout=W.QFormLayout(self.form)
        self.spare=W.QDoubleSpinBox();self.spare.setRange(0,1000);self.spare.setDecimals(1);self.spare.setSuffix(' %')
        self.nfpa=W.QComboBox();self.nfpa.addItem('2024')
        self.ul_enabled=W.QCheckBox('Use UL 508A project profile')
        self.ul=W.QLineEdit('3 (revision 2025-06-26)');self.ul.setReadOnly(True)
        self.naming=W.QComboBox();self.naming.addItem('IEC')
        self.wire_profile=W.QLineEdit()
        file_row=W.QWidget();row=W.QHBoxLayout(file_row);row.setContentsMargins(0,0,0,0);row.addWidget(self.wire_profile)
        browse=W.QPushButton('Browse…');row.addWidget(browse)
        def choose():
            path,_=W.QFileDialog.getOpenFileName(self.form,'Source-backed wire rules',self.wire_profile.text(),'JSON (*.json)')
            if path:self.wire_profile.setText(path)
        browse.clicked.connect(choose)
        layout.addRow('Spare I/O',self.spare);layout.addRow('NFPA 79 edition',self.nfpa)
        layout.addRow(self.ul_enabled);layout.addRow('UL 508A edition',self.ul)
        layout.addRow('Device naming profile',self.naming);layout.addRow('Wire-rule profile file',file_row)
        note=W.QLabel('The profile must supply sourced per-circuit colors and sizes. Standards edition labels do not provide code tables or certify a design.')
        note.setWordWrap(True);layout.addRow(note)
        self.loadSettings()

    def loadSettings(self):
        import FreeCAD as App
        pref=App.ParamGet(PARAMETER_PATH)
        self.spare.setValue(pref.GetFloat('Spare',.2)*100)
        self.nfpa.setCurrentText(pref.GetString('NFPA79Edition','2024'))
        self.ul_enabled.setChecked(pref.GetBool('UL508AEnabled',False))
        self.ul.setText(pref.GetString('UL508AEdition','3 (revision 2025-06-26)'))
        self.naming.setCurrentText(pref.GetString('NamingProfile','IEC'))
        self.wire_profile.setText(pref.GetString('WireRuleProfile',''))

    def saveSettings(self):
        import FreeCAD as App
        filename=self.wire_profile.text().strip()
        if filename:
            path=Path(filename).expanduser()
            if path.is_absolute():read_wire_profile(path)
            else:
                from .commands import store
                read_wire_profile(store().path.parent/path)
        pref=App.ParamGet(PARAMETER_PATH)
        pref.SetFloat('Spare',self.spare.value()/100)
        pref.SetString('NFPA79Edition',self.nfpa.currentText())
        pref.SetBool('UL508AEnabled',self.ul_enabled.isChecked())
        pref.SetString('UL508AEdition',self.ul.text())
        pref.SetString('NamingProfile',self.naming.currentText())
        pref.SetString('WireRuleProfile',filename)


def register_preferences():
    global _registered
    if _registered:return
    import FreeCADGui as Gui
    Gui.addIconPath(str(Path(__file__).parent/'resources/icons'))
    Gui.addPreferencePage(PreferencesPage,'IntegraCADAlpha')
    _registered=True


def populate_wire_profile(project,rules):
    """Apply the selected per-circuit profile to persistent physical wires."""
    changed=[]
    by_circuit=(rules or {}).get('circuits',{})
    with project.transaction():
        for record in project.list():
            if record['kind'] not in ('CI_Wire','CI_Cable','wire','cable'):continue
            rule=by_circuit.get(str(record['properties'].get('circuit_id','')))
            if rule is None or record['properties'].get('wire_rule')==rule:continue
            changed.append(project.update(record['id'],{'wire_rule':rule,'review_status':'needs_review'}))
    return changed
