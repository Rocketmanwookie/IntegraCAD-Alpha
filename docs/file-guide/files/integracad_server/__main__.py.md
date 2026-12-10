# integracad_server/__main__.py

[Original file](../../../../integracad_server/__main__.py) · [All files](../../FILE_GUIDE.md)

## What it is and what it does

Exposes operator commands for the optional service, including account administration and consistent database backup.

Source SHA-256: `f9bcc6b9d3254b0c708443ae1f120726207bc046a524d864dc47ac554aac7a35`. Size: 2,726 bytes.

## What it connects to

Outgoing imports and literal file/module references (all branches, including test-only and lazy imports):

- [integracad_server/app.py](app.py.md) — import on line 9.

Incoming imports and literal references from other scanned files:

- [scripts/explain_repository.py](../scripts/explain_repository.py.md) — literal reference on line 72.
- [tests/test_service.py](../tests/test_service.py.md) — import on line 164; literal reference on line 164.

Other imported modules (standard library, optional add-ons, or runtime-provided names; not proof they are installed):

`argparse`, `contextlib`, `getpass`, `os`, `pathlib`, `sqlite3`, `wsgiref.simple_server`.

## Definitions to know

| Definition | Starts at line | Responsibility |
| --- | ---: | --- |
| <code>backup_database</code> | [L12](#L12) | Capture and integrity-check a consistent online SQLite backup. |
| <code>main</code> | [L34](#L34) | Defines main(); its body runs when called. |

## Line-by-line walkthrough

Each row corresponds to one physical source line. The source column preserves indentation; long statements may span several rows. Python notes describe syntax and the enclosing operation; they do not establish runtime results or engineering correctness.

| Line | Original source | Explanation |
| ---: | --- | --- |
| <a id="L1"></a>1 | <code>&quot;&quot;&quot;Operator&#160;commands.&#160;Password&#160;entry&#160;is&#160;interactive&#160;and&#160;never&#160;echoed.&quot;&quot;&quot;</code> | Documentation string: describes this module; it supplies documentation rather than performing the described action. |
| <a id="L2"></a>2 | <code>import&#160;argparse</code> | Imports argparse so this scope can use those modules. |
| <a id="L3"></a>3 | <code>from&#160;contextlib&#160;import&#160;closing</code> | Imports closing from contextlib. |
| <a id="L4"></a>4 | <code>import&#160;getpass</code> | Imports getpass so this scope can use those modules. |
| <a id="L5"></a>5 | <code>import&#160;os</code> | Imports os so this scope can use those modules. |
| <a id="L6"></a>6 | <code>from&#160;pathlib&#160;import&#160;Path</code> | Imports Path from pathlib. |
| <a id="L7"></a>7 | <code>import&#160;sqlite3</code> | Imports sqlite3 so this scope can use those modules. |
| <a id="L8"></a>8 | <code>from&#160;wsgiref.simple_server&#160;import&#160;make_server</code> | Imports make_server from wsgiref.simple_server. |
| <a id="L9"></a>9 | <code>from&#160;.app&#160;import&#160;Accounts,&#160;Application</code> | Imports Accounts, Application from .app. Leading dots refer to the current package. |
| <a id="L10"></a>10 | <code></code> | Blank separator; no executable instruction. |
| <a id="L11"></a>11 | <code></code> | Blank separator; no executable instruction. |
| <a id="L12"></a>12 | <code>def&#160;backup_database(source,&#160;destination):</code> | Defines backup_database(source, destination); its body runs when called. Purpose: Capture and integrity-check a consistent online SQLite backup. |
| <a id="L13"></a>13 | <code>&#160;&#160;&#160;&#160;&quot;&quot;&quot;Capture&#160;and&#160;integrity-check&#160;a&#160;consistent&#160;online&#160;SQLite&#160;backup.&quot;&quot;&quot;</code> | Documentation string: describes backup_database; it supplies documentation rather than performing the described action. |
| <a id="L14"></a>14 | <code>&#160;&#160;&#160;&#160;source,&#160;destination&#160;=&#160;Path(source).resolve(),&#160;Path(destination).resolve()</code> | Assigns a tuple containing the result of Path(source).resolve(), the result of Path(destination).resolve() to (source, destination). |
| <a id="L15"></a>15 | <code>&#160;&#160;&#160;&#160;if&#160;source&#160;==&#160;destination&#160;or&#160;destination.exists():</code> | Checks whether (source equals destination) or (the result of destination.exists()); runs this branch only when true. |
| <a id="L16"></a>16 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Backup&#160;must&#160;be&#160;a&#160;new&#160;file&#160;distinct&#160;from&#160;the&#160;live&#160;database&#x27;)</code> | Raises the result of ValueError(&#x27;Backup must be a new file distinct from the live database&#x27;); normal execution stops here unless handled. |
| <a id="L17"></a>17 | <code>&#160;&#160;&#160;&#160;if&#160;not&#160;source.is_file():</code> | Checks whether not (the result of source.is_file()); runs this branch only when true. |
| <a id="L18"></a>18 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;ValueError(&#x27;Source&#160;database&#160;does&#160;not&#160;exist&#x27;)</code> | Raises the result of ValueError(&#x27;Source database does not exist&#x27;); normal execution stops here unless handled. |
| <a id="L19"></a>19 | <code>&#160;&#160;&#160;&#160;destination.parent.mkdir(parents=True,&#160;exist_ok=True)</code> | Calls destination.parent.mkdir with parents=True; exist_ok=True; its implementation determines the effects. |
| <a id="L20"></a>20 | <code>&#160;&#160;&#160;&#160;fd&#160;=&#160;os.open(destination,&#160;os.O_CREAT&#160;&#124;&#160;os.O_EXCL&#160;&#124;&#160;os.O_WRONLY,&#160;0o600)</code> | Assigns the result of os.open(destination, os.O_CREAT combined with &#124; os.O_EXCL combined with &#124; os.O_WRONLY, 384) to fd. |
| <a id="L21"></a>21 | <code>&#160;&#160;&#160;&#160;os.close(fd)</code> | Calls os.close with fd; its implementation determines the effects. |
| <a id="L22"></a>22 | <code>&#160;&#160;&#160;&#160;try:</code> | Starts a protected block; the following except/else/finally clauses control error handling and cleanup. |
| <a id="L23"></a>23 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;closing(sqlite3.connect(source.as_uri()&#160;+&#160;&#x27;?mode=ro&#x27;,&#160;uri=True))&#160;as&#160;live:</code> | Enters the result of closing(the result of sqlite3.connect(the result of source.as_uri() plus &#x27;?mode=ro&#x27;, uri=True)) as live; the context manager handles exit, including exceptions. |
| <a id="L24"></a>24 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;closing(sqlite3.connect(destination))&#160;as&#160;backup:</code> | Enters the result of closing(the result of sqlite3.connect(destination)) as backup; the context manager handles exit, including exceptions. |
| <a id="L25"></a>25 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;live.backup(backup)</code> | Calls live.backup with backup; its implementation determines the effects. |
| <a id="L26"></a>26 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;backup.execute(&#x27;PRAGMA&#160;integrity_check&#x27;).fetchone()[0]&#160;!=&#160;&#x27;ok&#x27;:</code> | Checks whether the result of backup.execute(&#x27;PRAGMA integrity_check&#x27;).fetchone()[0] does not equal &#x27;ok&#x27;; runs this branch only when true. |
| <a id="L27"></a>27 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise&#160;RuntimeError(&#x27;Backup&#160;integrity&#160;check&#160;failed&#x27;)</code> | Raises the result of RuntimeError(&#x27;Backup integrity check failed&#x27;); normal execution stops here unless handled. |
| <a id="L28"></a>28 | <code>&#160;&#160;&#160;&#160;except&#160;Exception:</code> | Handles Exception raised by the protected block. |
| <a id="L29"></a>29 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;destination.unlink(missing_ok=True)</code> | Calls destination.unlink with missing_ok=True; its implementation determines the effects. |
| <a id="L30"></a>30 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;raise</code> | Re-raises the exception currently being handled. |
| <a id="L31"></a>31 | <code>&#160;&#160;&#160;&#160;return&#160;destination</code> | Returns destination to the caller and leaves this function. |
| <a id="L32"></a>32 | <code></code> | Blank separator; no executable instruction. |
| <a id="L33"></a>33 | <code></code> | Blank separator; no executable instruction. |
| <a id="L34"></a>34 | <code>def&#160;main():</code> | Defines main(); its body runs when called. |
| <a id="L35"></a>35 | <code>&#160;&#160;&#160;&#160;parser&#160;=&#160;argparse.ArgumentParser(description=&#x27;IntegraCAD&#160;collaboration&#160;service&#x27;)</code> | Assigns the result of argparse.ArgumentParser(description=&#x27;IntegraCAD collaboration service&#x27;) to parser. |
| <a id="L36"></a>36 | <code>&#160;&#160;&#160;&#160;parser.add_argument(&#x27;--database&#x27;,&#160;required=True)</code> | Calls parser.add_argument with &#x27;--database&#x27;; required=True; its implementation determines the effects. |
| <a id="L37"></a>37 | <code>&#160;&#160;&#160;&#160;commands&#160;=&#160;parser.add_subparsers(dest=&#x27;command&#x27;,&#160;required=True)</code> | Assigns the result of parser.add_subparsers(dest=&#x27;command&#x27;, required=True) to commands. |
| <a id="L38"></a>38 | <code>&#160;&#160;&#160;&#160;add&#160;=&#160;commands.add_parser(&#x27;add-user&#x27;)</code> | Assigns the result of commands.add_parser(&#x27;add-user&#x27;) to add. |
| <a id="L39"></a>39 | <code>&#160;&#160;&#160;&#160;add.add_argument(&#x27;username&#x27;)</code> | Calls add.add_argument with &#x27;username&#x27;; its implementation determines the effects. |
| <a id="L40"></a>40 | <code>&#160;&#160;&#160;&#160;add.add_argument(&#x27;--role&#x27;,&#160;choices=[&#x27;admin&#x27;,&#160;&#x27;designer&#x27;,&#160;&#x27;submitter&#x27;],&#160;required=True)</code> | Calls add.add_argument with &#x27;--role&#x27;; choices=a list containing &#x27;admin&#x27;, &#x27;designer&#x27;, &#x27;submitter&#x27;; required=True; its implementation determines the effects. |
| <a id="L41"></a>41 | <code>&#160;&#160;&#160;&#160;add.add_argument(&#x27;--organization&#x27;,&#160;required=True)</code> | Calls add.add_argument with &#x27;--organization&#x27;; required=True; its implementation determines the effects. |
| <a id="L42"></a>42 | <code>&#160;&#160;&#160;&#160;serve&#160;=&#160;commands.add_parser(&#x27;serve&#x27;)</code> | Assigns the result of commands.add_parser(&#x27;serve&#x27;) to serve. |
| <a id="L43"></a>43 | <code>&#160;&#160;&#160;&#160;serve.add_argument(&#x27;--port&#x27;,&#160;type=int,&#160;default=8765)</code> | Calls serve.add_argument with &#x27;--port&#x27;; type=int; default=8765; its implementation determines the effects. |
| <a id="L44"></a>44 | <code>&#160;&#160;&#160;&#160;backup&#160;=&#160;commands.add_parser(&#x27;backup&#x27;)</code> | Assigns the result of commands.add_parser(&#x27;backup&#x27;) to backup. |
| <a id="L45"></a>45 | <code>&#160;&#160;&#160;&#160;backup.add_argument(&#x27;destination&#x27;,&#160;help=&#x27;New&#160;backup&#160;path;&#160;never&#160;overwrite&#160;an&#160;existing&#160;backup&#x27;)</code> | Calls backup.add_argument with &#x27;destination&#x27;; help=&#x27;New backup path; never overwrite an existing backup&#x27;; its implementation determines the effects. |
| <a id="L46"></a>46 | <code>&#160;&#160;&#160;&#160;args&#160;=&#160;parser.parse_args()</code> | Assigns the result of parser.parse_args() to args. |
| <a id="L47"></a>47 | <code>&#160;&#160;&#160;&#160;if&#160;args.command&#160;==&#160;&#x27;backup&#x27;:</code> | Checks whether args.command equals &#x27;backup&#x27;; runs this branch only when true. |
| <a id="L48"></a>48 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;print(backup_database(args.database,&#160;args.destination))</code> | Calls print with the result of backup_database(args.database, args.destination); its implementation determines the effects. |
| <a id="L49"></a>49 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;return</code> | Returns no value to the caller and leaves this function. |
| <a id="L50"></a>50 | <code>&#160;&#160;&#160;&#160;accounts&#160;=&#160;Accounts(args.database)</code> | Assigns the result of Accounts(args.database) to accounts. |
| <a id="L51"></a>51 | <code>&#160;&#160;&#160;&#160;if&#160;args.command&#160;==&#160;&#x27;add-user&#x27;:</code> | Checks whether args.command equals &#x27;add-user&#x27;; runs this branch only when true. |
| <a id="L52"></a>52 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;password&#160;=&#160;getpass.getpass(&#x27;Password&#160;(12+&#160;characters):&#160;&#x27;)</code> | Assigns the result of getpass.getpass(&#x27;Password (12+ characters):&#x27;) to password. |
| <a id="L53"></a>53 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;if&#160;password&#160;!=&#160;getpass.getpass(&#x27;Confirm&#160;password:&#160;&#x27;):</code> | Checks whether password does not equal the result of getpass.getpass(&#x27;Confirm password:&#x27;); runs this branch only when true. |
| <a id="L54"></a>54 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;parser.error(&#x27;Passwords&#160;do&#160;not&#160;match&#x27;)</code> | Calls parser.error with &#x27;Passwords do not match&#x27;; its implementation determines the effects. |
| <a id="L55"></a>55 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;accounts.add_user(args.username,&#160;password,&#160;args.role,&#160;args.organization)</code> | Calls accounts.add_user with args.username; password; args.role; args.organization; its implementation determines the effects. |
| <a id="L56"></a>56 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;print(&#x27;User&#160;created&#x27;)</code> | Calls print with &#x27;User created&#x27;; its implementation determines the effects. |
| <a id="L57"></a>57 | <code>&#160;&#160;&#160;&#160;else:</code> | Runs the alternative branch when the preceding if/elif conditions did not match. |
| <a id="L58"></a>58 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;print(&#x27;Development&#160;service:&#160;http://127.0.0.1:&#x27;&#160;+&#160;str(args.port))</code> | Calls print with &#x27;Development service: http://127.0.0.1:&#x27; plus the text form of args.port; its implementation determines the effects. |
| <a id="L59"></a>59 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;with&#160;make_server(&#x27;127.0.0.1&#x27;,&#160;args.port,&#160;Application(accounts))&#160;as&#160;server:</code> | Enters the result of make_server(&#x27;127.0.0.1&#x27;, args.port, the result of Application(accounts)) as server; the context manager handles exit, including exceptions. |
| <a id="L60"></a>60 | <code>&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;&#160;server.serve_forever()</code> | Calls server.serve_forever without arguments; its implementation determines the effects. |
| <a id="L61"></a>61 | <code></code> | Blank separator; no executable instruction. |
| <a id="L62"></a>62 | <code></code> | Blank separator; no executable instruction. |
| <a id="L63"></a>63 | <code>if&#160;__name__&#160;==&#160;&#x27;__main__&#x27;:</code> | Checks whether __name__ equals &#x27;__main__&#x27;; runs this branch only when true. |
| <a id="L64"></a>64 | <code>&#160;&#160;&#160;&#160;main()</code> | Calls main without arguments; its implementation determines the effects. |
