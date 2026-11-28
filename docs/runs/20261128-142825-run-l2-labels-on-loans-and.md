# Run 132: accepted

*A change run, started 2026-11-28 14:28 UTC, took 183m 30s, an estimated $6.08 of agent time.*

## The request

Run L2, labels on loans and holds: a loan and a hold are named by who and what, not by their key, in every list, crumb and choice.

The operator, 2026-11-28: queue it after bttr_erp gains labels through a reference ("yes"). bttr_erp's L-prep 9 (its run 131) lets a declared label name a reference and show the referred row's label, chaining; a part through a reference is set off by " · "; a period fact's label shows its dates only where the label declares `valid` (bttr_erp's rulings.md, "Apps on bttr_erp", 2026-11-28; its developer guide, docs/guide/declaring-a-table.md, is what this run reads). The case the operator was shown: a copy labelled by its book and barcode, so a loan reads "Dune C-0042 · Ana Ruiz", and a hold by its book and patron. The declaration's comment on loans and holds having no label (bttr_library/declaration.yaml) is replaced by what they now say; this repo's rulings.md, "What names a loan and a hold ... is the planner's call, from the docs", still holds for the choice of parts. The bttr_erp-lacks entry in docs/backlog.md for a label through a reference is closed by this run.

Not in this run: the library's rules (loan limit, loan period, memberships), which wait for bttr_erp's answer on where an app's rules live.

## Sent back with

- 1. Step 2: the builder cannot run a command. In its step, the builder asks for a measurement ({"measure": ...}): the exact files bttr_erp's designer writes for the new declaration (each file's name and full content, and whether last-generated.yaml changes). The orchestrator runs the designer on a scratch copy and answers with them; the builder then writes those files exactly, and leaves every applied migration as it is. last-generated.yaml is written from that answer, never edited otherwise. 2. Keep the example labels in the declaration's comment alone; the README states the rule (who and what, chained, no dates) and points to the comment. 3. Cite bttr_erp's guide by its heading, declaring-a-table.md "A row's label", not "section 4". 4. Tests 1 and 2 compare str(item[f"{table}_uid"]) with str(loaded.keys[local]), as conftest.list_keys does.

## The dialogue

### Round 1

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: No dialogue: bttr_erp's 2026-11-28 label rulings (and the operator's Q285 pick in its run 131) settle how a chained label reads, and this repo's rulings.md leaves the choice of parts to the planner, so nothing is left that only the asker can answer.):

- nothing to raise

The architect:

- A note for the planner: README.md (step 3) and the declaration's comment (step 1) would both spell out the example labels, so the next label change leaves two places stale; keep the examples in bttr_library/declaration.yaml's comment alone and have the README state the rule (who and what, chained, no dates) and point there; the CHANGELOG entry is history and may keep its examples (ideal: well-defined layers, one home per fact).
- A note for the planner: The new comment in bttr_library/declaration.yaml should cite bttr_erp's guide by its heading, declaring-a-table.md "A row's label", rather than "section 4", so a renumbering of bttr_erp's guide does not leave a wrong pointer (coupling to another repo's document layout).
- A note for the planner: In tests/test_labels.py, test 1 (the JSON list) carries the run's claim; tests 2 and 3 mostly re-check bttr's promise that a label reads the same in a get and on a page (R2), which the operator's 2026-11-26 rule says to presume; consider keeping one HTML case per table for the ask's 'crumb' and folding the rest into one parametrised test.
- A note for the planner: Under 'Guards', tests/test_migrations.py's committed-migrations test proves the new change files are the designer's output for the new declaration, not that nothing changed; name that as its claim (B10: the gate matches the claim).

The plan check:

- A note for the planner: Tests 1 and 2: compare `str(item[f"{table}_uid"])` with `str(loaded.keys[local])`, as `conftest.list_keys` does, so that a UUID object against a string cannot make the item seem missing.
- A note for the planner: `bttr_library/migrations/last-generated.yaml` holds a copy of the old comment, 'Loans and holds have no label' (line 47). The designer's rerun should replace it, so the plan could tell the builder to leave that file to the designer and never edit it by hand.
- A note for the planner: Test 3 checks both HTML pages in one test. Asserting the record page and the list page as separate cases would make a failure name its page, though one test also works.
- A note for the planner: The guide says searching by a label that names a reference has no test yet (declaring-a-table.md section 4). The ask does not ask for search, so this is at most a backlog line for bttr_erp, not part of this run.
- A note for the planner: The README's 'How loans and holds are named' note (README.md line 47) and the declaration's comment are the only places in the package that still say loans and holds are named by key. CHANGELOG line 5 and the run-125 record are history and rightly stay.

The planner proposed plan version 1; it was replied to, not agreed: 1. Step 2: the builder cannot run a command. In its step, the builder asks for a measurement ({"measure": ...}): the exact files bttr_erp's designer writes for the new declaration (each file's name and full content, and whether last-generated.yaml changes). The orchestrator runs the designer on a scratch copy and answers with them; the builder then writes those files exactly, and leaves every applied migration as it is. last-generated.yaml is written from that answer, never edited otherwise. 2. Keep the example labels in the declaration's comment alone; the README states the rule (who and what, chained, no dates) and points to the comment. 3. Cite bttr_erp's guide by its heading, declaring-a-table.md "A row's label", not "section 4". 4. Tests 1 and 2 compare str(item[f"{table}_uid"]) with str(loaded.keys[local]), as conftest.list_keys does..

