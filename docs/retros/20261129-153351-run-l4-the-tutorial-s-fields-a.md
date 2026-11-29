---
kind: retro
run: "20261129-153351-run-l4-the-tutorial-s-fields-a"
date: 2026-11-29
outcome: converged; every step passed; the full suite passes (83 tests, 17 of them new); the build needed three attempts
cost: $10.10
minutes: 21.0
---

# Retro: Run L4, the tutorial's fields

[[20261129-153351-run-l4-the-tutorial-s-fields-a]]

## What worked

- The change converged and all 83 tests pass. The 17 new cases failed before the build and pass after it, and the run added 170 test lines against a budget of 300 without deleting a test (converge reasons; test attempt 3).
- The plan measured before it wrote. The designer's output for the library's declaration was measured in full during planning, and the single 0005 migration matched that output byte for byte at build (converge reasons; planner measurement).
- The operator's one question was answered in one word, `a`, and the run went on without a wait on him beyond that answer (architect question, operator answer).

## What did not

- Waiting and between-step time was 34.9 minutes, against 21.0 minutes of steps. Most of the sprint's 55.9 minutes was not work.
- The dialogue ran three attempts and cost $6.76 (its speakers' rows sum to $6.76; the record gives $6.77, a one-cent rounding gap). Attempts 2 and 3 cost $4.19 of that. The record does not say what sent them back.
- Build ran three times. Attempt 2 stopped with a question because the builder could not produce the designer's files; attempts 2 and 3 cost $0.75 together. The fetch of those files took one extra measurement round.
- Test attempts 1 and 2 returned `check` (1.0 minute between them). The record does not say what they checked.
- The factory's lines_within_length smell flagged 25 lines in the generated 0005 migration files, at 124 to 1,316 characters against a limit of 120. The builder cannot wrap them without breaking the byte match. The plan had the full text of these lines at the designer measurement and did not weigh them.
- The plan's architect backlog entry named `webtest.forms.Text`, but the build changed the test to check tag and type. The entry was rewritten at architecture_review (architecture_review, details).

## The refinement

- The planning dialogue asked 9 questions over its three attempts: 8 were measurements and 1 was a question to the operator. Round 1 had 8 items (analyst 1, planner 2, architect 1 question and 2 measurements, check 2). Round 2 had 1 (check).
- Settleable before the run:
  - The paid control. The operator's question was whether a yes/no shows as a checkbox or a text box in bttr_erp. The ruling ("a membership's paid yes/no") names no control, and the control is a fact that could have been measured before the request was written. The operator chose `a`, the text box.
  - How bttr_erp declares, shows, saves and loads a BOOLEAN column. The request's depends-on list names only sections 5 and 6 of declaring-a-table.md, and the planner, architect and check all found that bttr_erp's docs have no boolean section. Those facts had to be measured.
  - The designer's output for the library's declaration, which the build later needed again. It could have been measured before the run.
- No two rulings disagreed.
- The depends-on list was not complete. The plan had to add: the boolean facts above; the Markdown packages `markdown-it-py` and `nh3`, which section 5 presumes and which entered `uv.lock` outside the plan's file list; and requirements/acceptance-targets.md, which is not among the copied docs, so the field kinds were taken from what Frappe's tutorial is known to have.

## Opportunities

- Add a boolean section to bttr_erp's developer docs: the declaration, the form control, what an unticked box saves, the JSON type and fixture behaviour. Written once, it removes the boolean measurements from the dialogue. Where: bttr_erp's docs.
- Make the designer its own step, run after the declaration is edited and before the build, so the builder receives the migration files instead of asking for them (build attempt 2). Where: the factory's step order for a change that declares tables.
- Exclude generated migration files from lines_within_length, so a designer's one-line SQL does not surface as a build smell. Where: the factory's smell check.
- Change the planner's search instructions: a Grep over a `.factory-built-on/` or `.factory-main/` directory returns nothing, so the planner must Grep each file by its path. Where: the planner's prompt. This nearly hid the one line on booleans in web-pages.md.
- Write architect backlog entries after the build, from the diff, so they cannot name a class the test no longer uses. Where: the order of architecture_review and the backlog step.

## Threats

- The paid yes/no is a text box, and Frappe's tutorial has a checkbox. This is the operator's decision (`a`), made knowingly. The checkbox backlog entry belongs in bttr_erp, which this run may not write, so it reaches the operator only as a note.
- When the checkbox arrives, three places must change together: the `paid` control case in tests/test_fields.py, the Paid bullet in README.md, and the declaration's comment on `paid`, which says rules.py does not read it (architecture_review, warnings).
- The 1,316-character migration lines were visible at the plan step, and the ideal that a newcomer can read the code top to bottom was not weighed there. No constitution MUST was broken, but the ideal was missed at planning and only surfaced as a smell at build.
- `markdown-it-py` and `nh3` are new dependencies of bttr_erp, added outside the plan's file list. Markdown support now rests on them.
- The text box departs from the prior art the ideals name (Frappe's checkbox). It is the operator's choice, and it stays a gap until the checkbox run.

## Friction

- The record does not say what test attempts 1 and 2 checked.
- The dialogue total ($6.77) is one cent above the sum of its rows ($6.76); the overall total ($10.10) is one cent above the rows' sum ($10.09). Both are rounding.
