# freecad/IntegraCADAlpha/resources/icons/place_terminal.svg

[Original file](../../../../../../../freecad/IntegraCADAlpha/resources/icons/place_terminal.svg) · [All files](../../../../../FILE_GUIDE.md)

## What it is and what it does

Vector artwork for the place terminal icon. FreeCAD/Qt or documentation renders its SVG shapes; it contains no Python behavior.

Source SHA-256: `020cc1e32c19535f1a1d90a8434fcb4f67015d3b9ad06e78d5ba90e45fb64dd6`. Size: 2,147 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [docs/TOOLBAR_WORKFLOW.md](../../../../docs/TOOLBAR_WORKFLOW.md.md) — literal reference on line 157.
- [freecad/IntegraCADAlpha/commands.py](../../commands.py.md) — Command.GetResources icon-name rule for IA_PlaceTerminal.

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&lt;svg&#160;xmlns=&quot;http://www.w3.org/2000/svg&quot;&#160;width=&quot;32&quot;&#160;height=&quot;32&quot;&#160;viewBox=&quot;0&#160;0&#160;32&#160;32&quot;&gt;&lt;title&gt;Place&#160;a&#160;terminal&#160;on&#160;the&#160;selected&#160;device&lt;/title&gt;&lt;defs&#160;xmlns=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;linearGradient&#160;id=&quot;blue&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#93c7f4&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#396b9f&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;cyan&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#69ecf1&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#28a6b9&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;teal&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#76e6da&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#248a87&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;green&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#a5e564&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#4b9e48&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;gold&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#ffe476&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#c99422&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;red&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#ff8b7d&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#ca3d3e&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;paper&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#ffffff&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#d4dde3&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;linearGradient&#160;id=&quot;silver&quot;&#160;x1=&quot;0&quot;&#160;y1=&quot;0&quot;&#160;x2=&quot;0.8&quot;&#160;y2=&quot;1&quot;&gt;&lt;stop&#160;offset=&quot;0&quot;&#160;stop-color=&quot;#e7eef2&quot;&#160;/&gt;&lt;stop&#160;offset=&quot;1&quot;&#160;stop-color=&quot;#8ba0b1&quot;&#160;/&gt;&lt;/linearGradient&gt;&lt;/defs&gt;&lt;g&#160;stroke=&quot;#17232d&quot;&#160;stroke-width=&quot;1.6&quot;&#160;stroke-linecap=&quot;round&quot;&#160;stroke-linejoin=&quot;round&quot;&gt;</code> | SVG markup : defines the coordinate system/root, title markup, reusable definitions, a color gradient, a gradient color stop, a group of shapes. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L2"></a>2 | <code>&lt;path&#160;d=&quot;M3&#160;16l4-4h12v13l-4&#160;4H3z&quot;&#160;fill=&quot;url(#green)&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L3"></a>3 | <code>&lt;path&#160;d=&quot;M3&#160;16h12v13M15&#160;16l4-4&quot;&#160;fill=&quot;none&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L4"></a>4 | <code>&lt;rect&#160;x=&quot;5&quot;&#160;y=&quot;18&quot;&#160;width=&quot;8&quot;&#160;height=&quot;8&quot;&#160;rx=&quot;1&quot;&#160;fill=&quot;url(#silver)&quot;/&gt;</code> | SVG markup : defines a rectangle. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L5"></a>5 | <code>&lt;circle&#160;cx=&quot;9&quot;&#160;cy=&quot;22&quot;&#160;r=&quot;2.3&quot;&#160;fill=&quot;url(#gold)&quot;/&gt;</code> | SVG markup : defines a circle. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L6"></a>6 | <code>&lt;path&#160;d=&quot;M7.7&#160;23.3l2.6-2.6&quot;&#160;fill=&quot;none&quot;&#160;stroke-width=&quot;1.2&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L7"></a>7 | <code>&lt;path&#160;d=&quot;M6&#160;14h10&quot;&#160;fill=&quot;none&quot;&#160;stroke=&quot;#e8ffcc&quot;&#160;stroke-width=&quot;0.9&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L8"></a>8 | <code>&lt;circle&#160;cx=&quot;24&quot;&#160;cy=&quot;8&quot;&#160;r=&quot;4&quot;&#160;fill=&quot;url(#gold)&quot;/&gt;</code> | SVG markup : defines a circle. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L9"></a>9 | <code>&lt;path&#160;d=&quot;M24&#160;2v3m0&#160;6v3M18&#160;8h3m6&#160;0h3&quot;&#160;fill=&quot;none&quot;&#160;stroke=&quot;#17232d&quot;&#160;stroke-width=&quot;2.7&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L10"></a>10 | <code>&lt;path&#160;d=&quot;M24&#160;2v3m0&#160;6v3M18&#160;8h3m6&#160;0h3&quot;&#160;fill=&quot;none&quot;&#160;stroke=&quot;#fff0a0&quot;&#160;stroke-width=&quot;1.2&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L11"></a>11 | <code>&lt;path&#160;d=&quot;M24&#160;16l-5&#160;5&#160;3&#160;3-9&#160;2&#160;2-9&#160;2&#160;2&#160;5-5z&quot;&#160;fill=&quot;url(#blue)&quot;/&gt;</code> | SVG markup : defines a vector path. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
| <a id="L12"></a>12 | <code>&lt;/g&gt;&lt;/svg&gt;</code> | SVG markup closing the current element. Attributes supply positions, shapes, strokes, fills, and transforms to the renderer. |
