# Backlog

What the library needs later, and what bttr_erp lacks that the library found.

## bttr_erp lacks (found by run 125, the library on bttr, planned from bttr_erp's docs alone)

- **A retired genre's name cannot be added again**: the retired row stays in the unique index, and bttr offers no way to
  bring it back (reference-data.md, "Undo, then add the same name"). bttr_erp run 130 (L-prep 8), the operator's pick of 2026-11-28.
- **Commands for a step to run** (a factory note, not bttr's): this run's build was mostly bttr's own commands
  (`new_app`, `design`); the builder has no shell, so the orchestrator ran them and reported the files.

## bttr_erp lacks (found by run 20261128-204458-run-l3-the-library-s-rules-springfield-s, L3)

- bttr_erp's docs do not say that a rule receives a daterange as psycopg's `Range` (Q301); bttr_library/rules.py `first_day` and `is_open` rest on it.
- bttr_erp's docs give no operator for an open range; `valid__@: infinity` in bttr_library/rules.py `open_loans_of` was measured (Q298) and rests on source behaviour.
- bttr_erp's docs do not say how to add a required column to a table that may hold rows, other than regenerating the migrations (Q303 and the 2026-11-28 rulings).
- Warning: bttr refuses a range with no start on an edit ("needs a start date") but not on a create, where a loan's `(,)` is refused at `/values/due_on`, a field the create form does not require; ask bttr_erp to refuse it on a create too, then drop the unreachable "needs a first day" branch of `LoanRules.not_a_member` in bttr_library/rules.py.
- Suggestion: bttr starts with no rules and says nothing when an app.ini lacks `bttr.rules` (rules.md section 8), so a demo that misses README's copy step lends with no limit; ask bttr_erp for a loud failure or a startup line.

## Tidies (found by run 20261128-204458-run-l3-the-library-s-rules-springfield-s, L3)

- `due_on` is set on a create only, so an edit that moves a loan's start leaves its due date where it was (Frappe's tutorial sets it once at issue too); left for a later tidy.
- A return that sends `valid` re-runs the membership check on the loan's first day; harmless, since it was covered when lent.
- An edit or removal of a membership is not checked against the loans it covered (Frappe does not either).
- The due date is not shown before the save (rules.md section 9).
- The limit is not guarded against two saves at once (rules.md section 7).
- Suggestion: bttr_library/rules.py spells bttr's key name `loan_uid` twice (`loan["loan_uid"]` and `"loan_uid__!"`); name it once in the module, so a change in how bttr names a key is one edit (B1).
- Suggestion: tests/test_rules.py `run` reads steps as positional tuples and `made[which]` by index, with `None` placeholders for edits; give lends and edits small named step types so a case reads without counting positions.
- Suggestion: tests/test_overlap.py `post_loan` and tests/test_rules.py `lend_step` both post a loan and compare `list_keys` before and after; have `post_loan` call conftest's `lend` and move the before/after check to tests/conftest.py.
- Suggestion: tests/test_rules.py `copy_loans` finds a copy's book by splitting its fixture name at "-", which breaks for a book whose local name has a hyphen; look the book up in a small map or pass it, as test_overlap.py does.

## Tidies (found by run 20261128-142825-run-l2-labels-on-loans-and)

- Suggestion: in tests/test_labels.py, give each case its id with `pytest.param(..., id=...)` and drop the `IDS` list, so adding a case is one edit, not two lists kept in step by position.
- Suggestion: tests/test_labels.py `table_of` and `is_key` restate conftest.list_keys's rule for a list's table and a row's key; move them to tests/conftest.py and have `list_keys` use them, so the rule is written once.
- Warning: the comment above `loan` in bttr_library/declaration.yaml quotes Springfield's titles, barcodes and names, and last-generated.yaml copies it; when springfield.yaml or a label changes, update the comment in the same run and rerun the designer, or the two drift.
- **Warning** — tests/test_migrations.py: the committed-migrations test asserts a rerun writes nothing, which holds even when a committed file's text differs from the designer's (run 132's 0005 lost a trailing space on three lines and passed); it cannot catch a hand-written or hand-edited migration (a fresh generation writes a different history, so it is no comparison), so when the orchestrator answers a designer measurement, compare the written files with its output byte for byte at merge. Found by the orchestrator at run 132's merge.
