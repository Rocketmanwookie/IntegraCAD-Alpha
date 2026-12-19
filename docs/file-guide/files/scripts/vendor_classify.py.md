# scripts/vendor_classify.py

[Original file](../../../../scripts/vendor_classify.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Classify a file as belonging to a manufacturer, by explicit word.

Word boundaries stop substrings from matching: 'nvent' must not match 'Inventory' or
'Convention', and 'hammond' must not match an unrelated word. Used when sorting
downloaded files into vendor folders; a non-vendor file must classify as [].

Source SHA-256: `2640e0e2347db0d00724a14e737e672e53cbac4dc115dd40b12ab10831421608`. Size: 1,058 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

No direct reference found within the scanned source set. This does not prove the file is unused.

Incoming imports and literal references from other scanned files:

- [tests/test_vendor_classify.py](../tests/test_vendor_classify.py.md) — literal reference on line 1.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`re`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>classify</code> | [L25](#L25) | Defines classify(text: str); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Classify&#160;a&#160;file&#160;as&#160;belonging&#160;to&#160;a&#160;manufacturer,&#160;by&#160;explicit&#160;word.</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code></code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L3"></a>3 | <code>Word&#160;boundaries&#160;stop&#160;substrings&#160;from&#160;matching:&#160;&#x27;nvent&#x27;&#160;must&#160;not&#160;match&#160;&#x27;Inventory&#x27;&#160;or</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L4"></a>4 | <code>&#x27;Convention&#x27;,&#160;and&#160;&#x27;hammond&#x27;&#160;must&#160;not&#160;match&#160;an&#160;unrelated&#160;word.&#160;Used&#160;when&#160;sorting</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L5"></a>5 | <code>downloaded&#160;files&#160;into&#160;vendor&#160;folders;&#160;a&#160;non-vendor&#160;file&#160;must&#160;classify&#160;as&#160;[].</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L6"></a>6 | <code>&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L7"></a>7 | <code>import&#160;re</code> | Imports re so this scope can use those modules. |
| <a id="L8"></a>8 | <code></code> | Blank separator; no executable instruction. |
| <a id="L9"></a>9 | <code>VENDOR_PATTERNS&#160;=&#160;{</code> | Assigns a dictionary with keys &#x27;siemens&#x27;, &#x27;phoenix&#x27;, &#x27;hammond&#x27;, &#x27;nvent_hoffman&#x27;, &#x27;panduit&#x27;, &#x27;weidmuller&#x27;, &#x27;pilz&#x27;, &#x27;schmersal&#x27;, &#x27;wago&#x27;, &#x27;citel&#x27;, &#x27;erico&#x27; to VENDOR_PATTERNS. |
| <a id="L10"></a>10 | <code>&#160;&#160;&#160;&#160;&#x27;siemens&#x27;:&#160;r&#x27;\bsiemens\b&#124;\bSIEMENSKinControl\b&#124;\b(6ES7&#124;6AV&#124;6EP&#124;6GK&#124;3RV&#124;3RT&#124;3RH&#124;3RA&#124;3TK&#124;3TH&#124;3SK&#124;3SU&#124;3VA&#124;8WD)\d&#124;\bG_ST70_XX_&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;siemens&#x27; → &#x27;\\bsiemens\\b&#124;\\bSIEMENSKinControl\\b&#124;\\b(6ES7&#124;6AV&#124;6EP&#124;6GK&#124;3RV&#124;3RT&#124;3RH&#124;3RA&#124;3TK&#124;3TH&#124;3SK&#124;3SU&#124;3VA&#124;8WD)\\d&#124;\\bG_ST70_XX_&#x27;. |
| <a id="L11"></a>11 | <code>&#160;&#160;&#160;&#160;&#x27;phoenix&#x27;:&#160;r&#x27;\bphoenix\b&#124;\bval-sec\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;phoenix&#x27; → &#x27;\\bphoenix\\b&#124;\\bval-sec\\b&#x27;. |
| <a id="L12"></a>12 | <code>&#160;&#160;&#160;&#160;&#x27;hammond&#x27;:&#160;r&#x27;\bhammond\b&#124;\bEN4SD&#124;\bEPG?3036\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;hammond&#x27; → &#x27;\\bhammond\\b&#124;\\bEN4SD&#124;\\bEPG?3036\\b&#x27;. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&#x27;nvent_hoffman&#x27;:&#160;r&#x27;\bnvent\b&#124;\bhoffman\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;nvent_hoffman&#x27; → &#x27;\\bnvent\\b&#124;\\bhoffman\\b&#x27;. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#x27;panduit&#x27;:&#160;r&#x27;\bpanduit\b&#124;\bpanelmax\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;panduit&#x27; → &#x27;\\bpanduit\\b&#124;\\bpanelmax\\b&#x27;. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#x27;weidmuller&#x27;:&#160;r&#x27;\bweidm\w*&#124;\b1933750000\b&#124;\b1875210000\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;weidmuller&#x27; → &#x27;\\bweidm\\w*&#124;\\b1933750000\\b&#124;\\b1875210000\\b&#x27;. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#x27;pilz&#x27;:&#160;r&#x27;\bpilz\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;pilz&#x27; → &#x27;\\bpilz\\b&#x27;. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#x27;schmersal&#x27;:&#160;r&#x27;\bschmersal\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;schmersal&#x27; → &#x27;\\bschmersal\\b&#x27;. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#x27;wago&#x27;:&#160;r&#x27;\bwago\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;wago&#x27; → &#x27;\\bwago\\b&#x27;. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#x27;citel&#x27;:&#160;r&#x27;\bcitel\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;citel&#x27; → &#x27;\\bcitel\\b&#x27;. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#x27;erico&#x27;:&#160;r&#x27;\berico\b&#x27;,</code> | Part of the operation begun on line 9. Adds dictionary entry &#x27;erico&#x27; → &#x27;\\berico\\b&#x27;. |
| <a id="L21"></a>21 | <code>}</code> | Closes or continues the expression begun on line 9: Assigns a dictionary with keys &#x27;siemens&#x27;, &#x27;phoenix&#x27;, &#x27;hammond&#x27;, &#x27;nvent_hoffman&#x27;, &#x27;panduit&#x27;, &#x27;weidmuller&#x27;, &#x27;pilz&#x27;, &#x27;schmersal&#x27;, &#x27;wago&#x27;, &#x27;citel&#x27;, &#x27;erico&#x27; to VENDOR_PATTERNS. |
| <a id="L22"></a>22 | <code>_COMPILED&#160;=&#160;{k:&#160;re.compile(v,&#160;re.IGNORECASE)&#160;for&#160;k,&#160;v&#160;in&#160;VENDOR_PATTERNS.items()}</code> | Assigns values built from k: the result of re.compile(v, re.IGNORECASE), for (k, v) in the result of VENDOR_PATTERNS.items() to _COMPILED. |
| <a id="L23"></a>23 | <code></code> | Blank separator; no executable instruction. |
| <a id="L24"></a>24 | <code></code> | Blank separator; no executable instruction. |
| <a id="L25"></a>25 | <code>def&#160;classify(text:&#160;str)&#160;-&gt;&#160;list:</code> | Defines classify(text: str); its body runs when called. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;return&#160;[vendor&#160;for&#160;vendor,&#160;rx&#160;in&#160;_COMPILED.items()&#160;if&#160;rx.search(text)]</code> | Returns values built from vendor, for (vendor, rx) in the result of _COMPILED.items() when the result of rx.search(text) to the caller and leaves this function. |
