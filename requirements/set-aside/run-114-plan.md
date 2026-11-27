Run 114, plan version 1 (proposed in round 5)

## Rulings applied (the operator, 2026-11-27, `requirements/rulings.md`, section 'The app (2026-11-27, refined by question and answer with the orchestrator)')
- **'Declaration only'.** Nothing is built in bttr_erp (FR-163). Each gap is worked around here as far as this run needs. Each workaround is marked in code with a one-line `# bttr_erp lacks …` comment and listed in `docs/backlog.md`.
- **'Staff only'.** The librarian is a user and a tenant member. `patron` is a plain table, and patrons do not sign in.
- **'Neither yet'.** No membership periods, loan period or loan limit.
- **'Book + copies'.** Loans sit under a copy. The period-fact overlap refusal is tested.
- **'Keep holds'.** Holds sit under a book.
- **'A seed command'.** One command applies bttr_erp's migrations and the library's, then adds a tenant, a librarian and demo rows. Applied whole: it makes *a* tenant, and a re-run on a ready database changes nothing, whatever email it is given.
- **'patron'.** The borrower's table is `patron`.
- **bttr_erp's ruling that `/ref` is changed outside the app (Q205).** It holds here, per this repo's rulings header. Genres are written by the seed only. A librarian reads them at `/ref/genre?tenant=<t>`.

## Files

**`bttr_library/migrations/` (builder)**
- The committed output of `.venv/bin/python -m bttr_erp.design library.yaml bttr_library/migrations/`: eight `.up.sql`/`.down.sql` pairs and `last-generated.yaml` (Q190).
- Generate it after the `library.yaml` comment below is changed.
- It sits inside the package, so system scripts and library scripts are both found through `importlib.resources`.

**`library.yaml` (builder)**
- Line 3's comment only: change `migrations/` to `bttr_library/migrations/`. No table changes.

**`bttr_library/__init__.py` (builder)**
- Empty.

**`bttr_library/declaration.py` (builder): the one owner of `library.yaml`**
- `PATH = Path(__file__).resolve().parent.parent / "library.yaml"`. The file stays at the repo root: it is the operator's declaration, named there in the ask. The project is virtual, so it only runs from the checkout.
- `text()` returns `PATH.read_text()`.
- `table_names()` returns `[table.name for table, _migration in bttr_erp.design.generated(text())]` (Q215).

**`bttr_library/migrate.py` (builder): the one place migrations are applied**
- `system_scripts()`: the texts of `*.up.sql` under `importlib.resources.files("bttr_erp.migrations")`, sorted by name (Q195).
- `library_scripts()`: the same, for `importlib.resources.files("bttr_library") / "migrations"`.
- `apply(connection)`:
  - runs each script, system scripts first, with `connection.execution_options(no_parameters=True).exec_driver_sql(script)`;
  - commits nothing;
  - comment: `# bttr_erp lacks a migrate command and a record of applied migrations: the seed and the tests apply them here`.
- `tables_exist(connection)`: true when `sqlalchemy.inspect(connection).has_table(name, schema="public")` holds for every name in `declaration.table_names()` (Q210).

**`bttr_library/demo.py` (builder): domain data only**
- `ROWS`: one literal list of `(table, local_name, values)`, in dependency order. A reference is given by local name, e.g. `{"book_uid": "dune"}`.
- The rows:
  - 3 genres, e.g. `{"name": "fiction", "label": "Fiction", "title": "Fiction"}` (Q205);
  - 3 authors;
  - 4 books, some with `genre_uid`;
  - 5 `book_author` rows;
  - 6 copies `{"book_uid", "barcode"}`;
  - 4 patrons;
  - 2 loans on different copies, `{"copy_uid", "patron_uid", "valid": "[2026-11-01,2026-11-15)"}` (Q217);
  - 1 hold `{"book_uid", "patron_uid"}`.

**`bttr_library/seed.py` (builder)**
- Imports `from bttr_library import demo, migrate` and reads `demo.ROWS` at call time, so a test's monkeypatch takes effect.
- `load_demo(gateway, rows)`: for each row, three steps:
  1. replace local names in the values with uids already made;
  2. call `created = gateway.create(table, values)`;
  3. remember `created[f"{table}_uid"]` under the local name. Q230 confirms `genre_uid` and `book_author_uid`, and the returned dict has no separate key field. That line carries `# bttr_erp lacks a returned key apart from its column name`.
  - Comment on the function: `# bttr_erp lacks a seeding primitive (B9): this loader is mechanism, kept apart to be lifted out`.
