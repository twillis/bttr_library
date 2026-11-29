# Rulings

The operator's decisions for the library. Each line: date, the ruling, the option he picked or his words. bttr_erp's
own rulings (`../bttr_erp/requirements/rulings.md`) hold here too, unless a line below says otherwise.

## The app (2026-11-27, refined by question and answer with the orchestrator)

- **2026-11-27** — Its own repo, `src/bttr_library`, with bttr_erp as an editable path dependency: "Own repo with bttr
  erp as dependency"; then "src/bttr_library, path dep". The factory lets the library's runs read bttr_erp's tree by a
  named readable path (his pick, "Factory reads a named path").
- **2026-11-27** — The first run proves the declaration alone: the tables and a small app that serves them with bttr's
  generic pages, no new bttr features. Whatever is missing or awkward becomes bttr_erp's list of runs ("Declaration
  only").
- **2026-11-27** — Staff sign in (librarians are users and tenant members); patrons are records and do not sign in
  ("Staff only").
- **2026-11-27** — No membership periods, loan period or limit on loans in the first declaration; they come in a later
  library run, once bttr has a place for such rules ("Neither yet").
- **2026-11-27** — A book (the title) and its copies (each barcode on the shelf); a loan is a period on a copy, so two
  loans of one copy never overlap; whether a copy is out is read from its loans ("Book + copies").
- **2026-11-27** — Holds are kept: a patron waiting for a book ("Keep holds").
- **2026-11-27** — The demo's data comes from a seed command: bttr's and the library's migrations, a tenant, a
  librarian, and a handful of books, copies, patrons and loans ("A seed command").
- **2026-11-27** — The borrower's table is `patron`, so it is not confused with a tenant's members
  (`/tenant/<t>/members`, bttr_erp run 10b) ("patron").

## The re-plan (2026-11-27, refined while bttr_erp's L-prep runs built)

- **2026-11-27** — The library is re-planned after bttr_erp gained what it lacked (L-prep 1 to 6: migrate, new_app and
  the test plugin, tenants, fixtures, a tenant's own reference data, dates), from run 114's set-aside plan
  (`requirements/set-aside/run-114-plan.md`). "I'm inclined to fix the erp and then re run the planning based on this
  plan and erp updates". Its agents read bttr_erp's docs, never its source (FR-164; bttr_erp rulings, Process,
  2026-11-27).
- **2026-11-27** — The repo takes new_app's layout: a `bttr_library/` package holding the declaration and its
  migrations, `app.ini.example`, tests on bttr's plugin; its rulings, IDEALS and `.factory.toml` stay ("Yes, new_app's
  layout").
- **2026-11-27** — `genre` is name plus label, as every vocabulary is; its `title` column goes ("Drop title").
- **2026-11-27** — The demo's genres are Springfield's own, loaded by the demo fixture into the tenant's own scope, so
  a librarian can add, relabel or hide them in the app ("The tenant's own, by fixture").
- **2026-11-27** — What names a loan and a hold in lists and crumbs is the planner's call, from what bttr's declaration
  supports as its docs say, with the reason given ("Planner's call, from the docs").

## The library's rules (2026-11-28, run 135)

- **2026-11-28** — The loan period sets a separate due date, kept apart from the loan's range; the range's To stays empty until the copy comes back, and a loan counts toward the limit until it is returned, overdue or not (his pick "A" to Q295; ERPNext and Odoo keep a due date apart from the return).
- **2026-11-28** — A loan's due date is required; the loan table is dropped and recreated to add it, since nothing is deployed: "Just drop and recreate the table, there's no existing data right now" (his words, when the designer refused a new required column on a table that may hold rows).
- **2026-11-28** — Until the first real deploy, migrations may be regenerated from scratch instead of changed step by step; a database made before is recreated. "At this stage even generating migrations is on the table this software hasn't left my laptop", then his pick "A" (for this repo and for bttr_erp's own). Supersedes the drop-and-recreate line above for run 135, which regenerates the library's migrations.

## The rest of Frappe's tutorial (2026-11-29)

- **2026-11-29** — The library finishes the tutorial in the order bttr_erp's rulings give (long text, an image, a page guests can read, naming series, draft and submitted documents), a library run after each bttr_erp run that it uses (bttr_erp rulings.md, 2026-11-29, his pick "A").
- **2026-11-29** — The fields run adds every field Frappe's tutorial has that the library lacks: a book's description (Markdown), cover image and publisher; a patron's phone; a membership's paid yes/no (his pick "A").
- **2026-11-29** — No demo covers in that run: Springfield's fixture gains descriptions and publishers, and a librarian uploads covers on the page; images in a fixture are bttr_erp's backlog, a small run later if wanted (his pick "A").
- **2026-11-29** — The public catalogue (bttr_erp run 144's public branch) shows a book's own columns: title, ISBN, genre, publisher, description and cover. Its authors (a link table) and whether a copy is in (read from loans) wait for bttr_erp to show linked rows and worked-out values to guests, a bttr_erp backlog entry (his pick "A").
- **2026-11-29** — A book is not public until a librarian marks it published, as Frappe's `published` defaults off; Springfield's demo fixture publishes both its books (his pick "A").
- **2026-11-29, the orchestrator's reading, not his pick** — The library numbers its memberships as the tutorial names them, `LMS-` and five digits (`LMS.#####`), with no year (the tutorial has none) and gaps allowed (bttr_erp run-order row 'L-prep 13 (rulings)': "the library would use the default"). Adding the series to the existing membership table regenerates the library's migrations (rulings.md, 2026-11-28: "regenerated from scratch"), as bttr_erp's designer requires (run 146).
- **2026-11-29** — Only memberships become submittable: a loan is returned by setting its end, and a submitted row is wholly locked, so submittable loans wait for bttr_erp's allow-on-submit (backlog) (his pick "A").
- **2026-11-29** — Springfield's demo memberships load submitted, once bttr_erp lets a fixture row load as submitted (bttr_erp run L-prep 15), so the demo's loans stand under the rule that only submitted memberships count (his pick "A").