### Round 2

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: No dialogue left: the operator's 2026-11-28 label rulings in bttr_erp and the picks of its run 131 settle how a chained label reads, this repo's rulings.md leaves the choice of parts to the planner, and round 2 only applies the operator's four points.):

- Declined, with its reason: The architect's note to fold test 2 into test 1: kept as its own test because the operator's point 4 names tests 1 and 2, and a get is where the ask's 'crumb' label comes from.
- Declined, with its reason: The plan check's note on searching by a label that names a reference: left out because the ask does not ask for search, and bttr_erp's guide already records it as untested, so there is nothing for this repo's backlog to add.

The architect:

- nothing to raise

The plan check:

- A note for the planner: Step 2: the designer copies the declaration, comment included, into last-generated.yaml, so the builder should finish step 1's declaration.yaml (comment and all) before asking for the measurement, and the measurement must be taken on that exact text; any later edit to step 1 leaves the committed-migrations guard failing.
- A note for the planner: Step 2: the copy's current label is in 0003-copy.up.sql's `COMMENT ON TABLE copy IS 'bttr: label barcode'` and its view's $row_label, so the measured answer should include a new change file that alters both; if it leaves either unchanged, ask about it before the builder writes the files.
- A note for the planner: Test 3, copy cases: whether the page text already contains 'The Hobbit · 0001' before the build depends on the crumb separator, which bttr_erp's web-pages.md does not state; the test writer's fail-before-the-build run will show it, and if it passes early, match on the row's own link or title rather than the whole page.

The planner proposed plan version 2; it was agreed, and approved.

## The approved plan (version 2)

# Run L2: labels on loans and holds

**For whom.** Springfield's librarians (rulings.md, 2026-11-27, "Staff only"). Until now a loan and a hold were listed and crumbed by their key. After this run each one is named by who and what: "The Hobbit · 0001 · Ann Smith" for a loan, "Pippi Longstocking · Ann Smith" for a hold.

