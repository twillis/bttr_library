---
kind: retro
run: "20261128-204458-run-l3-the-library-s-rules-springfield-s"
date: 2026-11-28
outcome: "converged: 66 tests pass; awaiting the operator's merge check"
cost: "$17.36"
minutes: 35.8
---

# Retro: Run L3, the library's rules

Run record: [[20261128-204458-run-l3-the-library-s-rules-springfield-s]]

## What worked

- The run converged. The tests after the build passed on attempt 3 (`66 passed, 2 warnings`). The build added 221 test lines against a budget of 300, and no test file was deleted.
- The measurement round-trip worked. Eight measurements and one operator question went out in round 1 and were answered. The operator chose "a": the due date kept apart from the range, with only loans that have no To counting toward the limit. The build followed that choice.
- Every dialogue step passed. The round-4 blocking point was resolved and the plan passed its check in round 5.
- The build's one question (attempt 1) was answered, and build attempt 2 passed.

## What did not

- Planning cost $12.04 of the $17.36 (about 69%) across five dialogue rounds. The round-4 rewrite of the migrations section was needed because the dialogue_check note says the plan was written against the 20:59 ruling, not the 21:09 one.
- Four agents asked the same list-operator question in round 1 (analyst, planner, architect, check). Three asked for the Python type of `valid` (planner, architect, check). Each was asked again in different words.
- Test shape was missed at its source. write_tests and mend_tests produced positional tuples with index references and `None` placeholders. Ideal 2 (a competent newcomer can read it) was checked only at converge ($0.79), which flagged it as broken.
- The plan's claim that the no-first-day refusal is "reached on an edit" was never measured. bttr refuses first, the test writer departed from the plan, and the planned "needs a first day" branch in `bttr_library/rules.py` is now unreachable.
- Test coverage fell from 100.0% to 90.5% (-9.5 points). The test step still passed; the factory recorded it as a `coverage_holds` smell, and its record does not say which file caused the fall.
- The build raised 17 `lines_within_length` smells. Most sit in designer-generated migration files that the builder cannot shorten.

## The refinement

Ten asks reached the planning dialogue: eight measurements and two questions (the round-1 operator question on the loan period, and the round-4 points question on the migrations).

Could have been settled before the run:
- **The loan period question.** The request says both "a new loan's end date comes from the loan period" and "a loan is a period fact on a copy". The two readings of where the due date lives were open until the operator answered "a". A ruling stating where the due date lives would have settled it before round 1.
- **Two rulings disagreed.** The 20:59 drop-and-recreate ruling and the 21:09 regenerate ruling conflicted, and the dialogue planned against the older one. Only the current ruling should have been in play at the start.
- **Measurable before the run.** bttr's Python type for a daterange and its open-range list operator were asked by four agents. One measurement taken beforehand would have answered all of them.
- **Measure after the freeze.** The designer's output was asked in round 1, before the declaration's names and comments settled, so it had to be asked again after the edit (dialogue_planner).

The request's dependency list was not complete. The plan had to add the list-operator and daterange measurements, the designer's output, the 21:09 migrations ruling, and facts the docs do not give: the name of bttr_erp's system `membership` table (never measured; the designer's exit 0 is the only evidence), the shape of `state.key`, whether a DATE comes back over JSON as an ISO string, and what `bttr_load_fixture` raises on a refusal (that test was left out).

## Opportunities

- **Measure before the run, and write the answers into the request:** bttr's daterange Python type and the open-range list operator. This is one measurement in place of four agents' duplicate asks. Where: the orchestrator's pre-run measurement list.
- **Have each dialogue round read the current rulings,** so a superseded ruling cannot anchor a plan. Where: the orchestrator's dialogue context.
- **Put the docs gaps into bttr_erp's `docs/guide/rules.md`:** the list operators (now only in `list_query.py`, which planners may not read), a worked example on a period fact's `valid`, the `state.key` shape, and the DATE form over JSON. Where: bttr_erp's rules guide, section 5 and the worked example.
- **Name the step shape in the write_tests prompt:** multi-step tests use named step types, not positional tuples. Where: the write_tests persona prompt. This moves ideal 2 to the step that broke it.
- **Make a coverage fall beyond 1 point a blocking check, not a smell.** Where: the test step's gate setting.

## Threats

- **The migrations.** The 21 regenerated files change text that `migrate` refuses on any database migrated before this run, so Springfield's database must be dropped and recreated. The README's earlier claim that 0006-remove-loan drops the loans was wrong and was corrected in round 4. The merge stays unverified until the operator's byte comparison and that recreation are done.
- **A silent default (constitution B6).** Part III applies to bttr_erp work, and B6 asks each plan to say whether every default fails loudly or silently. The plan did not answer that for the missing `bttr.rules` line in `app.ini`. The review found that without it the app lends with no limit and says nothing.
- **The review's reach.** architecture_review was denied access to bttr_erp, so its finding that bttr refuses an empty start on a create rests on a test comment. The dead "needs a first day" branch shipped as a result.
- **Coverage.** A 9.5-point fall passed the test gate, so the next run can lose coverage without stopping.
