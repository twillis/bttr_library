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
