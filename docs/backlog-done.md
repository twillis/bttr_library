# Backlog, done

## bttr_erp lacks (found by run 125, the library on bttr, planned from bttr_erp's docs alone)

- **The guide gaps** (an edit's version, what a label may name, a row with no label, the link's `columns` form, the `valid` column, a designer rerun, the overlap's 409 and a create's 201): answered by bttr_erp run 127 (L-prep 7), docs/guide/declaring-a-table.md and json-saves.md. Fixtures and roles was already in fixtures.md ("`--as`"). A label that shows a referred row's label: bttr_erp run 131 (L-prep 9), by the operator's picks of 2026-11-28.
  Closed by run 20261128-142825-run-l2-labels-on-loans-and (L2), which declares labels through a reference on copy, loan and hold.

## Tidies (found by run 20261128-142825-run-l2-labels-on-loans-and)

- Suggestion: in tests/test_labels.py, give each case its id with `pytest.param(..., id=...)` and drop the `IDS` list, so adding a case is one edit, not two lists kept in step by position.
  Closed by run 20261129-202359-run-l6-numbered-memberships-each-members (L6), which writes each case as `pytest.param(..., id=...)`.