**Depends on, presumed to work** (bttr_erp run 131, L-prep 9, as bttr_erp's `docs/guide/declaring-a-table.md` "A row's label" says):
- a declared label may name a reference column, and that part shows the referred row's whole label, chained;
- a reference part is set off by " · ", and a table's own columns are joined by a space;
- a period fact shows its dates only where its label declares `valid`;
- a row's label reads the same everywhere: in a list, a get, a crumb and a select;
- the designer writes a change file for a changed declaration (`migrations.md`).

## The rulings applied

- **R1.** The operator, 2026-11-28, in bttr_erp's `requirements/rulings.md`, "Apps on bttr_erp":
  - labels chain;
  - a part through a reference is set off by " · ";
  - a period fact's dates show only where its label declares `valid`;
  - a row's label reads the same everywhere.
- **R2.** The operator's pick "a" to Q285, recorded in bttr_erp run 131's record (`docs/runs/20261128-135748-run-l-prep-9-label-through-a.md`) and in the same rulings heading. A copy labelled `[book_uid, barcode]` reads "Dune · C-0042", and a loan labelled `[copy_uid, patron_uid]` reads "Dune · C-0042 · Ana Ruiz" (the guide, "A row's label").
  - The ask writes the loan as "Dune C-0042 · Ana Ruiz". That spelling is the one R2 overruled, so this plan follows R2.
- **R3.** This repo's `requirements/rulings.md`, "The re-plan", 2026-11-27: "What names a loan and a hold in lists and crumbs is the planner's call, from what bttr's declaration supports as its docs say, with the reason given". The parts chosen, and why, are below.
- **R4.** The operator, 2026-11-28, in the ask:
  - a copy is labelled by its book and barcode;
  - a loan by its copy and patron;
  - a hold by its book and patron.
- **R5.** The operator, 2026-11-28, sending plan version 1 back (the dialogue's round 1, recorded in this run's record):
  - the builder gets the designer's files by a measurement;
  - the examples live in the declaration's comment alone;
  - bttr_erp's guide is cited by its heading;
  - tests 1 and 2 compare keys as `str(...)`.

## The labels chosen (R3, R4)

| Table | `label` | Springfield's row | Reads |
|---|---|---|---|
| copy | `[book_uid, barcode]` | hobbit-1 | The Hobbit · 0001 |
| loan | `[copy_uid, patron_uid]` | ann-hobbit-1 | The Hobbit · 0001 · Ann Smith |
| loan | (same) | bob-hobbit-2 | The Hobbit · 0002 · Bob Jones |
| hold | `[book_uid, patron_uid]` | ann-pippi | Pippi Longstocking · Ann Smith |

Why these parts:
- **The copy's label changes too.** The ask's case asks for it (R4), and a loan's label shows the copy's whole label (R1). A copy listed under its book now repeats the book's title. R1 makes that intended: a label reads the same everywhere.
- **The loan leaves out `valid`.** The case shown to the operator has no dates. The loan list and record already show From and To beside the label.
- **The hold leaves out `note`.** A note is optional and says nothing about who or what.
- **This matches Odoo and ERPNext.** Odoo's `display_name` and ERPNext's title fields name a document by its related records, not by its dates.
- **On "choice" in the ask:** no table refers to a loan or a hold, so no select lists them. The copy's new label is what any select of copies shows (R1).

## 1. `bttr_library/declaration.yaml` (builder)

- `copy`: `label: barcode` becomes `label: [book_uid, barcode]`.
- `loan`: add `label: [copy_uid, patron_uid]`.
- `hold`: add `label: [book_uid, patron_uid]`.
- Replace the four-line comment above `loan` ("Loans and holds have no label, so each is linked and crumbed by its key ...") with this. It is the one place that holds the examples (R5):

```yaml
  # A loan is named by its copy and patron, "The Hobbit · 0001 · Ann Smith"; a hold by its book and patron,
  # "Pippi Longstocking · Ann Smith"; a copy by its book and barcode, "The Hobbit · 0001". A part through a reference
  # shows that row's whole label, set off by " · " (bttr_erp docs/guide/declaring-a-table.md, "A row's label").
  # The loan's label leaves out valid: its From and To are shown beside it.
```

## 2. The migrations (builder, by a measurement)

The builder cannot run a command (R5), so its step has two parts:

1. **The builder asks** for a measurement, in its reply's `measure`: "Run bttr_erp's designer, `uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations`, on a scratch copy of this checkout with step 1's declaration. Give every file it writes or changes under `bttr_library/migrations/`: each file's name, its full content, and whether `last-generated.yaml` changes."
2. **The orchestrator answers.** It runs the designer on a scratch copy and replies with those files.
3. **The builder writes them**, after the answer:
   - every new file, with the exact name and content given;
   - `last-generated.yaml`, only as given in the answer, never edited otherwise. It holds a copy of the old comment, and the answer replaces it;
   - nothing else: every applied `.up.sql` and `.down.sql` stays exactly as it is (`migrations.md`).

## 3. `README.md` (builder)

Rewrite the "How loans and holds are named" note to state the rule, with no example labels (R5):
- a loan is named by its copy and patron, a hold by its book and patron, and a copy by its book and barcode;
- a part through a reference shows that row's whole label, chained;
- no dates are in a loan's label;
- the examples are in the comment above `loan` in `bttr_library/declaration.yaml`.

## 4. Tests: `tests/test_labels.py`, new (test writer)

Every test uses the `librarian` fixture from `tests/conftest.py`, which loads Springfield. Import `JSON`, `HTML` and `loans_of` from `conftest`. No new helper goes into `conftest.py`.

The cases are one table, `CASES`. Each case is (address built from the tenant and `loaded`, local name of the row, expected label):
- copy: `/tenant/{t}/book/{loaded.keys['hobbit']}/copy`, `hobbit-1`, "The Hobbit · 0001"
- loan: `loans_of(t, loaded, "hobbit", "hobbit-1")`, `ann-hobbit-1`, "The Hobbit · 0001 · Ann Smith"
- loan: `/tenant/{t}/loan`, the top-level list, `bob-hobbit-2`, "The Hobbit · 0002 · Bob Jones"
- hold: `/tenant/{t}/book/{loaded.keys['pippi']}/hold`, `ann-pippi`, "Pippi Longstocking · Ann Smith"
- hold: `/tenant/{t}/hold`, the hold queue, `ann-pippi`, "Pippi Longstocking · Ann Smith"

In every test, `table` is the address's last segment, as `conftest.list_keys` takes it. A key is matched as `str(item[f"{table}_uid"]) == str(loaded.keys[local])`, as `conftest.list_keys` does (R5).

The tests:
1. **`test_a_list_names_each_row_by_its_label`**, parametrised over `CASES`.
   - GET the address as JSON, status 200.
   - Find the one item in `$items` whose key matches.
   - Its `$row_label` equals the expected label exactly, which also shows that a loan's label has no dates.
2. **`test_a_get_names_the_row_by_the_same_label`**, parametrised over `CASES`.
   - GET `<address>/<loaded.keys[local]>` as JSON, status 200.
   - The row's key matches.
   - Its `$row_label` equals the expected label.
3. **`test_a_page_shows_the_label`**, parametrised over `CASES` × the two pages, so a failure names its page:
   - `record`: `<address>/<key>`, where the label is in the crumbs and title;
   - `list`: `<address>`, where the label is in the row's link.
   - GET as HTML, status 200, and the page's text contains the expected label.

**Guards.** These pass today and must still pass. Each names its claim (B10):
- `tests/test_migrations.py::test_the_committed_migrations_are_what_the_declaration_generates`: the committed migrations are the designer's output for the new declaration. It does not claim that nothing changed.
- `tests/test_pages.py`: every table still adds a row and serves its page.
- `tests/test_fixture.py`: Springfield still loads.

**Refusals.** This run adds none. It declares only labels that the guide's "A row's label" allows: an entity's own and reference columns, no cycle. There is no refusal to test.

## 5. Docs (documenter)

`CHANGELOG.md`: one new entry saying loans, holds and copies are now named by who and what, with Springfield's three examples. The CHANGELOG is history, so it may keep examples. The earlier entry that says loans and holds have no label stays as history.

## 6. Architect

This run answers one backlog entry, under "bttr_erp lacks (found by run 125 ...)". Its last open part, a label that shows a referred row's label, is used and shown by this run. The architect alone closes it: they move it from `docs/backlog.md` to `docs/backlog-done.md`, naming this run (L2). Its text:

> "**The guide gaps** (an edit's version, what a label may name, a row with no label, the link's `columns` form, the `valid` column, a designer rerun, the overlap's 409 and a create's 201): answered by bttr_erp run 127 (L-prep 7), docs/guide/declaring-a-table.md and json-saves.md. Fixtures and roles was already in fixtures.md ("`--as`"). A label that shows a referred row's label: bttr_erp run 131 (L-prep 9), by the operator's picks of 2026-11-28."

No other step changes the backlog.

## Where it differs from what it carries over

- **From run 125's declaration:**
  - the copy's label changes from `barcode` to `[book_uid, barcode]` (R1, R4);
  - loans and holds now have a label, where before they were named by their key;
  - the comment that said why they had none is replaced.
- **From the ask's example string:** the separator after the book is " · ", not a space (R2, and the guide's own example).
- **From the README's note:** it states the rule and no longer spells out labels (R5).

