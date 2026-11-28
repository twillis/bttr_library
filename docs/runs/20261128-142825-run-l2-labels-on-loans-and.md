# Run 132

*A change run, started 2026-11-28 14:28 UTC.*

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
