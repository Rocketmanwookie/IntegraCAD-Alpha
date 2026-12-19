"""Native category→item catalog chooser; source metadata is never inferred."""
import copy
import json
from pathlib import Path


def catalog_items(catalog):
    """Keep each source product intact while deriving a display category.

    The list index is the stable selector key within this loaded catalog, so
    duplicate article numbers from different vendors remain selectable.
    """
    products=catalog.get('products',[]) if isinstance(catalog,dict) else catalog
    if not isinstance(products,list):raise ValueError('Catalog products must be a list')
    result=[]
    names={'cpu':'CPU','module':'Signal module','power_supply':'Power supply','remote_io':'Remote I/O','hmi':'HMI'}
    for index,product in enumerate(products):
        if not isinstance(product,dict):raise ValueError('Each catalog item must be an object')
        article=product.get('article_number',product.get('id',''))
        if not isinstance(article,str) or not article.strip():raise ValueError('Each item requires an article_number or id')
        category=product.get('category')
        if not category:
            role=product.get('kind')
            if not role and isinstance(product.get('roles'),list) and product['roles']:role=product['roles'][0]
            category=names.get(str(role),str(role or 'Other').replace('_',' ').capitalize())
        if not isinstance(category,str):raise ValueError('Item category must be text')
        result.append({'key':index,'category':category,'article_number':article,'manufacturer':str(product.get('manufacturer','')),
            'label':str(product.get('label',product.get('name',article))),'product':copy.deepcopy(product)})
    return result


def categories(items):return sorted({item['category'] for item in items},key=str.casefold)


def filter_items(items,category='',search=''):
    """Apply the category first, then search the complete selected product data."""
    text=search.strip().casefold()
    return [item for item in items if (not category or item['category']==category) and (not text or text in json.dumps(item['product'],ensure_ascii=False,sort_keys=True).casefold())]


def default_hardware_catalog_path(saved_path='', *, root=None):
    """Resolve saved preference, else modular Sourced Hardware Catalog, else legacy sample."""
    if saved_path:
        saved=Path(saved_path)
        if saved.is_file():return saved
    base=Path(root) if root is not None else Path(__file__).resolve().parents[2]
    manifest=base/'catalogs'/'index.json'
    if manifest.is_file():return manifest
    return base/'examples'/'siemens-g2-catalog.json'


def read_catalog(path):
    """Load a user-selected catalog or modular manifest and reject nonfinite JSON values."""
    from integracad.catalog import load_catalog
    catalog=load_catalog(path)
    catalog_items(catalog)
    return catalog


class HardwareBrowser:
    """Qt chooser wrapper exposing explicit selection and its source catalog."""
    def __init__(self,project):
        from .commands import qt,ROOT
        import FreeCAD as App
        W,_=qt();self.W=W;self.project=project;self.catalog={'products':[]};self.items=[];self.action=None;self.selected=None
        self.dialog=W.QDialog();self.dialog.setWindowTitle('IntegraCAD Alpha · Hardware');self.dialog.resize(850,650)
        layout=W.QVBoxLayout(self.dialog)
        source_row=W.QHBoxLayout();self.source=W.QLineEdit();self.source.setReadOnly(True);self.source.setObjectName('hardwareCatalogSource');source_row.addWidget(self.source)
        load=W.QPushButton('Choose catalog…');source_row.addWidget(load);layout.addLayout(source_row)
        self.description=W.QLabel();self.description.setWordWrap(True);layout.addWidget(self.description)
        filters=W.QFormLayout();self.category=W.QComboBox();self.search=W.QLineEdit();self.search.setPlaceholderText('Search article, manufacturer, label or technical data');self.search.setClearButtonEnabled(True)
        self.item=W.QComboBox();self.category.setObjectName('hardwareCategory');self.search.setObjectName('hardwareSearch');self.item.setObjectName('hardwareItem');filters.addRow('Category',self.category);filters.addRow('Search',self.search);filters.addRow('Individual item',self.item);layout.addLayout(filters)
        self.details=W.QPlainTextEdit();self.details.setReadOnly(True);self.details.setObjectName('hardwareItemDetails');layout.addWidget(self.details)
        self.status=W.QLabel();layout.addWidget(self.status)
        workflow=W.QLabel('Suggested sequence: panel layout → place hardware → route physical wires → drawings. Safety work can continue in parallel.');workflow.setWordWrap(True);layout.addWidget(workflow)
        row=W.QHBoxLayout();self.place=W.QPushButton('Place selected item');configure=W.QPushButton('Configure from I/O');close=W.QPushButton('Close')
        for button in (self.place,configure,close):row.addWidget(button)
        layout.addLayout(row)
        self.category.currentIndexChanged.connect(self.refresh_items);self.search.textChanged.connect(self.refresh_items);self.item.currentIndexChanged.connect(self.refresh_details)
        self.place.clicked.connect(self.choose);configure.clicked.connect(self.configure);close.clicked.connect(self.dialog.reject)
        def load_file():
            path,_=W.QFileDialog.getOpenFileName(self.dialog,'Hardware catalog JSON',self.source.text(),'JSON (*.json)')
            if not path:return
            try:self.load(path)
            except Exception as exc:W.QMessageBox.warning(self.dialog,'Invalid catalog',str(exc))
        load.clicked.connect(load_file)
        prefs=App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha')
        path=default_hardware_catalog_path(prefs.GetString('HardwareCatalog',''),root=ROOT)
        if path.is_file():self.load(path)
        else:
            self.category.addItem('All categories','');self.refresh_items()
            self.description.setText('Choose a sourced catalog JSON file. This installation contains no default catalog.')

    def load(self,path):
        import FreeCAD as App
        catalog=read_catalog(path);items=catalog_items(catalog)
        self.catalog,self.items=catalog,items;self.source.setText(str(Path(path).resolve()))
        self.description.setText(catalog.get('description','Catalog item data is shown below; product ratings and geometry remain subject to source review.') if isinstance(catalog,dict) else 'User-selected catalog')
        self.category.blockSignals(True);self.category.clear();self.category.addItem('All categories','')
        for category in categories(items):self.category.addItem(category,category)
        self.category.blockSignals(False);self.refresh_items()
        App.ParamGet('User parameter:BaseApp/Preferences/Mod/IntegraCADAlpha').SetString('HardwareCatalog',self.source.text())

    def refresh_items(self,*args):
        category=self.category.currentData() or ''
        visible=filter_items(self.items,category,self.search.text())
        self.item.blockSignals(True);self.item.clear()
        for item in visible:self.item.addItem(item['article_number']+' · '+item['label']+(' · '+item['manufacturer'] if item['manufacturer'] else ''),item['key'])
        self.item.blockSignals(False);self.status.setText(str(len(visible))+' matching items / '+str(len(self.items))+' catalog items');self.refresh_details()

    def refresh_details(self,*args):
        key=self.item.currentData();selected=next((i for i in self.items if i['key']==key),None)
        self.place.setEnabled(selected is not None)
        self.details.setPlainText(json.dumps({'catalog_file':self.source.text(),'item':selected['product'],'source_review':'Source metadata is displayed, not certified; missing terminal or CAD data will not be invented.'},indent=2,ensure_ascii=False) if selected else 'No matching item. Change the category/search or load another catalog.')

    def choose(self):
        key=self.item.currentData();self.selected=next((i['product'] for i in self.items if i['key']==key),None)
        if self.selected is None:return
        self.action='place';self.dialog.accept()

    def configure(self):self.action='configure';self.dialog.accept()
    def exec_(self):return self.dialog.exec_()
