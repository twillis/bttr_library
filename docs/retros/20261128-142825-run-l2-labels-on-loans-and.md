---
kind: retro
run: "20261128-142825-run-l2-labels-on-loans-and"
date: 2026-11-28
outcome: converged; all planned steps built and 44 tests pass; the backlog 'Tidies' section and the stricter test 3 await merge decisions
cost: $6.07
minutes: 13.0
---

# Retro: Run L2, labels on loans and holds

Run: [[20261128-142825-run-l2-labels-on-loans-and]]

## What worked

- The red step held. All 20 new test cases failed before the build, and the tests passed on the first run after it (`44 passed, 2 warnings in 15.04s`).
- All four of the operator's send-back points reached the final diff: the designer output measured and written exactly (Q290), the examples kept in the declaration's comment alone, the guide cited by heading, and `str()` key matching in tests 1 and 2.
- The analyst found the conflict between the request's example ("Dune C-0042 · Ana Ruiz") and bttr_erp's ruling, settled it from the docs, and said so.
- Scope stayed small: 73 test lines added, none removed, within the 300-line budget; coverage held at 100.0%.
- The build's one stop was cheap: attempt 1 ended on a question ($0.30), and attempt 2 passed ($0.42).

## What did not

- The send-back cost a second dialogue round: $1.59 and 3.2 minutes, against $2.52 and 5.5 minutes for the first round.
- Waiting for the operator and gaps between steps took 5.8 minutes, more than the planner's first pass (2.3 minutes).
- Build attempt 2 passed with eight lines of migration 0005 over the codebase's 120-character limit (the longest 883 characters). The smell was reported and left in place.
- Converge found a 'Tidies' section in `docs/backlog.md` that the plan did not approve ("No other step changes the backlog"). The diff does not show which step added it.
- `tests/test_labels.py` repeats `conftest.list_keys`'s rule in `table_of` and `is_key`, and uses a parallel `IDS` list. The plan's "no new helper goes into conftest.py" kept the rule written twice.

## The refinement

- The planning dialogue asked nothing in either round: 0 questions, 0 of them measurements.
- A ruling already said it: the request's example "Dune C-0042 · Ana Ruiz" puts a space where bttr_erp's ruling of 2026-11-28 and its guide put " · " before a part that comes through a reference. The request should have been written from the ruling. The analyst and planner each had to resolve it, and the second round carried it again.
- A fact could have been measured first: the exact files bttr_erp's designer writes for the new declaration (migration 0005 and `last-generated.yaml`). The builder cannot run commands, so the measurement came later from the orchestrator (Q290).
- A fact could have been measured first: how a record page marks up its crumbs and its title. `web-pages.md` does not say, so test 3 could not name an element.
- The request's list of what the change depends on was incomplete. It named bttr_erp's run 131, the rulings, the guide and the declaration comment, but not the designer output or the crumb markup. The plan had to add the first, and write_tests had to work around the second.

## Opportunities

- **Dialogue analyst prompt:** when a request's literal example conflicts with a cited ruling, ask the operator rather than settling it silently. The settling was right; the question would have fixed the request.
- **Dialogue planner prompt:** when the change depends on generated output, put a `{"measure": ...}` in the first round. That is the step that would have avoided most of the second round.
- **Build prompt:** state the 120-character limit, including SQL, so migration lines are wrapped before the smell check runs.
- **Plan gates and write_tests prompt:** name the claim each gate proves. Test 3 should check the crumb element separately from the title. Ask for `pytest.param(..., id=...)` in place of the `IDS` list, and let a shared rule move to `conftest.py`.
- **Per-step commits:** record each step as its own commit, so any backlog change can be traced to the step that made it.

## Threats

- On record pages test 3 accepts the label in either the crumb or the title, so a crumb that still shows a key would pass. The gate proves less than the claim the ask names. Under Part III, B10 requires that every gate name the claim it proves; the gap was missed at the plan and write_tests steps.
- `bttr_library/declaration.yaml`'s comment quotes Springfield's titles, barcodes and names, and `last-generated.yaml` copies it. When the data or a label changes, the two drift unless the designer is rerun (architecture review warning). The operator chose to keep the examples in the comment; the cost of that choice is this drift risk.
- The three 'Tidies' entries in `docs/backlog.md` were not approved. Keep or drop them at merge.
- No test shows a select (a choice) listing copies by the new label. The copy select is untested.
- The 120-character lines in migration 0005 pass the build but make it harder for a newcomer to read top to bottom, which the ideals ask for.