## B6: if a default is wrong, is it loud or silent?

- **A withdrawn patron or copy:** a referred row the tenant cannot see is left out of the label, and the row stays reachable by its key (the guide, "A row's label"). This is bttr's behaviour, unchanged here.
- **A loan's label has no dates:** this is not silent. The From and To columns are beside it on every list and record.

## S7: where a caller can override

The declaration's `label` key is the override. A tenant-level relabel is not in this run.

## Left for the operator at merge

Nothing outside the steps' paths goes out of date.

## Not in this run

- The library's rules (loan limit, loan period, memberships), as the ask says.
- Searching by a chained label. The ask does not ask for search, and bttr_erp's guide already records that it has no test yet.

## Similar runs, from the factory's records

No run of this kind on this codebase has been accepted yet.

## The estimate

Four steps: test writer, builder (with one measurement round), documenter, architect. A small change: three declaration lines and a comment, one or two generated migration files, a README note, about 60 lines of parametrised tests, and one CHANGELOG entry. About 30 to 45 minutes of run time including the measurement, roughly $4 to $8. There is no similar accepted run to compare with; run 125 was larger.

Beside it, from the factory's own records, the last 5 runs of this kind on this codebase that were accepted:

- none yet

## Declined by the planner, with its reason

- The architect's note to fold test 2 into test 1: kept as its own test because the operator's point 4 names tests 1 and 2, and a get is where the ask's 'crumb' label comes from.
- The plan check's note on searching by a label that names a reference: left out because the ask does not ask for search, and bttr_erp's guide already records it as untested, so there is nothing for this repo's backlog to add.

## Notes raised on this plan, not taken into it

Notes never hold the dialogue open; the plan above is what is built. Reply with any you want taken.

- the plan check: Step 2: the designer copies the declaration, comment included, into last-generated.yaml, so the builder should finish step 1's declaration.yaml (comment and all) before asking for the measurement, and the measurement must be taken on that exact text; any later edit to step 1 leaves the committed-migrations guard failing.
- the plan check: Step 2: the copy's current label is in 0003-copy.up.sql's `COMMENT ON TABLE copy IS 'bttr: label barcode'` and its view's $row_label, so the measured answer should include a new change file that alters both; if it leaves either unchanged, ask about it before the builder writes the files.
- the plan check: Test 3, copy cases: whether the page text already contains 'The Hobbit · 0001' before the build depends on the crumb separator, which bttr_erp's web-pages.md does not state; the test writer's fail-before-the-build run will show it, and if it passes early, match on the row's own link or title rather than the whole page.

## How it follows the ideals

- Well-defined layers: the label is declared data that bttr derives in every layer, and its examples have one home, the declaration's comment, with the README pointing there.
- Readable code: the tests are one plain table of cases with named addresses and labels, and the key match is spelled out as conftest.list_keys spells it.
- Language paradigms: plain pytest parametrisation and YAML declaration, with no new helpers or abstractions.
- Parametrised tests: one table of cases drives the list, get and page tests, and the page test is parametrised by page as well.
- Prior art: naming a loan by its copy and patron follows Odoo's display_name and ERPNext's title fields; nothing they lack is built.

## Where it conflicts with them

- The ask spells the loan 'Dune C-0042 · Ana Ruiz', but the operator's later pick in bttr_erp run 131 (R2) and bttr_erp's guide give 'Dune · C-0042 · Ana Ruiz'; the plan follows the ruling.

## How it went

| Step | Attempt | Result |
|------|---------|--------|
| dialogue_analyst | 1 | passed |
| dialogue_planner | 1 | passed |
| dialogue_architect | 1 | passed |
| dialogue_check | 1 | passed |
| dialogue_analyst | 2 | passed |
| dialogue_planner | 2 | passed |
| dialogue_architect | 2 | passed |
| dialogue_check | 2 | passed |
| baseline | 1 | passed |
| write_tests | 1 | passed |
| red | 1 | passed |
| build | 1 | question |
| build | 2 | passed |
| test | 1 | passed |
| architecture_review | 1 | passed |
| document | 1 | passed |
| converge | 1 | passed |
| retro | 1 | passed |
| finish | 1 | passed |

**Outcome: accepted.** the tests pass and the review found the result matches the request, the plan and the ideals

## The review: accept

