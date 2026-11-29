---
kind: retro
run: "20261129-181818-run-l5-the-public-catalogue-a"
date: 2026-11-29
outcome: "Converged. 110 tests passed. No step after the dialogue failed or retried. The review's tidy items went to docs/backlog.md, not into the code."
cost: "$8.74"
minutes: 18.4
---

# Retro: Run L5, the public catalogue

Run record: [[20261129-181818-run-l5-the-public-catalogue-a]]

## What worked

- Every step after the dialogue passed on its first attempt: baseline, write_tests, red, build, test, architecture_review, document, converge. The test step reported `110 passed, 2 warnings in 49.32s`. Coverage went from 90.5% to 90.9%.
- The run added 214 lines of tests against a budget of 300, and removed or rewrote none.
- Converge found every test case in plan item 8 present, including the 200 check before each 404 on the cover.
- The 0006 migration matches the designer output that round 1 measured, according to converge.

## What did not

- The planning dialogue cost $6.16 of the $8.74 total (70%) and 11.6 of the 18.4 step-minutes (63%), over three rounds.
- The build smell check flagged 18 lines in the generated 0006 up and down SQL files as longer than 120 characters: 9 in each. The builder did not write those lines. The record does not say whether they were cleared, and the build passed with them.
- The review and converge found duplicated test helpers. The PNG and upload code is copied between `test_fields.py` and `test_public.py`. A fifth save-then-find-key copy and a third copy of book addresses also exist. These went to `docs/backlog.md`, not into this run.
- Converge also found a break of the ideal "prefer plain statements": `test_the_tables_page_links_to_books_and_no_other_table` finds each linked table through a chain of three splits inside a set comprehension. Write_tests and build did not catch it, though the ideal was in their brief.
- Converge added things the plan did not hold: the comment above `published` ran to two lines where the plan said one, and a README sentence came from a plan-check note that never reached the plan.
- Round 2's architect blocking point was read against a draft that was not labelled. The round 3 planner note says that labelling would have spared a re-check. Round 3 cost $1.75 and 3.0 minutes.
- Stated total minutes are 18.4, but the step rows sum to 18.7. The record gives no reason for the 0.3 difference.

## The refinement

- The planning dialogue asked 2 questions, and both were measurements. Both were in round 1. The record lists no questions for rounds 2 and 3.
- Measurement 1 (the designer's exact output for a new `published` column, and whether it touches other views) could have been measured before the run. No ruling settles the generated text. The rulings say migrations may be regenerated, not what the designer emits. The builder cannot run the designer, so the only source was a measurement, and the request should have listed that as a dependency.
- Measurement 2 (what the `bttr_settings` fixture yields, and whether an override reaches the TestApp) could have been measured before the run. The request's dependency list named `docs/guide/public-pages.md`, `docs/guide/declaring-a-table.md` and `docs/web-pages.md`, but not the testing guide.
- The dependency list was not complete. The plan had to add the testing guide for `bttr_settings`, `migrations.md` to learn whether the designer compares `last-generated.yaml` by text or by content, and the Q324 transcript in `docs/runs`. That transcript was cited only by number, and the builder copied the migration text from it. `public-pages.md` also does not say whether a row's link is relative or absolute, so the tests match on how the address ends.
- No two rulings disagreed. The published-default ruling of 2026-11-29 and the fixture that publishes both books are consistent.

## Opportunities

- Give the build step permission to run `uv run python -m bttr_erp.design`. Then the migration text is produced and checked, not copied from a transcript. This removes the copy step and the round-1 measurement.
- Exempt designer-generated migration files from `lines_within_length`, or have the check skip them. The 18 flagged lines are output the builder cannot reshape.
- Have the planner write every accepted plan-check note into the plan before converge, so the plan states what was built.
- Have write_tests check `tests/conftest.py` for an existing helper before writing its own. That would have stopped the copied PNG and upload code.
- List the testing guide and `migrations.md` in a request's dependencies whenever the change adds a test fixture or a migration.

## Threats

- The 0006 migration was copied by hand from a transcript. If the designer compares `last-generated.yaml` by text, a later regeneration of the declaration could rewrite it. Before the first deploy that is cheap. After it, it is not.
- The README's claim that `/public/<t>` answers 404 without the `bttr.public` line has no test. It rests on bttr_erp's documentation.
- The duplicated helpers and the chained split are debt that grows. Run L6 adds authors and availability to `BOOK_COLUMNS` and to the README list, which is kept by hand in two places.
- The two pytest warnings are not explained in the record.
- The plan and the built README diverge in places, so the plan is no longer the full record of what was built.
