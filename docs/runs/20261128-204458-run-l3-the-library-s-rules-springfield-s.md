# Run 135: accepted

*A change run, started 2026-11-28 20:44 UTC, took 50m 22s, an estimated $17.38 of agent time.*

## The request

Run L3, the library's rules: Springfield's admins set a loan period and a loan limit, patrons hold memberships, and the library keeps the tutorial's lending rules on every save: a new loan's end date comes from the loan period, a patron's open loans stay within the limit, and a loan needs a membership of its patron that covers it.

The operator, 2026-11-28 (bttr_erp requirements/rulings.md, "Apps on bttr_erp"): "bttr should have an answer for this, and then the library app gets to write rules according to how bttr answers". bttr_erp has answered: settings, one row per tenant, changed by its admins (its run 133, docs/guide/settings.md), and an app's rules on save (its run 134, docs/guide/rules.md). This lifts this repo's 2026-11-27 ruling "Neither yet" (requirements/rulings.md, "No membership periods, loan period or limit on loans in the first declaration; they come in a later library run, once bttr has a place for such rules"). The rules are Frappe's tutorial rules 3, 4 and 7 (bttr_erp requirements/acceptance-targets.md, phase 1, read through bttr_erp's docs as this repo's planners always do), matching the tutorial's intent and not its faults: a membership covers its first and last day; the loan period sets a loan's end, not a membership's length; returned loans take no place under the limit. A loan here is a period fact on a copy (its `valid` range), not Frappe's issue and return transactions; plan the rules on that shape. Planned from bttr_erp's docs alone, as every run here is; what it still asks grades the docs.

The builder cannot run a command: where it needs bttr_erp's designer's output for the changed declaration, it asks for it as a measurement, and the orchestrator answers with the files (as run 132 did).

Not in this run, and nothing here should make them harder: a public catalogue for guests; holds counting against the limit unless the dialogue finds the tutorial's intent needs it; fines and renewals.

## The dialogue

### Notes added to this run

Rulings and facts added while the dialogue runs. A ruling here stands over the ask and over any earlier answer.

- 2026-11-28 20:59 UTC, from the operator: The operator, 2026-11-28, on the designer refusing a new required due_on: "Just drop and recreate the table, there's no existing data right now". So due_on is required, and the loan table is dropped and recreated in two designer runs. Measured by the orchestrator the same day on a scratch copy of main 052b9b4: (1) loan removed from the declaration -> the designer writes 0006-remove-loan (.up.sql: DROP VIEW summary_view__loan; DROP TABLE loan) and last-generated.yaml, exit 0; (2) loan declared again with {name: due_on, type: DATE} after patron_uid, plus library_settings and membership as in Q303 -> it writes 0007-create-library_settings-and-2-more, whose .up.sql creates library_settings, membership and loan (due_on DATE NOT NULL), exit 0. The builder asks for both steps' files as a measurement, as before.
- 2026-11-28 21:09 UTC, from the operator: The operator, 2026-11-28, superseding the drop-and-recreate note: "At this stage even generating migrations is on the table this software hasn't left my laptop", then his pick "A": regenerate the library's migrations from scratch. So the run deletes every .sql file and last-generated.yaml under bttr_library/migrations (README.md stays) and the designer writes one fresh set from the new declaration. Measured by the orchestrator the same day, scratch copy of main 052b9b4, declaration with loan's {name: due_on, type: DATE} (required) and library_settings and membership as in Q303: exit 0, writing 0001-author, 0001-genre, 0001-library_settings, 0001-patron, 0002-book, 0002-membership, 0003-book_author, 0003-copy, 0003-hold, 0004-loan (each .up.sql and .down.sql) and last-generated.yaml; 0004-loan.up.sql has 'due_on DATE NOT NULL'. No 0005 or later file. Names that existed before now hold different text (copy and hold carry their labels from the start), so a database migrated before this run is recreated, not migrated. The builder asks for the files as a measurement, as before; the deletions go in its reply's delete list.

### Round 1

The analyst:

- Asked (Q295): A loan is a range on a copy, and bttr reads an empty To as "still out". What should the loan period set? a) a new due date, kept apart from the range; the To stays empty until the copy comes back, and only loans with no To count toward the limit  b) the range's To itself, so a loan counts toward the limit only while today falls inside it, and an overdue loan stops counting  c) something else
  Answered by the operator: a
  Checked against the rulings: Read .factory-main/requirements/rulings.md (all entries: 'Neither yet', 2026-11-27, now lifted by the ask; 'Book + copies', a loan is a period on a copy and whether a copy is out is read from its loans), bttr_erp's dates ruling as quoted in docs/guide/dates.md ('Yes, empty to = open': 'a loan is out until its end is set'), and rules.md §1 (defaults fill only a column not given or given null). None of them says whether the loan period sets the range's end or a separate due date. The ask says 'end', while the dates ruling has the end mean 'returned'.
- Asked for a measurement (Q296): In bttr_erp's list syntax (bttr_erp/repo/list_query.py, OPERATORS), as a rule's gateway.count reads it: give the full list of operators. Is there one that matches a daterange column whose upper bound is open (for example, loan rows whose valid is '[2026-11-20,)' but not '[2026-11-01,2026-11-15)')? If there is, what is it called and what value does it take?
  The same as another agent's question: merged into Q298 and answered there, once.

The planner (aligned: no; how much dialogue this needs: Little: the rulings, the constitution and bttr_erp's rules and settings guides settle every choice, so no question goes to the asker; this round needs only two facts measured about the rules interface, which bttr_erp's docs leave out and which the code's date arithmetic and the open-loan count depend on.):

- Asked for a measurement (Q297): Measure the Python type of a loan's `valid` value inside the rules. Set-up: a `TableRules` for `public.loan` (a period fact under `copy`, with `patron_uid` referencing `patron`) is named by `bttr.rules`. Report `type()` and `repr()` of `new.values["valid"]` in `defaults`, and of `saved.row["valid"]` in `check`, for two creates of a loan: (i) a JSON save to /tenant/<t>/book/<b>/copy/<c>/loan/@@form with "valid": "[2026-11-01,)"; (ii) a page form create with From 2026-11-01 and To blank. For each, report whether `.lower` is a `datetime.date`, and how the missing end shows (`.upper`, `.upper_inf`, or something else). Then repeat (i) with "valid": "[2026-11-01,2026-11-15)" and report `.upper`.
  The same as another agent's question: merged into Q301 and answered there, once.
- Asked for a measurement (Q298): Measure the list syntax a rule's `gateway.count` takes. Report every entry of `OPERATORS` in bttr_erp/repo/list_query.py, each with its suffix, the value text it takes, and what it matches. Then, with three `public.loan` rows of one patron P whose `valid` values are "[2026-11-01,2026-11-15)", "[2026-11-20,)" and "[2026-12-01,)", give the query mapping that makes `gateway.count("loan", {...})` return 2 (P's loans whose `valid` has no end), and confirm it returns 2. Also report whether a loan row with `deleted_at` set (recorded in error) is counted.
  Answered by the orchestrator: Measured by the orchestrator, 2026-11-28, bttr_erp main a31778e (Python 3.13.5, psycopg 3.3.9, PostgreSQL 18.6), on a scratch database with a loan period fact under copy (as bttr_library declares it). OPERATORS in bttr_erp/repo/list_query.py, as its module docstring states them: `__!` not equals; `__>` more than; `__>>` at least; `__<` less than; `__<<` at most; `__~` contains, case-insensitive, on a text column (% and _ matched as themselves); `__@` contains: on an array column every value given, on a range column each value given, an element of the range's subtype or itself a range; `__null` is empty (bare, true, 1, yes or on) or not empty (false, 0, no or off); a bare key is equals. A repeated value is IN for equals, NOT IN for `__!`, any of them for `__~`, all of them for `__@`; the comparisons and `__null` take one; a blank value is dropped except for `__null`. There is no operator for "the range has no upper bound". With P's three loans valid "[2026-11-01,2026-11-15)", "[2026-11-20,)" and "[2026-12-01,)", `gateway.count("loan", {"patron_uid": "<P>", "valid__@": "infinity"})` returned 2 (an unbounded range contains the date 'infinity'; a bounded one does not). After one of the two open loans was removed (period fact: recorded in error, deleted_at set; one row had deleted_at set), the same count returned 1: a row recorded in error is not counted. Also measured: `{"patron_uid": "<P>", "valid__@": "2026-11-10"}` returned 1.

The architect:

- Asked for a measurement (Q299): On bttr_erp with a period-fact `loan` whose `valid` is a daterange: in a TableRules `defaults(new)` and `check(saved)`, what Python type `new.values["valid"]` and `saved.row["valid"]` hold for a loan created over JSON with `"valid": "[2026-11-20,)"` and for one created on its page with From 2026-11-20 and To blank, and which attribute or call gives the first day as a datetime.date and which tells that the range has no upper bound.
  The same as another agent's question: merged into Q301 and answered there, once.
- Asked for a measurement (Q300): On bttr_erp, which operator in the list syntax (bttr_erp/repo/list_query.py, OPERATORS) selects the rows whose daterange column `valid` has no upper bound, written as the query dict `gateway.count("loan", {...})` takes, so that the count of patron P's loans whose `valid` is open, other than loan L, can be read in one call; and if no operator does, say so.
  The same as another agent's question: merged into Q298 and answered there, once.
