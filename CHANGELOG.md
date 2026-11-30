# Changelog

- Run 125: the library on bttr. new_app's layout (`bttr_library/` with its declaration, generated migrations and the
  Springfield demo fixture), served by bttr's own commands and pages; no Python of its own. Genres are name and label;
  loans and holds have no label (see docs/backlog.md, "bttr_erp lacks").
- Run L2 (20261128-142825-run-l2-labels-on-loans-and): loans, holds and copies are named by who and what, not by key,
  in every list, get, crumb and page. A copy reads "The Hobbit · 0001", a loan "The Hobbit · 0001 · Ann Smith" and a
  hold "Pippi Longstocking · Ann Smith". A loan's label has no dates; its From and To are shown beside it. This needs
  bttr_erp's labels through a reference (run 131). The change is migration 0005. It supersedes the run 125 note that
  loans and holds have no label.
- Run L3 (20261128-204458-run-l3-the-library-s-rules-springfield-s): the library's lending rules, on every save
  (`bttr_library/rules.py`, bttr_erp's rules on save). The admin sets the loan period and the loan limit in a settings
  table, one row per tenant, defaulting to 14 days and 5 loans; a tenant with no row gets the defaults. Librarians
  record each patron's memberships, which cover their first and last day. A new loan gets a required `due_on`: its
  first day plus the loan period, unless one is sent. A patron's open loans (a blank To, overdue or not) stay within
  the limit; returned loans take no place. A loan's first day must fall inside a membership of its patron, and a loan
  with no first day is refused. Springfield's fixture gains its settings row, two memberships, and the due dates the
  rule gives its loans. `app.ini.example` gains `bttr.rules`, and an existing `app.ini` needs that line copied in. The
  migrations are regenerated from scratch (21 files, `0005-label-copy-and-2-more` is gone: copy and hold carry their
  labels from `0003`), so a database made before this run must be dropped, recreated and migrated again.
- Run L4 (20261129-153351-run-l4-the-tutorial-s-fields-a): the fields of Frappe's Library Management tutorial that the
  library lacked. A book has a publisher, a Markdown description (shown formatted on its page) and a cover a librarian
  uploads on its form page; a patron has a phone; a membership has Paid, a text box taking yes or no (a checkbox waits
  on bttr_erp, see docs/backlog.md). A new membership is not paid. Springfield's two books gain a description and a
  publisher; no demo book gets a cover. The change is migration `0005-add-patron-phone-and-4-more`. An existing demo
  database migrates forward, then `pserve` restarts; the new demo descriptions and publishers load only into a new
  database (fixtures load once, per bttr_erp's fixtures.md section 8). `rules.py` does not read Paid yet.
- Run L5 (20261129-181818-run-l5-the-public-catalogue-a): the public catalogue, as Frappe's tutorial's portal pages. A
  guest who is not signed in reads the published books at `/public/<t>/book` (the list) and `/public/<t>/book/<b>` (each
  book's page); `/public/<t>` links to the tables a guest may read, which is books only. A guest sees a book's title,
  ISBN, genre, publisher, description and cover (`BOOK_COLUMNS` in `bttr_library/public.py`); not its authors or whether
  a copy is in, which wait on bttr_erp (docs/backlog.md, "bttr_erp lacks"). A book is public only when its new Published
  column is `yes`; it defaults to `no`, and Springfield's two books are published. The change is migration
  `0006-add-book-published`, which the designer generated. Setting: `app.ini.example` gains `bttr.public`, and an
  existing `app.ini` needs that line copied in; without it, the guest pages answer 404. An existing demo database
  migrates forward and then `pserve` restarts, but its books stay unpublished, since a second fixture load skips every
  row: publish them on their form pages, or recreate the database. Tests: `tests/test_public.py` (new) and a
  `bttr_settings` override and `guest` fixture in `tests/conftest.py`; 110 tests pass, 214 lines added, none removed,
  coverage 90.5% to 90.9%. The generated migration's SQL lines run past 120 characters, as the designer writes them;
  they are left as generated.
- Run L6 (20261129-202359-run-l6-numbered-memberships-each-members): each membership is numbered by Springfield's series,
  `LMS-00001`, `LMS-00002` and on (Frappe's `LMS.#####`: no year, gaps allowed). bttr sets the number on each insert;
  the form has no box for it, and a save or a fixture row that sends one is refused. A membership is named and found by
  its number: `LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31`, and `?number__~=LMS-00002` finds Bob's. Draft and
  submitted memberships and other tables are not numbered. The migrations are regenerated from scratch, since a
  numbered column is given only when its table is made: `0005` and `0006` are gone, and the set is 21 files. A demo
  database made before this run is refused by `migrate`, so drop it, recreate it and migrate, as README.md says. Tests:
  `tests/test_numbers.py` (new) and `tests/test_labels.py`; 135 tests pass, 188 lines added, 28 lines removed or
  rewritten, no test file deleted, coverage 90.9% before and after. The generated migrations' SQL lines run past 120
  characters, as the designer writes them; they are left as generated.
- Run L7 (20261130-002857-run-l7-submittable-memberships-a-librari): memberships are submittable, as Library Membership
  is in Frappe's tutorial. A new membership is a draft and covers no loan; Submit makes it count and locks it (a locked
  one refuses an edit and a delete); an admin cancels a submitted membership, and a cancelled one covers no loan; an
  admin's Amend makes a draft copy numbered `LMS-00001-1`, linked to its original. A loan's first day must fall inside a
  submitted membership of its patron (`bttr_library/rules.py` counts submitted memberships only). Springfield's two
  memberships load submitted, so the demo's loans stand. Only memberships change: loans are not submittable, and a
  membership's cancel is not checked against its loans. The change is `0002-membership`,
  regenerated with `document_status` and `amended_from` columns and a `membership_document` trigger, and the migrations
  are regenerated from scratch, so a demo database made before this run must be dropped, recreated and migrated, as
  README.md says. `rules.py` does not read Paid yet. Tests: `tests/test_documents.py` (new), plus edits to four files
  that use a draft or the shared free span; 162 tests pass, 327 lines added (the run's budget is 300), 26 lines removed
  or rewritten, no test file deleted, coverage 90.9% to 91.2%. The generated migration's SQL lines run past 120
  characters, as the designer writes them; they are left as generated.
