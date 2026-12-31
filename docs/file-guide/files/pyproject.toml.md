# pyproject.toml

[Original file](../../../pyproject.toml) · [All files](../FILE_GUIDE.md)

## What it is and what it does

Configures Python packaging, Python-version requirements, package discovery, and included HTML/SVG resources.

Source SHA-256: `3d12cda6af9670442fabdb15e16924f7b684ef3e12fe26bf18ed4d36166d3f07`. Size: 510 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [freecad/IntegraCADAlpha/__init__.py](freecad/IntegraCADAlpha/__init__.py.md) — literal reference on line 13.
- [integracad/__init__.py](integracad/__init__.py.md) — literal reference on line 13.
- [integracad_server/__init__.py](integracad_server/__init__.py.md) — literal reference on line 13.

Incoming imports and literal references from other scanned files:

- [docs/FILE_CLEANUP_AUDIT.md](docs/FILE_CLEANUP_AUDIT.md.md) — literal reference on line 135.
- [scripts/explain_repository.py](scripts/explain_repository.py.md) — literal reference on line 37.
- [tests/test_packaging.py](tests/test_packaging.py.md) — literal reference on line 69.
- [tests/test_retired_modules.py](tests/test_retired_modules.py.md) — literal reference on line 11.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>[build-system]</code> | Selects the build-system settings table. |
| <a id="L2"></a>2 | <code>requires&#160;=&#160;[&quot;setuptools&gt;=68&quot;]</code> | Sets requires in build-system to [&quot;setuptools&gt;=68&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L3"></a>3 | <code>build-backend&#160;=&#160;&quot;setuptools.build_meta&quot;</code> | Sets build-backend in build-system to &quot;setuptools.build_meta&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L4"></a>4 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L5"></a>5 | <code>[project]</code> | Selects the project settings table. |
| <a id="L6"></a>6 | <code>name&#160;=&#160;&quot;integracad-alpha&quot;</code> | Sets name in project to &quot;integracad-alpha&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L7"></a>7 | <code>version&#160;=&#160;&quot;0.1.0&quot;</code> | Sets version in project to &quot;0.1.0&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L8"></a>8 | <code>description&#160;=&#160;&quot;Traceable&#160;controls&#160;engineering&#160;domain&#160;and&#160;FreeCAD&#160;workbench&quot;</code> | Sets description in project to &quot;Traceable controls engineering domain and FreeCAD workbench&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L9"></a>9 | <code>requires-python&#160;=&#160;&quot;&gt;=3.10&quot;</code> | Sets requires-python in project to &quot;&gt;=3.10&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L10"></a>10 | <code>license&#160;=&#160;&quot;MIT&quot;</code> | Sets license in project to &quot;MIT&quot;. This is declarative data; its consumer decides how it is used. |
| <a id="L11"></a>11 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L12"></a>12 | <code>[tool.setuptools.packages.find]</code> | Selects the tool.setuptools.packages.find settings table. |
| <a id="L13"></a>13 | <code>include&#160;=&#160;[&quot;integracad*&quot;,&#160;&quot;freecad.IntegraCADAlpha*&quot;,&#160;&quot;integracad_server*&quot;]</code> | Sets include in tool.setuptools.packages.find to [&quot;integracad*&quot;, &quot;freecad.IntegraCADAlpha*&quot;, &quot;integracad_server*&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L14"></a>14 | <code>namespaces&#160;=&#160;true</code> | Sets namespaces in tool.setuptools.packages.find to true. This is declarative data; its consumer decides how it is used. |
| <a id="L15"></a>15 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L16"></a>16 | <code>[tool.setuptools.package-data]</code> | Selects the tool.setuptools.package-data settings table. |
| <a id="L17"></a>17 | <code>&quot;freecad.IntegraCADAlpha&quot;&#160;=&#160;[&quot;resources/icons/*.svg&quot;]</code> | Sets &quot;freecad.IntegraCADAlpha&quot; in tool.setuptools.package-data to [&quot;resources/icons/*.svg&quot;]. This is declarative data; its consumer decides how it is used. |
| <a id="L18"></a>18 | <code></code> | Blank separator; adds visual spacing without supplying a value or instruction. |
| <a id="L19"></a>19 | <code>&quot;integracad_server&quot;&#160;=&#160;[&quot;index.html&quot;]</code> | Sets &quot;integracad_server&quot; in tool.setuptools.package-data to [&quot;index.html&quot;]. This is declarative data; its consumer decides how it is used. |