- `add_reference_scope(connection, tenant)`:
  - runs `connection.execute(sqlalchemy.text("INSERT INTO ref_data_scope (uid, parent_uid, tenant_uid, scope_type, scope_name) VALUES (gen_random_uuid(), NULL, :tenant, 'tenant', 'library')"), {"tenant": tenant})`;
  - comment: `# bttr_erp lacks a way to give a tenant its reference-data scope node: the gateway refuses it, so SQL (Q205)`;
  - it is the only place in this repo, tests included, that names `ref_data_scope` or its values;
  - genres belong to the tenant (B5 allows either; a platform row is SQL only).
- `tenant_exists(connection) -> bool`:
  - returns `connection.execute(sqlalchemy.text("SELECT EXISTS (SELECT 1 FROM tenant)")).scalar_one()`;
  - comment: `# bttr_erp lacks a reader for tenants: multitenancy has no list or count (Q235), so one read here`;
  - it is the only place in this repo, tests aside, that reads `tenant`.
- `is_ready(connection) -> bool`: `migrate.tables_exist(connection) and tenant_exists(connection)`.
  - The tenant is checked only after the tables: `tenant` is a system table, which exists whenever the tables do.
- `add_library(connection, setup, email, name, password_hash) -> uuid` runs in one transaction, the caller's:
  1. `tenant = multitenancy.add_tenant(connection)`;
  2. `user = Accounts(connection).add_user(email, name, password_hash)`;
  3. `multitenancy.add_member(connection, tenant, user, "admin")`. The first librarian is the only one who can add colleagues, and both admin and member write every table (Q220);
  4. `add_reference_scope(connection, tenant)`;
  5. `load_demo(setup.bind(connection, tenant, user), demo.ROWS)`;
  6. return `tenant`.
- `seed(engine, email, name, password_hash) -> uuid`:
  1. `with engine.connect() as connection: tables = migrate.tables_exist(connection)`;
  2. if not `tables`: `with engine.begin() as connection: migrate.apply(connection)`. This is the first transaction. On a database that already has part of the scripts, it fails on a `CREATE` and rolls back, loudly (B6);
  3. `setup = bttr_erp.repo.learn(engine)`, after the commit: `learn` takes an engine only and cannot see uncommitted tables (Q223). Comment: `# bttr_erp lacks a way to learn the catalog inside the caller's transaction: so two transactions`;
  4. `with engine.begin() as connection: return add_library(connection, setup, email, name, password_hash)`. This is the second transaction. If it fails, a re-run skips step 2 and retries it cleanly.
- **What 'ready' means:**
  - Every library table exists and a tenant exists.
  - The tables come from the first transaction. The tenant, the librarian and the demo rows come together from the second, or not at all.
  - A re-run with any email on a ready database says so and changes nothing.
- `read_password()`:
  - calls `getpass.getpass` twice, through the module;
  - raises `ValueError("the passwords differ")` on a mismatch (Q216);
  - has no length check: bttr_erp's `passwords.hash_password` owns the rule (Q234);
  - comment: `# bttr_erp lacks a password prompt apart from its add-user command: restated here as admin does it`.
