# tests/test_packaging.py

[Original file](../../../../tests/test_packaging.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Automated regression tests for packaging. Source archives must never label uncommitted bytes with a committed SHA.

Source SHA-256: `71da2c59e64faea38ebb18e65ed85c55d7f52c582ae445a0b74ee698952ef6b3`. Size: 3,939 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [LICENSE](../LICENSE.md) — literal reference on line 21.
- [freecad/IntegraCADAlpha/__init__.py](../freecad/IntegraCADAlpha/__init__.py.md) — literal reference on line 21.
- [freecad/IntegraCADAlpha/init_gui.py](../freecad/IntegraCADAlpha/init_gui.py.md) — literal reference on line 21.
- [integracad/project.py](../integracad/project.py.md) — literal reference on line 21.
- [package.xml](../package.xml.md) — literal reference on line 21.
- [scripts/package_workbench.py](../scripts/package_workbench.py.md) — literal reference on line 11.

Incoming imports and literal references from other scanned files:

No direct reference found within the scanned source set. This does not prove the file is unused.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`json`, `pathlib`, `shutil`, `subprocess`, `sys`, `tempfile`, `unittest`, `zipfile`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>SourcePackageTests</code> | [L16](#L16) | Defines the SourcePackageTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <code>SourcePackageTests.setUp</code> | [L17](#L17) | Defines setUp(self); its body runs when called. |
| <code>SourcePackageTests.tearDown</code> | [L27](#L27) | Defines tearDown(self); its body runs when called. |
| <code>SourcePackageTests.run_git</code> | [L28](#L28) | Defines run_git(self, *args); its body runs when called. |
| <code>SourcePackageTests.package</code> | [L30](#L30) | Defines package(self); its body runs when called. |
| <code>SourcePackageTests.test_clean_archive_matches_its_recorded_commit</code> | [L32](#L32) | Regression scenario: clean archive matches its recorded commit. Read the assertions for the exact expected result. |
| <code>SourcePackageTests.test_tracked_build_info_does_not_create_duplicate_zip_entry</code> | [L40](#L40) | Regression scenario: tracked build info does not create duplicate zip entry. Read the assertions for the exact expected result. |
| <code>SourcePackageTests.test_modified_or_staged_source_refuses_misleading_archive</code> | [L51](#L51) | Regression scenario: modified or staged source refuses misleading archive. Read the assertions for the exact expected result. |
| <code>SourcePackageTests.test_untracked_source_cannot_be_silently_omitted</code> | [L58](#L58) | Regression scenario: untracked source cannot be silently omitted. Read the assertions for the exact expected result. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Source&#160;archives&#160;must&#160;never&#160;label&#160;uncommitted&#160;bytes&#160;with&#160;a&#160;committed&#160;SHA.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;json</code> | Imports json so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L4"></a>4 | <code>import&#160;shutil</code> | Imports shutil so this scope can use those modules. |
| <a id="L5"></a>5 | <code>import&#160;subprocess</code> | Imports subprocess so this scope can use those modules. |
| <a id="L6"></a>6 | <code>import&#160;sys</code> | Imports sys so this scope can use those modules. |
| <a id="L7"></a>7 | <code>import&#160;tempfile</code> | Imports tempfile so this scope can use those modules. |
| <a id="L8"></a>8 | <code>import&#160;unittest</code> | Imports unittest so this scope can use those modules. |
| <a id="L9"></a>9 | <code>from&#160;zipfile&#160;import&#160;ZipFile</code> | Imports ZipFile from zipfile. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code>SCRIPT=Path(__file__).resolve().parents[1]/&#x27;scripts/package_workbench.py&#x27;</code> | Assigns Path(__file__).resolve().parents[1] divided by &#x27;scripts/package_workbench.py&#x27; to SCRIPT. |
| <a id="L12"></a>12 | <code>#&#160;Git&#160;hooks&#160;export&#160;GIT_DIR&#160;/&#160;GIT_INDEX_FILE&#160;/&#160;GIT_WORK_TREE;&#160;inherited,&#160;they&#160;point&#160;the&#160;fixture</code> | Comment for the reader; Python does not execute it. |
| <a id="L13"></a>13 | <code>#&#160;repos&#160;at&#160;the&#160;outer&#160;repository.&#160;Strip&#160;them&#160;so&#160;each&#160;fixture&#160;is&#160;isolated.</code> | Comment for the reader; Python does not execute it. |
| <a id="L14"></a>14 | <code>CLEAN_ENV={k:v&#160;for&#160;k,v&#160;in&#160;__import__(&#x27;os&#x27;).environ.items()&#160;if&#160;not&#160;k.startswith(&#x27;GIT_&#x27;)}</code> | Assigns values built from k: v, for (k, v) in the result of __import__(&#x27;os&#x27;).environ.items() when not (the result of k.startswith(&#x27;GIT_&#x27;)) to CLEAN_ENV. |
| <a id="L15"></a>15 | <code></code> | Blank separator; no executable instruction. |
| <a id="L16"></a>16 | <code>class&#160;SourcePackageTests(unittest.TestCase):</code> | Defines the SourcePackageTests class, based on unittest.TestCase. Its methods and attributes are defined below. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;def&#160;setUp(self):</code> | Defines setUp(self); its body runs when called. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.temp=tempfile.TemporaryDirectory();self.base=Path(self.temp.name)</code> | Assigns the result of tempfile.TemporaryDirectory() to self.temp. Assigns the result of Path(self.temp.name) to self.base. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.repo=self.base/&#x27;repo&#x27;;self.repo.mkdir()</code> | Assigns self.base divided by &#x27;repo&#x27; to self.repo. Calls self.repo.mkdir without arguments; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.run_git(&#x27;init&#x27;,&#x27;-q&#x27;)</code> | Calls self.run_git with &#x27;init&#x27;; &#x27;-q&#x27;; its implementation determines the effects. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;name&#160;in&#160;[&#x27;package.xml&#x27;,&#x27;LICENSE&#x27;,&#x27;freecad/IntegraCADAlpha/__init__.py&#x27;,&#x27;freecad/IntegraCADAlpha/init_gui.py&#x27;,&#x27;integracad/project.py&#x27;]:</code> | Loops through a list containing &#x27;package.xml&#x27;, &#x27;LICENSE&#x27;, &#x27;freecad/IntegraCADAlpha/__init__.py&#x27;, &#x27;freecad/IntegraCADAlpha/init_gui.py&#x27;, &#x27;integracad/project.py&#x27;, assigning each item to name. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=self.repo/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(&#x27;committed&#160;source\n&#x27;)</code> | Assigns self.repo divided by name to path. Calls path.parent.mkdir with parents=True; exist_ok=True; its implementation determines the effects. Calls path.write_text with &#x27;committed source&#x27;; its implementation determines the effects. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;script=self.repo/&#x27;scripts/package_workbench.py&#x27;;script.parent.mkdir();shutil.copy2(SCRIPT,script)</code> | Assigns self.repo divided by &#x27;scripts/package_workbench.py&#x27; to script. Calls script.parent.mkdir without arguments; its implementation determines the effects. Calls shutil.copy2 with SCRIPT; script; its implementation determines the effects. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.run_git(&#x27;add&#x27;,&#x27;.&#x27;)</code> | Calls self.run_git with &#x27;add&#x27;; &#x27;.&#x27;; its implementation determines the effects. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.run_git(&#x27;-c&#x27;,&#x27;user.name=Package&#160;Test&#x27;,&#x27;-c&#x27;,&#x27;user.email=package-test@example.invalid&#x27;,&#x27;commit&#x27;,&#x27;-qm&#x27;,&#x27;Fixture&#x27;)</code> | Calls self.run_git with &#x27;-c&#x27;; &#x27;user.name=Package Test&#x27;; &#x27;-c&#x27;; &#x27;user.email=package-test@example.invalid&#x27;; &#x27;commit&#x27;; &#x27;-qm&#x27;; &#x27;Fixture&#x27;; its implementation determines the effects. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.archive=self.base/&#x27;workbench.zip&#x27;</code> | Assigns self.base divided by &#x27;workbench.zip&#x27; to self.archive. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;def&#160;tearDown(self):self.temp.cleanup()</code> | Defines tearDown(self); its body runs when called. Calls self.temp.cleanup without arguments; its implementation determines the effects. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;def&#160;run_git(self,*args):</code> | Defines run_git(self, *args); its body runs when called. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;subprocess.check_output([&#x27;git&#x27;,&#x27;-C&#x27;,str(self.repo),*args],text=True,env=CLEAN_ENV)</code> | Returns the result of subprocess.check_output(a list containing &#x27;git&#x27;, &#x27;-C&#x27;, the text form of self.repo, *args, text=True, env=CLEAN_ENV) to the caller and leaves this function. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;def&#160;package(self):</code> | Defines package(self); its body runs when called. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return&#160;subprocess.run([sys.executable,str(self.repo/&#x27;scripts/package_workbench.py&#x27;),str(self.archive)],capture_output=True,text=True,env=CLEAN_ENV)</code> | Returns the result of subprocess.run(a list containing sys.executable, the text form of self.repo divided by &#x27;scripts/package_workbench.py&#x27;, the text form of self.archive, capture_output=True, text=True, env=CLEAN_ENV) to the caller and leaves this function. |
| <a id="L32"></a>32 | <code>&#160;&#160;&#160;&#160;def&#160;test_clean_archive_matches_its_recorded_commit(self):</code> | Defines test_clean_archive_matches_its_recorded_commit(self); its body runs when called. |
| <a id="L33"></a>33 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=self.package();self.assertEqual(result.returncode,0,result.stderr)</code> | Assigns the result of self.package() to result. Runs the test check self.assertEqual(result.returncode, 0, result.stderr); a failed assertion marks the test as failed. |
| <a id="L34"></a>34 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ZipFile(self.archive)&#160;as&#160;archive:</code> | Enters the result of ZipFile(self.archive) as archive; the context manager handles exit, including exceptions. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;names=archive.namelist()</code> | Assigns the result of archive.namelist() to names. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(names),len(set(names)),&#x27;Archive&#160;must&#160;not&#160;contain&#160;duplicate&#160;entries&#x27;)</code> | Runs the test check self.assertEqual(len(names), len(set(names)), &#x27;Archive must not contain duplicate entries&#x27;); a failed assertion marks the test as failed. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;info=json.loads(archive.read(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;))</code> | Assigns the result of json.loads(the result of archive.read(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;)) to info. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(info[&#x27;commit&#x27;],self.run_git(&#x27;rev-parse&#x27;,&#x27;HEAD&#x27;).strip())</code> | Runs the test check self.assertEqual(info[&#x27;commit&#x27;], self.run_git(&#x27;rev-parse&#x27;, &#x27;HEAD&#x27;).strip()); a failed assertion marks the test as failed. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(archive.read(&#x27;IntegraCADAlpha/integracad/project.py&#x27;),b&#x27;committed&#160;source\n&#x27;)</code> | Runs the test check self.assertEqual(archive.read(&#x27;IntegraCADAlpha/integracad/project.py&#x27;), b&#x27;committed source\n&#x27;); a failed assertion marks the test as failed. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;def&#160;test_tracked_build_info_does_not_create_duplicate_zip_entry(self):</code> | Defines test_tracked_build_info_does_not_create_duplicate_zip_entry(self); its body runs when called. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(self.repo/&#x27;BUILD_INFO.json&#x27;).write_text(json.dumps({&#x27;commit&#x27;:&#x27;0000000stale&#x27;})+&#x27;\n&#x27;)</code> | Calls (self.repo / &#x27;BUILD_INFO.json&#x27;).write_text with the result of json.dumps(a dictionary with keys &#x27;commit&#x27;) plus &#x27;&#x27;; its implementation determines the effects. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.run_git(&#x27;add&#x27;,&#x27;BUILD_INFO.json&#x27;)</code> | Calls self.run_git with &#x27;add&#x27;; &#x27;BUILD_INFO.json&#x27;; its implementation determines the effects. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.run_git(&#x27;-c&#x27;,&#x27;user.name=Package&#160;Test&#x27;,&#x27;-c&#x27;,&#x27;user.email=package-test@example.invalid&#x27;,&#x27;commit&#x27;,&#x27;-qm&#x27;,&#x27;Track&#160;stale&#160;BUILD_INFO&#x27;)</code> | Calls self.run_git with &#x27;-c&#x27;; &#x27;user.name=Package Test&#x27;; &#x27;-c&#x27;; &#x27;user.email=package-test@example.invalid&#x27;; &#x27;commit&#x27;; &#x27;-qm&#x27;; &#x27;Track stale BUILD_INFO&#x27;; its implementation determines the effects. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=self.package();self.assertEqual(result.returncode,0,result.stderr)</code> | Assigns the result of self.package() to result. Runs the test check self.assertEqual(result.returncode, 0, result.stderr); a failed assertion marks the test as failed. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;ZipFile(self.archive)&#160;as&#160;archive:</code> | Enters the result of ZipFile(self.archive) as archive; the context manager handles exit, including exceptions. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;names=archive.namelist()</code> | Assigns the result of archive.namelist() to names. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(names.count(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;),1)</code> | Runs the test check self.assertEqual(names.count(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;), 1); a failed assertion marks the test as failed. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(len(names),len(set(names)))</code> | Runs the test check self.assertEqual(len(names), len(set(names))); a failed assertion marks the test as failed. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;info=json.loads(archive.read(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;))</code> | Assigns the result of json.loads(the result of archive.read(&#x27;IntegraCADAlpha/BUILD_INFO.json&#x27;)) to info. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertEqual(info[&#x27;commit&#x27;],self.run_git(&#x27;rev-parse&#x27;,&#x27;HEAD&#x27;).strip())</code> | Runs the test check self.assertEqual(info[&#x27;commit&#x27;], self.run_git(&#x27;rev-parse&#x27;, &#x27;HEAD&#x27;).strip()); a failed assertion marks the test as failed. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;def&#160;test_modified_or_staged_source_refuses_misleading_archive(self):</code> | Defines test_modified_or_staged_source_refuses_misleading_archive(self); its body runs when called. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;path=self.repo/&#x27;integracad/project.py&#x27;;path.write_text(&#x27;uncommitted&#160;changes\n&#x27;)</code> | Assigns self.repo divided by &#x27;integracad/project.py&#x27; to path. Calls path.write_text with &#x27;uncommitted changes&#x27;; its implementation determines the effects. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;for&#160;staged&#160;in&#160;[False,True]:</code> | Loops through a list containing False, True, assigning each item to staged. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;staged:self.run_git(&#x27;add&#x27;,&#x27;integracad/project.py&#x27;)</code> | Checks whether staged; runs this branch only when true. Calls self.run_git with &#x27;add&#x27;; &#x27;integracad/project.py&#x27;; its implementation determines the effects. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=self.package()</code> | Assigns the result of self.package() to result. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotEqual(result.returncode,0,&#x27;Uncommitted&#160;bytes&#160;were&#160;mislabeled&#160;with&#160;HEAD&#x27;)</code> | Runs the test check self.assertNotEqual(result.returncode, 0, &#x27;Uncommitted bytes were mislabeled with HEAD&#x27;); a failed assertion marks the test as failed. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(self.archive.exists())</code> | Runs the test check self.assertFalse(self.archive.exists()); a failed assertion marks the test as failed. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;def&#160;test_untracked_source_cannot_be_silently_omitted(self):</code> | Defines test_untracked_source_cannot_be_silently_omitted(self); its body runs when called. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;(self.repo/&#x27;integracad/new_feature.py&#x27;).write_text(&#x27;required&#160;new&#160;module\n&#x27;)</code> | Calls (self.repo / &#x27;integracad/new_feature.py&#x27;).write_text with &#x27;required new module&#x27;; its implementation determines the effects. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;result=self.package()</code> | Assigns the result of self.package() to result. |
| <a id="L61"></a>61 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertNotEqual(result.returncode,0,&#x27;Untracked&#160;source&#160;silently&#160;disappeared&#160;from&#160;delivery&#x27;)</code> | Runs the test check self.assertNotEqual(result.returncode, 0, &#x27;Untracked source silently disappeared from delivery&#x27;); a failed assertion marks the test as failed. |
| <a id="L62"></a>62 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;self.assertFalse(self.archive.exists())</code> | Runs the test check self.assertFalse(self.archive.exists()); a failed assertion marks the test as failed. |
| <a id="L63"></a>63 | <code></code> | Blank separator; no executable instruction. |
| <a id="L64"></a>64 | <code>if&#160;__name__==&#x27;__main__&#x27;:unittest.main()</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. Runs the test check unittest.main(); a failed assertion marks the test as failed. |
