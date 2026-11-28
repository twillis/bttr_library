# Backlog

What the library needs later, and what bttr_erp lacks that the library found.

## bttr_erp lacks (found by run 125, the library on bttr, planned from bttr_erp's docs alone)

- **A retired genre's name cannot be added again**: the retired row stays in the unique index, and bttr offers no way to
  bring it back (reference-data.md, "Undo, then add the same name"). bttr_erp run 130 (L-prep 8), the operator's pick of 2026-11-28.
- **Commands for a step to run** (a factory note, not bttr's): this run's build was mostly bttr's own commands
  (`new_app`, `design`); the builder has no shell, so the orchestrator ran them and reported the files.

## Tidies (found by run 20261128-142825-run-l2-labels-on-loans-and)

- Suggestion: in tests/test_labels.py, give each case its id with `pytest.param(..., id=...)` and drop the `IDS` list, so adding a case is one edit, not two lists kept in step by position.
- Suggestion: tests/test_labels.py `table_of` and `is_key` restate conftest.list_keys's rule for a list's table and a row's key; move them to tests/conftest.py and have `list_keys` use them, so the rule is written once.
- Warning: the comment above `loan` in bttr_library/declaration.yaml quotes Springfield's titles, barcodes and names, and last-generated.yaml copies it; when springfield.yaml or a label changes, update the comment in the same run and rerun the designer, or the two drift.
- **Warning** — tests/test_migrations.py: the committed-migrations test asserts a rerun writes nothing, which holds even when a committed file's text differs from the designer's (run 132's 0005 lost a trailing space on three lines and passed); it cannot catch a hand-written or hand-edited migration (a fresh generation writes a different history, so it is no comparison), so when the orchestrator answers a designer measurement, compare the written files with its output byte for byte at merge. Found by the orchestrator at run 132's merge.
