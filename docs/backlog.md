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
- A membership's cancel is not checked against the loans it covered (Frappe's link check, on bttr_erp's backlog); run L7 locked a submitted membership's edit and removal, and a draft covers no loan, so the cancel is what is left.
- The due date is not shown before the save (rules.md section 9).
- The limit is not guarded against two saves at once (rules.md section 7).
- Suggestion: bttr_library/rules.py spells bttr's key name `loan_uid` twice (`loan["loan_uid"]` and `"loan_uid__!"`); name it once in the module, so a change in how bttr names a key is one edit (B1).
- Suggestion: tests/test_rules.py `run` reads steps as positional tuples and `made[which]` by index, with `None` placeholders for edits; give lends and edits small named step types so a case reads without counting positions.
- Suggestion: "save, then find the one new key by `list_keys` before and after" is written out in tests/test_overlap.py `post_loan`, tests/test_rules.py `lend_step`, tests/test_pages.py `test_a_librarian_adds_a_row_and_reads_its_page` and (run L4) tests/test_fields.py `test_each_new_field_round_trips_over_json`; give tests/conftest.py one `add_row(app, path, values)` built on `save` that returns the new key, and have all four call it (test_pages.py:42 and test_overlap.py:12 still hand-write `save`'s post); run L5 added a fifth, tests/test_public.py `new_book`; run L7 added three that read the key from the answer's `state.key` instead (tests/conftest.py `draft_membership`, tests/test_documents.py `test_only_a_submitted_membership_covers_a_loan` and `test_a_draft_may_overlap_but_its_submit_is_refused`), which is the simpler way for `add_row` to find it.
- Suggestion: tests/test_rules.py `copy_loans` finds a copy's book by splitting its fixture name at "-", which breaks for a book whose local name has a hyphen; look the book up in a small map or pass it, as test_overlap.py does.

## bttr_erp lacks (found by run 20261129-153351-run-l4-the-tutorial-s-fields-a, L4)

- A yes/no column shows as a text box, not a checkbox (the operator's 'a' to Q315, 2026-11-29); when bttr_erp gains a checkbox, change tests/test_fields.py's `paid` case of `test_each_new_field_has_its_control_on_the_form_page` (`("input", "text")`), `test_paid_on_the_form_page`'s typed values, and README.md's Paid bullet in the same run; Published too (run L5): tests/test_public.py `test_a_librarian_marks_a_book_published_on_its_form_page`'s typed `yes` and `no`, and README.md's Public catalogue sentence on typing `yes` in Published.
- bttr_erp's docs do not say how a BOOLEAN shows on the form page or reads back (Q312).
- bttr_erp's docs do not say that a fixture takes the strings "true" and "false" for a boolean (Q317), or that a JSON save takes a JSON boolean (Q320).
- bttr_erp's docs do not say how the designer names one change file for several new columns (Q313).

## Tidies (found by run 20261129-153351-run-l4-the-tutorial-s-fields-a, L4)

- Springfield's demo has no paid membership, since the ruling names only descriptions and publishers for the fixture.
- Suggestion: the addresses of the book list and the patron list are written out both in tests/test_pages.py `CASES` and in tests/test_fields.py `books`, `patrons`, and run L5 wrote the book addresses again in tests/test_public.py `staff_book`, `new_book` and `test_a_guests_post_is_refused_and_writes_nothing`; move them beside `loans_of` in tests/conftest.py, so a change of parent or path is one edit. Run L6 moved Ann's memberships to tests/conftest.py `anns_memberships` (used by test_fields.py, test_labels.py, test_numbers.py); still left: test_pages.py's Ann case, test_rules.py `create`'s membership path, and tests/test_numbers.py `test_the_fixture_numbers_its_memberships_in_file_order`, which spells a patron's membership address itself; make it `memberships_of(t, loaded, patron)`, as `loans_of` is, and have all of them call it.

## bttr_erp lacks (found by run 20261129-181818-run-l5-the-public-catalogue-a, L5)

- A guest's page shows no authors (a link table) and no availability (worked out from loans) until bttr_erp shows linked rows and worked-out values to guests (ruling 2026-11-29); when it does, add them to bttr_library/public.py `BOOK_COLUMNS` and to README.md's Public catalogue list of what a guest sees, in the same run.
- bttr_erp's `docs/guide/testing-an-app.md` section 4 does not say that `bttr_settings` is a plain dict an app may override (Q325); the fixture itself is bttr_erp's existing entry 'Suggestion — `bttr_erp/testing.py`: a `bttr_public` fixture beside `bttr_rules`', and when it lands, replace tests/conftest.py's `bttr_settings` override with it.

## Tidies (found by run 20261129-181818-run-l5-the-public-catalogue-a, L5)

- Springfield's demo has no unpublished book, since the ruling has the fixture publish both.
- Suggestion: tests/test_public.py copies test_fields.py's `PNG` and its cover upload (form_holding, `webtest.Upload`, submit); move `PNG` and an `upload_cover(app, row)` to tests/conftest.py and have both files call it, so a change in how the form takes an image is one edit.
- Suggestion: tests/test_public.py `test_the_tables_page_links_to_books_and_no_other_table` finds each linked table by a chain of three `split`s inside a set comprehension; give it a named helper (`table_linked(href, prefix)`) so the test reads without working the chain out.

## bttr_erp lacks (found by run 20261129-202359-run-l6-numbered-memberships-each-members, L6)

- testing-an-app.md and fixtures.md do not say that `bttr_load_fixture` raises `bttr_erp.repo.refusal.Refusal` on a refused file, or what its text reads (Q335); tests/test_numbers.py imports it from that inner module, so ask bttr_erp to name it from a public one (such as `bttr_erp.testing`) and import it from there.
- bttr_erp's docs do not give the words of a sent-number refusal (`is server-managed, so it is not sent`, Q337), or the form document's `not_sent` key (Q340).
- Warning: the designer refuses a series added to an existing table (declaring-a-table.md section 7), so numbering another table, or changing membership's series, is possible only by regenerating the migrations, which the 2026-11-28 ruling allows only until the first real deploy; ask bttr_erp for a change path (add the column, number existing rows, then make it required) before then.

## Tidies (found by run 20261129-202359-run-l6-numbered-memberships-each-members, L6)

- Springfield's demo has no membership with a gap in its numbers.
- The edit case of tests/test_numbers.py `test_a_sent_number_is_refused_and_nothing_is_written` does not check the refusal's words, since only the create's were measured.

## bttr_erp lacks (found by run 20261130-002857-run-l7-submittable-memberships-a-librari, L7)

- json-saves.md section 7 does not say how a submit that breaks a period's no-overlap rule is refused (409 `conflict`, empty fields, Q344).
- json-saves.md does not word a locked document's refusals (edit, delete, a second amend; Q346, Q347, Q349); tests/test_documents.py rests on the measured words.

## Tidies (found by run 20261130-002857-run-l7-submittable-memberships-a-librari, L7)

- Suggestion: a fixture membership's row address is spelled in tests/test_fields.py `fixture_membership`, tests/test_documents.py `ann_2026` and inline in its `test_the_fixtures_memberships_load_submitted`, and `read(app, row)` is defined in both files; move `fixture_membership` and `read` to tests/conftest.py beside `anns_memberships` and have both files call them.
- Suggestion: tests/test_documents.py builds bttr's refusal prefix `"public.membership: "` by hand in three tests (`test_a_move_its_state_does_not_allow_is_refused`, `test_a_submitted_membership_is_locked`, `test_a_draft_may_overlap_but_its_submit_is_refused`); name it once in the module (`refused(words, row)`), so a change in how bttr_erp prefixes a database refusal, or a schema other than `public`, is one edit.

## Tidies (found by run 20261128-142825-run-l2-labels-on-loans-and)

- Suggestion: tests/test_labels.py `table_of` and `is_key` restate conftest.list_keys's rule for a list's table and a row's key; move them to tests/conftest.py and have `list_keys` use them, so the rule is written once.
- Warning: the comment above `loan` in bttr_library/declaration.yaml quotes Springfield's titles, barcodes and names, and last-generated.yaml copies it; when springfield.yaml or a label changes, update the comment in the same run and rerun the designer, or the two drift.
- **Warning** — tests/test_migrations.py: the committed-migrations test asserts a rerun writes nothing, which holds even when a committed file's text differs from the designer's (run 132's 0005 lost a trailing space on three lines and passed); it cannot catch a hand-written or hand-edited migration (a fresh generation writes a different history, so it is no comparison), so when the orchestrator answers a designer measurement, compare the written files with its output byte for byte at merge. Found by the orchestrator at run 132's merge.
