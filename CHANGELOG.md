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
