# Changelog

- Run 125: the library on bttr. new_app's layout (`bttr_library/` with its declaration, generated migrations and the
  Springfield demo fixture), served by bttr's own commands and pages; no Python of its own. Genres are name and label;
  loans and holds have no label (see docs/backlog.md, "bttr_erp lacks").
- Run L2 (20261128-142825-run-l2-labels-on-loans-and): loans, holds and copies are named by who and what, not by key,
  in every list, get, crumb and page. A copy reads "The Hobbit · 0001", a loan "The Hobbit · 0001 · Ann Smith" and a
  hold "Pippi Longstocking · Ann Smith". A loan's label has no dates; its From and To are shown beside it. This needs
  bttr_erp's labels through a reference (run 131). The change is migration 0005. It supersedes the run 125 note that
  loans and holds have no label.
