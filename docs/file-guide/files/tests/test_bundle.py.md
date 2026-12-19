# tests/test_bundle.py

[Original file](../../../../tests/test_bundle.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for bundle. The test methods below specify the individual success and failure cases.

Source SHA-256: `a65397cd323772d3ed213dd9725223723089f694f96712bceefc7b117b56dd0d`. Size: 4,273 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad/bundle.py](../integracad/bundle.py.md) — import on line 10; literal reference on line 10.
- [integracad/portable.py](../integracad/portable.py.md) — import on line 9; literal reference on line 9.
- [integracad/project.py](../integracad/project.py.md) — import on line 8; literal reference on line 8.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`json`, `os`, `pathlib`, `tempfile`, `unittest`, `zipfile`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>BundleTests</code> | [L12](#L12) | Defines the BundleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>BundleTests.setUp</code> | [L13](#L13) | Defines setUp(self); its body runs when called. |
| <code>BundleTests.tearDown</code> | [L24](#L24) | Defines tearDown(self); its body runs when called. |
| <code>BundleTests.test_complete_project_bundle_relocates_with_assets_and_history</code> | [L25](#L25) | Regression scenario: complete project bundle relocates with assets and history. Read the assertions for the exact expected result. |
| <code>BundleTests.test_existing_destinations_and_external_or_symlink_assets_are_refused</code> | [L36](#L36) | Regression scenario: existing destinations and external or symlink assets are refused. Read the assertions for the exact expected result. |
| <code>BundleTests.test_zip_traversal_symlinks_and_duplicate_names_are_rejected</code> | [L45](#L45) | Regression scenario: zip traversal symlinks and duplicate names are rejected. Read the assertions for the exact expected result. |
| <code>BundleTests.test_corrupt_manifest_hash_does_not_leave_partial_destination</code> | [L59](#L59) | Regression scenario: corrupt manifest hash does not leave partial destination. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L2"></a>2 | <code>import&#160;os</code> | Imports os so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L4"></a>4 | <code>import&#160;tempfile</code> | Imports tempfile so this scope can use those modules. |
| <a id="L5"></a>5 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L6"></a>6 | <code>from&#160;zipfile&#160;import&#160;ZipFile,ZipInfo</code> | Imports ZipFile, ZipInfo from zipfile. |
| <a id="L7"></a>7 | <code></code> | Blank separator; no executable instruction. |
| <a id="L8"></a>8 | <code>from&#160;integracad.project&#160;import&#160;ProjectStore</code> | Imports ProjectStore from integracad.project. |
| <a id="L9"></a>9 | <code>from&#160;integracad.portable&#160;import&#160;project_id</code> | Imports project_id from integracad.portable. |
| <a id="L10"></a>10 | <code>from&#160;integracad.bundle&#160;import&#160;export_bundle,&#160;import_bundle</code> | Imports export_bundle, import_bundle from integracad.bundle. |
| <a id="L11"></a>11 | <code></code> | Blank separator; no executable instruction. |
| <a id="L12"></a>12 | <code>class&#160;BundleTests(unittest.TestCase):</code> | Defines the BundleTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;def&#160;setUp(self):</code> | Defines setUp(self); its body runs when called. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)</code> | Assigns the result of tempfile.TemporaryDirectory() to self.temp. Assigns the result of Path(self.temp.name) to self.base. |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.project=self.base/&#x27;source&#x27;;self.project.mkdir()</code> | Assigns self.base divided by &#x27;source&#x27; to self.project. Calls self.project.mkdir without arguments; its implementation determines the effects. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store=ProjectStore(self.project/&#x27;controls.sqlite&#x27;);project_id(self.store)</code> | Assigns the result of ProjectStore(self.project divided by &#x27;controls.sqlite&#x27;) to self.store. Calls project_id with self.store; its implementation determines the effects. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(self.project/&#x27;machine.FCStd&#x27;).write_bytes(b&#x27;test&#160;CAD&#160;container,&#160;never&#160;executed&#x27;)</code> | Calls (self.project / &#x27;machine.FCStd&#x27;).write_bytes with b&#x27;test CAD container, never executed&#x27;; its implementation determines the effects. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;external=self.base/&#x27;part.step&#x27;;external.write_bytes(b&#x27;test&#160;STEP&#160;geometry&#x27;)</code> | Assigns self.base divided by &#x27;part.step&#x27; to external. Calls external.write_bytes with b&#x27;test STEP geometry&#x27;; its implementation determines the effects. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.asset=self.store.import_asset(external)</code> | Assigns the result of self.store.import_asset(external) to self.asset. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.part=self.store.create(&#x27;CI_LibraryPart&#x27;,&#x27;Part&#x27;,{&#x27;asset_path&#x27;:self.asset})</code> | Assigns the result of self.store.create(&#x27;CI_LibraryPart&#x27;, &#x27;Part&#x27;, a dictionary with keys &#x27;asset_path&#x27;) to self.part. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;submission=self.store.submit({&#x27;kind&#x27;:&#x27;CI_Device&#x27;},&#x27;sales&#x27;);self.store.approve(submission[&#x27;id&#x27;],&#x27;designer&#x27;)</code> | Assigns the result of self.store.submit(a dictionary with keys &#x27;kind&#x27;, &#x27;sales&#x27;) to submission. Calls self.store.approve with submission[&#x27;id&#x27;]; &#x27;designer&#x27;; its implementation determines the effects. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.store.set_exchange(&#x27;history&#x27;,{&#x27;receipt&#x27;:&#x27;accepted&#x27;})</code> | Calls self.store.set_exchange with &#x27;history&#x27;; a dictionary with keys &#x27;receipt&#x27;; its implementation determines the effects. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.archive=self.base/&#x27;project.zip&#x27;</code> | Assigns self.base divided by &#x27;project.zip&#x27; to self.archive. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;def&#160;tearDown(self):self.store.close();self.temp.cleanup()</code> | Defines tearDown(self); its body runs when called. Calls self.store.close without arguments; its implementation determines the effects. Calls self.temp.cleanup without arguments; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;def&#160;test_complete_project_bundle_relocates_with_assets_and_history(self):</code> | Defines test_complete_project_bundle_relocates_with_assets_and_history(self); its body runs when called. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;export_bundle(self.store,self.archive,files=[&#x27;machine.FCStd&#x27;])</code> | Calls export_bundle with self.store; self.archive; files=a list containing &#x27;machine.FCStd&#x27;; its implementation determines the effects. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target=self.base/&#x27;imported&#x27;;database=import_bundle(self.archive,target)</code> | Assigns self.base divided by &#x27;imported&#x27; to target. Assigns the result of import_bundle(self.archive, target) to database. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(database,target/&#x27;controls.sqlite&#x27;)</code> | Runs the test check self.assertEqual(database, target / &#x27;controls.sqlite&#x27;); a failed assertion marks the test as failed. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ProjectStore(database)&#160;as&#160;restored:</code> | Enters the result of ProjectStore(database) as restored; the context manager handles exit, including exceptions. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(restored.get(self.part[&#x27;id&#x27;]),self.part)</code> | Runs the test check self.assertEqual(restored.get(self.part[&#x27;id&#x27;]), self.part); a failed assertion marks the test as failed. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(restored.get_exchange(&#x27;history&#x27;),{&#x27;receipt&#x27;:&#x27;accepted&#x27;})</code> | Runs the test check self.assertEqual(restored.get_exchange(&#x27;history&#x27;), {&#x27;receipt&#x27;: &#x27;accepted&#x27;}); a failed assertion marks the test as failed. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(restored.submissions()[0][&#x27;status&#x27;],&#x27;approved&#x27;)</code> | Runs the test check self.assertEqual(restored.submissions()[0][&#x27;status&#x27;], &#x27;approved&#x27;); a failed assertion marks the test as failed. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(project_id(restored),project_id(self.store))</code> | Runs the test check self.assertEqual(project_id(restored), project_id(self.store)); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual((target/self.asset).read_bytes(),b&#x27;test&#160;STEP&#160;geometry&#x27;)</code> | Runs the test check self.assertEqual((target / self.asset).read_bytes(), b&#x27;test STEP geometry&#x27;); a failed assertion marks the test as failed. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual((target/&#x27;machine.FCStd&#x27;).read_bytes(),(self.project/&#x27;machine.FCStd&#x27;).read_bytes())</code> | Runs the test check self.assertEqual((target / &#x27;machine.FCStd&#x27;).read_bytes(), (self.project / &#x27;machine.FCStd&#x27;).read_bytes()); a failed assertion marks the test as failed. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;def&#160;test_existing_destinations_and_external_or_symlink_assets_are_refused(self):</code> | Defines test_existing_destinations_and_external_or_symlink_assets_are_refused(self); its body runs when called. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;export_bundle(self.store,self.archive)</code> | Calls export_bundle with self.store; self.archive; its implementation determines the effects. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):export_bundle(self.store,self.archive)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls export_bundle with self.store; self.archive; its implementation determines the effects. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):export_bundle(self.store,self.base/&#x27;external.zip&#x27;,files=[&#x27;../part.step&#x27;])</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls export_bundle with self.store; self.base divided by &#x27;external.zip&#x27;; files=a list containing &#x27;../part.step&#x27;; its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;link=self.project/&#x27;link.step&#x27;;link.symlink_to(self.base/&#x27;part.step&#x27;)</code> | Assigns self.project divided by &#x27;link.step&#x27; to link. Calls link.symlink_to with self.base divided by &#x27;part.step&#x27;; its implementation determines the effects. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):export_bundle(self.store,self.base/&#x27;link.zip&#x27;,files=[&#x27;link.step&#x27;])</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls export_bundle with self.store; self.base divided by &#x27;link.zip&#x27;; files=a list containing &#x27;link.step&#x27;; its implementation determines the effects. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target=self.base/&#x27;existing&#x27;;target.mkdir();(target/&#x27;keep&#x27;).write_text(&#x27;keep&#x27;)</code> | Assigns self.base divided by &#x27;existing&#x27; to target. Calls target.mkdir without arguments; its implementation determines the effects. Calls (target / &#x27;keep&#x27;).write_text with &#x27;keep&#x27;; its implementation determines the effects. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):import_bundle(self.archive,target)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls import_bundle with self.archive; target; its implementation determines the effects. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual((target/&#x27;keep&#x27;).read_text(),&#x27;keep&#x27;)</code> | Runs the test check self.assertEqual((target / &#x27;keep&#x27;).read_text(), &#x27;keep&#x27;); a failed assertion marks the test as failed. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;def&#160;test_zip_traversal_symlinks_and_duplicate_names_are_rejected(self):</code> | Defines test_zip_traversal_symlinks_and_duplicate_names_are_rejected(self); its body runs when called. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;index,names&#160;in&#160;enumerate([[&#x27;../escape&#x27;],[&#x27;/absolute&#x27;],[&#x27;nested\\escape&#x27;],[&#x27;file&#x27;,&#x27;file&#x27;]]):</code> | Loops through index/value pairs from a list containing a list containing &#x27;../escape&#x27;, a list containing &#x27;/absolute&#x27;, a list containing &#x27;nested\\escape&#x27;, a list containing &#x27;file&#x27;, &#x27;file&#x27;, assigning each item to (index, names). |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=self.base/f&#x27;unsafe{index}.zip&#x27;</code> | Assigns self.base divided by formatted text f&#x27;unsafe{index}.zip&#x27; to path. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ZipFile(path,&#x27;w&#x27;)&#160;as&#160;archive:</code> | Enters the result of ZipFile(path, &#x27;w&#x27;) as archive; the context manager handles exit, including exceptions. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;names:</code> | Loops through names, assigning each item to name. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;name&#160;in&#160;archive.namelist():</code> | Checks whether name is in the result of archive.namelist(); runs this branch only when true. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertWarnsRegex(UserWarning,&#x27;Duplicate&#160;name&#x27;):archive.writestr(name,b&#x27;no&#x27;)</code> | Enters the result of self.assertWarnsRegex(UserWarning, &#x27;Duplicate name&#x27;); the context manager handles exit, including exceptions. Calls archive.writestr with name; b&#x27;no&#x27;; its implementation determines the effects. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;else:archive.writestr(name,b&#x27;no&#x27;)</code> | Calls archive.writestr with name; b&#x27;no&#x27;; its implementation determines the effects. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):import_bundle(path,self.base/f&#x27;unsafe-target{index}&#x27;)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls import_bundle with path; self.base divided by formatted text f&#x27;unsafe-target{index}&#x27;; its implementation determines the effects. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=self.base/&#x27;symlink.zip&#x27;</code> | Assigns self.base divided by &#x27;symlink.zip&#x27; to path. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ZipFile(path,&#x27;w&#x27;)&#160;as&#160;archive:</code> | Enters the result of ZipFile(path, &#x27;w&#x27;) as archive; the context manager handles exit, including exceptions. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;info=ZipInfo(&#x27;link&#x27;);info.create_system=3;info.external_attr=(0o120777&lt;&lt;16)</code> | Assigns the result of ZipInfo(&#x27;link&#x27;) to info. Assigns 3 to info.create_system. Assigns 41471 shifted left by 16 to info.external_attr. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;archive.writestr(info,b&#x27;/etc/passwd&#x27;)</code> | Calls archive.writestr with info; b&#x27;/etc/passwd&#x27;; its implementation determines the effects. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):import_bundle(path,self.base/&#x27;symlink-target&#x27;)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls import_bundle with path; self.base divided by &#x27;symlink-target&#x27;; its implementation determines the effects. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;def&#160;test_corrupt_manifest_hash_does_not_leave_partial_destination(self):</code> | Defines test_corrupt_manifest_hash_does_not_leave_partial_destination(self); its body runs when called. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;export_bundle(self.store,self.archive)</code> | Calls export_bundle with self.store; self.archive; its implementation determines the effects. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;corrupted=self.base/&#x27;corrupt.zip&#x27;</code> | Assigns self.base divided by &#x27;corrupt.zip&#x27; to corrupted. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ZipFile(self.archive)&#160;as&#160;original,ZipFile(corrupted,&#x27;w&#x27;)&#160;as&#160;bad:</code> | Enters the result of ZipFile(self.archive) as original; the result of ZipFile(corrupted, &#x27;w&#x27;) as bad; the context manager handles exit, including exceptions. |
| <a id="L63"></a>63 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;item&#160;in&#160;original.infolist():</code> | Loops through the result of original.infolist(), assigning each item to item. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;data=original.read(item)</code> | Assigns the result of original.read(item) to data. |
| <a id="L65"></a>65 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;item.filename==self.asset:data=b&#x27;corrupted&#160;geometry&#x27;</code> | Checks whether item.filename equals self.asset; runs this branch only when true. Assigns b&#x27;corrupted geometry&#x27; to data. |
| <a id="L66"></a>66 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;bad.writestr(item.filename,data)</code> | Calls bad.writestr with item.filename; data; its implementation determines the effects. |
| <a id="L67"></a>67 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;target=self.base/&#x27;should-not-exist&#x27;</code> | Assigns self.base divided by &#x27;should-not-exist&#x27; to target. |
| <a id="L68"></a>68 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;self.assertRaises(ValueError):import_bundle(corrupted,target)</code> | Enters the result of self.assertRaises(ValueError); the context manager handles exit, including exceptions. Calls import_bundle with corrupted; target; its implementation determines the effects. |
| <a id="L69"></a>69 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(target.exists())</code> | Runs the test check self.assertFalse(target.exists()); a failed assertion marks the test as failed. |
