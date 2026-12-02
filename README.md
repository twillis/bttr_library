# bttr_library

A library run on [bttr_erp](../bttr_erp): books and their copies, authors, genres, patrons, loans and holds.

It is bttr_erp's first proof app (bttr_erp `requirements/system.md`, section 7, phase 1: "Library management", from
Frappe's tutorial app). It matches the tutorial's intent, not its behaviour. Like `bttr_examples` for Clojure bttr, it
is a **consumer** of bttr_erp, not part of it: what it needs and bttr_erp lacks becomes bttr_erp's work.

- `bttr_library/declaration.yaml` declares the tables, in bttr_erp's declaration format.
- `bttr_library/migrations/` holds the migrations bttr_erp's designer generated from it.
- `bttr_library/fixtures/springfield.yaml` is Springfield Library's demo data.
- `requirements/` holds what the operator has decided for the library.
- bttr_erp is an editable path dependency (`pyproject.toml`).

## Running it

Each step is a command run from this folder, in the order bttr_erp's guide gives.

1. Install: `uv sync`
2. Make a database: `createdb bttr_library`. Any name works, as long as step 3 uses it.
3. `cp app.ini.example app.ini`, then in `app.ini`:
   - set `sqlalchemy.url` to the database;
   - fill the blank `bttr.session.secret` with the output of
     `python -c "import secrets; print(secrets.token_urlsafe(32))"`. The app refuses to start while the secret is blank
     (bttr_erp `docs/guide/starting-an-app.md`, section 4).
4. Make the tables: `uv run python -m bttr_erp.migrate app.ini`
5. Make the tenant: `uv run python -m bttr_erp.admin app.ini add-tenant --name 'Springfield Library'`
6. Make the librarian: `uv run python -m bttr_erp.admin app.ini add-user <email> --name <name>`. It asks for the
   password twice.
7. Make them the tenant's admin: `uv run python -m bttr_erp.admin app.ini add-member 'Springfield Library' <email> --role admin`
8. Load the demo data:
   `uv run python -m bttr_erp.fixtures app.ini bttr_library/fixtures/springfield.yaml --tenant 'Springfield Library' --as <email>`
9. Serve it: `uv run pserve app.ini`, then open http://localhost:6543/me and sign in. Restart `pserve` after any
   migrate.

Patrons are records, not users: only the librarian signs in.

## Lending rules

The admin sets the loan period and the loan limit at `/tenant/<t>/library_settings`. A tenant with no row there gets 14
days and 5 loans. A patron's memberships are kept at `/tenant/<t>/patron/<p>/membership`. `bttr_library/rules.py`
keeps three rules on every save (bttr_erp `docs/guide/rules.md`):

- A new loan is due its first day plus the loan period, unless a due date is given.
- A patron's open loans (those with a blank To, overdue or not) stay within the loan limit; returned loans take no place.
- A loan's first day falls inside a submitted membership of its patron, which covers its first and its last day. A
  loan with no first day is refused.

## Memberships: draft, submit, cancel, amend

A membership is a document, as Library Membership is in Frappe's tutorial (bttr_erp
`docs/guide/declaring-a-table.md`, section 8):

- A new membership is a draft, and covers no loan.
- Submit, on its page, makes it count and locks it. A member or an admin may submit.
- Only an admin cancels a submitted membership. A cancelled membership is kept, and covers no loan.
- An admin's Amend, on a cancelled membership, makes a new draft copy, `LMS-00001-1`, linked to its original, to
  correct and submit.
- A draft is edited, and removed with Recorded in error, as before.
- A cancel does not check the membership's loans: bttr_erp has no link check yet.

## Public catalogue

Patrons read the published books without signing in, as the portal pages of Frappe's Library Management tutorial do
(bttr_erp `docs/guide/public-pages.md`):

- `/public/<t>` links to the tables guests may read, `/public/<t>/book` lists the published books, and
  `/public/<t>/book/<b>` is each book's page. None of them asks for a sign-in.
- A guest sees a book's title, ISBN, genre, publisher, description and cover (`BOOK_COLUMNS` in
  `bttr_library/public.py`). They don't see its authors or whether a copy is in.
- A new book is not public until a librarian types `yes` in Published on its form page; `no` takes it down. Published
  is a text box, as Paid is (bttr does not yet show a yes/no field as a checkbox).