- Every step of the approved plan was built: the declaration's three labels and its new comment, verbatim; migration 0005 and last-generated.yaml exactly as the orchestrator measured (Q290), with no applied migration touched; the README note stating the rule with no examples; the parametrised label tests with str() key matching; the CHANGELOG entry; and the backlog entry moved to backlog-done.md naming L2.
- All 20 new test cases failed before the build and all 44 tests pass after it, including the committed-migrations, pages and fixture guards.
- The one thing beyond the plan is a new 'Tidies' section in docs/backlog.md. Decide at merge whether to keep it.
- Test coverage gap: on a record page the test accepts the label in either the crumb or the title, so a crumb that still showed a key would pass as long as the title showed the label. The ask names crumbs explicitly, so consider a crumb-specific check in a later request.
- No test shows a select (a choice) listing copies by the new label. The plan's reason holds, since no table refers to a loan or a hold, but the copy select is untested here.

## Sprint review

For the operator at merge: what to take into the next request.

### Unbuilt

- none

### Requirement changes proposed

- docs/backlog.md gained a new section, 'Tidies (found by run 20261128-142825-run-l2-labels-on-loans-and)', with three entries: two test tidies and a warning that the comment's examples can drift. The plan's only backlog change was moving the closed entry ('No other step changes the backlog'). This adds backlog items the plan did not approve; keep or drop them at merge.

### Ideals reported broken

- none

### Implementation details

- Test 3 checks that the label is one element's whole text (regex `>\s*label\s*<`) instead of 'the page's text contains the expected label'. This follows the plan check's note about the crumb separator, and it is stricter than the plan.
- tests/test_labels.py defines its own helpers (`under`, `table_of`, `is_key`) and a parallel `IDS` list for test ids. The plan said no new helper goes into conftest.py, so they live in the test file.
- The CHANGELOG entry also names migration 0005 and the run's full id. The plan asked only for who-and-what and the three examples, which are there.
- docs/backlog-done.md gained a heading 'bttr_erp lacks (found by run 125 ...)' above the moved entry, plus a line naming this run (L2). The plan asked only that the entry be moved, naming L2.

### Architect's warnings

- The comment above `loan` in bttr_library/declaration.yaml quotes Springfield's titles, barcodes and names, and last-generated.yaml copies it; when springfield.yaml or a label changes, update the comment in the same run and rerun the designer, or the two drift apart (ideal: layers that absorb change).

### Architect's suggestions

- In tests/test_labels.py, give each case its id with pytest.param(..., id=...) and drop the IDS list, so adding a case is one edit, not two lists kept in step by position (ideal: code a newcomer can follow; parametrised tests).
- tests/test_labels.py's table_of and is_key repeat conftest.list_keys's rule for a list's table and a row's key; move them to tests/conftest.py and have list_keys use them, so the rule is written once (ideal: impeccably organized; priority: repeated code).

## What changed

Run L2 names loans, holds and copies by who and what instead of by key, in every list, get, crumb and page. A copy reads "The Hobbit · 0001" (book and barcode), a loan "The Hobbit · 0001 · Ann Smith" (copy and patron), and a hold "Pippi Longstocking · Ann Smith" (book and patron). A loan's label carries no dates; its From and To are shown beside it. The change is in bttr_library/declaration.yaml, a generated migration 0005 (its up and down files, with last-generated.yaml updated from the designer's measured output), the README's naming note, and a new tests/test_labels.py. The factory measured 44 tests passing after the build, and coverage at 100%. The migration's generated SQL has lines over the 120-character limit (the smell report lists eight), so they are generated output, not hand-written code. I added one CHANGELOG entry under run 125's note and left its "no label" text as history. The run 125 note in CHANGELOG.md is superseded, not edited. I did not change docs/backlog.md or docs/backlog-done.md: they are the architect's to close. The working tree does already carry a diff to both: backlog-done.md records the closed entry, and backlog.md gains a new "Tidies" section that the plan did not call for. The factory will undo those changes, so the architect should expect to redo the closure and decide whether the tidies belong there. Not in this run: the library's rules (loan limit, loan period, memberships), and search by a chained label.

## Smells

Measured by the factory and reported, never a reason a step went back: tidy them at merge or in a later tidy.

- build (attempt 2), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: bttr_library/migrations/0005-label-copy-and-2-more.down.sql:1 (283), bttr_library/migrations/0005-label-copy-and-2-more.down.sql:9 (343), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:1 (283), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:7 (453), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:10 (658), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:11 (234), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:13 (883), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:14 (342)

## What the factory measured

- The tests after the build, as the factory ran them (test, attempt 1): passed. The test command's last line: `44 passed, 2 warnings in 15.04s`
- Lines of tests this run added: 73; the codebase's budget for one run: 300, so within it.
- Lines of tests this run removed or rewrote: 0; test files deleted: none. A test cut removes lines: none were cut only if this is 0.
- Smells found: build (attempt 2), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: bttr_library/migrations/0005-label-copy-and-2-more.down.sql:1 (283), bttr_library/migrations/0005-label-copy-and-2-more.down.sql:9 (343), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:1 (283), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:7 (453), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:10 (658), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:11 (234), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:13 (883), bttr_library/migrations/0005-label-copy-and-2-more.up.sql:14 (342)
- Coverage: 100.0% before, 100.0% after (+0.0).

## Coverage

Coverage: 100.0% before, 100.0% after (+0.0).

## The tests before and after the build

### Before the build

