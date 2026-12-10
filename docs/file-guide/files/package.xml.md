# package.xml

[Original file](../../../package.xml) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Tells FreeCAD Addon Manager the package identity, workbench class, namespaced source directory, icons, and add-on dependencies.

Source SHA-256: `58fb7a28da6e04c2c0cf530d594f003021ebdcd97a64198a6da6cd1b98e3f778`. Size: 1,096 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [LICENSE](LICENSE.md) — literal reference on line 7.
- [freecad/IntegraCADAlpha/resources/icons/integracad.svg](freecad/IntegraCADAlpha/resources/icons/integracad.svg.md) — literal reference on line 18.

Incoming imports and literal references from other scanned files:

- [docs/BACKLOG.md](docs/BACKLOG.md.md) — literal reference on line 44.
- [docs/FILE_CLEANUP_AUDIT.md](docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 132.
- [docs/QUICK_START.md](docs/QUICK_START.md.md) — literal reference on line 3.
- [docs/evidence/2026-11-06-final-package-qa.md](docs/evidence/2026-11-06-final-package-qa.md.md) — literal reference on line 11.
- [docs/evidence/2026-11-06-source-package-audit.md](docs/evidence/2026-11-06-source-package-audit.md.md) — literal reference on line 20.
- [docs/superpowers/plans/2026-11-06-integracad-alpha.md](docs/superpowers/plans/2026-11-06-integracad-alpha.md.md) — literal reference on line 40.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 36.
- [scripts/package_workbench.py](scripts/package_workbench.py.md) — literal reference on line 20.
- [tests/test_packaging.py](tests/test_packaging.py.md) — literal reference on line 18.
- [tests/test_retired_modules.py](tests/test_retired_modules.py.md) — literal reference on line 11.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&lt;?xml&#160;version=&quot;1.0&quot;&#160;encoding=&quot;UTF-8&quot;?&gt;</code> | XML package metadata closing the current element; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L2"></a>2 | <code>&lt;package&#160;xmlns=&quot;https://wiki.freecad.org/Package_Metadata&quot;&#160;format=&quot;1&quot;&gt;</code> | XML package metadata : defines package; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L3"></a>3 | <code>&#160;&#160;&lt;name&gt;IntegraCAD&#160;Alpha&lt;/name&gt;</code> | XML package metadata : defines name; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L4"></a>4 | <code>&#160;&#160;&lt;description&gt;Controls&#160;engineering&#160;workbench&#160;with&#160;traceable&#160;terminals,&#160;panel&#160;layout&#160;and&#160;reviewed&#160;documentation.&lt;/description&gt;</code> | XML package metadata : defines description; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L5"></a>5 | <code>&#160;&#160;&lt;version&gt;0.1.0&lt;/version&gt;</code> | XML package metadata : defines version; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L6"></a>6 | <code>&#160;&#160;&lt;date&gt;2026-11-23&lt;/date&gt;</code> | XML package metadata : defines date; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L7"></a>7 | <code>&#160;&#160;&lt;license&#160;file=&quot;LICENSE&quot;&gt;MIT&lt;/license&gt;</code> | XML package metadata : defines license; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L8"></a>8 | <code>&#160;&#160;&lt;maintainer&#160;email=&quot;lierdg@outlook.com&quot;&gt;IntegraCAD&#160;Alpha&#160;contributors&lt;/maintainer&gt;</code> | XML package metadata : defines maintainer; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L9"></a>9 | <code>&#160;&#160;&lt;url&#160;type=&quot;repository&quot;&#160;branch=&quot;main&quot;&gt;https://github.com/Rocketmanwookie/IntegraCAD-Alpha&lt;/url&gt;</code> | XML package metadata : defines url; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L10"></a>10 | <code>&#160;&#160;&lt;content&gt;</code> | XML package metadata : defines content; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&lt;workbench&gt;</code> | XML package metadata : defines workbench; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;name&gt;IntegraCADAlpha&lt;/name&gt;</code> | XML package metadata : defines name; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;classname&gt;IntegraCADWorkbench&lt;/classname&gt;</code> | XML package metadata : defines classname; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;subdirectory&gt;freecad/IntegraCADAlpha&lt;/subdirectory&gt;</code> | XML package metadata : defines subdirectory; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&lt;icon&gt;resources/icons/integracad.svg&lt;/icon&gt;</code> | XML package metadata : defines icon; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&lt;/workbench&gt;</code> | XML package metadata closing the current element; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L17"></a>17 | <code>&#160;&#160;&lt;/content&gt;</code> | XML package metadata closing the current element; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L18"></a>18 | <code>&#160;&#160;&lt;icon&gt;freecad/IntegraCADAlpha/resources/icons/integracad.svg&lt;/icon&gt;</code> | XML package metadata : defines icon; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L19"></a>19 | <code>&#160;&#160;&lt;depend&gt;Cables&#160;Workbench&lt;/depend&gt;</code> | XML package metadata : defines depend; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L20"></a>20 | <code>&#160;&#160;&lt;depend&gt;Fasteners&#160;Workbench&lt;/depend&gt;</code> | XML package metadata : defines depend; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L21"></a>21 | <code>&#160;&#160;&lt;depend&gt;Bill&#160;of&#160;Materials&#160;Workbench&lt;/depend&gt;</code> | XML package metadata : defines depend; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L22"></a>22 | <code>&#160;&#160;&lt;url&#160;type=&quot;readme&quot;&gt;https://github.com/Rocketmanwookie/IntegraCAD-Alpha/blob/main/README.md&lt;/url&gt;</code> | XML package metadata : defines url; FreeCAD reads these values to discover and describe the add-on. |
| <a id="L23"></a>23 | <code>&lt;/package&gt;</code> | XML package metadata closing the current element; FreeCAD reads these values to discover and describe the add-on. |
