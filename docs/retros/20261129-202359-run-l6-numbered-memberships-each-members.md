---
kind: retro
run: "20261129-202359-run-l6-numbered-memberships-each-members"
date: 2026-11-29
outcome: converged; 135 tests pass; merge pending (byte-for-byte migration compare, demo database recreation)
cost: "$11.80"
minutes: 22.8
---

# Retro: Run L6, numbered memberships

[[20261129-202359-run-l6-numbered-memberships-each-members]]

Figures are the factory's totals. The step rows add to 22.6 minutes and $11.79; the difference is probably rounding of the rows, so the totals are used here. Waiting and between-step time was 20.4 minutes, outside the 22.8.

## What worked

- Tests went red before the build and passed after it: `red` passed, and `test` (attempt 1) reported `135 passed, 2 warnings`. Coverage held at 90.9%.
- The test budget held: 188 lines added against a budget of 300, and no test files were deleted.
- The build was cheap: $1.01 for 1.7 minutes. The migrations came from bttr_erp's designer, not hand-written SQL.
- Architecture review and converge tidied the tests (a shared `memberships` helper, an `ann_2026` helper, a parametrised test 5) and put the design risks in the backlog rather than in the code.

## What did not

- The planning dialogue ran three attempts: $3.71, $2.41 and $2.12, $8.25 in all, or 70% of the run's cost. Each failed check blocked on a defect in the plan, not in the work. Attempt 1 cited "measurement 1" and "measurement 2" without saying what they measure. Attempt 2 needed refusal texts the docs do not give. Attempt 3 asked the plan to predict which tests pass before the build, which the planner prompt forbids.
- The build plan would have removed files it had just written: it says to delete 25 files and then write 21, but the factory deletes after the step. Only the 4 that no longer exist could be listed.
- The document step could not do what the plan asked. The plan says to update README.md, but the documenter's writable paths are docs/ and CHANGELOG.md. The README change was already in the worktree and was left alone.
- Designer output tripped the line-length smell: five added lines over 120 in `bttr_library/migrations/`, the longest 1408 characters (`0002-membership.up.sql:25`). The builder cannot wrap generated SQL.
- Converge checked only the first line of each migration against Q334. Only `0002-membership.up.sql` was compared in full, so the byte-for-byte check is left to merge.
- The test run reported 2 warnings, and the record does not say what they are.

## The refinement

The planning dialogue asked 8 questions, all of them measurements. The record lists all 8 under round 1. The four check measurements of refusal texts (form and fixture, before and after the build) match attempt 2's complaint, and are counted as those four.

Could have been settled before the run:

- **The designer's output for a numbered membership** (analyst). The request already names the change, so the orchestrator could have run the designer on it and recorded the files and the trigger before the run.
- **Whether the designer accepts `series` on a period fact** (planner). The naming-series doc shows only an entity, so this should have been measured first. The planner's YAML rests on it.
- **The refusal texts and exception classes** for a form number and a fixture number, before and after the build. The docs give neither, so the request's dependency list should have carried them. Four check measurements went on them.
- **The server-managed key in the form's JSON GET** (check). Measurable before the run.
- **The ruling's limit.** The architect reads the 2026-11-28 ruling as allowing regeneration only until the first real deploy. The request quotes only "regenerated from scratch". The limit was already in the record and was not carried into the request.
- **The numbering shape** (no year, gaps allowed) is, by the request's own account, the orchestrator's reading of the tutorial, not an operator pick. The operator approved without comment. This is a question the operator could have been asked before the run.

Was the dependency list complete? No. The plan had to add: the designer command and how a builder runs it (the builder cannot, so each declaration change cost a measurement); bttr_erp's test plugin (`signed_in`, `bttr_load_fixture`, JSON conventions); a public path for `Refusal`, since none is named and the tests import `bttr_erp.repo.refusal`; and the fact that the `.factory-built-on/` and `.factory-main/` copies are invisible to search, so the guide's section had to be found by reading whole files.

## Opportunities

1. **Refinement:** run bttr_erp's designer on the numbered row, and record its refusal texts and the server-managed key, before the request is sent. Add them to the dependency list. This would have saved the four refusal measurements and most of the round trips. Where: the orchestrator's refinement step and request template.
2. **Plan check:** require each "measurement" in a plan to name what it covers, and align the check with the planner prompt so the check does not ask for pass/fail predictions the planner is forbidden to make. Where: the `dialogue_check` and `dialogue_planner` prompts.
3. **Build order:** either delete listed files before the build writes, or state in the planner prompt that a delete and a write of the same name are one change. Where: the factory's step order, or the planner prompt.
4. **Document scope:** add README.md to the documenter's writable paths, since the plan asks for it. Where: the `document` step's path setting.
5. **Smell check:** exempt designer-generated migrations from `lines_within_length`, or let the plan list generated files. Where: the build step's smell check.
6. **Converge:** run the designer and diff the migrations against its output before handing over, as the plan asked, rather than leaving it to merge. Where: the converge prompt.
7. **Analyst search:** point analysts at direct reads for `.factory-built-on/` and `.factory-main/`, or make those copies visible to search. Where: the analyst's tool setup.

## Threats

- **Regeneration ceiling.** The designer refuses a series added to an existing table. Numbering another table, or changing membership's series, means regenerating the migrations, which the 2026-11-28 ruling allows only until the first real deploy. Ask bttr_erp for a change path before then (architecture review).
- **Unverified migrations.** Only the membership migration was compared to Q334 in full. The other 20 were checked by first line only. Recreating the demo database follows the byte-for-byte compare at merge.
- **Not covered by tests:** gaps in the numbers, and the exact words of a refused edit. Both are in the backlog.
- **A dropped README note.** Following the plan, "Bringing an existing demo database up to date" lost its bullet saying guest pages answer 404 until `bttr.public` is set. If the note is still true, it is lost. Check it before merge.
- **A private import.** The number tests import `Refusal` from `bttr_erp.repo.refusal`. A change in bttr_erp breaks them until bttr_erp exports the name.
- **The numbering shape** is recorded as the orchestrator's reading, not as the operator's choice. That should be settled before the first real deploy.