- `main(argv=None) -> int`:
  1. argparse takes `CONFIG` (the ini), `EMAIL` and `--name NAME` (required, as add-user takes it);
  2. `engine = bttr_erp.repo.engine_from_settings(pyramid.paster.get_appsettings(CONFIG))`;
  3. `with engine.connect() as connection: ready = is_ready(connection)`. If ready, print `the library is ready already; nothing changed` and return 0, before any prompt;
  4. `password_hash = passwords.hash_password(read_password())`. On `ValueError` (a mismatch, or bttr_erp's "a password has at least 12 characters", Q234), print it to stderr and return 1, as bttr_erp.admin does (Q216). Nothing has been written at this point;
  5. `tenant = seed(engine, EMAIL, NAME, password_hash)`; print the tenant key; return 0.
- `if __name__ == "__main__": sys.exit(main())`.

**`bttr_library/app.py` (builder): the serve command**
- bttr_erp's app learns every table from the database when it starts (Q218), so `bttr_erp.web:main` serves the library unchanged and `declared` is left out.
- `make_app(config_uri)` returns `bttr_erp.web.main({}, **pyramid.paster.get_appsettings(config_uri))`.
- `make_server(app, port)` returns `wsgiref.simple_server.make_server("127.0.0.1", port, app)`.
- `serve(argv=None)`:
  - argparse takes `CONFIG` and `--port` (default 6543);
  - prints the sign-in URL;
  - calls `make_server(make_app(CONFIG), port).serve_forever()`;
  - comment: `# bttr_erp lacks a serve command and a runtime WSGI server (waitress is only webtest's dev dependency, Q206)`.
- `wsgiref` is in the standard library, so `uv.lock` does not change.
- `if __name__ == "__main__": serve()`.

**`library.example.ini` (builder)**
- `[app:main]`:
  - `use = call:bttr_erp.web:main`
  - `sqlalchemy.url = postgresql+psycopg://USER@/library?host=/var/run/postgresql`
  - `bttr.session.secret = CHANGE-ME`
  - `bttr.session.secure = false`
- Comment: `# bttr_erp lacks an example ini (Q206)`.
- Both commands read the database from a required CONFIG, under bttr_erp's own `sqlalchemy.url`. There is no default and no environment fallback, so a missing setting fails loudly (B6).

**`.gitignore` (builder)**
- Add `library.ini`.

**`README.md` (builder)**
- Run everything from the repo root (the project is virtual).
- `createdb library`, then `cp library.example.ini library.ini` and edit it.
- `.venv/bin/python -m bttr_library.seed library.ini librarian@example.org --name 'Head Librarian'`. Run again, with any email, it says the library is ready and changes nothing.
- `.venv/bin/python -m bttr_library.app library.ini`, then open http://127.0.0.1:6543/sign-in.
- To regenerate: `.venv/bin/python -m bttr_erp.design library.yaml bttr_library/migrations/`.

## Tests (test writer, `tests/` only, under 300 lines; count the lines before the red run)

**`tests/conftest.py`**
- bttr_erp's pattern, copied, not imported (Q198):
  - `PG_BIN = sorted(Path("/usr/lib/postgresql").glob("*/bin"))[-1]`;
  - a session fixture runs `initdb -A trust -U bttr --no-sync` and `pg_ctl`, with the socket in `tempfile.TemporaryDirectory(prefix="pg")` and `listen_addresses=''`;
  - a `database` fixture makes a fresh database per test and yields its URL;
  - comment: `# bttr_erp lacks a test-database fixture an app can share`.
- `ini(tmp_path, url)` writes a temporary ini like `library.example.ini`, with the URL.
- `PASSWORD = "x" * passwords.MIN_LENGTH`.
- `seeded`: `tenant = seed.seed(make_engine(url), "lib@example.org", "Lib", passwords.hash_password(PASSWORD))`; yields the URL, the ini and the tenant.
- `librarian`:
  1. builds `webtest.TestApp(bttr_library.app.make_app(ini))`;
  2. `GET /sign-in` with `Accept: text/html`, takes `form = response.forms["sign-in"]`, sets `email` and `password`, and `form.submit(headers={"Accept": "text/html"})` gives 303 to `http://localhost/me` (Q231 a, b);
  3. sign-in starts a new session, so it then does `GET /tenant/{t}/book/@@form` with `Accept: text/html` and takes the token from the first form that has a `csrf_token` field (Q231 d);
  4. yields the app, the tenant and the token.
- No test inserts `ref_data_scope` rows itself.

**`tests/test_migrations.py`**
- **The committed SQL equals a fresh generation.** `{p.name: p.read_text()}` of `bttr_library/migrations/*.sql`, up and down files, equals `bttr_erp.design.migrations(declaration.text())`, names and texts (Q221). `last-generated.yaml` is not compared.
- `library_scripts()` finds at least one file.
- **On a fresh database:** `tables_exist` is false. After `apply` in `engine.begin()`, every name in `declaration.table_names()` exists in `public`, and `tables_exist` is true.

**`tests/test_seed.py`**
- **Load:** `seed()` loads each library table with as many rows as `demo.ROWS` has for it.
- **First run:** on a fresh database, with `getpass.getpass` patched to return `PASSWORD`, `main([ini, email, "--name", "Lib"])` returns 0 and prints a tenant key.
- **Re-run**, parametrised over the same email and a different email. With getpass patched to raise, a second `main`:
  - returns 0 and prints 'ready already';
  - leaves the row count of every `BASE TABLE` in `information_schema.tables` outside `pg_catalog` and `information_schema` unchanged.
- **Retry after a failed second transaction:**
  1. monkeypatch `demo.ROWS` with an extra last row the gateway refuses: a loan whose `patron_uid` is a literal `uuid.uuid4()` that is no patron, so the foreign key refuses it, not a KeyError on a local name. `seed()` raises;
  2. the library tables exist, and `SELECT count(*) FROM tenant` and `FROM app_user` are 0;
  3. with `demo.ROWS` restored, `main` returns 0 and the demo counts are as in the load test.
- **Password refusals**, one parametrised test. Each `main` returns 1, writes the message to stderr, and leaves no library table:
  - two passwords that differ;
  - a password one character shorter than `MIN_LENGTH` (refused by bttr_erp's `hash_password`, Q234).
- **Partial database:** on a database with only bttr_erp's system migrations, `seed()` raises and no library table exists.
- **Missing argument:** `main([])` raises `SystemExit` with `.code == 2` (argparse, CONFIG missing).

**`tests/test_app.py`**
- `make_server(app, 0)`, then `.server_close()`, so that only `serve_forever` is left uncovered.

**`tests/test_pages.py`**
- `CASES`: one parametrised table of `(table, path_template, values)`:
  - `author`, `book`, `patron` and `book_author` at `/tenant/{t}/<table>`;
  - `copy` and `hold` at `/tenant/{t}/book/{b}/<table>`;
  - `loan` at `/tenant/{t}/book/{b}/copy/{c}/loan`, with `valid` `[2027-01-01,2027-01-05)`;
  - `{b}`, `{c}`, the patron and the author are rows the test makes itself.
- For each case:
  1. `POST <path>/@@form` with `{"values": …}`, `Accept: application/json` and `X-CSRF-Token` gives 201 (Q220);
  2. each value of `state.key` appears in the text of the JSON `GET <path>`, which answers 200 (Q241);
  3. `GET <path>` with `Accept: text/html` gives 200.
- `test_genre_is_read_at_ref`: the JSON `GET /ref/genre?tenant={t}` gives 200, and its text contains a seeded genre's label (Q205, Q241).
- `test_every_table_is_covered`: the set of `CASES` tables plus `{"genre"}` equals `set(declaration.table_names())`.
- **Overlap**, parametrised. Each case makes its own book, two copies, and a first loan `[2027-02-01,2027-02-15)` on copy 1. Every range is written half-open, with `)`:
  - copy 1, `[2027-02-15,2027-02-20)`: 201;
  - copy 2, `[2027-02-10,2027-02-20)`: 201;
  - copy 1, `[2027-02-10,2027-02-20)`: 409, with `body["kind"] == "conflict"` and `"/values/valid"` in `body["fields"]` (Q204), and `SELECT count(*) FROM loan WHERE copy_uid = :c` unchanged;
  - no PostgreSQL message text is matched.
- **Signed out**, parametrised (Q231 c):
  - `GET /tenant/{t}/book` with `Accept: application/json` gives 401;
  - with `Accept: text/html` it gives 303, and `Location == f"http://localhost/sign-in?came_from=%2Ftenant%2F{t}%2Fbook"`.

## Docs (architect, documenter)

**`docs/backlog.md` (architect)**
- One `bttr_erp lacks …` entry per comment in the code, each saying where it hurt:
  - a migrate command and a record of applied migrations (`migrate.py`);
  - a way to learn the catalog inside the caller's transaction (`seed.seed`: two transactions);
  - a reader for tenants (`seed.tenant_exists`, a raw read beside S3);
  - a password prompt apart from add-user (`seed.read_password`);
  - a way to make a tenant's reference-data scope node (`seed.add_reference_scope`);
  - a seeding primitive (`seed.load_demo`);
  - a returned key apart from its column name (`seed.load_demo`);
  - a serve command and a runtime WSGI server (`app.py`);
  - an example ini (`library.example.ini`);
  - a shared test-database fixture (`tests/conftest.py`).
- From a librarian's view:
  - tenant staff cannot keep their own reference data (a librarian cannot add a genre, Q205);
  - no date or range inputs: a loan's `valid` is one text box taking `[2026-11-01,2026-11-15)` (Q222).
- Backlog entries this run answers: none (`docs/backlog.md` holds only its heading).

**`CHANGELOG.md` (documenter)**
- One line for the run.

## Left as they are
- No page configuration or overrides. Tenants show by key. One tenant in the demo.
- pyramid and sqlalchemy stay transitive through bttr_erp: naming them would change `uv.lock`.
- Principle IV: the factory writes the run's record in `docs/runs/`. This repo has no spec kit feature folder, so no `specs/` folder is made.
- bttr_erp is not changed (FR-163).

## Where it differs from what it carries over
- `conftest.py` copies bttr_erp's private-PostgreSQL fixture, but applies migrations through `bttr_library.migrate`, which adds the library's scripts.
- The seed calls bttr_erp's repo functions, not the admin command line. So the readiness check comes before the password prompt, the password is hashed before anything is written, and the tenant, librarian and demo rows are one transaction.
- It restates admin's prompt (asked twice, exit 1 on a mismatch), because that prompt cannot be called on its own.
- Readiness reads `tenant` directly, where bttr_erp would use a repo, because multitenancy offers no reader (Q235).

## The estimate

Four steps: tests (about 280 lines across four files), build (about 250 lines: six small modules, the generated migrations, an ini, the README), architect (backlog) and documenter (one line). A small-to-medium change, about 60–90 minutes of agent time and roughly $15–30. No accepted run on this codebase to compare with.

Beside it, from the factory's own records, the last 5 runs of this kind on this codebase that were accepted:

- none yet

## Notes raised on this plan, not taken into it

Notes never hold the dialogue open; the plan above is what is built. Reply with any you want taken.

- the architect: tests/test_seed.py, the retry case: assert 'no tenant and no librarian' through `seed.tenant_exists(connection)` and `Accounts(connection).user_by_email(email) is None` rather than `SELECT count(*) FROM tenant` and `FROM app_user`, so `seed.tenant_exists` stays the one place in the repo that reads bttr_erp's `tenant` table and one line changes when bttr_erp ships a tenant reader (coupling to another layer's internals; ideal: layers that absorb change).
- the architect: tests/conftest.py `ini`: build the temporary ini by reading `library.example.ini` and replacing only `sqlalchemy.url` (configparser), rather than restating its settings, so the tests prove the example file the README tells the librarian to copy, and a drift between the two fails a test instead of a first start (repeated code; B6, loud over silent).
- the plan check: tests/test_seed.py, retry after a failed second transaction: the exception the gateway raises for a loan whose patron_uid matches no patron (a bttr_erp Refusal, or sqlalchemy.exc.IntegrityError raised during the insert or at commit) was never measured. Assert `pytest.raises((bttr_erp.repo.Refusal, sqlalchemy.exc.IntegrityError))` rather than guessing one of them.
- the plan check: tests/test_seed.py, retry step 3: the second `main` finds no tenant, so it prompts for the password. The test must patch `getpass.getpass` to return `PASSWORD` there, unlike the re-run test, where getpass is patched to raise.
- the plan check: bttr_library/seed.load_demo: say how a value is recognised as a local name. One way: a value is swapped only when it is a `str` found among the names already made. The retry test's literal `uuid.UUID` then reaches the gateway, and a misspelt name still fails loudly, because the gateway refuses a string that is not a uuid.
- the plan check: tests/test_pages.py CASES step 2: Q241 measured that a list's JSON contains the row's key for book and loan only. The same is presumed for author, patron, book_author, copy and hold, which use the same generic list. If one of them fails in the red run, check that presumption first.

How it follows your ideals:
  - Well-defined layers: each fact has one owner (the declaration in declaration.py, migrations in migrate.py, demo data in demo.py, workarounds in single marked functions), and bttr_erp is reached only through its public repo, design and web functions, so a gap it fills later changes one place.
  - Readable top to bottom: the seed is main → is_ready → read_password → hash → seed (two named transactions) → add_library, each step a plain named call with no clever compression.
  - Python's paradigms: argparse, importlib.resources, context-managed connections, module-level functions and a literal data list, with no class hierarchy borrowed from another language.
  - Parametrised tests: one case table each for the tables, the overlap rule, the re-runs, the password refusals and the signed-out responses.
  - Prior art: like Odoo's and ERPNext's demo-data loaders and Django's migrate, the seed applies the schema once, loads demo data in a transaction and is a no-op on a set-up database. Nothing they don't do is built.

Conflicts with your ideals:
  - The ask's 'changes nothing on a ready database' with any email needs a tenant read that bttr_erp's repos do not offer, so one marked raw `SELECT EXISTS (SELECT 1 FROM tenant)` stands beside constitution S3 ('All persistence MUST go through a repo'). The operator's 'Declaration only' ruling (2026-11-27) tells this run to work around such gaps here and log them, and it is logged as 'bttr_erp lacks a reader for tenants'.
  - B9 places seeding primitives in bttr, but 'Declaration only' forbids building in bttr_erp this run, so the loader lives here, kept apart and marked to be lifted out.

Next:  factory plan, then factory agree, or reply with factory revise "..."   |   factory abandon
