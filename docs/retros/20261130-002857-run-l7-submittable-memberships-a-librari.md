---
kind: retro
run: "20261130-002857-run-l7-submittable-memberships-a-librari"
date: 2026-11-29
outcome: "Built, tests passing (162 passed; coverage 90.9% to 91.2%). The operator approved without comment. Open at merge: whether bttr_library/migrations/README.md stays."
cost: "$10.10"
minutes: "22.9"
---

# Retro: Run L7, submittable memberships

Run record: [[20261130-002857-run-l7-submittable-memberships-a-librari]]

## What worked

- The build did what the plan asked. The tests after the build passed (`162 passed, 2 warnings`), and converge found every builder item in the diff: the `submittable` key, the `rules.py` count, both fixture memberships loaded submitted, and the README section.
- Measuring before writing paid off. Eight measurements gave the plan the refusal words and page text it needed, and write_tests used them. Only the planner's reading of every test touching `ann-2026` found that loading a fixture as submitted locks it, so that breakage was caught in planning rather than in the build.
- Cost was modest: $10.10 over 17 steps, and every step passed. Only the dialogue ran a second round.
- No test file was deleted. 26 lines of tests were removed or rewritten.

## What did not

- The dialogue ran twice. Attempt 2 of the four speakers cost $2.38 and 3.2 minutes, out of $5.93 for the eight speaker rows. The facts that forced the second round could have been measured before the dialogue began.
- The test budget was exceeded: 327 lines added against a budget of 300. The factory flagged it only after the build.
- Three migration lines break the 120-character limit: `0002-membership.up.sql` lines 19 (171 characters), 25 (152) and 29 (1461). The build did not catch them before converge.
- The plan contradicted itself, and only build and converge caught it. Its byte-for-byte instruction for `last-generated.yaml` conflicted with the reworded declaration comment. Its delete rule would have removed the hand-written `bttr_library/migrations/README.md`. Converge kept the file and the reworded copy, both against the plan's literal wording.
- Converge departed from the plan in three smaller places: the architect's new backlog entry was not written, the cancel-blocked-by-loans backlog line was reworded rather than added under an L7 heading, and the JSON DELETE case checks no `fields`.
- The totals do not quite add up. The step rows sum to 23.1 minutes, not the 22.9 stated. The eight speaker rows sum to $5.93, not $5.94. The $10.10 total does reconcile with all rows.
- Waiting for the operator and between steps took 14.1 minutes, against 22.9 minutes of steps.

## The refinement

- **Questions asked:** the record shows eight Round 1 requests, and all eight were measurements: four from `dialogue_planner`, one from `dialogue_architect` and three from `dialogue_check`. The reviewers' references run from Q342 to Q349, which matches these eight. No question asked for a decision.
- **Could have been settled before the run:**
  - *A fact that could have been measured first.* All eight measured running behaviour that the docs do not give. `json-saves.md` section 7 lists only 403, 404 and 422. The refusal words for an overlapping submit, for an edit or remove of a submitted row, and the amend answer's body were all unknown until measured. The page's Status text and button words were also unknown.
  - *A ruling gap.* `docs/backlog.md:43` presumes "the draft-and-submitted run that makes a valid membership depend on paid". No ruling says whether a membership's `paid` flag counts, and the two records leave it ambiguous whether this run is that run.
  - *A missing dependency.* The request cites `requirements/acceptance-targets.md` for "rules 2 and 4", but that file is not among the copied docs, so the analyst and the checker both had to infer which rules were meant.
  - No two rulings disagreed.
- **Was the dependency list complete?** No. The list named `declaring-a-table.md` section 8, `rules.md`, `fixtures.md` and `web-pages.md`. It left out `json-saves.md`, which the architect needed, and `acceptance-targets.md`, which it cited. It also did not flag that loading fixtures as submitted would break earlier runs' tests. The plan had to add the reading of `json-saves.md`, the rewrites of the tests that edit `ann-2026`, and the `paid` question was left open.

## Opportunities

- **Refinement, before the dialogue:** measure on a scratch system the refusal and status texts for an overlapping submit, for an edit or remove of a submitted row, and the amend answer's body, and record them with the request. Where: the operator and orchestrator's refinement record.
- **Refinement:** rule on whether a membership's `paid` flag counts, and either copy `acceptance-targets.md` or quote its rules 2 and 4 in the request. Where: `requirements/rulings.md` and the request's dependency list.
- **Context set:** give `dialogue_analyst`, `dialogue_architect` and `dialogue_check` `json-saves.md` and `acceptance-targets.md` among the bttr_erp docs they read. Where: the bttr_erp doc copy step in the factory's context setup.
- **Search:** the content search returns nothing under the hidden `.factory-built-on/` folder, so the analyst, the build and the architect each read whole files by hand. Where: the search tool's settings for hidden folders.
- **Planner:** quote measured strings whole in the plan, and make the generated-file instruction follow the final declaration, or re-measure after any comment change. Where: the `dialogue_planner` prompt.
- **Planner:** exempt hand-written files in folders the design tool writes into from the delete rule. Where: the planner's delete-instruction template.
- **write_tests:** check the 300-line test budget before finishing, and reuse shared helpers (`fixture_membership`, `read`, a named refusal prefix, `add_row` reading `state.key`) rather than writing copies. Where: the `write_tests` persona.
- **Build:** check the 120-character line limit before handing off. Where: the build's self-check. The 1461-character line is the worst case.

## Threats

- Loading demo memberships as submitted locks them. Any later run that edits Springfield's memberships will hit the same breakage, and this run already rewrote 26 lines of tests because of it.
- The refusal tests depend on bttr_erp's database wording (`"public.membership: "`). If bttr_erp rewords it, the tests break in three places until the architect's single helper is in place.
- Migrations may still be regenerated until the first deploy, so `last-generated.yaml` and the migrations README can drift again. The merge decision on the README is still open.
- Cancelling a membership that covers open loans is not blocked and not tested. That was out of scope by design and sits on the backlog, but it is a live gap.
- The `paid` question is unresolved. A later run may assume an answer that nobody has ruled on.
- The 1461-character migration line and the duplicated test helpers work against the ideal that a newcomer can read the code top to bottom. The review raised the helpers as suggestions, not blockers. No rule outranked another in this run.