- Blocking: tests/test_pages.py `test_every_declared_table_has_a_case` fails once `library_settings` and `membership` are declared; the plan must say how each is covered: a membership case that adds a non-overlapping membership (for example for patron Cy, or Bob from 2027-11-01), and a `library_settings` case that edits the one fixture row or is listed beside genre as covered by test_rules.py, since a second settings row is refused 409.
- Blocking: bttr_library/fixtures/springfield.yaml: the planned memberships do not cover the loan that tests/test_pages.py `test_a_loan_entered_from_and_to_on_its_page_is_listed_with_both_days` makes for Ann from 2027-01-04, and a conftest helper adding a second membership for Ann or Bob overlapping the fixture's would be refused as an overlap; widen the fixture memberships to cover every date the existing tests lend on (for example Ann [2026-01-01,2028-01-01)), leave test_pages, test_overlap and test_labels unchanged, and drop the helper or keep it for patrons with no fixture membership only.
- Blocking: The draft relies on 'measurement 1' (how the first day of `valid` and an open upper bound are read in a rule) and 'measurement 2' (the count query for open loans) but does not state them, and bttr_erp's rules.md answers neither for a period fact; state them as this reply's `measure` items, and plan rules.py on the answers.
- A note for the planner: bttr_library/rules.py: read the driver's range attributes (lower bound, open upper) only inside two small named functions, `first_day(valid)` and `is_open(valid)`, so a psycopg or bttr_erp change to how a daterange is handed to a rule changes two lines, not three checks (coupling; ideal: well-defined layers).
- A note for the planner: bttr_library/rules.py: put the open-loans count in one named function, `open_loans_of(gateway, patron, other_than)`, so the list-syntax operator (documented only in bttr_erp's source) is written in one place.
- A note for the planner: tests/conftest.py: have `bttr_rules` read `bttr.rules` from app.ini.example, as `bttr_migrations` already reads `bttr.migrations`, so the rules' name is written once.
- A note for the planner: bttr_library/declaration.yaml: name the settings column `loan_period_days`, as settings.md's own example does, since the admin's form shows the column name and a bare `loan_period` does not say its unit (ideal: readable by a newcomer).
- A note for the planner: docs/backlog.md's open warning on the comment above `loan` applies here: this plan edits that comment, and last-generated.yaml copies it, so the designer measurement must be taken after the comment edit, in the same run.
- A note for the planner: docs/backlog.md's open warning on tests/test_migrations.py applies here: the orchestrator's answered migration files for membership, library_settings and loan's `due_on` are compared with the designer's output byte for byte at merge; name that in 'Left for the operator at merge'.
- A note for the planner: Backlog note to add: `due_on` is set on a create only, so an edit that moves a loan's start leaves its due date where it was (Frappe's tutorial sets it once at issue too); left for a later tidy.

The plan check:

- Asked for a measurement (Q301): In a LoanRules on loan (period-fact, parent copy, valid daterange): the Python type and repr of NewRow.values['valid'] and of SavedRow.row['valid'], and how its lower bound and its missing upper bound read, for a loan created (a) by JSON post_json of {"valid": "[2026-11-01,)"}, (b) by the page form with $from.valid 2026-11-01 and $to.valid blank, (c) by a fixture row valid "[2026-11-01,)", and (d) by JSON {"valid": "[2026-11-01,2026-11-15)"}.
  Answered by the orchestrator: Measured by the orchestrator, 2026-11-28, same versions, with an app rule on loan (period fact under copy, valid daterange) whose table declares defaulted = ("due_on",) so that `defaults` runs, recording what each hook received. In all four cases both NewRow.values['valid'] and SavedRow.row['valid'] are psycopg's `Range` (psycopg.types.range.Range): (a) JSON {"valid": "[2026-11-01,)"}: Range(datetime.date(2026, 11, 1), None, '[)'); lower is datetime.date(2026, 11, 1), upper is None, upper_inf is True. (b) the page form with $from.valid 2026-11-01 and $to.valid blank (answered 303): the same Range, upper None, upper_inf True. (c) a fixture row valid "[2026-11-01,)": the same Range, upper None, upper_inf True. (d) JSON {"valid": "[2026-11-01,2026-11-15)"}: Range(datetime.date(2026, 11, 1), datetime.date(2026, 11, 15), '[)'); upper is datetime.date(2026, 11, 15) (the day after the last day, half-open), upper_inf False. NewRow.values['valid'] and SavedRow.row['valid'] had the same repr in every case. Note: `defaults` is called only when the table's rules declare a non-empty `defaulted`; with none, only `check` ran.
- Asked for a measurement (Q302): The list-syntax query, through a rule's saved.gateway.count('loan', {...}), that counts a patron's loans whose valid range has no upper bound (open), excluding one loan_uid with 'loan_uid__!': for a patron with one loan valid '[2026-11-01,2026-11-15)' and one loan valid '[2026-11-20,)': the query dict sent and the count it returns (expected 1).
  The same as another agent's question: merged into Q298 and answered there, once.
- Asked for a measurement (Q303): The designer's output (bttr_erp.design on bttr_library/declaration.yaml into bttr_library/migrations) after adding library_settings (entity, one_per_tenant, loan_period and loan_limit INTEGER with defaults '14' and '5' and the two checks), membership (period-fact, parent patron, label [patron_uid, valid]) and loan's column {name: due_on, type: DATE}: the files it writes and last-generated.yaml.
  Answered by the orchestrator: Measured by the orchestrator, 2026-11-28, on a scratch copy of bttr_library main 052b9b4 with its environment (bttr_erp main a31778e), running python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations after editing the declaration as the question says. What I used: loan gains '- {name: due_on, type: DATE}' after patron_uid; appended at the end: library_settings (archetype entity, one_per_tenant: true, columns {name: loan_period, type: INTEGER, default: "14"} and {name: loan_limit, type: INTEGER, default: "5"}, checks {loan_period_positive: "loan_period > 0", loan_limit_positive: "loan_limit > 0"}) and membership (archetype period-fact, parent patron, label [patron_uid, valid]). FIRST RESULT: with due_on required, the designer refused, exit 1, writing nothing: 'bttr_library/declaration.yaml: table loan, column due_on: is new and required with no default, and the table may already hold rows; give it a default, or make it optional'. SECOND: with due_on declared '{name: due_on, type: DATE, optional: true}', it printed 'wrote 0006-create-library_settings-and-2-more.down.sql', 'wrote 0006-create-library_settings-and-2-more.up.sql', 'wrote last-generated.yaml', exit 0; no existing file changed (diff -rq lists only those three). Each file follows, between BEGIN and END lines that are not part of it. EVERY LINE BETWEEN THEM IS INDENTED BY TWO SPACES THAT ARE NOT PART OF THE FILE (so the answer keeps the YAML's '#' lines); remove two leading spaces from each line to get the file. Each file ends with a newline.
  ----- BEGIN bttr_library/migrations/0006-create-library_settings-and-2-more.up.sql -----
  -- 0006-create-library_settings-and-2-more: a change to the declaration, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never rewrites a file it has written.
  DROP VIEW summary_view__loan;
  -- library_settings: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE library_settings (
      library_settings_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      loan_period INTEGER NOT NULL DEFAULT 14,
      loan_limit INTEGER NOT NULL DEFAULT 5,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT library_settings_uid_tenant_unique UNIQUE (library_settings_uid, tenant_uid),
      CONSTRAINT library_settings_loan_period_positive CHECK (loan_period > 0),
      CONSTRAINT library_settings_loan_limit_positive CHECK (loan_limit > 0)
  );
  CREATE UNIQUE INDEX library_settings_one_per_tenant ON library_settings (tenant_uid) WHERE deleted_at IS NULL;
  -- membership: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE membership (
      membership_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      patron_uid UUID NOT NULL,
      valid DATERANGE NOT NULL,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT membership_uid_tenant_unique UNIQUE (membership_uid, tenant_uid),
      CONSTRAINT membership_patron_uid_tenant_fk FOREIGN KEY (patron_uid, tenant_uid) REFERENCES patron (patron_uid, tenant_uid),
      CONSTRAINT membership_no_overlap EXCLUDE USING gist (tenant_uid WITH =, patron_uid WITH =, valid WITH &&) WHERE (deleted_at IS NULL),
      CONSTRAINT membership_valid_not_empty CHECK (NOT isempty(valid))
  );
  CREATE TRIGGER "membership_record_history" AFTER INSERT OR UPDATE OR DELETE ON "public"."membership" FOR EACH ROW EXECUTE FUNCTION "public"."keep_record_history"();
  COMMENT ON TABLE membership IS 'bttr: label patron_uid valid';
  ALTER TABLE loan ADD COLUMN due_on DATE;
  CREATE VIEW summary_view__membership AS
  SELECT membership.membership_uid, membership.tenant_uid, membership.patron_uid, membership.valid, membership.created_at, membership.updated_at, membership.created_by, membership.updated_by, membership.deleted_at, membership.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CASE WHEN isempty(membership.valid) THEN CAST(membership.valid AS TEXT) WHEN (NOT ((lower_inf(membership.valid) OR isfinite(lower(membership.valid))) AND (upper_inf(membership.valid) OR isfinite(upper(membership.valid))))) THEN CAST(membership.valid AS TEXT) WHEN (NOT lower_inf(membership.valid) AND NOT upper_inf(membership.valid)) THEN to_char(lower(membership.valid), 'YYYY-MM-DD') || ' to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') WHEN NOT lower_inf(membership.valid) THEN 'from ' || to_char(lower(membership.valid), 'YYYY-MM-DD') WHEN NOT upper_inf(membership.valid) THEN 'to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') ELSE CAST(membership.valid AS TEXT) END, '')), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron" 
  FROM membership LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = membership.patron_uid AND patron_1.tenant_uid = membership.tenant_uid;
  CREATE VIEW summary_view__loan AS
  SELECT loan.loan_uid, loan.tenant_uid, loan.copy_uid, loan.patron_uid, loan.due_on, loan.valid, loan.created_at, loan.updated_at, loan.created_by, loan.updated_by, loan.deleted_at, loan.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), ''), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), '')), '') AS "$row_label", nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), '') AS "$copy", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron" 
  FROM loan LEFT OUTER JOIN copy AS copy_1 ON copy_1.copy_uid = loan.copy_uid AND copy_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN book AS book_1 ON book_1.book_uid = copy_1.book_uid AND book_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = loan.patron_uid AND patron_1.tenant_uid = loan.tenant_uid;
  ----- END bttr_library/migrations/0006-create-library_settings-and-2-more.up.sql -----
  ----- BEGIN bttr_library/migrations/0006-create-library_settings-and-2-more.down.sql -----
  -- 0006-create-library_settings-and-2-more: a change to the declaration, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never rewrites a file it has written.
  DROP VIEW summary_view__loan;
  DROP VIEW summary_view__membership;
  ALTER TABLE loan DROP COLUMN due_on;
  -- membership: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP TABLE membership;
  -- library_settings: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP TABLE library_settings;
  CREATE VIEW summary_view__loan AS
  SELECT loan.loan_uid, loan.tenant_uid, loan.copy_uid, loan.patron_uid, loan.valid, loan.created_at, loan.updated_at, loan.created_by, loan.updated_by, loan.deleted_at, loan.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), ''), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), '')), '') AS "$row_label", nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), '') AS "$copy", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron" 
  FROM loan LEFT OUTER JOIN copy AS copy_1 ON copy_1.copy_uid = loan.copy_uid AND copy_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN book AS book_1 ON book_1.book_uid = copy_1.book_uid AND book_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = loan.patron_uid AND patron_1.tenant_uid = loan.tenant_uid;
  ----- END bttr_library/migrations/0006-create-library_settings-and-2-more.down.sql -----
  ----- BEGIN bttr_library/migrations/last-generated.yaml -----
  # The library: bttr_erp's first proof app (bttr_erp requirements/system.md 7, phase 1).
  #
  # The tables, in bttr_erp's declaration format:
  #   uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations
  # writes them.
  
  tables:
    - name: genre                     # a vocabulary: Fiction, History, Children's ... each tenant's own, by fixture
      archetype: ref-data
  
    - name: author
      archetype: entity
      label: [given_name, family_name]
      columns:
        - {name: given_name}
        - {name: family_name}
  
    - name: book                      # a title the library holds
      archetype: entity
      label: title
      columns:
        - {name: title}
        - {name: isbn, optional: true}
        - {name: genre_uid, references: genre, optional: true}
  
    - name: book_author               # a book has many authors, an author many books
      archetype: link
      parent: [book, author]
  
    - name: copy                      # a copy on the shelf, under its book
      archetype: entity
      parent: book
      label: [book_uid, barcode]
      columns:
        - {name: barcode}
        - {name: shelf, optional: true}
  
    - name: patron                   # a library patron: a record, not a user; patrons do not sign in
      archetype: entity
      label: [given_name, family_name]
      history: true
      columns:
        - {name: given_name}
        - {name: family_name}
        - {name: email, optional: true}
  
    # A loan is named by its copy and patron, "The Hobbit · 0001 · Ann Smith"; a hold by its book and patron,
    # "Pippi Longstocking · Ann Smith"; a copy by its book and barcode, "The Hobbit · 0001". A part through a reference
    # shows that row's whole label, set off by " · " (bttr_erp docs/guide/declaring-a-table.md, "A row's label").
    # The loan's label leaves out valid: its From and To are shown beside it.
    - name: loan                      # a copy out to a patron, for a span of days; two loans of one copy never overlap
      archetype: period-fact
      parent: copy
      label: [copy_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: due_on, type: DATE, optional: true}
  
    - name: hold                      # a patron waiting for a book; the top-level list is the hold queue
      archetype: entity
      parent: book
      label: [book_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: note, optional: true}
  
    - name: library_settings
      archetype: entity
      one_per_tenant: true
      columns:
        - {name: loan_period, type: INTEGER, default: "14"}
        - {name: loan_limit, type: INTEGER, default: "5"}
      checks: {loan_period_positive: "loan_period > 0", loan_limit_positive: "loan_limit > 0"}
  
    - name: membership
      archetype: period-fact
      parent: patron
      label: [patron_uid, valid]
  ----- END bttr_library/migrations/last-generated.yaml -----