```text
FFFFFFFFFFFFFFFFFFFF                                                     [100%]
=================================== FAILURES ===================================
___________ test_a_list_names_each_row_by_its_label[copy-under-book] ___________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc939897f0>, tenant=UUID('4b38248c-734c-42ac-b5cc-b8e...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('fa4d96aa-0c9e-4933-ae41-b91cc50b9bf6'))), skipped=()))
address = <function under.<locals>.<lambda> at 0x78fc93aebe20>
local = 'hobbit-1', label = 'The Hobbit · 0001'

    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert '0001' == 'The Hobbit · 0001'
E         
E         - The Hobbit · 0001
E         + 0001

tests/test_labels.py:45: AssertionError
___________ test_a_list_names_each_row_by_its_label[loan-under-copy] ___________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc932e0410>, tenant=UUID('ffa81b33-47bd-490f-bf0f-2f5...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('da781926-e577-422b-b6af-bd2bce85c0b9'))), skipped=()))
address = <function <lambda> at 0x78fc93aebec0>, local = 'ann-hobbit-1'
label = 'The Hobbit · 0001 · Ann Smith'

    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'e7af3b19-549...-864d65448a7d' == 'The Hobbit ·...1 · Ann Smith'
E         
E         - The Hobbit · 0001 · Ann Smith
E         + e7af3b19-5495-4b90-9f10-864d65448a7d

tests/test_labels.py:45: AssertionError
___________ test_a_list_names_each_row_by_its_label[loan-top-level] ____________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc92f92210>, tenant=UUID('080ef65b-5df7-4d95-9cf9-577...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('356a1155-d32d-4445-833d-efd08e84cb3f'))), skipped=()))
address = <function <lambda> at 0x78fc93aebf60>, local = 'bob-hobbit-2'
label = 'The Hobbit · 0002 · Bob Jones'

    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert '356a1155-d32...-efd08e84cb3f' == 'The Hobbit ·...2 · Bob Jones'
E         
E         - The Hobbit · 0002 · Bob Jones
E         + 356a1155-d32d-4445-833d-efd08e84cb3f

tests/test_labels.py:45: AssertionError
___________ test_a_list_names_each_row_by_its_label[hold-under-book] ___________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc939e9f30>, tenant=UUID('02406172-960d-4520-bd34-2a0...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('a605e767-3332-4508-bae3-797bc9f88217'))), skipped=()))
address = <function under.<locals>.<lambda> at 0x78fc9392c040>
local = 'ann-pippi', label = 'Pippi Longstocking · Ann Smith'

    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'Large print' == 'Pippi Longst...g · Ann Smith'
E         
E         - Pippi Longstocking · Ann Smith
E         + Large print

tests/test_labels.py:45: AssertionError
_____________ test_a_list_names_each_row_by_its_label[hold-queue] ______________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc92cae9e0>, tenant=UUID('e252b8e0-f210-4e10-9d0b-1d8...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('bc1e4022-2857-4465-9b19-7a5ea4f0fc15'))), skipped=()))
address = <function <lambda> at 0x78fc9392c0e0>, local = 'ann-pippi'
label = 'Pippi Longstocking · Ann Smith'

    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'Large print' == 'Pippi Longst...g · Ann Smith'
E         
E         - Pippi Longstocking · Ann Smith
E         + Large print

tests/test_labels.py:45: AssertionError
_________ test_a_get_names_the_row_by_the_same_label[copy-under-book] __________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc92088cb0>, tenant=UUID('dc02041f-4bc2-4067-9308-713...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('7cb45b68-d3e0-4240-a86b-7f921bc7d5ec'))), skipped=()))
address = <function under.<locals>.<lambda> at 0x78fc93aebe20>
local = 'hobbit-1', label = 'The Hobbit · 0001'

    
… 775 lines left out …
d0ff7472495f">Large print</a></td>
E               <td>Ann Smith</td>
E               <td>Large print</td>
E             </tr>
E           </tbody>
E         </table>
E         
E           </main>
E         </body>
E         </html>
E       assert None
E        +  where None = <function search at 0x78fc9748b4c0>('>\\s*Pippi\\ Longstocking\\ ·\\ Ann\\ Smith\\s*<', '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...\n      <td>Ann Smith</td>\n      <td>Large print</td>\n    </tr>\n  </tbody>\n</table>\n\n  </main>\n</body>\n</html>')
E        +    where <function search at 0x78fc9748b4c0> = re.search
E        +    and   '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...\n      <td>Ann Smith</td>\n      <td>Large print</td>\n    </tr>\n  </tbody>\n</table>\n\n  </main>\n</body>\n</html>' = <200 OK text/html body=b'\n<!doct...tml>'/2466>.text

tests/test_labels.py:73: AssertionError
________________ test_a_page_shows_the_label[hold-queue-record] ________________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc933b6780>, tenant=UUID('99bb9f77-d63b-4a81-88c6-f94...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('a088cb05-9d4d-489e-b2a6-b273e6b36bd2'))), skipped=()))
address = <function <lambda> at 0x78fc9392c0e0>, local = 'ann-pippi'
label = 'Pippi Longstocking · Ann Smith', page = 'record'

    @pytest.mark.parametrize("page", ["record", "list"])
    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_page_shows_the_label(librarian, address, local, label, page):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        if page == "record":
            path = f"{path}/{loaded.keys[local]}"
    
        answer = app.get(path, headers=HTML, status=200)
    
        assert answer.content_type == "text/html"
        # The label is one element's whole text (the row's link, a crumb or the title), so a crumb trail that happens to
        # join "The Hobbit" and "0001" with its own separator does not pass for the copy's label.
>       assert re.search(rf">\s*{re.escape(label)}\s*<", answer.text), answer.text
E       AssertionError: 
E         <!doctype html>
E         <html lang="en">
E         <head>
E           <meta charset="utf-8">
E           <meta name="viewport" content="width=device-width, initial-scale=1">
E           <title>Large print - bttr</title>
E           <link rel="stylesheet" href="/static/bttr.css">
E         </head>
E         <body>
E           <header>
E             <nav class="site">
E               <a href="/me">Home</a>
E               <a href="/ref?tenant=99bb9f77-d63b-4a81-88c6-f94aad492905">Reference data</a>
E               <form id="sign-out" method="post" action="/sign-out">
E           <input type="hidden" name="csrf_token" value="c69a8220f588425f8cd689a4976e211c">
E           <button type="submit">Sign out</button>
E         </form>
E             </nav>
E             <nav class="crumbs" aria-label="Where this is">
E               <ol>
E                 <li><a href="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905">Tenant 2ca9687e1b53</a></li>
E                 <li><a href="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905/hold">Hold</a></li>
E                 <li aria-current="page">Large print</li>
E               </ol>
E             </nav>
E           </header>
E           <main>
E             <h1>Large print</h1>
E             
E         <p class="actions"><a href="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905/hold/d46f8b58-971a-4de5-a2ba-2659ccba2b2c/@@form">Edit</a></p>
E         <dl class="record">
E           <dt>Book</dt>
E           <dd><a href="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905/book/c734a315-a50c-43b9-ae53-d319a02d40ba">Pippi Longstocking</a></dd>
E           <dt>Patron</dt>
E           <dd><a href="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905/patron/0a8def4c-7fdf-4f72-a32d-e4e4497b5a8f">Ann Smith</a></dd>
E           <dt>Note</dt>
E           <dd>Large print</dd>
E           <dt>Created by</dt>
E           <dd>0ecba4f6b6a1@example.org</dd>
E           <dt>Updated by</dt>
E           <dd>0ecba4f6b6a1@example.org</dd>
E         </dl>
E         <details class="remove">
E           <summary>Remove</summary>
E           <form id="remove" method="post" action="/tenant/99bb9f77-d63b-4a81-88c6-f94aad492905/hold/d46f8b58-971a-4de5-a2ba-2659ccba2b2c/@@remove">
E           <input type="hidden" name="csrf_token" value="c69a8220f588425f8cd689a4976e211c">
E           <button type="submit">Remove</button>
E         </form>
E         </details>
E         
E           </main>
E         </body>
E         </html>
E       assert None
E        +  where None = <function search at 0x78fc9748b4c0>('>\\s*Pippi\\ Longstocking\\ ·\\ Ann\\ Smith\\s*<', '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...588425f8cd689a4976e211c">\n  <button type="submit">Remove</button>\n</form>\n</details>\n\n  </main>\n</body>\n</html>')
E        +    where <function search at 0x78fc9748b4c0> = re.search
E        +    and   '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...588425f8cd689a4976e211c">\n  <button type="submit">Remove</button>\n</form>\n</details>\n\n  </main>\n</body>\n</html>' = <200 OK text/html body=b'\n<!doct...tml>'/1924>.text

tests/test_labels.py:73: AssertionError
_________________ test_a_page_shows_the_label[hold-queue-list] _________________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x78fc92f3def0>, tenant=UUID('c2bcb441-339a-493b-9c66-a07...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('817152eb-e3c4-4424-af30-76ae745deb46'))), skipped=()))
address = <function <lambda> at 0x78fc9392c0e0>, local = 'ann-pippi'
label = 'Pippi Longstocking · Ann Smith', page = 'list'

    @pytest.mark.parametrize("page", ["record", "list"])
    @pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
    def test_a_page_shows_the_label(librarian, address, local, label, page):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        if page == "record":
            path = f"{path}/{loaded.keys[local]}"
    
        answer = app.get(path, headers=HTML, status=200)
    
        assert answer.content_type == "text/html"
        # The label is one element's whole text (the row's link, a crumb or the title), so a crumb trail that happens to
        # join "The Hobbit" and "0001" with its own separator does not pass for the copy's label.
>       assert re.search(rf">\s*{re.escape(label)}\s*<", answer.text), answer.text
E       AssertionError: 
E         <!doctype html>
E         <html lang="en">
E         <head>
E           <meta charset="utf-8">
E           <meta name="viewport" content="width=device-width, initial-scale=1">
E           <title>Hold - bttr</title>
E           <link rel="stylesheet" href="/static/bttr.css">
E         </head>
E         <body>
E           <header>
E             <nav class="site">
E               <a href="/me">Home</a>
E               <a href="/ref?tenant=c2bcb441-339a-493b-9c66-a0771230c498">Reference data</a>
E               <form id="sign-out" method="post" action="/sign-out">
E           <input type="hidden" name="csrf_token" value="87811ca36d094c32a3ca94eff170867e">
E           <button type="submit">Sign out</button>
E         </form>
E             </nav>
E             <nav class="crumbs" aria-label="Where this is">
E               <ol>
E                 <li><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498">Tenant bf1f7259bfae</a></li>
E                 <li aria-current="page">Hold</li>
E               </ol>
E             </nav>
E           </header>
E           <main>
E             <h1>Hold</h1>
E             
E         <p class="actions"><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold/@@form">New</a></p>
E         <form id="filter" method="get" action="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold">
E           <label>Row label <input type="text" name="$row_label__~" value=""></label>
E           <label>Book <input type="text" name="$book__~" value=""></label>
E           <label>Patron <input type="text" name="$patron__~" value=""></label>
E           <label>Note <input type="text" name="note__~" value=""></label>
E           <button type="submit">Filter</button>
E         </form>
E         <p class="summary">rows 1 to 1 of 1</p>
E         <table>
E           <thead>
E             <tr>
E               <th scope="col"><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold?%24sort=%24row_label">Row label</a></th>
E               <th scope="col"><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold?%24sort=%24book">Book</a></th>
E               <th scope="col"><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold?%24sort=%24patron">Patron</a></th>
E               <th scope="col"><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold?%24sort=note">Note</a></th>
E             </tr>
E           </thead>
E           <tbody>
E             <tr>
E               <td><a href="/tenant/c2bcb441-339a-493b-9c66-a0771230c498/hold/c62b4896-bc90-47b1-b22b-83cc79ae143f">Large print</a></td>
E               <td>Pippi Longstocking</td>
E               <td>Ann Smith</td>
E               <td>Large print</td>
E             </tr>
E           </tbody>
E         </table>
E         
E           </main>
E         </body>
E         </html>
E       assert None
E        +  where None = <function search at 0x78fc9748b4c0>('>\\s*Pippi\\ Longstocking\\ ·\\ Ann\\ Smith\\s*<', '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...\n      <td>Ann Smith</td>\n      <td>Large print</td>\n    </tr>\n  </tbody>\n</table>\n\n  </main>\n</body>\n</html>')
E        +    where <function search at 0x78fc9748b4c0> = re.search
E        +    and   '\n<!doctype html>\n<html lang="en">\n<head>\n  <meta charset="utf-8">\n  <meta name="viewport" content="width=device-...\n      <td>Ann Smith</td>\n      <td>Large print</td>\n    </tr>\n  </tbody>\n</table>\n\n  </main>\n</body>\n</html>' = <200 OK text/html body=b'\n<!doct...tml>'/2204>.text

tests/test_labels.py:73: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/132/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/132/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[copy-under-book]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[loan-under-copy]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[loan-top-level]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[hold-under-book]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[hold-queue]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[copy-under-book]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[loan-under-copy]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[loan-top-level]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[hold-under-book]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[hold-queue]
FAILED tests/test_labels.py::test_a_page_shows_the_label[copy-under-book-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[copy-under-book-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[loan-under-copy-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[loan-under-copy-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[loan-top-level-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[loan-top-level-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[hold-under-book-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[hold-under-book-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[hold-queue-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[hold-queue-list] - A...
20 failed, 2 warnings in 5.68s
```