- Springfield's two demo books are published.
- The setting is the `bttr.public` line in `app.ini`. Without it, `/public/<t>` answers 404.

**Bringing an existing demo database up to date:**

- Run L6 regenerated the migrations, because a numbered column is given only when its table is made (the operator's
  ruling of 2026-11-28: until the first real deploy, migrations may be regenerated from scratch). `migrate` therefore
  refuses a database made before this run.
- Do not follow that refusal's advice to restore the file and add a change file: the designer refuses a series added
  to an existing table (bttr_erp `docs/guide/declaring-a-table.md`, section 7). Recreate the database instead.
- Run L7 regenerated the migrations again, since a membership became submittable. Recreate the database in the same
  steps.
- Copy the `bttr.modules` and `bttr.public` lines from `app.ini.example` into `app.ini` if they are missing, in place of
  any `bttr.migrations` or `bttr.rules` lines, which bttr_erp now refuses (bttr_erp run 14c). Without `bttr.modules` the
  app has neither its tables nor its rules.
- Stop `pserve`, since `dropdb` fails while it holds a connection. Then run `dropdb bttr_library`, run steps 2 and 4
  to 8 above, and start `pserve` again.

## Notes

- **Where each table is** (`<t>` is the tenant's key):
  - books, authors and patrons are at `/tenant/<t>/book`, `/tenant/<t>/author` and `/tenant/<t>/patron`;
  - copies, holds and book_author (a book's authors) are under a book: `/tenant/<t>/book/<b>/copy`, and so on;
  - loans are under a copy, `/tenant/<t>/book/<b>/copy/<c>/loan`, with From and an inclusive To; a loan still out has
    a blank To, and a loan that overlaps another of the same copy is refused; each loan also has a due date, its first
    day plus the loan period, and needs a submitted membership of its patron covering its first day;
  - genres are at `/ref/genre?tenant=<t>`.
- **What each table holds** (the fields of Frappe's Library Management tutorial):
  - A book has a publisher and a Markdown description, shown formatted on its page.
  - A book has a cover, which a librarian uploads on the book's form page (PNG, JPEG, GIF or WebP, up to 10 MB). The
    demo data loads no covers.
  - A patron has a phone.
  - A membership has Paid, a text box (bttr does not yet show a yes/no field as a checkbox). It takes `yes` or `no`
    (also `true` or `false`), and a new membership is not paid. On an edit, emptying the box is refused as required.
  - A membership has a number, `LMS-00001`, `LMS-00002` and on: Springfield's own series (Frappe's `LMS.#####`). bttr
    gives it when the membership is saved, and the form has no box for it. A save, or a fixture row, that sends a
    number is refused. Numbers may skip one, since a failed save can use one up (the 2026-11-29 ruling allows gaps).
    Find a membership with `?number__~=LMS-00002` on `/tenant/<t>/membership`.
  - Springfield's demo memberships load submitted, so the demo's loans stand.
- **How loans and holds are named:** by who and what. A loan is named by its copy and patron, a hold by its book and
  patron, and a copy by its book and barcode. A part through a reference shows that row's whole label, chained. A
  loan's label has no dates; its From and To are shown beside it. The examples are in the comment above `loan` in
  `bttr_library/declaration.yaml`. A membership is named by its number, patron and dates:
  `LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31`.
- **Genres:**
  - A librarian changes Springfield's genres with Add, Edit and Retire, not Relabel or Hide. They are the tenant's own
    rows, and relabel and hide are refused on those with 422 (bttr_erp `docs/guide/reference-data.md`, sections 2 to 4).
  - **A warning:** once a genre is retired, Add of the same name is refused. The retired row stays in the unique index,
    and bttr does not yet offer to bring it back (reference-data.md, 'Undo, then add the same name'). Relabel a genre
    with Edit, rather than retiring it and adding it again.
- **The fixture's name:** keep `springfield.yaml`'s name once it has been loaded. The fixture record is keyed by file
  name, so a renamed file loads every row again, as duplicates and with no warning (bttr_erp `docs/guide/fixtures.md`,
  section 8).
- **A change to the tables:** edit `bttr_library/declaration.yaml`, then
  `uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations` writes the new migrations.
- **Tests:** run them with `uv run pytest`. They need PostgreSQL under `/usr/lib/postgresql` (bttr_erp
  `docs/guide/testing-an-app.md`, section 3).