- Blocking: The plan rests on 'measurement 1' (how valid's lower bound and open end read in a rule) and 'measurement 2' (the query for open loans), which have not been taken; rules.md section 5 documents only __null, __! and __@, none of which selects a range with no upper bound, and dates.md warns a date may read as the text 'infinity'. Take both measurements (see measure) before the rules.py step can name its code.
- Blocking: tests/test_pages.py:56-58 lends to Ann from 2027-01-04, but the planned fixture membership for Ann is [2026-01-01,2027-01-01), last day 2026-12-31, so the page save is refused instead of 303. The plan's step of giving the patron a membership first in test_pages, test_overlap and test_labels also breaks them: their patrons are Ann and Bob, who already hold fixture memberships, and a second overlapping membership is refused 409. Fix: make Ann's fixture membership [2026-01-01,2028-01-01) and drop that step; the fixture memberships then cover every loan the existing tests make (Bob's 2026-11-10, 2026-11-15, 2026-12-01; Ann's 2027-01-04).
- Blocking: tests/test_pages.py:47-48 (test_every_declared_table_has_a_case) fails once library_settings and membership are declared, and the plan leaves that file untouched. Fix: add a membership case (for example Ann, valid [2028-01-01,2029-01-01), under /tenant/<t>/patron/<ann>/membership), and exclude library_settings next to genre with the reason in the comment: Springfield's fixture already holds its one row, so a second create is a 409 by settings.md section 6, and the admin-edits-loan_period-to-7 test covers its write.
- Blocking: The run's tests must fail before the build, but these limit cases pass before it, because with no limit rule the loan saves: 'a second open loan stands', 'a closed loan for a patron already at the limit stands', 'two closed loans plus one open loan stand'. Fix: each such case also asserts the saved loan's due_on (From + 14), a column that does not exist before the build.
- A note for the planner: Springfield's loan_period of 14 equals the declared default, so 'From only gives From + 14 (Springfield's setting)' cannot tell the setting from the default; a Springfield value such as 21 would (the admin-sets-7 test does cover reading the row).
- A note for the planner: The membership check reads the loan's first day only, as Frappe's tutorial checks the issue date and rules.md section 2 checks lent_on; say so in the plan, since the ask says 'covers it'.
- A note for the planner: With valid absent, the NOT NULL refusal may name due_on as well as valid; check that claim in the plan or reword it.
- A note for the planner: The README note should say the changed fixture loads into a new database: the load is recorded by file name (fixtures.md section 8), so a database that already loaded springfield.yaml skips it and never gets the memberships or the settings row.

### Round 2

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the rulings (with Q295's answer now recorded as the 2026-11-28 ruling) and bttr_erp's rules and settings guides settle every choice, and the measurements answered in round 1 (Q298, Q301, Q303) settle the two facts the docs leave out, so nothing is left for the asker.):

- nothing to raise

The architect:

- Blocking: bttr_library/declaration.yaml and bttr_library/migrations/: the plan declares due_on optional and commits one 0006-create-library_settings-and-2-more, which contradicts the operator's ruling of 2026-11-28 (the notes added to this run; main requirements/rulings.md, 'The library's rules': 'A loan's due date is required; the loan table is dropped and recreated'). Declare {name: due_on, type: DATE} with no optional. Commit the two designer runs the orchestrator measured: 0006-remove-loan.up.sql and .down.sql (loan removed from the declaration), then 0007-create-library_settings-and-2-more.up.sql and .down.sql plus last-generated.yaml (the final declaration). The builder asks for both as measurements, and takes step 2 after the comment edits and the loan_period_days rename.
- A note for the planner: The plan's 'Where this differs' section: replace the bullet '`due_on` is optional in the declaration' with the drop-and-recreate ruling, cited.
- A note for the planner: bttr_library/rules.py defaults: the reason 'due_on is optional, so the NOT NULL refusal then names valid alone' no longer holds once due_on is required; with valid missing the refusal will name due_on too, so reword it.
- A note for the planner: 'Left for the operator at merge' and the README's 'Lending rules': an existing demo database loses all its loans at 0006-remove-loan and skips the changed springfield.yaml (fixtures.md section 8), so say it ends with no loans, settings row or memberships and must be recreated; and the byte-for-byte comparison covers 0006-remove-loan, 0007-create-library_settings-and-2-more (both .up.sql and .down.sql) and last-generated.yaml.
- A note for the planner: bttr_library/rules.py: is_open (valid.upper_inf) and open_loans_of (valid__@: infinity) are two encodings of 'open'; give each a comment naming the other, so a change to how bttr_erp or psycopg hands over a range is made in both (coupling; ideal: well-defined layers).

The plan check:

- Blocking: The plan goes against the operator's ruling of 2026-11-28, given as a note to this run and recorded in .factory-main/requirements/rulings.md under "The library's rules (2026-11-28, run 135)": "A loan's due date is required; the loan table is dropped and recreated to add it, since nothing is deployed: 'Just drop and recreate the table, there's no existing data right now'". The plan still declares `{name: due_on, type: DATE, optional: true}`. It has a 'Where this differs' bullet saying due_on is optional. It plans one 0006-create-library_settings-and-2-more migration. Its defaults comment depends on due_on being optional. Its 'Left for the operator at merge' says an old database 'gets the new migration (due_on is optional)' and its old loans 'keep an empty due_on'. All of these must change in this run. Fix: (1) declare `- {name: due_on, type: DATE}` after patron_uid, with no `optional`. (2) The builder edits the declaration in two steps and asks for each step's designer output as a measurement. Step one removes loan from the declaration; the measured output is 0006-remove-loan.up.sql and .down.sql. Step two puts loan back with due_on, adds library_settings (with loan_period_days) and membership, and includes the new comments; the measured output is 0007-create-library_settings-and-2-more.up.sql and .down.sql plus last-generated.yaml. The builder commits both pairs and the last-generated.yaml from step two. (3) Delete the 'due_on is optional in the declaration' bullet. Cite this ruling under 'Rulings applied'. (4) Reword the merge note and the README: on an existing database, migrate drops the loan table and every loan in it, which the ruling accepts. The database must be recreated so the fixture loads again. (5) In the merge note, the byte-for-byte comparison must cover all four migration files and last-generated.yaml.
- A note for the planner: Once due_on is required, the defaults comment 'the NOT NULL refusal then names valid alone' is probably wrong. In the recreated table due_on comes before valid (Q303's view lists copy_uid, patron_uid, due_on, valid), and PostgreSQL checks NOT NULL in column order. Either reword the comment to say only that nothing is filled and the write is refused, or check which field the refusal names.
- A note for the planner: Ask for step two's measurement only after both comment edits, the one above loan and the one above membership, so that the committed last-generated.yaml contains them (backlog warning on the comment above loan).
- A note for the planner: The 'Where this differs' section can now drop the designer-refusal point (Q303), because the ruling settled it; cite the ruling instead.

### Round 3

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the rulings (now including the operator's two of 2026-11-28 under "The library's rules") and bttr_erp's rules and settings guides settle every choice, and the measurements Q298, Q301, Q303 and the orchestrator's note on the two designer runs settle what the docs leave out, so nothing is left for the asker.):

- nothing to raise

The architect:

- Blocking: bttr_library/migrations/ step 1: the plan says step one's last-generated.yaml is not written, but bttr_erp's designer computes the next migration against last-generated.yaml, so step two's measurement taken on the builder's tree would diff against main's file (loan with no due_on) and be refused again as Q303's first result was; write step one's last-generated.yaml into the tree as answered and let step two's answer overwrite it, so only step two's version is committed, and say that step two's measurement is taken with 0006-remove-loan and step one's last-generated.yaml in place.

The plan check:

- Blocking: bttr_library/migrations/, step 1: the plan says step 1's last-generated.yaml is not committed, which in practice means not written. The designer finds what changed by comparing the declaration with last-generated.yaml in the migrations folder. If step 2 is measured on a folder holding only 0006-remove-loan's two .sql files and main's last-generated.yaml (which still has loan), it sees due_on as a new required column on a table that may hold rows. It then refuses as in Q303, exit 1, and the builder is stuck. The orchestrator's note measured step 2 on top of step 1's full output. Fix: in step 1 the builder writes all three answered files: 0006-remove-loan.up.sql, 0006-remove-loan.down.sql and last-generated.yaml. The step-2 request says it is to be run on that folder. Step 2's last-generated.yaml then overwrites step 1's, so only step 2's ends up committed.
- A note for the planner: README 'Recreate an existing demo database' and the merge note: an app.ini copied before this run has no bttr.rules line. rules.md section 8 says that without the setting the app has no rules, and nothing reports it. So also tell the operator to copy the new bttr.rules line from app.ini.example into app.ini.
- A note for the planner: bttr_library/rules.py: dates.md does not refuse a loan valid of '(,)', and it accepts '[-infinity,...)'. first_day then returns None, or the text 'infinity', and the timedelta addition and isoformat() fail with a 500. The failure is loud, but defaults could return {} when the lower bound is not a datetime.date, so the NOT NULL refusal answers instead. The ERPs always ask for a start date, so refusing in one line is enough.
- A note for the planner: tests/test_rules.py: the plan gives no due_on for the two membership cases that stand. From their setup they are 2026-01-22 (Ann from 2026-01-01) and 2028-01-21 (Ann from 2027-12-31). Limit case 4's due dates are 2026-12-07 for the closed loan [2026-11-16,2026-11-20) and 2026-12-12 for each open loan from 2026-11-21. Stating them saves the test writer working them out.
- A note for the planner: app.ini.example line 13, 'tests/conftest.py names the same folder': once conftest reads bttr.migrations through example_setting, 'reads this line' says it better, matching the new bttr.rules comment.
- A note for the planner: tests/conftest.py's new post_loan(app, path, patron_key, valid, due_on=None) has the same name as tests/test_overlap.py's local post_loan(librarian, copy, valid), with a different signature. Name the conftest helper differently, or record the duplicate as a backlog suggestion like the one for test_labels' table_of.
- A note for the planner: README Notes, the bullet on loans (lines 43-44): it describes From and To only. A clause saying each loan now has a due date, and needs a membership covering its first day, would keep that bullet true beside the new 'Lending rules' section.

### Round 4

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the rulings (including the operator's two of 2026-11-28 under "The library's rules") and bttr_erp's rules and settings guides settle every choice, and Q298, Q301, Q303 and the orchestrator's note on the two designer runs settle what the docs leave out, so nothing is left for the asker.):

- nothing to raise

The architect:

- A note for the planner: bttr_library/rules.py: defaults and _over_the_limit each call gateway.single("library_settings") and index a column by name; put that read in one named function beside open_loans_of and memberships_covering (say library_settings_of(gateway)), so a later rename of loan_period_days or loan_limit, like this run's own rename, is made in one place (coupling; ideal: well-defined layers).
- A note for the planner: bttr_library/rules.py: _over_the_limit(saved, loan, wrong) and _not_a_member(saved, loan, wrong) write into a dict passed in; have each return its own {field: message} (empty when it passes) and let check merge them, so a reader sees each check's output without following the shared dict (ideal: readable top to bottom, Python's paradigms).

The plan check:

- Blocking: The plan's migrations follow a ruling that has been replaced. The operator's note of 2026-11-28 21:09 UTC, recorded in .factory-main/requirements/rulings.md under "The library's rules (2026-11-28, run 135)", reads: "Until the first real deploy, migrations may be regenerated from scratch instead of changed step by step; a database made before is recreated ... Supersedes the drop-and-recreate line above for run 135, which regenerates the library's migrations." The plan still uses the replaced two-step remove-and-re-add (0006-remove-loan, then 0007-create-library_settings-and-2-more). Fix it in every place that depends on this. (1) bttr_library/migrations/: replace the two steps with one. Make every declaration edit first, with all comments final and loan_period_days in place. Then delete every .sql file and last-generated.yaml under bttr_library/migrations, keeping README.md. That is 0001-author, 0001-genre, 0001-patron, 0002-book, 0003-book_author, 0003-copy, 0003-hold, 0004-loan and 0005-label-copy-and-2-more (each .up.sql and .down.sql), plus last-generated.yaml, all in the reply's delete list. Then ask for one measurement: the designer's output on the emptied folder. The note expects 0001-author, 0001-genre, 0001-library_settings, 0001-patron, 0002-book, 0002-membership, 0003-book_author, 0003-copy, 0003-hold and 0004-loan (each .up.sql and .down.sql) and last-generated.yaml. Write them exactly as answered. (2) Rulings applied: cite the 21:09 regenerate ruling and say it replaces the drop-and-recreate line for this run. Keep only the drop-and-recreate ruling's 'due_on is required'. (3) Where this differs: replace 'loan is recreated rather than altered' with 'the migrations are regenerated from scratch (ruling above)'. (4) README 'Lending rules' and 'Left for the operator at merge': remove the claim that migrate's 0006-remove-loan drops the loans. On a database migrated before this run, migrate refuses the applied files whose text has changed (0003-copy, 0003-hold, 0004-loan and the others the run regenerates), so the database must be dropped and recreated, then migrated and loaded with the fixture. Keep the bttr.rules line step. (5) The merge note's byte-for-byte comparison covers all 21 regenerated files (ten .up.sql/.down.sql pairs and last-generated.yaml) against the orchestrator's one measured output, and confirms that no 0005 or later file remains.
- A note for the planner: bttr_library/migrations/README.md says 'A file that has been applied must not be edited ... Write a change as a new file instead'. It stays, as the operator said. The builder could add one sentence citing the 2026-11-28 ruling that until the first real deploy the set may be regenerated and an earlier database recreated, so the README does not seem to contradict this run's commit.
- A note for the planner: The architect's backlog note 'bttr_erp's docs do not say how to add a required column to a table that may hold rows, other than removing and re-declaring it (Q303 and the 2026-11-28 ruling)' should end '... other than regenerating the migrations (Q303 and the 2026-11-28 rulings)', since this run regenerates rather than re-declares.
- A note for the planner: The CHANGELOG entry should say the migration set was regenerated (0005-label-copy-and-2-more no longer exists; copy and hold carry their labels from 0003), because the run-131 entry at CHANGELOG.md:9 names 'migration 0005'.
- A note for the planner: The 'Bring an existing demo database up to date' text no longer needs the fixtures.md section 8 argument: a recreated database loads springfield.yaml fresh in any case, so 'recreate the database, migrate, load the fixture' is enough.

The factory:

- Asked (Q304): The agents have raised blocking points for 3 rounds without settling them among themselves:
- the plan check: The plan's migrations follow a ruling that has been replaced. The operator's note of 2026-11-28 21:09 UTC, recorded in .factory-main/requirements/rulings.md under "The library's rules (2026-11-28, run 135)", reads: "Until the first real deploy, migrations may be regenerated from scratch instead of changed step by step; a database made before is recreated ... Supersedes the drop-and-recreate line above for run 135, which regenerates the library's migrations." The plan still uses the replaced two-step remove-and-re-add (0006-remove-loan, then 0007-create-library_settings-and-2-more). Fix it in every place that depends on this. (1) bttr_library/migrations/: replace the two steps with one. Make every declaration edit first, with all comments final and loan_period_days in place. Then delete every .sql file and last-generated.yaml under bttr_library/migrations, keeping README.md. That is 0001-author, 0001-genre, 0001-patron, 0002-book, 0003-book_author, 0003-copy, 0003-hold, 0004-loan and 0005-label-copy-and-2-more (each .up.sql and .down.sql), plus last-generated.yaml, all in the reply's delete list. Then ask for one measurement: the designer's output on the emptied folder. The note expects 0001-author, 0001-genre, 0001-library_settings, 0001-patron, 0002-book, 0002-membership, 0003-book_author, 0003-copy, 0003-hold and 0004-loan (each .up.sql and .down.sql) and last-generated.yaml. Write them exactly as answered. (2) Rulings applied: cite the 21:09 regenerate ruling and say it replaces the drop-and-recreate line for this run. Keep only the drop-and-recreate ruling's 'due_on is required'. (3) Where this differs: replace 'loan is recreated rather than altered' with 'the migrations are regenerated from scratch (ruling above)'. (4) README 'Lending rules' and 'Left for the operator at merge': remove the claim that migrate's 0006-remove-loan drops the loans. On a database migrated before this run, migrate refuses the applied files whose text has changed (0003-copy, 0003-hold, 0004-loan and the others the run regenerates), so the database must be dropped and recreated, then migrated and loaded with the fixture. Keep the bttr.rules line step. (5) The merge note's byte-for-byte comparison covers all 21 regenerated files (ten .up.sql/.down.sql pairs and last-generated.yaml) against the orchestrator's one measured output, and confirms that no 0005 or later file remains.
What should they do?
  Answered by the orchestrator: Take the plan check's points (1) to (5) as written. The operator's ruling settles it: rulings.md, "The library's rules (2026-11-28, run 135)", "Until the first real deploy, migrations may be regenerated from scratch instead of changed step by step; a database made before is recreated", his pick "A", which supersedes the drop-and-recreate line for this run (due_on stays required). The orchestrator answers the regenerate measurement at build from the final declaration, whatever its column names (loan_period_days included).

### Round 5

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the operator's rulings under "The library's rules (2026-11-28, run 135)" and bttr_erp's rules and settings guides settle every choice, and Q298, Q301 and the orchestrator's note on regenerating the migrations settle what the docs leave out, so nothing is left for the asker.):

- nothing to raise

The architect:

- nothing to raise

The plan check:

- A note for the planner: tests/test_rules.py 'No first day' create case: the plan expects the database's NOT NULL refusal on due_on as a 400 validation at /values/due_on. bttr_erp json-saves.md section 6 ('a value its column refuses ... validation, 400, /values/<column>') and rules.md section 2 ('the NOT NULL refusal then names lent_on') support this, but no measurement shows it; if the build answers otherwise, that test's expectation is the one to correct.
- A note for the planner: bttr_library/rules.py first_day: the plan says a valid of None gives None, so the function must check for None before reading .lower; say so in its body, as a plain if, rather than relying on isinstance on an attribute it has not yet read.
- A note for the planner: The regenerated set brings back the summary-view lines over 120 characters that run L2's retro flagged in 0005 (now in 0003-copy, 0003-hold, 0004-loan and 0002-membership); they are the designer's output and are written as answered, so the plan could say they are left as they are, as run L2's were.

The planner proposed plan version 1; it was agreed, and approved.

Re-checked against the codebase at 15852a69fd, which had moved: accept; found: nothing.

## The approved plan (version 1)

# Run L3: the library's rules

**Who it is for:** Springfield Library's librarians and its admin.

**What they can do afterwards that they could not before:**
- The admin sets the loan period and the loan limit.
- Librarians record each patron's memberships.
- Every loan saved (from a page, over JSON or from a fixture) gets a due date.
- A loan is refused when the patron already has the limit's number of open loans, or when no membership of the patron covers the loan's first day.

## Rulings applied

All three of the operator's rulings below are recorded in `requirements/rulings.md`, under "The library's rules (2026-11-28, run 135)".

- **The loan period sets a separate due date.** The operator, 2026-11-28, his pick A to Q295: "The loan period sets a separate due date, kept apart from the loan's range; the range's To stays empty until the copy comes back, and a loan counts toward the limit until it is returned, overdue or not."
  - `loan` gains `due_on`, which the rule fills. The rule does not touch `valid`.
  - An open loan is one whose `valid` has no upper bound. Only open loans count toward the limit, overdue or not.
- **A loan's due date is required.** The operator, 2026-11-28, same heading: "A loan's due date is required". So `due_on` is declared with no `optional`. The rest of that line (drop and recreate the loan table) is replaced for this run by the next ruling.
- **The migrations are regenerated from scratch.** The operator, 2026-11-28, same heading, and the note added to this run at 21:09 UTC: "Until the first real deploy, migrations may be regenerated from scratch instead of changed step by step; a database made before is recreated." His words: "At this stage even generating migrations is on the table this software hasn't left my laptop", then his pick "A". Applied in full:
  - Every `.sql` file and `last-generated.yaml` under `bttr_library/migrations` is deleted, and the designer writes one fresh set.
  - A database made before this run is recreated, not migrated. The README and the merge note say so.
  - The orchestrator confirmed this way at Q304.
- **'Neither yet' is lifted.** That ruling is this repo's, 2026-11-27 (`requirements/rulings.md`, "The app"). The operator lifted it on 2026-11-28 (bttr_erp `requirements/rulings.md`, "Apps on bttr_erp", quoted in the ask).
- **'Book + copies'** (2026-11-27, "The app"): "a loan is a period on a copy … whether a copy is out is read from its loans". The rules work on the loan as a period fact, not on issue and return transactions.
- **'Staff only'** (2026-11-27, "The app"): patrons do not sign in. Librarians write memberships and loans.
- **Only a tenant's admins change settings.** bttr_erp's ruling of 2026-11-28 (`settings.md` §3, picks to Q291). The fixture is already loaded `--as` an admin: README step 8 and the `librarian` fixture (`signed_in(role="admin")`).
- **'Planner's call, from the docs'** (2026-11-27, "The re-plan"): membership is labelled `[patron_uid, valid]`, for example "Ann Smith · 2026-01-01 to 2027-12-31", which names whose membership it is and when it runs.

## Where this differs from what it carries over

The sources are bttr_erp `rules.md` §2 (its `lending` example) and Frappe's tutorial rules 3, 4 and 7.

- **The tutorial's three faults are not copied.**
  - Only open loans count toward the limit.
  - A membership covers its first and its last day.
  - The loan period sets the due date, not a membership's length.
- **A loan has no `lent_on` or `returned_on`; it has `valid`.**
  - The first day is `valid`'s lower bound.
  - "Returned" means `valid` has an upper bound.
  - So the limit check runs when `valid` changes as well as when `patron_uid` changes, and re-opening a returned loan is checked.
- **The membership check reads only the loan's first day**, as the tutorial checks the issue date and `rules.md` §2 checks `lent_on`. The ask says "covers it". A loan that runs past the membership's end still stands, as in Frappe.
- **A loan with no first day is refused.** `rules.md` §2 relies on `lent_on` being required. Here `valid` may be given as `(,)` or `(,2026-12-01)`, which dates.md does not refuse. The ERPs always ask for a start date, so this run refuses such a loan in one line instead of letting the date arithmetic fail with a 500.
- **`due_on` is required, and the migrations are regenerated from scratch** (rulings above), not changed step by step.
- **Holds do not count toward the limit.** The tutorial's rule 4 counts issued articles only.

## Files

### bttr_library/declaration.yaml (builder)

The final declaration:

- **`loan`** stays where it is, between `patron` and `hold`.
  - Add `- {name: due_on, type: DATE}` after `patron_uid`, with no `optional`.
  - Add one line to the comment above `loan`: `# A loan's due_on is its first day plus the tenant's loan_period_days, filled on a create by bttr_library/rules.py; it is due then, and out until its To is set.`
- **New, appended: `library_settings`.**
  - Comment: `# Springfield's lending settings, one row per tenant, changed by its admins (bttr_erp docs/guide/settings.md)`.
  - `archetype: entity`, `one_per_tenant: true`.
  - Columns: `{name: loan_period_days, type: INTEGER, default: "14"}` and `{name: loan_limit, type: INTEGER, default: "5"}`.
  - Checks: `{loan_period_days_positive: "loan_period_days > 0", loan_limit_positive: "loan_limit > 0"}`.
- **New, appended: `membership`.**
  - Comment: `# a patron's membership, from its first day to its last; two of one patron never overlap; a loan starts inside one`.
  - `archetype: period-fact`, `parent: patron`, `label: [patron_uid, valid]`.

### bttr_library/migrations/ (builder)

The builder cannot run the designer, so it gets the output in one step, asked as a measurement:

1. **Finish the declaration first.** Make every edit above, including both new comments and `loan_period_days`, before asking. The committed `last-generated.yaml` then holds them. This follows the backlog warning "Warning: the comment above `loan` in bttr_library/declaration.yaml quotes Springfield's titles, … and last-generated.yaml copies it".
2. **Delete the old set.** List these 19 files under `delete` in the builder's reply, and keep `README.md`:
   - `0001-author`, `0001-genre`, `0001-patron`, `0002-book`, `0003-book_author`, `0003-copy`, `0003-hold`, `0004-loan` and `0005-label-copy-and-2-more`, each `.up.sql` and `.down.sql`;
   - `last-generated.yaml`.
3. **Ask for the new set.** Ask for one measurement: the output of `python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations` on the final declaration, with the folder emptied of everything but `README.md`. The orchestrator's note expects these 21 files:
   - `0001-author`, `0001-genre`, `0001-library_settings`, `0001-patron`, `0002-book`, `0002-membership`, `0003-book_author`, `0003-copy`, `0003-hold` and `0004-loan`, each `.up.sql` and `.down.sql`;
   - `last-generated.yaml`.
   - `0004-loan.up.sql` should hold `due_on DATE NOT NULL`.
4. **Write the answer.** Write every answered file exactly as answered.
5. **One sentence in `bttr_library/migrations/README.md`.** Its rule "a file that has been applied must not be edited" stays. Add after it: until the first real deploy, the set may be regenerated from scratch and a database made before recreated (the operator, 2026-11-28, `requirements/rulings.md`, "The library's rules").

The earlier scratch outputs, Q303's included, only show the shape. They are not the files to commit.

### bttr_library/rules.py (builder, new)

```python
"""The library's lending rules, applied on every save (bttr_erp docs/guide/rules.md)."""
import datetime
from bttr_erp.rules import Rules, TableRules
```

A module of small named reads, then one class.

**Reading the range.** A loan's `valid` reaches a rule as psycopg's `Range` (Q301). The driver's range is read here only:

- `first_day(valid) -> datetime.date | None`
  - Return `valid.lower` if it is a `datetime.date`, otherwise `None`.
  - `None` covers `(,…)` and a non-date lower bound (dates.md warns of the text 'infinity').
  - A `valid` of `None` also gives `None`.
- `is_open(valid) -> bool`
  - Return `valid.upper_inf`, which is true when the To is empty.
  - Its comment names `open_loans_of` as the same "open", written in the list syntax, so a change to how bttr_erp or psycopg hands over a range is made in both.

**Reading the database.** The list syntax and settings columns are read here only:

- `library_settings_of(gateway)`
  - Return `gateway.single("library_settings")`.
  - Its comment: the one place that reads the settings row, so a renamed column is changed here and in its callers' named fields only.
  - It is used as `library_settings_of(g)["loan_period_days"]` and `["loan_limit"]`.
- `open_loans_of(gateway, patron, other_than) -> int`
  - Return `gateway.count("loan", {"patron_uid": str(patron), "valid__@": "infinity", "loan_uid__!": str(other_than)})`.
  - Its comment says why this works: an open range contains the date `infinity` and a closed one does not. Q298 measured this; bttr_erp's docs do not say it.
  - The comment also names `is_open` as the same "open" on a row.
- `memberships_covering(gateway, patron, day) -> int`
  - Return `gateway.count("membership", {"patron_uid": str(patron), "valid__@": day.isoformat()})`.

**`class LoanRules(TableRules)`:**

- `defaulted = ("due_on",)`. A create form then does not require `due_on`, and a value that is sent is kept (`rules.md` §1).
- `defaults(self, new)`:
  - `start = first_day(new.values.get("valid"))`.
  - If `start` is None, return `{}`. With no first day there is no due date: nothing is filled, and the database's NOT NULL refusal answers.
  - Otherwise `period = datetime.timedelta(days=library_settings_of(new.gateway)["loan_period_days"])`.
  - Return `{"due_on": start + period}`.
- `check(self, saved)`:
  - If not `saved.creating`, and `saved.given` holds neither `patron_uid` nor `valid`, return `{}`.
  - Otherwise return `{**self.over_the_limit(saved), **self.not_a_member(saved)}`.
- `over_the_limit(self, saved) -> dict`:
  - `loan = saved.row`.
  - If not `is_open(loan["valid"])`, return `{}`.
  - `others = open_loans_of(saved.gateway, loan["patron_uid"], loan["loan_uid"])`.
  - `limit = library_settings_of(saved.gateway)["loan_limit"]`.
  - If `others >= limit`, return `{"patron_uid": f"has {others} open loans; this library lends at most {limit}"}`.
  - Otherwise return `{}`.
- `not_a_member(self, saved) -> dict`:
  - `start = first_day(saved.row["valid"])`.
  - If `start` is None, return `{"valid": "needs a first day"}`. This is the one-line refusal; it is reached on an edit.
  - If `memberships_covering(saved.gateway, saved.row["patron_uid"], start) == 0`, return `{"valid": "starts on a day no membership of this patron covers"}`.
  - Otherwise return `{}`.

`RULES = Rules({"loan": LoanRules()})`.

### app.ini.example (builder)

- Line 13 becomes: `# The app's migrations, as <package>:<folder>. tests/conftest.py reads this line.`
- After `bttr.migrations`, add:

```
# The app's rules on save, as <module>:<name> (bttr_erp docs/guide/rules.md). tests/conftest.py reads this line.
bttr.rules = bttr_library.rules:RULES
```

### bttr_library/fixtures/springfield.yaml (builder)

- **Before `genre`:** add `library_settings` with one row, `springfield: {loan_period_days: 21, loan_limit: 2}`. A period of 21 tells Springfield's setting apart from the declared default of 14.
- **Between `patron` and `loan`:** add `membership`, with the comment `# listed before the loans it covers (rules.md section 6)`. Its rows:
  - `ann-2026: {patron_uid: ann, valid: "[2026-01-01,2028-01-01)"}`
  - `bob-2026: {patron_uid: bob, valid: "[2026-11-01,2027-11-01)"}`
- These cover every loan the fixture and the existing tests make: Ann's on 2026-11-01 and 2027-01-04, and Bob's on 2026-11-10, 2026-11-15, 2026-11-20 and 2026-12-01. Bob has one open loan, so the existing tests stay within the limit of 2.
- The loan rows are unchanged and give no `due_on`. The rule fills it: 2026-11-22 for `ann-hobbit-1` and 2026-12-11 for `bob-hobbit-2`.

### README.md (builder)

- **Notes, the loans bullet:** add a clause saying each loan also has a due date, its first day plus the loan period, and needs a membership of its patron covering its first day.
- **A new short section, "Lending rules":**
  - The admin sets the loan period and the limit at `/tenant/<t>/library_settings`. A tenant with no row gets 14 days and 5 loans.
  - Memberships are kept at `/tenant/<t>/patron/<p>/membership`.
  - The three rules, one sentence each.
  - **Bringing an existing demo database up to date:**
    - Copy the new `bttr.rules` line from `app.ini.example` into `app.ini`. Without it the app has no rules, and nothing reports it (`rules.md` §8).
    - The migrations were regenerated (the operator's ruling of 2026-11-28), so migrate refuses a database made before this run.
    - Drop and recreate the database, migrate it, and load `springfield.yaml`.

## Tests (test writer; tests/ only)

### tests/conftest.py

- Factor `example_setting(name)` out of `bttr_migrations`. It reads `[app:main]` from `app.ini.example`.
- `bttr_migrations` returns `example_setting("bttr.migrations")`.
- A new `bttr_rules` fixture returns `example_setting("bttr.rules")`, so the rules' name is written once.
- Add a helper `lend(app, path, patron_key, valid, due_on=None)`. It posts a loan over JSON with `expect_errors=True` and returns the answer. It is named apart from `test_overlap.py`'s local `post_loan`, which stays.

### tests/test_pages.py

- Add a case to `CASES`: `("membership", lambda t, loaded: f"/tenant/{t}/patron/{loaded.keys['ann']}/membership", {"valid": "[2028-01-01,2029-01-01)"})`. It does not overlap Ann's fixture membership.
- `test_every_declared_table_has_a_case` gains `"library_settings"` beside `"genre"`, with this comment: `# library_settings: Springfield's fixture holds its one row, so a second create is a 409 (settings.md section 6); test_rules.py edits it`.
- Nothing else changes. The fixture's memberships cover these tests' loans, and the create form does not require `due_on`.

### tests/test_fixture.py

Add one parametrised test, reading each loan's JSON: each fixture loan's `due_on` is its first day plus 21.

- `ann-hobbit-1`: "2026-11-22".
- `bob-hobbit-2`: "2026-12-11".

The row counts follow `fixture_row_count()` and need no edit.

### tests/test_rules.py (new)

The tests run on the `librarian` fixture, whose settings are: loan period 21, loan limit 2. Bob has one open loan, on hobbit-2. The free copies are hobbit-3 and pippi-1.

- Every saved case asserts 201 **and** the stored `due_on`.
- Every refused case asserts all of these:
  - status 400;
  - `kind == "validation"`;
  - the exact `fields` entry;
  - the copy's loan list is unchanged.

The refusal messages:

- **Limit:** `/values/patron_uid`: `has 2 open loans; this library lends at most 2`.
- **Membership:** `/values/valid`: `starts on a day no membership of this patron covers`.
- **No first day:** `/values/valid`: `needs a first day`.

**Due date** (parametrised):

1. Ann, hobbit-3, valid `[2026-11-25,)`: due_on `2026-12-16`.
2. The same, sending `due_on: "2026-12-31"`: `2026-12-31` is kept.
3. A closed loan, Ann, hobbit-3, `[2026-11-16,2026-11-20)`: due_on `2026-12-07`.
4. The admin sets the loan period to 7, then Ann, hobbit-3, `[2026-11-25,)`: due_on `2026-12-02`.
   - The edit is over JSON: list `/tenant/<t>/library_settings`, `GET <row>/@@form` for `state.version`, then `PUT` `{"values": {"loan_period_days": 7}, "version": …}`.
5. A tenant with no settings row: due_on is the first day plus 14.
   - A fresh `signed_in(role="admin")`, with no fixture, creates over JSON a book, a copy, a patron, the patron's membership `[2026-01-01,2027-01-01)`, and then a loan `[2026-11-25,)`.
   - Expected due_on: `2026-12-09`.

**Limit** (Bob starts at 1 open loan):

1. A second open loan stands: Bob, hobbit-3, `[2026-11-25,)`. Due 2026-12-16.
2. A third open loan is refused: after case 1, Bob, pippi-1, `[2026-11-26,)`.
3. A closed loan for a patron at the limit stands: after case 1, Bob, pippi-1, `[2026-11-26,2026-11-28)`. Due 2026-12-17.
4. Closed loans take no place:
   - Ann has one closed loan from the fixture and adds a closed hobbit-3 loan, `[2026-11-16,2026-11-20)`, due 2026-12-07.
   - She then adds open loans on hobbit-3 `[2026-11-21,)` and on pippi-1 `[2026-11-21,)`. Both stand, each due 2026-12-12.
5. Re-opening a returned loan at the limit is refused:
   - After cases 1 and 3, `PUT` Bob's pippi-1 loan with `valid: "[2026-11-26,)"`.
   - It is refused at `/values/patron_uid`, and the loan's `valid` still reads `[2026-11-26,2026-11-28)`.

**Membership** (closed three-day loans on hobbit-3, so the limit plays no part):

1. Ann from 2026-01-01, her membership's first day: stands, due 2026-01-22.
2. Ann from 2027-12-31, its last day: stands, due 2028-01-21.
3. Ann from 2025-12-31, the day before: refused.
4. Ann from 2028-01-01, the day after: refused.
5. A patron with no membership: refused. Patron Cy is created over JSON first.
6. Another patron's membership does not count: Bob from 2026-10-15 is refused. Ann's membership covers that day; Bob's does not.

**No first day** (parametrised, two cases):

1. Create: Ann, hobbit-3, valid `(,)`.
   - Refused 400, `kind == "validation"`, with a `fields` entry at `/values/due_on`. Defaults fill nothing, and `due_on` is the only NULL column.
   - The message is the database refusal's own, so only the key is asserted.
   - No loan is added.
2. Edit: after membership case 1, `PUT` Ann's loan with `valid: "(,2026-01-04)"`.
   - Refused at `/values/valid` with `needs a first day`.
   - The loan's `valid` still reads `[2026-01-01,2026-01-04)`.

**Both at once:**

- After limit case 1, Bob, pippi-1, valid `[2026-10-15,)`.
- One refusal with both fields: `/values/patron_uid` and `/values/valid`.

### tests/test_migrations.py

Unchanged.

## Architect

- **Backlog entries answered:** none. No entry in `docs/backlog.md` names these rules.
- **Add these backlog notes:**
  - "`due_on` is set on a create only, so an edit that moves a loan's start leaves its due date where it was (Frappe's tutorial sets it once at issue too); left for a later tidy."
  - "A return that sends `valid` re-runs the membership check on the loan's first day; harmless, since it was covered when lent."
  - "An edit or removal of a membership is not checked against the loans it covered (Frappe does not either)."
  - "The due date is not shown before the save (rules.md section 9)."
  - "The limit is not guarded against two saves at once (rules.md section 7)."
  - Under the bttr_erp-lacks heading, three gaps in bttr_erp's docs that this run had to measure:
    - "bttr_erp's docs do not say that a rule receives a daterange as psycopg's `Range` (Q301)".
    - "bttr_erp's docs give no operator for an open range; `valid__@: infinity` was measured (Q298) and rests on source behaviour".
    - "bttr_erp's docs do not say how to add a required column to a table that may hold rows, other than regenerating the migrations (Q303 and the 2026-11-28 rulings)".

## Documenter

Add a CHANGELOG.md entry covering:

- the settings table;
- memberships;
- the required `due_on`;
- the three rules, and the refusal of a loan with no first day;
- the fixture's new rows;
- the new `bttr.rules` line in `app.ini.example`;
- the regenerated migration set. `0005-label-copy-and-2-more`, named in the run-131 entry, no longer exists: copy and hold carry their labels from `0003`.

## Left for the operator at merge

- **Compare the migrations byte for byte.** Compare the 21 regenerated files (ten `.up.sql`/`.down.sql` pairs and `last-generated.yaml`) with the orchestrator's one measured output. Confirm that no `0005` or later file remains. `test_migrations.py` cannot catch a difference; see the backlog warning "tests/test_migrations.py: the committed-migrations test asserts a rerun writes nothing…".
- **Bring an existing demo database and `app.ini` up to date.**
  - Copy the new `bttr.rules` line from `app.ini.example` into `app.ini`. Without it the app runs with no rules, and nothing reports it (`rules.md` §8).
  - Migrate refuses a database made before this run: applied files such as `0003-copy`, `0003-hold` and `0004-loan` now hold different text.
  - Drop and recreate the database, migrate it, and load `springfield.yaml`, as the operator's ruling of 2026-11-28 allows.
  - B10: no compatibility work.

## The estimate

Four steps (tests, build with one designer measurement, architect, documenter). A medium change: one new module of about 70 lines, two declaration entries, fixture rows, a regenerated migration set written from the measurement, and one new test file of about 30 cases. About 25-35 minutes of steps and $10-14, above run 132 (14 minutes, $6.08) because of the rules module, the larger test file and the 21-file measurement.

Beside it, from the factory's own records, the last 5 runs of this kind on this codebase that were accepted:

- Run 132 (accepted, 2026-11-28): 14 minutes of steps, $6.08

## Notes raised on this plan, not taken into it

Notes never hold the dialogue open; the plan above is what is built. Reply with any you want taken.

- the plan check: tests/test_rules.py 'No first day' create case: the plan expects the database's NOT NULL refusal on due_on as a 400 validation at /values/due_on. bttr_erp json-saves.md section 6 ('a value its column refuses ... validation, 400, /values/<column>') and rules.md section 2 ('the NOT NULL refusal then names lent_on') support this, but no measurement shows it; if the build answers otherwise, that test's expectation is the one to correct.
- the plan check: bttr_library/rules.py first_day: the plan says a valid of None gives None, so the function must check for None before reading .lower; say so in its body, as a plain if, rather than relying on isinstance on an attribute it has not yet read.
- the plan check: The regenerated set brings back the summary-view lines over 120 characters that run L2's retro flagged in 0005 (now in 0003-copy, 0003-hold, 0004-loan and 0002-membership); they are the designer's output and are written as answered, so the plan could say they are left as they are, as run L2's were.

## How it follows the ideals

- Well-defined layers: the rules live in the control layer through bttr_erp's TableRules. How a range is read, the list syntax and the settings row are each read in one named function, so a change in bttr_erp or psycopg is made in one place.
- Readable top to bottom: each check is a named method that returns its own refusals, and check only merges them; named intermediate values, no one-liners.
- Python's paradigms: a TableRules subclass, plain functions, dict merging, isinstance for the date check.
- Parametrised tests: the due-date, limit, membership and no-first-day cases are each one table of cases.
- Prior art: the rules follow Frappe's tutorial and ERPNext/Odoo's separate due date. Cases they do not handle (membership edits after lending, concurrent saves) are left out and noted, and a loan with no first day is refused in one line.

## How it went

| Step | Attempt | Result |
|------|---------|--------|
| dialogue_analyst | 1 | passed |
| dialogue_planner | 1 | passed |
| dialogue_architect | 1 | passed |
| dialogue_check | 1 | passed |
| merge_questions | 1 | passed |
| dialogue_analyst | 2 | passed |
| dialogue_planner | 2 | passed |
| dialogue_architect | 2 | passed |
| dialogue_check | 2 | passed |
| dialogue_analyst | 3 | passed |
| dialogue_planner | 3 | passed |
| dialogue_architect | 3 | passed |
| dialogue_check | 3 | passed |
| dialogue_analyst | 4 | passed |
| dialogue_planner | 4 | passed |
| dialogue_architect | 4 | passed |
| dialogue_check | 4 | passed |
| dialogue_analyst | 5 | passed |
| dialogue_planner | 5 | passed |
| dialogue_architect | 5 | passed |
| dialogue_check | 5 | passed |
| recheck_plan | 1 | passed |
| baseline | 1 | passed |
| write_tests | 1 | passed |
| red | 1 | passed |
| build | 1 | question |
| build | 2 | passed |
| test | 1 | check: tests_pass (failed: tests.test_rules::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[open], tests.test_rules::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[a-sent-due-date-is-kept], tests.test_rules::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[closed], tests.test_rules::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[after-the-admin-sets-7-days], tests.test_rules::test_a_tenant_with_no_settings_row_lends_for_the_declared_14_days and 10 more) |
| build | 3 | check: verdict (tests/test_rules.py lend_step (line 52) builds the loan's address from str(answer.json['state']['key']), but bttr's create answers state.key as a mapping such…) |
| mend_tests | 1 | passed |
| test | 2 | check: tests_pass (failed: tests.test_rules::test_a_loan_with_no_first_day_is_refused[edit]) |
| test | 3 | passed |
| architecture_review | 1 | passed |
| document | 1 | passed |
| converge | 1 | passed |
| retro | 1 | passed |
| finish | 1 | passed |

**Outcome: accepted.** the tests pass and the review found the result matches the request, the plan and the ideals

## The review: accept

- Every file the plan names was changed as planned: the declaration, the 21 regenerated migration files (spot-checked against the orchestrator's measured output, trailing spaces included, with no 0005 left), rules.py, app.ini.example, the fixture, the README, the migrations README, the CHANGELOG and the backlog.
- All test cases the plan lists for due dates, the limit, memberships, no first day and both refusals at once are present, and the full suite passes: 66 tests.
- The rule's own 'needs a first day' message is never reached or tested, because bttr refuses a range with no start on an edit first. Decide at merge whether to ask bttr_erp to refuse it on a create too and then remove the branch, as the backlog proposes.
- tests/test_rules.py builds its cases from positional tuples, with an EDIT marker, index references to earlier steps and None placeholders. To read a case you must count positions; give lends and edits small named step types, as the backlog already suggests.

## Sprint review

For the operator at merge: what to take into the next request.

### Unbuilt

- none

### Requirement changes proposed

- none

### Ideals reported broken

- Code a competent newcomer can read top to bottom (ideal 2): tests/test_rules.py's run() reads steps as positional tuples, with an EDIT sentinel, made[which] index references and None placeholders, so a case such as (EDIT, 1, "[2026-11-26,)", OVER) can only be followed by counting positions.

### Implementation details

- tests/test_rules.py 'No first day' edit case asserts bttr's own refusal '/values/valid: needs a start date' instead of the plan's 'needs a first day', because bttr refuses an edited range with no start before the rule runs; the loan is still refused at the planned field.
- bttr_library/rules.py keeps the planned 'needs a first day' branch of LoanRules.not_a_member, but it is now unreachable (bttr refuses on an edit first; the database's NOT NULL on due_on refuses on a create) and no test exercises it; the backlog records asking bttr_erp to refuse a missing start on a create and then dropping the branch.
- The fixture's genre comment lost one alignment space; test_pages.py splits the library_settings comment over two lines; the backlog gains extra warnings and suggestions beyond the planned notes.
- The declaration's due_on comment line and the generated summary-view lines exceed the line length; they are what the plan specified or the designer's output, so they are smells only.

### Architect's warnings

- A loan with no first day is refused by bttr on an edit and at /values/due_on on a create, so `LoanRules.not_a_member`'s 'needs a first day' branch in bttr_library/rules.py cannot be reached and the create refusal names a field the form does not require; ask bttr_erp to refuse an empty start on a create as it does on an edit, then delete the branch.

### Architect's suggestions

- Ask bttr_erp for a loud failure or a startup line when app.ini lacks bttr.rules, since without it the app lends with no limit and says nothing (rules.md section 8; B6).
- In bttr_library/rules.py, name bttr's key `loan_uid` once instead of spelling it in two places, so a change in how bttr names keys is one edit (B1).
- In tests/test_rules.py, give lend and edit steps small named types instead of positional tuples and `made[which]` lookups by index (the readability ideal).
- Have tests/test_overlap.py `post_loan` call conftest's `lend`, and move the before-and-after `list_keys` check it shares with test_rules.py `lend_step` into tests/conftest.py.
- In tests/test_rules.py `copy_loans`, stop finding a copy's book by splitting its fixture name at '-'; pass the book or look it up in a map, as test_overlap.py does.

## What changed

Run L3 adds Springfield's lending rules, applied on every save by bttr_library/rules.py. The admin sets the loan period and loan limit in a settings table with one row per tenant; a tenant with no row gets 14 days and 5 loans. Librarians record each patron's memberships, which cover their first and last day. A new loan gets a required due_on, its first day plus the loan period, unless one is sent. A patron's open loans (blank To, overdue or not) must stay within the limit, and returned loans take no place. A loan's first day must fall inside a membership of its patron, and a loan with no first day is refused. Springfield's fixture gains its settings row, two memberships and the due dates the rule gives its loans. app.ini.example gains the bttr.rules line, which an existing app.ini must copy in, or the app runs with no rules and nothing reports it. The migrations are regenerated from scratch: 21 files, with 0005-label-copy-and-2-more gone and copy and hold carrying their labels from 0003. A database made before this run must be dropped, recreated and migrated again. The factory's test run passed (66 passed, 2 warnings). The run added 221 test lines against a budget of 300, cut none, and deleted no test files. Coverage fell from 100.0% to 90.5%, more than one point, so the new rule paths are not all exercised. Ten generated SQL lines exceed the 120-character limit; they are the designer's output and are left as written. The operator should compare the regenerated migrations byte for byte against the measured output at merge.

## Smells

Measured by the factory and reported, never a reason a step went back: tidy them at merge or in a later tidy.

- build (attempt 2), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: README.md:45 (121), bttr_library/declaration.yaml:51 (162), bttr_library/migrations/0001-library_settings.down.sql:1 (247), bttr_library/migrations/0001-library_settings.up.sql:1 (247), bttr_library/migrations/0002-membership.down.sql:1 (246), bttr_library/migrations/0002-membership.up.sql:1 (246), bttr_library/migrations/0002-membership.up.sql:14 (127), bttr_library/migrations/0002-membership.up.sql:15 (137), bttr_library/migrations/0002-membership.up.sql:18 (164), bttr_library/migrations/0002-membership.up.sql:21 (1284), bttr_library/migrations/0002-membership.up.sql:22 (146), bttr_library/migrations/0003-copy.up.sql:19 (453), bttr_library/migrations/0003-hold.up.sql:20 (658), bttr_library/migrations/0003-hold.up.sql:21 (234), bttr_library/migrations/0004-loan.up.sql:24 (896), bttr_library/migrations/0004-loan.up.sql:25 (342), bttr_library/migrations/last-generated.yaml:51 (162)
- test (attempt 3), coverage_holds: coverage 100.0% before, 90.5% after (-9.5); it fell by more than 1 points; most: 

## What the factory measured

- The tests after the build, as the factory ran them (test, attempt 3): passed. The test command's last line: `66 passed, 2 warnings in 30.88s`
- Lines of tests this run added: 221; the codebase's budget for one run: 300, so within it.
- Lines of tests this run removed or rewrote: 5; test files deleted: none. A test cut removes lines: none were cut only if this is 0.
- Smells found: build (attempt 2), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: README.md:45 (121), bttr_library/declaration.yaml:51 (162), bttr_library/migrations/0001-library_settings.down.sql:1 (247), bttr_library/migrations/0001-library_settings.up.sql:1 (247), bttr_library/migrations/0002-membership.down.sql:1 (246), bttr_library/migrations/0002-membership.up.sql:1 (246), bttr_library/migrations/0002-membership.up.sql:14 (127), bttr_library/migrations/0002-membership.up.sql:15 (137), bttr_library/migrations/0002-membership.up.sql:18 (164), bttr_library/migrations/0002-membership.up.sql:21 (1284), bttr_library/migrations/0002-membership.up.sql:22 (146), bttr_library/migrations/0003-copy.up.sql:19 (453), bttr_library/migrations/0003-hold.up.sql:20 (658), bttr_library/migrations/0003-hold.up.sql:21 (234), bttr_library/migrations/0004-loan.up.sql:24 (896), bttr_library/migrations/0004-loan.up.sql:25 (342), bttr_library/migrations/last-generated.yaml:51 (162); test (attempt 3), coverage_holds: coverage 100.0% before, 90.5% after (-9.5); it fell by more than 1 points; most: 
- Coverage: 100.0% before, 90.5% after (-9.5).

## Coverage

Coverage: 100.0% before, 90.5% after (-9.5).

## The tests before and after the build

### Before the build

```text
EEEEEEEEEEEEEFEEEEEEEEEEEEEEEEEEEE                                       [100%]
==================================== ERRORS ====================================
_____ ERROR at setup of test_the_first_load_loads_every_row_and_skips_none _____

request = <SubRequest 'bttr_settings' for <Function test_the_first_load_loads_every_row_and_skips_none>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_659847284fc3?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
___ ERROR at setup of test_a_second_load_skips_every_row_and_keeps_the_keys ____

request = <SubRequest 'bttr_settings' for <Function test_a_second_load_skips_every_row_and_keeps_the_keys>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_0f5b816d5252?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
_________ ERROR at setup of test_the_loan_still_out_has_an_open_range __________

request = <SubRequest 'bttr_settings' for <Function test_the_loan_still_out_has_an_open_range>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_00efe8cba48d?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
_ ERROR at setup of test_each_fixture_loan_is_due_its_first_day_plus_springfields_21_days[ended] _

request = <SubRequest 'bttr_settings' for <Function test_each_fixture_loan_is_due_its_first_day_plus_springfields_21_days[ended]>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_ef393b1f0792?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTT
… 1005 lines left out …
rary-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
_____ ERROR at setup of test_a_patron_with_no_membership_is_refused_a_loan _____

request = <SubRequest 'bttr_settings' for <Function test_a_patron_with_no_membership_is_refused_a_loan>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_0bb60a5dd07b?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
______ ERROR at setup of test_a_loan_with_no_first_day_is_refused[create] ______

request = <SubRequest 'bttr_settings' for <Function test_a_loan_with_no_first_day_is_refused[create]>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_051447047857?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
_______ ERROR at setup of test_a_loan_with_no_first_day_is_refused[edit] _______

request = <SubRequest 'bttr_settings' for <Function test_a_loan_with_no_first_day_is_refused[edit]>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_a3a65bfa64cd?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
_ ERROR at setup of test_a_loan_over_the_limit_and_outside_a_membership_is_refused_at_both_fields _

request = <SubRequest 'bttr_settings' for <Function test_a_loan_over_the_limit_and_outside_a_membership_is_refused_at_both_fields>>
bttr_database_url = 'postgresql+psycopg://bttr@/t_4c5f89bad4da?host=/tmp/pg_6wbevi4'
bttr_migrations = 'bttr_library:migrations'

    @pytest.fixture
    def bttr_settings(request, bttr_database_url, bttr_migrations):
        """The app's settings for the test. The cookie goes over plain HTTP, since WebTest sends no HTTPS.
    
        `bttr_rules` is read through `request`, not as a parameter: a test module that imports the plugin's fixtures by
        name, instead of `pytest_plugins`, may leave it out, and then has no rules, its default."""
        settings = {"sqlalchemy.url": bttr_database_url, SECRET: TEST_SECRET, SECURE: "false"}
        if bttr_migrations is not None:
            settings[MIGRATIONS] = bttr_migrations
>       app_rules = _rules_named(request)
                    ^^^^^^^^^^^^^^^^^^^^^

../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:160: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
../../../projects/2026_projects/src/bttr_erp/bttr_erp/testing.py:169: in _rules_named
    return request.getfixturevalue("bttr_rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:39: in bttr_rules
    return example_setting("bttr.rules")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/conftest.py:27: in example_setting
    return ini["app:main"][name]
           ^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <Section: app:main>, key = 'bttr.rules'

    def __getitem__(self, key):
        if not self._parser.has_option(self._name, key):
>           raise KeyError(key)
E           KeyError: 'bttr.rules'

../../codebases/bttr_library-d718aaab/.local/share/uv/python/cpython-3.13.14-linux-x86_64-gnu/lib/python3.13/configparser.py:1285: KeyError
=================================== FAILURES ===================================
_____________________ test_every_declared_table_has_a_case _____________________

    def test_every_declared_table_has_a_case():
        # genre: test_genre.py
        # library_settings: Springfield's fixture holds its one row, so a second create is a 409 (settings.md section 6);
        # test_rules.py edits it
>       assert set(declared_tables()) == {case[0] for case in CASES} | {"genre", "library_settings"}
E       AssertionError: assert {'author', 'b..., 'hold', ...} == {'author', 'b..., 'hold', ...}
E         
E         Extra items in the right set:
E         'membership'
E         'library_settings'
E         Use -v to get more diff

tests/test_pages.py:56: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/135/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/135/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_pages.py::test_every_declared_table_has_a_case - AssertionE...
ERROR tests/test_fixture.py::test_the_first_load_loads_every_row_and_skips_none
ERROR tests/test_fixture.py::test_a_second_load_skips_every_row_and_keeps_the_keys
ERROR tests/test_fixture.py::test_the_loan_still_out_has_an_open_range - KeyE...
ERROR tests/test_fixture.py::test_each_fixture_loan_is_due_its_first_day_plus_springfields_21_days[ended]
ERROR tests/test_fixture.py::test_each_fixture_loan_is_due_its_first_day_plus_springfields_21_days[still-out]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[author]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[book]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[patron]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[book_author]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[copy]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[hold]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[membership]
ERROR tests/test_pages.py::test_a_librarian_adds_a_row_and_reads_its_page[loan]
ERROR tests/test_pages.py::test_a_loan_entered_from_and_to_on_its_page_is_listed_with_both_days
ERROR tests/test_rules.py::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[open]
ERROR tests/test_rules.py::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[a-sent-due-date-is-kept]
ERROR tests/test_rules.py::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[closed]
ERROR tests/test_rules.py::test_a_new_loan_is_due_its_first_day_plus_the_loan_period[after-the-admin-sets-7-days]
ERROR tests/test_rules.py::test_a_tenant_with_no_settings_row_lends_for_the_declared_14_days
ERROR tests/test_rules.py::test_a_patrons_open_loans_stay_within_the_limit[a-second-open-loan-stands]
ERROR tests/test_rules.py::test_a_patrons_open_loans_stay_within_the_limit[a-third-open-loan-is-refused]
ERROR tests/test_rules.py::test_a_patrons_open_loans_stay_within_the_limit[a-closed-loan-at-the-limit-stands]
ERROR tests/test_rules.py::test_a_patrons_open_loans_stay_within_the_limit[closed-loans-take-no-place]
ERROR tests/test_rules.py::test_a_patrons_open_loans_stay_within_the_limit[reopening-a-returned-loan-at-the-limit-is-refused]
ERROR tests/test_rules.py::test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers[its-first-day]
ERROR tests/test_rules.py::test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers[its-last-day]
ERROR tests/test_rules.py::test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers[the-day-before]
ERROR tests/test_rules.py::test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers[the-day-after]
ERROR tests/test_rules.py::test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers[another-patrons-membership-does-not-count]
ERROR tests/test_rules.py::test_a_patron_with_no_membership_is_refused_a_loan
ERROR tests/test_rules.py::test_a_loan_with_no_first_day_is_refused[create]
ERROR tests/test_rules.py::test_a_loan_with_no_first_day_is_refused[edit] - K...
ERROR tests/test_rules.py::test_a_loan_over_the_limit_and_outside_a_membership_is_refused_at_both_fields
1 failed, 2 warnings, 33 errors in 3.71s
```

### After the build

```text
..................................................................       [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/135/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/135/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.13.14-final-0 _______________

Coverage JSON written to file coverage.json
66 passed, 2 warnings in 30.88s
```

## Time and cost

| Step | Attempt | Model | Outcome | Minutes | Cost |
|------|---------|-------|---------|---------|------|
| dialogue_analyst | 1 | standard | passed | 1.3 | $0.56 |
| dialogue_planner | 1 | standard | passed | 2.8 | $0.92 |
| dialogue_architect | 1 | standard | passed | 1.5 | $0.67 |
| dialogue_check | 1 | standard | passed | 2.0 | $0.77 |
| merge_questions | 1 | middle | passed | 0.1 | $0.03 |
| dialogue_analyst | 2 | standard | passed | 0.4 | $0.32 |
| dialogue_planner | 2 | standard | passed | 2.6 | $0.98 |
| dialogue_architect | 2 | standard | passed | 0.7 | $0.44 |
| dialogue_check | 2 | standard | passed | 1.1 | $0.62 |
| dialogue_analyst | 3 | standard | passed | 0.2 | $0.30 |
| dialogue_planner | 3 | standard | passed | 1.4 | $0.60 |
| dialogue_architect | 3 | standard | passed | 1.0 | $0.55 |
| dialogue_check | 3 | standard | passed | 2.3 | $1.04 |
| dialogue_analyst | 4 | standard | passed | 0.2 | $0.31 |
| dialogue_planner | 4 | standard | passed | 1.7 | $0.69 |
| dialogue_architect | 4 | standard | passed | 1.0 | $0.57 |
| dialogue_check | 4 | standard | passed | 0.8 | $0.55 |
| dialogue_analyst | 5 | standard | passed | 0.1 | $0.32 |
| dialogue_planner | 5 | standard | passed | 1.3 | $0.61 |
| dialogue_architect | 5 | standard | passed | 0.4 | $0.46 |
| dialogue_check | 5 | standard | passed | 1.2 | $0.76 |
| recheck_plan | 1 | standard | passed | 0.2 | $0.19 |
| baseline | 1 | - | passed | 0.3 | $0.00 |
| write_tests | 1 | standard | passed | 3.1 | $1.07 |
| red | 1 | - | passed | 0.1 | $0.00 |
| build | 1 | standard | question | 1.0 | $0.67 |
| build | 2 | standard | passed | 2.1 | $0.99 |
| test | 1 | - | check | 0.5 | $0.00 |
| build | 3 | standard | check | 0.7 | $0.65 |
| mend_tests | 1 | standard | passed | 0.3 | $0.23 |
| test | 2 | - | check | 0.5 | $0.00 |
| test | 3 | - | passed | 0.5 | $0.00 |
| architecture_review | 1 | standard | passed | 1.2 | $0.68 |
| document | 1 | light | passed | 0.2 | $0.01 |
| converge | 1 | standard | passed | 0.8 | $0.79 |
| retro | 1 | light | passed | 1.5 | $0.02 |
| finish | 1 | - | passed | 0.0 | $0.00 |

Total: 37.3 minutes of steps, $17.38.
Waiting for the operator, and between steps: 13.1 minutes.
The dialogue's speakers: $12.04 in all, the sum of their rows above.

## Commits on the run's branch

- `1e57cfd Plan: Run L3: the library's rules`
- `442f866 Tests: The tests check that a new loan's due_on is its first day plus…`
- `3e0f843 Needs me: Run L3: the library's rules`
- `8b54d3f Build, finished by the orchestrator on the operator's word ("A", fix and resume)`
- `6686c69 Resumed at test`
- `fd8d14c Backlog: A well-bounded change: every reading of the driver's range…`
- `d82ba69 Docs: Run L3 adds Springfield's lending rules, applied on every save…`
- `a2e7755 Retro: Run L3 converged to 66 passing tests in 35.8 minutes and…`