### After the build

```text
............................................                             [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/132/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/132/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.13.14-final-0 _______________

Coverage JSON written to file coverage.json
44 passed, 2 warnings in 15.04s
```

## Time and cost

| Step | Attempt | Model | Outcome | Minutes | Cost |
|------|---------|-------|---------|---------|------|
| dialogue_analyst | 1 | standard | passed | 0.6 | $0.33 |
| dialogue_planner | 1 | standard | passed | 2.3 | $1.05 |
| dialogue_architect | 1 | standard | passed | 1.3 | $0.54 |
| dialogue_check | 1 | standard | passed | 1.3 | $0.60 |
| dialogue_analyst | 2 | standard | passed | 0.2 | $0.20 |
| dialogue_planner | 2 | standard | passed | 1.0 | $0.40 |
| dialogue_architect | 2 | standard | passed | 0.4 | $0.30 |
| dialogue_check | 2 | standard | passed | 1.6 | $0.69 |
| baseline | 1 | - | passed | 0.2 | $0.00 |
| write_tests | 1 | standard | passed | 0.9 | $0.39 |
| red | 1 | - | passed | 0.1 | $0.00 |
| build | 1 | standard | question | 0.3 | $0.30 |
| build | 2 | standard | passed | 0.7 | $0.42 |
| test | 1 | - | passed | 0.3 | $0.00 |
| architecture_review | 1 | standard | passed | 0.9 | $0.45 |
| document | 1 | light | passed | 0.2 | $0.01 |
| converge | 1 | standard | passed | 0.6 | $0.39 |
| retro | 1 | light | passed | 1.2 | $0.02 |
| finish | 1 | - | passed | 0.0 | $0.00 |

Total: 14.1 minutes of steps, $6.08.
Waiting for the operator, and between steps: 5.8 minutes.
The dialogue's speakers: $4.11 in all, the sum of their rows above.

## Commits on the run's branch

- `fcd232f Plan: Run L2: labels on loans and holds`
- `a8a946c Tests: tests/test_labels.py checks that a copy reads 'The Hobbit ·…`
- `2f7b137 Build: Wrote bttr_erp's designer output for the new declaration…`
- `eb9775c Backlog: A small, well-placed change: the labels sit in the…`
- `37b6c84 Docs: Run L2 names loans, holds and copies by who and what instead of…`
- `716afdd Retro: The sprint converged: every planned step was built, 44 tests…`
