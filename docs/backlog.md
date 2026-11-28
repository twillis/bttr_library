# Backlog

What the library needs later, and what bttr_erp lacks that the library found.

## bttr_erp lacks (found by run 125, the library on bttr, planned from bttr_erp's docs alone)

- **An edit's `version` is not documented.** A JSON edit (`PUT <row>/@@form`) is refused 400, `/version is required`,
  without the version its form was read at (`GET <row>/@@form`, `state.version`). No page of the guide says so; the
  library's genre test failed on it, and the orchestrator fixed that test at merge (the operator's pick).
- **A label through a reference** (Q261, Q276): a `label` naming a reference column shows the referred row's key, not
  its label; nothing names a row by a referred row's label. A range in a label shows its half-open text, not the words
  dates.md gives a range everywhere else. The docs do not say what `label` may name. So loans and holds have no label.
- **What names a row with no label** (Q276): the key's text (`$row_label` is the key for a period fact, null for an
  entity); a label with a null part leaves it out, and an empty label falls back to the key. The docs say neither.
- **The link declaration** (Q265): the docs show only `parent: [book, author]` (fixtures.md); a `columns` form is
  accepted too and generates the same SQL.
- **The range column's name** (Q260): the docs give the type (daterange) but never name the `valid` column the
  period-fact archetype supplies, which `$from.valid` and a fixture's `valid:` both need.
- **A designer rerun with no change** (Q263): the docs do not say it prints `nothing written: the declaration is as last
  generated`, exits 0 and leaves every file as it was.
- **An overlap refusal** (Q259): dates.md does not give its status and JSON kind (409, `conflict`).
- **A JSON create's status** at `@@form` (201) is not documented.
- **Fixtures and roles:** the docs do not say whether a member, not an admin, may load a fixture's reference rows.
- **A retired genre's name cannot be added again**: the retired row stays in the unique index, and bttr offers no way to
  bring it back (reference-data.md, "Undo, then add the same name").
- **Commands for a step to run** (a factory note, not bttr's): this run's build was mostly bttr's own commands
  (`new_app`, `design`); the builder has no shell, so the orchestrator ran them and reported the files.
