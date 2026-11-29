# Run 147: accepted

*A change run, started 2026-11-29 20:23 UTC, took 44m 22s, an estimated $11.82 of agent time.*

## The request

Run L6, numbered memberships: each membership a librarian makes gets the next number of Springfield's series, LMS-00001, LMS-00002 and on, shown wherever the membership is named and searchable, as Frappe's Library Management tutorial names Library Membership LMS.##### (bttr_erp's requirements/acceptance-targets.md, Phase 1). Settled from the record, quoted from requirements/rulings.md's last line (the orchestrator's reading of the tutorial and the operator's rulings, not his pick): 'LMS- and five digits, with no year (the tutorial has none) and gaps allowed ... Adding the series to the existing membership table regenerates the library's migrations (rulings.md, 2026-11-28: "regenerated from scratch"), as bttr_erp's designer requires'. Depends on bttr_erp's docs: docs/guide/declaring-a-table.md section 7, 'A numbered row' (run 146), docs/guide/fixtures.md (fixture rows are numbered in load order; a fixture that writes the number is refused), docs/web-pages.md. The memberships' label keeps naming the patron and the dates beside the number. Update README.md (the demo database is recreated, since the migrations are regenerated). Not in this run, and nothing here should make them harder: draft and submitted memberships; numbering any other table.

## The dialogue

### Round 1

The analyst:

- Asked for a measurement (Q333): Run bttr_erp's designer from scratch (uv run python -m bttr_erp.design bttr_library/declaration.yaml <an empty folder>) on the library's declaration with one change: the membership table gains the column {name: number, series: {prefix: "LMS-", digits: 5}}, with gaps and yearly left to their defaults. Report: the list of files it writes, with their names; the membership table's CREATE statement, its numbering trigger and the unique index the trigger needs; the membership's summary view; and the new last-generated.yaml in full.
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). The declaration as committed, with `- {name: number, series: {prefix: "LMS-", digits: 5}}` added after membership's paid column (label left as [patron_uid, valid]); `uv run python -m bttr_erp.design bttr_library/declaration.yaml <an empty folder>`: exit 0, stderr only setuptools' pkg_resources warning. Files written (21): 0001-author.down.sql, 0001-author.up.sql, 0001-genre.down.sql, 0001-genre.up.sql, 0001-library_settings.down.sql, 0001-library_settings.up.sql, 0001-patron.down.sql, 0001-patron.up.sql, 0002-book.down.sql, 0002-book.up.sql, 0002-membership.down.sql, 0002-membership.up.sql, 0003-book_author.down.sql, 0003-book_author.up.sql, 0003-copy.down.sql, 0003-copy.up.sql, 0003-hold.down.sql, 0003-hold.up.sql, 0004-loan.down.sql, 0004-loan.up.sql, last-generated.yaml. Each block below is indented two spaces (not in the files).
The membership CREATE statement (0002-membership.up.sql):
  CREATE TABLE membership (
      membership_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      patron_uid UUID NOT NULL,
      paid BOOLEAN NOT NULL DEFAULT false,
      number TEXT NOT NULL,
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
The numbering trigger:
  CREATE TRIGGER "membership_number_series" BEFORE INSERT ON "public"."membership" FOR EACH ROW EXECUTE FUNCTION "public"."number_row"('number', 'LMS-', '5', 'all time', 'gaps');
The unique index it needs:
  CREATE UNIQUE INDEX "membership_number_series" ON "public"."membership" ("tenant_uid", "number");
The membership's summary view (note: with label [patron_uid, valid] the number leads the label):
  CREATE VIEW summary_view__membership AS
  SELECT membership.membership_uid, membership.tenant_uid, membership.patron_uid, membership.paid, membership.number, membership.valid, membership.created_at, membership.updated_at, membership.created_by, membership.updated_by, membership.deleted_at, membership.deleted_by, nullif(concat_ws(' · ', nullif(concat_ws(' ', nullif(CAST(membership.number AS TEXT), '')), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CASE WHEN isempty(membership.valid) THEN public.label_text(membership.valid) WHEN (NOT ((lower_inf(membership.valid) OR isfinite(lower(membership.valid))) AND (upper_inf(membership.valid) OR isfinite(upper(membership.valid))))) THEN public.label_text(membership.valid) WHEN (NOT lower_inf(membership.valid) AND NOT upper_inf(membership.valid)) THEN to_char(lower(membership.valid), 'YYYY-MM-DD') || ' to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') WHEN NOT lower_inf(membership.valid) THEN 'from ' || to_char(lower(membership.valid), 'YYYY-MM-DD') WHEN NOT upper_inf(membership.valid) THEN 'to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') ELSE public.label_text(membership.valid) END, '')), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron"
  FROM membership LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = membership.patron_uid AND patron_1.tenant_uid = membership.tenant_uid;
last-generated.yaml in full:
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
  
    # A book's label stays title, so its Markdown description never becomes the label
    # (bttr_erp docs/guide/declaring-a-table.md section 4 step 4, and section 5 'A label').
    - name: book                      # a title the library holds
      archetype: entity
      label: title
      columns:
        - {name: title}
        - {name: isbn, optional: true}
        - {name: genre_uid, references: genre, optional: true}
        - {name: publisher, optional: true}
        - {name: description, text: markdown, optional: true}
        # uploaded on the book's form page; Springfield's fixture sets none (ruling of 2026-11-29). Optional, since a
        # required image would make the fixture refuse to load (declaring-a-table.md section 6).
        - {name: cover, image: true, optional: true}
        # a guest sees the book only when this is true (bttr_erp docs/guide/public-pages.md); off by default, as Frappe's
        # published is (ruling of 2026-11-29). Not optional, as membership.paid is not, so it is never unknown.
        - {name: published, type: BOOLEAN, default: "false"}
  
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
        - {name: phone, optional: true}
  
    # A loan is named by its copy and patron, "The Hobbit · 0001 · Ann Smith"; a hold by its book and patron,
    # "Pippi Longstocking · Ann Smith"; a copy by its book and barcode, "The Hobbit · 0001". A part through a reference
    # shows that row's whole label, set off by " · " (bttr_erp docs/guide/declaring-a-table.md, "A row's label").
    # The loan's label leaves out valid: its From and To are shown beside it.
    # A loan's due_on is its first day plus the tenant's loan_period_days, filled on a create by bttr_library/rules.py; it is due then, and out until its To is set.
    - name: loan                      # a copy out to a patron, for a span of days; two loans of one copy never overlap
      archetype: period-fact
      parent: copy
      label: [copy_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: due_on, type: DATE}
  
    - name: hold                      # a patron waiting for a book; the top-level list is the hold queue
      archetype: entity
      parent: book
      label: [book_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: note, optional: true}
  
    # Springfield's lending settings, one row per tenant, changed by its admins (bttr_erp docs/guide/settings.md)
    - name: library_settings
      archetype: entity
      one_per_tenant: true
      columns:
        - {name: loan_period_days, type: INTEGER, default: "14"}
        - {name: loan_limit, type: INTEGER, default: "5"}
      checks: {loan_period_days_positive: "loan_period_days > 0", loan_limit_positive: "loan_limit > 0"}
  
    # a patron's membership, from its first day to its last; two of one patron never overlap; a loan starts inside one
    - name: membership
      archetype: period-fact
      parent: patron
      label: [patron_uid, valid]
      columns:
        # paid: yes or no, typed as yes or no on the form page (Q315); not optional, so a membership is never
        # unknown. bttr_library/rules.py does not read it.
        - {name: paid, type: BOOLEAN, default: "false"}
        - {name: number, series: {prefix: "LMS-", digits: 5}}

The planner (aligned: no; how much dialogue this needs: Little: the rulings settle the number's form and the regeneration, and bttr_erp's docs settle the label, search and refusals, so nothing goes to the asker; two facts need measuring first: the designer's exact output, which the builder cannot produce, and the exception the fixture helper raises.):

- Asked for a measurement (Q334): Run bttr_erp's designer, `uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations`. First empty `bttr_library/migrations/` of everything but `README.md`. Then replace the `membership` entry in `bttr_library/declaration.yaml`, and the comment line above it, with exactly the YAML below. Leave the rest of the file as committed at 472bf34. Report: the exit code, stdout and stderr, and each file written, in full and byte for byte (every `.up.sql` and `.down.sql`, and `last-generated.yaml`). If the designer refuses `series` on a period fact, report its exact words. The YAML:
```
  # a patron's membership, from its first day to its last; two of one patron never overlap; a loan starts inside one.
  # Each is numbered by its tenant's series, LMS-00001, LMS-00002 and on, and named "<number> · <patron> · <first day>
  # to <last day>" (bttr_erp docs/guide/declaring-a-table.md, sections 4 and 7).
  - name: membership
    archetype: period-fact
    parent: patron
    label: [number, patron_uid, valid]
    columns:
      # Frappe's LMS.#####: no year, and gaps allowed (requirements/rulings.md, 2026-11-29, the orchestrator's reading).
      # bttr sets it on each insert; a save or a fixture that sends it is refused.
      - {name: number, series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}}
      # paid: yes or no, typed as yes or no on the form page (Q315); not optional, so a membership is never
      # unknown. bttr_library/rules.py does not read it.
      - {name: paid, type: BOOLEAN, default: "false"}
```
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). bttr_library/migrations/ emptied of all but README.md; the membership entry and the comment line above it replaced with exactly your YAML (membership is the file's last table; the rest as committed). `uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations`: exit 0. stderr: only setuptools' pkg_resources deprecation warning. series is accepted on the period fact (no refusal). stdout: wrote 0001-author.down.sql; wrote 0001-author.up.sql; wrote 0001-genre.down.sql; wrote 0001-genre.up.sql; wrote 0001-library_settings.down.sql; wrote 0001-library_settings.up.sql; wrote 0001-patron.down.sql; wrote 0001-patron.up.sql; wrote 0002-book.down.sql; wrote 0002-book.up.sql; wrote 0002-membership.down.sql; wrote 0002-membership.up.sql; wrote 0003-book_author.down.sql; wrote 0003-book_author.up.sql; wrote 0003-copy.down.sql; wrote 0003-copy.up.sql; wrote 0003-hold.down.sql; wrote 0003-hold.up.sql; wrote 0004-loan.down.sql; wrote 0004-loan.up.sql; wrote last-generated.yaml. No line of any written file ends in a space. Each file in full follows, each line indented two spaces (the indent is not in the files):
0001-author.down.sql:
  -- author: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__author;
  DROP TABLE author;
0001-author.up.sql:
  -- author: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE author (
      author_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      given_name TEXT NOT NULL,
      family_name TEXT NOT NULL,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT author_uid_tenant_unique UNIQUE (author_uid, tenant_uid)
  );
  COMMENT ON TABLE author IS 'bttr: label given_name family_name';
  CREATE VIEW summary_view__author AS
  SELECT author.author_uid, author.tenant_uid, author.given_name, author.family_name, author.created_at, author.updated_at, author.created_by, author.updated_by, author.deleted_at, author.deleted_by, nullif(concat_ws(' ', nullif(CAST(author.given_name AS TEXT), ''), nullif(CAST(author.family_name AS TEXT), '')), '') AS "$row_label"
  FROM author;
0001-genre.down.sql:
  -- genre: ref-data, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP TABLE genre;
0001-genre.up.sql:
  -- genre: ref-data, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE genre (
      genre_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      name TEXT NOT NULL,
      label TEXT NOT NULL,
      type TEXT,
      scope_uid UUID REFERENCES ref_data_scope (uid) ON DELETE RESTRICT,
      sort_order INTEGER NOT NULL DEFAULT 0,
      active BOOLEAN NOT NULL DEFAULT TRUE,
      retired BOOLEAN NOT NULL DEFAULT FALSE,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
  );
  CREATE UNIQUE INDEX genre_scope_unique ON genre (scope_uid, name, coalesce(type, '')) NULLS NOT DISTINCT;
0001-library_settings.down.sql:
  -- library_settings: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP TABLE library_settings;
0001-library_settings.up.sql:
  -- library_settings: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE library_settings (
      library_settings_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      loan_period_days INTEGER NOT NULL DEFAULT 14,
      loan_limit INTEGER NOT NULL DEFAULT 5,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT library_settings_uid_tenant_unique UNIQUE (library_settings_uid, tenant_uid),
      CONSTRAINT library_settings_loan_period_days_positive CHECK (loan_period_days > 0),
      CONSTRAINT library_settings_loan_limit_positive CHECK (loan_limit > 0)
  );
  CREATE UNIQUE INDEX library_settings_one_per_tenant ON library_settings (tenant_uid) WHERE deleted_at IS NULL;
0001-patron.down.sql:
  -- patron: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__patron;
  DROP TABLE patron;
0001-patron.up.sql:
  -- patron: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE patron (
      patron_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      given_name TEXT NOT NULL,
      family_name TEXT NOT NULL,
      email TEXT,
      phone TEXT,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT patron_uid_tenant_unique UNIQUE (patron_uid, tenant_uid)
  );
  CREATE TRIGGER "patron_record_history" AFTER INSERT OR UPDATE OR DELETE ON "public"."patron" FOR EACH ROW EXECUTE FUNCTION "public"."keep_record_history"();
  COMMENT ON TABLE patron IS 'bttr: label given_name family_name';
  CREATE VIEW summary_view__patron AS
  SELECT patron.patron_uid, patron.tenant_uid, patron.given_name, patron.family_name, patron.email, patron.phone, patron.created_at, patron.updated_at, patron.created_by, patron.updated_by, patron.deleted_at, patron.deleted_by, nullif(concat_ws(' ', nullif(CAST(patron.given_name AS TEXT), ''), nullif(CAST(patron.family_name AS TEXT), '')), '') AS "$row_label"
  FROM patron;
0002-book.down.sql:
  -- book: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__book;
  DROP TABLE book;
0002-book.up.sql:
  -- book: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE book (
      book_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      title TEXT NOT NULL,
      isbn TEXT,
      genre_uid UUID,
      publisher TEXT,
      description TEXT,
      cover UUID,
      published BOOLEAN NOT NULL DEFAULT false,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT book_uid_tenant_unique UNIQUE (book_uid, tenant_uid),
      CONSTRAINT book_genre_uid_fk FOREIGN KEY (genre_uid) REFERENCES genre (genre_uid),
      CONSTRAINT book_cover_tenant_fk FOREIGN KEY (cover, tenant_uid) REFERENCES file (file_uid, tenant_uid)
  );
  COMMENT ON COLUMN book.description IS 'bttr: markdown';
  COMMENT ON COLUMN book.cover IS 'bttr: image';
  COMMENT ON TABLE book IS 'bttr: label title';
  CREATE VIEW summary_view__book AS
  SELECT book.book_uid, book.tenant_uid, book.title, book.isbn, book.genre_uid, book.publisher, book.description, book.cover, book.published, book.created_at, book.updated_at, book.created_by, book.updated_by, book.deleted_at, book.deleted_by, nullif(concat_ws(' ', nullif(CAST(book.title AS TEXT), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(file_1.original_filename AS TEXT), '')), '') AS "$cover", genre_1.label AS "$genre"
  FROM book LEFT OUTER JOIN file AS file_1 ON file_1.file_uid = book.cover AND file_1.tenant_uid = book.tenant_uid LEFT OUTER JOIN genre AS genre_1 ON genre_1.genre_uid = book.genre_uid AND (genre_1.scope_uid IS NULL OR (EXISTS (SELECT *
  FROM ref_data_scope AS ref_data_scope_1
  WHERE ref_data_scope_1.uid = genre_1.scope_uid AND (ref_data_scope_1.tenant_uid IS NULL OR ref_data_scope_1.tenant_uid = book.tenant_uid))));
0002-membership.down.sql:
  -- membership: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__membership;
  DROP TABLE membership;
0002-membership.up.sql:
  -- membership: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE membership (
      membership_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      patron_uid UUID NOT NULL,
      number TEXT NOT NULL,
      paid BOOLEAN NOT NULL DEFAULT false,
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
  CREATE UNIQUE INDEX "membership_number_series" ON "public"."membership" ("tenant_uid", "number");
  CREATE TRIGGER "membership_number_series" BEFORE INSERT ON "public"."membership" FOR EACH ROW EXECUTE FUNCTION "public"."number_row"('number', 'LMS-', '5', 'all time', 'gaps');
  CREATE TRIGGER "membership_record_history" AFTER INSERT OR UPDATE OR DELETE ON "public"."membership" FOR EACH ROW EXECUTE FUNCTION "public"."keep_record_history"();
  COMMENT ON TABLE membership IS 'bttr: label number patron_uid valid';
  CREATE VIEW summary_view__membership AS
  SELECT membership.membership_uid, membership.tenant_uid, membership.patron_uid, membership.number, membership.paid, membership.valid, membership.created_at, membership.updated_at, membership.created_by, membership.updated_by, membership.deleted_at, membership.deleted_by, nullif(concat_ws(' · ', nullif(concat_ws(' ', nullif(CAST(membership.number AS TEXT), '')), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CASE WHEN isempty(membership.valid) THEN public.label_text(membership.valid) WHEN (NOT ((lower_inf(membership.valid) OR isfinite(lower(membership.valid))) AND (upper_inf(membership.valid) OR isfinite(upper(membership.valid))))) THEN public.label_text(membership.valid) WHEN (NOT lower_inf(membership.valid) AND NOT upper_inf(membership.valid)) THEN to_char(lower(membership.valid), 'YYYY-MM-DD') || ' to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') WHEN NOT lower_inf(membership.valid) THEN 'from ' || to_char(lower(membership.valid), 'YYYY-MM-DD') WHEN NOT upper_inf(membership.valid) THEN 'to ' || to_char(upper(membership.valid) - 1, 'YYYY-MM-DD') ELSE public.label_text(membership.valid) END, '')), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron"
  FROM membership LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = membership.patron_uid AND patron_1.tenant_uid = membership.tenant_uid;
0003-book_author.down.sql:
  -- book_author: link, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP TABLE book_author;
0003-book_author.up.sql:
  -- book_author: link, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE book_author (
      book_author_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      book_uid UUID NOT NULL,
      author_uid UUID NOT NULL,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT book_author_uid_tenant_unique UNIQUE (book_author_uid, tenant_uid),
      CONSTRAINT book_author_book_uid_tenant_fk FOREIGN KEY (book_uid, tenant_uid) REFERENCES book (book_uid, tenant_uid),
      CONSTRAINT book_author_author_uid_tenant_fk FOREIGN KEY (author_uid, tenant_uid) REFERENCES author (author_uid, tenant_uid)
  );
  CREATE UNIQUE INDEX book_author_membership_unique ON book_author (tenant_uid, book_uid, author_uid) WHERE deleted_at IS NULL;
0003-copy.down.sql:
  -- copy: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__copy;
  DROP TABLE copy;
0003-copy.up.sql:
  -- copy: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE copy (
      copy_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      book_uid UUID NOT NULL,
      barcode TEXT NOT NULL,
      shelf TEXT,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT copy_uid_tenant_unique UNIQUE (copy_uid, tenant_uid),
      CONSTRAINT copy_book_uid_tenant_fk FOREIGN KEY (book_uid, tenant_uid) REFERENCES book (book_uid, tenant_uid)
  );
  COMMENT ON TABLE copy IS 'bttr: label book_uid barcode';
  CREATE VIEW summary_view__copy AS
  SELECT copy.copy_uid, copy.tenant_uid, copy.book_uid, copy.barcode, copy.shelf, copy.created_at, copy.updated_at, copy.created_by, copy.updated_by, copy.deleted_at, copy.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy.barcode AS TEXT), '')), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), '') AS "$book"
  FROM copy LEFT OUTER JOIN book AS book_1 ON book_1.book_uid = copy.book_uid AND book_1.tenant_uid = copy.tenant_uid;
0003-hold.down.sql:
  -- hold: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__hold;
  DROP TABLE hold;
0003-hold.up.sql:
  -- hold: entity, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE hold (
      hold_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      book_uid UUID NOT NULL,
      patron_uid UUID NOT NULL,
      note TEXT,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT hold_uid_tenant_unique UNIQUE (hold_uid, tenant_uid),
      CONSTRAINT hold_book_uid_tenant_fk FOREIGN KEY (book_uid, tenant_uid) REFERENCES book (book_uid, tenant_uid),
      CONSTRAINT hold_patron_uid_tenant_fk FOREIGN KEY (patron_uid, tenant_uid) REFERENCES patron (patron_uid, tenant_uid)
  );
  COMMENT ON TABLE hold IS 'bttr: label book_uid patron_uid';
  CREATE VIEW summary_view__hold AS
  SELECT hold.hold_uid, hold.tenant_uid, hold.book_uid, hold.patron_uid, hold.note, hold.created_at, hold.updated_at, hold.created_by, hold.updated_by, hold.deleted_at, hold.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), '')), '') AS "$row_label", nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), '') AS "$book", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron"
  FROM hold LEFT OUTER JOIN book AS book_1 ON book_1.book_uid = hold.book_uid AND book_1.tenant_uid = hold.tenant_uid LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = hold.patron_uid AND patron_1.tenant_uid = hold.tenant_uid;
0004-loan.down.sql:
  -- loan: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  DROP VIEW summary_view__loan;
  DROP TABLE loan;
0004-loan.up.sql:
  -- loan: period-fact, generated by bttr_erp.design. Edit the .up.sql freely until it is applied: python -m bttr_erp.migrate refuses an applied file whose text has changed, and never runs a .down.sql. A rerun never overwrites an edited file.
  CREATE TABLE loan (
      loan_uid UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      tenant_uid UUID NOT NULL REFERENCES tenant (tenant_uid) ON DELETE RESTRICT,
      copy_uid UUID NOT NULL,
      patron_uid UUID NOT NULL,
      due_on DATE NOT NULL,
      valid DATERANGE NOT NULL,
      created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
      created_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      updated_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      deleted_at TIMESTAMPTZ,
      deleted_by UUID REFERENCES app_user (app_user_uid) ON DELETE SET NULL,
      CONSTRAINT loan_uid_tenant_unique UNIQUE (loan_uid, tenant_uid),
      CONSTRAINT loan_copy_uid_tenant_fk FOREIGN KEY (copy_uid, tenant_uid) REFERENCES copy (copy_uid, tenant_uid),
      CONSTRAINT loan_no_overlap EXCLUDE USING gist (tenant_uid WITH =, copy_uid WITH =, valid WITH &&) WHERE (deleted_at IS NULL),
      CONSTRAINT loan_valid_not_empty CHECK (NOT isempty(valid)),
      CONSTRAINT loan_patron_uid_tenant_fk FOREIGN KEY (patron_uid, tenant_uid) REFERENCES patron (patron_uid, tenant_uid)
  );
  CREATE TRIGGER "loan_record_history" AFTER INSERT OR UPDATE OR DELETE ON "public"."loan" FOR EACH ROW EXECUTE FUNCTION "public"."keep_record_history"();
  COMMENT ON TABLE loan IS 'bttr: label copy_uid patron_uid';
  CREATE VIEW summary_view__loan AS
  SELECT loan.loan_uid, loan.tenant_uid, loan.copy_uid, loan.patron_uid, loan.due_on, loan.valid, loan.created_at, loan.updated_at, loan.created_by, loan.updated_by, loan.deleted_at, loan.deleted_by, nullif(concat_ws(' · ', nullif(nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), ''), ''), nullif(nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), ''), '')), '') AS "$row_label", nullif(concat_ws(' · ', nullif(nullif(concat_ws(' ', nullif(CAST(book_1.title AS TEXT), '')), ''), ''), nullif(concat_ws(' ', nullif(CAST(copy_1.barcode AS TEXT), '')), '')), '') AS "$copy", nullif(concat_ws(' ', nullif(CAST(patron_1.given_name AS TEXT), ''), nullif(CAST(patron_1.family_name AS TEXT), '')), '') AS "$patron"
  FROM loan LEFT OUTER JOIN copy AS copy_1 ON copy_1.copy_uid = loan.copy_uid AND copy_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN book AS book_1 ON book_1.book_uid = copy_1.book_uid AND book_1.tenant_uid = loan.tenant_uid LEFT OUTER JOIN patron AS patron_1 ON patron_1.patron_uid = loan.patron_uid AND patron_1.tenant_uid = loan.tenant_uid;
last-generated.yaml:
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
  
    # A book's label stays title, so its Markdown description never becomes the label
    # (bttr_erp docs/guide/declaring-a-table.md section 4 step 4, and section 5 'A label').
    - name: book                      # a title the library holds
      archetype: entity
      label: title
      columns:
        - {name: title}
        - {name: isbn, optional: true}
        - {name: genre_uid, references: genre, optional: true}
        - {name: publisher, optional: true}
        - {name: description, text: markdown, optional: true}
        # uploaded on the book's form page; Springfield's fixture sets none (ruling of 2026-11-29). Optional, since a
        # required image would make the fixture refuse to load (declaring-a-table.md section 6).
        - {name: cover, image: true, optional: true}
        # a guest sees the book only when this is true (bttr_erp docs/guide/public-pages.md); off by default, as Frappe's
        # published is (ruling of 2026-11-29). Not optional, as membership.paid is not, so it is never unknown.
        - {name: published, type: BOOLEAN, default: "false"}
  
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
        - {name: phone, optional: true}
  
    # A loan is named by its copy and patron, "The Hobbit · 0001 · Ann Smith"; a hold by its book and patron,
    # "Pippi Longstocking · Ann Smith"; a copy by its book and barcode, "The Hobbit · 0001". A part through a reference
    # shows that row's whole label, set off by " · " (bttr_erp docs/guide/declaring-a-table.md, "A row's label").
    # The loan's label leaves out valid: its From and To are shown beside it.
    # A loan's due_on is its first day plus the tenant's loan_period_days, filled on a create by bttr_library/rules.py; it is due then, and out until its To is set.
    - name: loan                      # a copy out to a patron, for a span of days; two loans of one copy never overlap
      archetype: period-fact
      parent: copy
      label: [copy_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: due_on, type: DATE}
  
    - name: hold                      # a patron waiting for a book; the top-level list is the hold queue
      archetype: entity
      parent: book
      label: [book_uid, patron_uid]
      columns:
        - {name: patron_uid, references: patron}
        - {name: note, optional: true}
  
    # Springfield's lending settings, one row per tenant, changed by its admins (bttr_erp docs/guide/settings.md)
    - name: library_settings
      archetype: entity
      one_per_tenant: true
      columns:
        - {name: loan_period_days, type: INTEGER, default: "14"}
        - {name: loan_limit, type: INTEGER, default: "5"}
      checks: {loan_period_days_positive: "loan_period_days > 0", loan_limit_positive: "loan_limit > 0"}
  
    # a patron's membership, from its first day to its last; two of one patron never overlap; a loan starts inside one.
    # Each is numbered by its tenant's series, LMS-00001, LMS-00002 and on, and named "<number> · <patron> · <first day>
    # to <last day>" (bttr_erp docs/guide/declaring-a-table.md, sections 4 and 7).
    - name: membership
      archetype: period-fact
      parent: patron
      label: [number, patron_uid, valid]
      columns:
        # Frappe's LMS.#####: no year, and gaps allowed (requirements/rulings.md, 2026-11-29, the orchestrator's reading).
        # bttr sets it on each insert; a save or a fixture that sends it is refused.
        - {name: number, series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}}
        # paid: yes or no, typed as yes or no on the form page (Q315); not optional, so a membership is never
        # unknown. bttr_library/rules.py does not read it.
        - {name: paid, type: BOOLEAN, default: "false"}
- Asked for a measurement (Q335): Use a library test database migrated from the regenerated set above. In a pytest test on bttr_erp's plugin, make a person with `signed_in(role="admin")`. Write a fixture file to tmp_path holding `patron` row `pat: {given_name: Pat, family_name: Lee}` and `membership` row `mine: {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}`. Call `bttr_load_fixture(path, tenant=person.tenant, as_email=person.email)` on it. Report: the class of the exception raised, with its import path (e.g. `bttr_erp.x.Y`); `str()` of it, exactly; and how many rows a JSON GET of `/tenant/<t>/patron` lists afterwards (expected 0).
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). The regenerated set from Q334 (the library's migrations folder, which the plugin migrates). A pytest test on the plugin: `person = signed_in(role="admin")`; a fixture file in tmp_path with patron pat {given_name: Pat, family_name: Lee} and membership mine {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}; `bttr_load_fixture(path, tenant=person.tenant, as_email=person.email)` raised class `bttr_erp.repo.refusal.Refusal`; str() exactly: 'membership mine: public.membership: number is set by the layer'. A JSON GET of /tenant/<t>/patron afterwards lists 0 rows ($total 0): the whole load rolled back.

The architect:

- A note for the planner: bttr_library/declaration.yaml: the series column can be written in the plan now from declaring-a-table.md section 7, `{name: number, series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}}`; measurement 1 is needed only for the migrations the designer writes, not for the declaration.
- A note for the planner: bttr_library/declaration.yaml: declare membership's label as `[number, patron_uid, valid]` rather than relying on section 4's rule that a numbered row's label is led by its number, so the label reads whole in the declaration (ideal: code read top to bottom).
- A note for the planner: Section 7 refuses a series only on ref-data, a link and a file, so a period fact takes one as documented; word the planned 'bttr_erp lacks' entry about period facts only if measurement 1 shows something the docs do not say.
- A note for the planner: tests/test_numbers.py would write Ann's memberships address a fourth time (already in tests/test_fields.py `anns_memberships`, the L4 backlog suggestion); move it to tests/conftest.py beside `loans_of` in this run and close that entry.
- A note for the planner: tests/test_numbers.py tests 2 (`json`) and 5 (`create`) add a sixth copy of the save-then-find-the-new-key pattern, and 5 (`edit`) restates tests/test_rules.py `assert_refused`/`edit_refused`; build the backlog's `add_row(app, path, values)` and share `assert_refused` through tests/conftest.py, closing that entry instead of growing it.
- A note for the planner: tests/test_labels.py: since the plan adds three cases to both `CASES` and `IDS`, take the L2 backlog tidy (one `pytest.param(..., id=...)` per case, drop `IDS`) in the same edit and close it.
- A note for the planner: README.md and the comment above membership in bttr_library/declaration.yaml should not both quote Springfield's label `LMS-00001 · Ann Smith · …` (the L2 backlog warning on comments drifting from springfield.yaml); keep the example in one place.
- A note for the planner: Drop the planned tidy 'a different number format is refused once the table exists': it restates bttr_erp's section 7 and its own backlog item, and costs the library nothing it does not already know.

The plan check:

- Asked for a measurement (Q336): On this checkout as it is now (membership has no number column), signed in as a Springfield admin: POST /tenant/<t>/patron/<ann>/membership/@@form with JSON {"values": {"valid": "[2028-01-01,2029-01-01)", "number": "LMS-99999"}}. Record the status, kind, and the exact text of fields["/values/number"].
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). The checkout as it is (membership has no number column), the library's `librarian` fixture (a Springfield admin with springfield.yaml loaded): JSON POST /tenant/<t>/patron/<ann>/membership/@@form with {"values": {"valid": "[2028-01-01,2029-01-01)", "number": "LMS-99999"}}: status 400, kind 'validation', fields["/values/number"] exactly 'is not a field of public.membership' (message: 'the form of public.membership: /values/number is not a field of public.membership').
- Asked for a measurement (Q337): With membership declared as a period-fact under patron with the column {name: number, series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}} and migrations regenerated, signed in as a Springfield admin: POST /tenant/<t>/patron/<ann>/membership/@@form with JSON {"values": {"valid": "[2028-01-01,2029-01-01)", "number": "LMS-99999"}}. Record the status, kind, and the exact text of fields["/values/number"].
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). Membership declared as in Q334 (period-fact under patron, number with series {prefix: "LMS-", digits: 5, yearly: false, gaps: true}), migrations regenerated, the `librarian` fixture (a Springfield admin, springfield.yaml loaded): the same JSON POST: status 400, kind 'validation', fields["/values/number"] exactly 'is server-managed, so it is not sent' (message: 'the form of public.membership: /values/number is server-managed, so it is not sent').
- Asked for a measurement (Q338): On this checkout as it is now (membership has no number column): bttr_load_fixture of a file holding patron pat {given_name: P, family_name: Q} and membership mine {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}, into a tenant from signed_in(role="admin"). Record the exception class and its full str().
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). The checkout as it is (no number column): the same fixture (patron pat {given_name: Pat, family_name: Lee}, membership mine with number: MINE) loaded into a tenant from signed_in(role="admin"): class `bttr_erp.repo.refusal.Refusal`; full str(): 'membership mine: public.membership: number is not a column of public.membership'. The patron list afterwards: 0 rows.
- Asked for a measurement (Q339): With membership declared with the series column number {prefix: "LMS-", digits: 5, yearly: false, gaps: true}: the same bttr_load_fixture of patron pat {given_name: P, family_name: Q} and membership mine {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}. Record the exception class and its full str().
  The same as another agent's question: merged into Q335 and answered there, once.
- Asked for a measurement (Q340): With membership declared with the series column number {prefix: "LMS-", digits: 5, yearly: false, gaps: true}: GET /tenant/<t>/patron/<ann>/membership/@@form with Accept application/json. Record the whole document, and the key under which number is listed as server-managed.
  Answered by the orchestrator: Measured 2026-11-29 on scratch copies of bttr_library at 472bf34 with bttr_erp at 7fbfbec (PostgreSQL 18, the plugin's own throwaway cluster). Membership with the series column as in Q334, migrations regenerated, the `librarian` fixture: GET /tenant/<t>/patron/<ann>/membership/@@form with Accept application/json. number is not among `fields`; it is listed under the key `not_sent` as {"name": "number", "why": "server-managed"}, and it is in neither schema's properties. The whole document (one line, as returned):
  {"form": null, "table": "public.membership", "key": ["membership_uid"], "fields": [{"name": "paid", "type": "boolean", "required": false, "default": "false", "reference": null, "rules": {}, "conditions": {}, "text": null, "image": false}, {"name": "valid", "type": "daterange", "required": true, "default": null, "reference": null, "rules": {}, "conditions": {}, "text": null, "image": false}], "not_sent": [{"name": "membership_uid", "why": "identity"}, {"name": "tenant_uid", "why": "server-managed"}, {"name": "patron_uid", "why": "wired-by-server"}, {"name": "number", "why": "server-managed"}, {"name": "created_at", "why": "server-managed"}, {"name": "updated_at", "why": "server-managed"}, {"name": "created_by", "why": "server-managed"}, {"name": "updated_by", "why": "server-managed"}, {"name": "deleted_at", "why": "server-managed"}, {"name": "deleted_by", "why": "server-managed"}, {"name": "$row_label", "why": "computed"}, {"name": "$patron", "why": "computed"}, {"name": "$created_by", "why": "computed"}, {"name": "$deleted_by", "why": "computed"}, {"name": "$updated_by", "why": "computed"}], "schema": {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object", "properties": {"paid": {"x-catalog-type": "boolean"}, "valid": {"x-catalog-type": "daterange"}}, "additionalProperties": false}, "create_schema": {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object", "properties": {"paid": {"x-catalog-type": "boolean"}, "valid": {"x-catalog-type": "daterange"}}, "additionalProperties": false, "required": ["valid"]}, "children": [], "save_schema": {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object", "properties": {"values": {"type": "object"}, "children": {"type": "object", "properties": {}, "additionalProperties": false}, "reason": {"type": "string"}}, "required": ["values"], "additionalProperties": false}}
- Blocking: Test 5 'create' (tests/test_numbers.py) cannot fail before the build. json-saves.md section 6 already refuses 'a value for a column the form does not have' with 400 validation at /values/<column>, and Ann's keys do not change. Fix: check the exact measured words at fields['/values/number'] for a numbered column, and show they differ from today's unknown-column words. If they are the same, name the case as existing behaviour.
- Blocking: Test 6 (tests/test_numbers.py) can pass before the build. A fixture row writing number: MINE to today's membership, which has no number column, is refused anyway, and that error likely names 'membership mine' and 'number'. Fix: check the series refusal's own measured words, with today's words measured beside them to show they differ.
- Blocking: Test 3 (tests/test_numbers.py) cannot fail before the build: with no number column there is no number input today. Fix: add a check that the JSON form document (GET .../@@form) lists number as server-managed, as declaring-a-table.md section 7 says; the key needs measuring. Otherwise name the test as existing behaviour.
- A note for the planner: Test 2's page case: fill form['paid'] (for example 'no') on the create page, since an emptied paid on the edit page is refused 'is required' (tests/test_fields.py test_paid_on_the_form_page) and the create page may not prefill it.
- A note for the planner: Test 6: check the measured message with `in str(excinfo.value)` or re.escape, not a bare pytest.raises(match=...), since bttr's refusal text may hold '.', '(' or ';'.
- A note for the planner: README: on an old database, migrate's refusal of a changed applied file says to restore the file's text and add a new change file (migrations.md), which the designer refuses for a series; say not to follow it and to drop the database instead.
- A note for the planner: README: dropdb fails while pserve holds a connection, so the recreate steps should stop pserve before dropdb bttr_library.
- A note for the planner: The checked expected values hold: Ann's label 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31', Bob's 'LMS-00002 · Bob Jones · 2026-11-01 to 2027-10-31', LMS-00003 for a new row in a new database per test, and the 25 files to delete.

### Round 2

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the rulings settle the number's form and the regeneration, bttr_erp's docs settle the label, search and refusals, and round 1's measurements gave the designer's exact output and every refusal's words, so nothing is left for the asker.):

- Declined, with its reason: Architect, build `add_row` and have all five callers use it: test_numbers no longer finds a new key (it reads the list's numbers), so this run adds no sixth copy, and rewriting five unrelated tests is outside the change. The entry is narrowed, not closed.
- Declined, with its reason: Architect, move Ann's memberships address and close the entry: taken for Ann's memberships only. The entry also covers book and patron addresses in test_pages.py and test_public.py, which this run doesn't touch, so it is narrowed rather than closed.
- Declined, with its reason: Plan check, check `in str(...)` or re.escape for test 6: met by an exact `==` on the measured str(), which is stricter and has no regex.

The architect:

- A note for the planner: tests/test_labels.py: write the three membership cases' address as `anns_memberships` itself, not `lambda t, loaded: anns_memberships(t, loaded)`, since the helper already takes (t, loaded) as the CASES address does (ideal: code read top to bottom).
- A note for the planner: Step 4, the backlog: leave the 'save, then find the one new key by `list_keys` before and after' entry unchanged rather than adding that `assert_refused` moved to tests/conftest.py, since that entry is about `add_row` and L6 adds no copy of it; the move of `assert_refused` is recorded by the run itself.
- A note for the planner: tests/test_numbers.py test 5 `edit` reads `@@form`'s `state.version` as tests/test_rules.py `edit_refused` does; put one `version_of(app, row)` in tests/conftest.py and have both call it, so a change in where bttr's form document holds the version is one edit.
- A note for the planner: tests/test_numbers.py test 5 `edit`: one measurement of the edit's refusal words (PUT ann-2026's @@form with {"values": {"number": "LMS-99999"}, "version": <its version>}) would let the case check them exactly and remove the planned tidy; the planner's choice, not a reason to hold the plan.

The plan check:

- Blocking: tests/test_numbers.py test 3 `test_the_form_has_no_number`: its two `html` cases (the edit form of Ann's ann-2026 and the create form of Ann's memberships) pass before the build, because today's membership has no number column and so no `number` input. Only the `json` cases fail first (Q340's `not_sent` entry is absent today). Fix: say in the plan that the two HTML cases guard behaviour already true (the build must add no input), and that they are expected to pass before the build. Keep them in the test.
- A note for the planner: Test 5 `edit` fails before the build only because reading `number` back fails; its 400, `validation` and `/values/number` checks already hold today (Q336's unknown-field refusal), so the plan could say the read-back is what shows the change.
- A note for the planner: The backlog entry the plan closes for tests/test_labels.py (docs/backlog.md line 58) and the one it narrows (line 42) match the plan's quoted text; line 42 also names tests/test_public.py's book addresses from run L5, which the narrowed wording should keep open.
- A note for the planner: The backlog warning at docs/backlog.md line 61 about tests/test_migrations.py names 'run 132's 0005'; that file no longer exists after this run, but it is history rather than a current claim, so it can stay as written.

### Round 3

The analyst:

- nothing to raise

The planner (aligned: yes; how much dialogue this needs: Little: the rulings settle the number's form and the regeneration, bttr_erp's docs settle the label, search and refusals, and round 1's measurements gave the designer's exact output and every refusal's words, so nothing is left for the asker.):

- Declined, with its reason: Architect, measure the refusal's words for an edit that sends a number: the edit case already shows the change by reading the number back, so the missing words stay a backlog tidy rather than costing another round.

The architect:

- nothing to raise

The plan check:

- A note for the planner: tests/test_numbers.py test 5 `create`: `assert_refused` compares the whole `fields` dict, so the case also requires that `/values/number` is the only field refused; that is right, since the `valid` it sends ([2028-01-01,2029-01-01)) does not overlap Ann's [2026-01-01,2028-01-01).

The planner proposed plan version 1; it was agreed, and approved.

## The approved plan (version 1)

# Run L6: numbered memberships

## Who and what
This is for Springfield Library's librarian, on the operator's library demo (rulings.md, 2026-11-27, "Staff only"). Each membership they record gets the next number of Springfield's series: `LMS-00001`, `LMS-00002` and on. They can name a membership by its number and find it by searching for it. Frappe's Library Management tutorial numbers Library Membership the same way, `LMS.#####` (bttr_erp requirements/acceptance-targets.md, Phase 1).

## Rulings applied, whole
- **The format.** `LMS-` and five digits, no year, gaps allowed.
  - Source: requirements/rulings.md, "The rest of Frappe's tutorial", 2026-11-29. This is the orchestrator's reading, not the operator's pick: "The library numbers its memberships as the tutorial names them, `LMS-` and five digits (`LMS.#####`), with no year … and gaps allowed".
  - Applied as `series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}`. The two defaults are written out so that the declaration states the ruling.
- **The migrations.** They are regenerated from scratch, and a demo database made before this run is recreated.
  - Source: the operator, 2026-11-28, rulings.md "The library's rules": "Until the first real deploy, migrations may be regenerated from scratch …".
  - Applied to the whole set, not only to membership. The designer refuses a series added to an existing table (declaring-a-table.md section 7), and the ask quotes the same line.
- **The tutorial's order.** Naming series comes before draft and submitted documents (rulings.md, 2026-11-29).
  - Draft and submitted memberships stay out of this run.
  - Nothing here touches `paid` or bttr_library/rules.py.

## Depends on (presumed to work as documented)
- bttr_erp docs/guide/declaring-a-table.md: section 7 'A numbered row', and section 4 for the label.
- docs/guide/fixtures.md: rows are numbered in load order, and a fixture that writes the number is refused.
- docs/web-pages.md: 'A numbered row'.
- docs/guide/testing-an-app.md section 4 (`bttr_load_fixture`). This corrects the ask's list, since test 6 uses it.

## Measured (round 1, 2026-11-29, bttr_library 472bf34 with bttr_erp 7fbfbec)
- **Q334, the designer's output.** Run on the YAML below, it writes 21 files, 0001 to 0004 and last-generated.yaml. The series is accepted on a period fact.
- **Q336 and Q337, a create that sends a number.** The answer is 400, of kind `validation`, at `/values/number`.
  - Today it reads `is not a field of public.membership`.
  - After the build it reads `is server-managed, so it is not sent`.
- **Q340, the JSON form document.** After the build, number is not among `fields`. `not_sent` holds `{"name": "number", "why": "server-managed"}`.
- **Q335 and Q338, a fixture row that writes a number.** `bttr_load_fixture` raises `bttr_erp.repo.refusal.Refusal`, and the whole load rolls back.
  - Today its str() is `membership mine: public.membership: number is not a column of public.membership`.
  - After the build it is `membership mine: public.membership: number is set by the layer`.

## Steps

### 1. Test writer: tests/

**tests/conftest.py**, three shared helpers:
- `anns_memberships(t, loaded)`, moved here from tests/test_fields.py and put beside `loans_of`. It returns `f"/tenant/{t}/patron/{loaded.keys['ann']}/membership"`. test_fields.py imports it.
- `assert_refused(answer, fields)`, moved here from tests/test_rules.py, unchanged. test_rules.py imports it.
- `version_of(app, form) -> str` (new). It returns `app.get(form, headers=JSON, status=200).json["state"]["version"]`, where `form` is a row's `@@form` address. These call it in place of their own copies of that line:
  - tests/test_rules.py `edit_refused`;
  - the settings edit in tests/test_rules.py (the line `version = app.get(form, ...)`);
  - tests/test_genre.py;
  - tests/test_numbers.py test 5.
  So a change in where bttr's form document holds the version is one edit.

**tests/test_labels.py**
- Take the L2 tidy: write each case as `pytest.param(path, name, label, id=...)` and drop `IDS`. The existing cases keep their ids.
- Add three membership cases:
  - `pytest.param(anns_memberships, "ann-2026", "LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31", id="membership-under-patron")`. The helper is the address itself, since it takes `(t, loaded)` as a `CASES` address does.
  - `pytest.param(lambda t, loaded: f"/tenant/{t}/membership", "ann-2026", "LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31", id="membership-top-level")`.
  - `pytest.param(lambda t, loaded: f"/tenant/{t}/membership", "bob-2026", "LMS-00002 · Bob Jones · 2026-11-01 to 2027-10-31", id="membership-second")`.
- The module docstring names memberships.

**tests/test_numbers.py (new)**

Docstring: memberships are numbered by Springfield's series (bttr_erp declaring-a-table.md section 7; rulings.md, 2026-11-29).

From conftest it uses `JSON`, `HTML`, `save`, `list_keys`, `form_holding`, `assert_refused`, `version_of` and `anns_memberships`. It defines two names of its own:
- `numbers(app, path) -> set[str]`: the `number` of each row in the JSON list at `path`.
- `SERVER_MANAGED = "is server-managed, so it is not sent"`: the measured words (Q337).

The tests:

1. **`test_the_fixture_numbers_its_memberships_in_file_order`**
   - Parametrised over `("ann", "ann-2026", "LMS-00001")` and `("bob", "bob-2026", "LMS-00002")`.
   - A JSON GET of `/tenant/<t>/patron/<p>/membership/<m>` has `["number"]` equal to the number.
2. **`test_a_new_membership_gets_the_next_number`**, parametrised over how the membership is made:
   - `json`: `save(app, anns_memberships(...), {"valid": "[2028-01-01,2029-01-01)"})`, which answers 201.
   - `page`: the HTML create form of Ann's memberships, found by `form_holding(page, "paid")`. Set `$from.valid` to `2028-01-01`, `$to.valid` to `2028-12-31` and `paid` to `no`, then submit, as test_pages.py does.
   - Either way, `numbers(app, anns_memberships(...))` is `{"LMS-00001", "LMS-00003"}`.
3. **`test_the_form_has_no_number`**
   - Parametrised over two forms: the edit form of Ann's `ann-2026` and the create form of Ann's memberships. Each is read two ways, making four cases:
     - `html`: the form found by `form_holding(page, "paid")` has no field named `number`.
     - `json`: the GET of `@@form` with `JSON` has no entry named `number` in `fields`, and `{"name": "number", "why": "server-managed"}` is in `not_sent` (Q340).
   - The `html` cases state a behaviour that is already true today: membership has no number column, so its forms have no number input. They are kept to make sure the build adds no input. The `json` cases' `not_sent` entry is what the build adds.
4. **`test_a_membership_is_found_by_its_number`**
   - Parametrised over the query keys `number__~` and `$row_label__~`.
   - `list_keys(app, f"/tenant/{t}/membership?{key}=LMS-00002")` is `{str(keys['bob-2026'])}`.
5. **`test_a_sent_number_is_refused_and_nothing_is_written`**, parametrised:
   - `create`: `save` on Ann's memberships with `{"valid": "[2028-01-01,2029-01-01)", "number": "LMS-99999"}`.
     - `assert_refused(answer, {"/values/number": SERVER_MANAGED})`.
     - `numbers(...)` of Ann's memberships is still `{"LMS-00001"}`.
   - `edit`: `put_json` on `ann-2026`'s `@@form` with `{"values": {"number": "LMS-99999"}, "version": version_of(app, form)}`, with `expect_errors=True`.
     - The answer is 400, of kind `validation`, and `"/values/number"` is in `fields`. These three checks hold today as well: a column the form lacks is refused at the same place (Q336).
     - A JSON GET of the row reads `number` equal to `"LMS-00001"`. This read-back is what shows the change.
     - Only the create's words were measured, so the edit case checks where the refusal is and the number read back, not the words.
6. **`test_a_fixture_that_writes_a_number_is_refused`**
   - A person from `signed_in(role="admin")`, with no Springfield load.
   - A tmp_path fixture holding patron `pat: {given_name: Pat, family_name: Lee}` and membership `mine: {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}`.
   - Wrap `bttr_load_fixture(path, tenant=person.tenant, as_email=person.email)` in `with pytest.raises(Refusal) as refused:`, with `from bttr_erp.repo.refusal import Refusal`.
   - Check `str(refused.value) == "membership mine: public.membership: number is set by the layer"`. This is an exact comparison, so no regex is involved (Q335).
   - A JSON GET of `/tenant/<t>/patron` has `$total` 0.

tests/test_migrations.py and tests/test_pages.py are unchanged. tests/test_fields.py, tests/test_rules.py and tests/test_genre.py change only by the moves and the `version_of` calls above. All of them must still pass on the regenerated set.

### 2. Builder

**bttr_library/declaration.yaml**

Replace the `membership` entry, and the comment line above it, with exactly this YAML. It is the one measured in Q334:
```yaml
  # a patron's membership, from its first day to its last; two of one patron never overlap; a loan starts inside one.
  # Each is numbered by its tenant's series, LMS-00001, LMS-00002 and on, and named "<number> · <patron> · <first day>
  # to <last day>" (bttr_erp docs/guide/declaring-a-table.md, sections 4 and 7).
  - name: membership
    archetype: period-fact
    parent: patron
    label: [number, patron_uid, valid]
    columns:
      # Frappe's LMS.#####: no year, and gaps allowed (requirements/rulings.md, 2026-11-29, the orchestrator's reading).
      # bttr sets it on each insert; a save or a fixture that sends it is refused.
      - {name: number, series: {prefix: "LMS-", digits: 5, yearly: false, gaps: true}}
      # paid: yes or no, typed as yes or no on the form page (Q315); not optional, so a membership is never
      # unknown. bttr_library/rules.py does not read it.
      - {name: paid, type: BOOLEAN, default: "false"}
```
Nothing else in the file changes. The comment quotes no Springfield row; Springfield's example label is in README.md only.

**bttr_library/migrations/**, regenerated as measured
- **Delete 25 files.** The builder lists them under `delete` in its reply. Each of these twelve names has a `.up.sql` and a `.down.sql`, and `last-generated.yaml` makes the 25th:
  - `0001-author`, `0001-genre`, `0001-library_settings`, `0001-patron`;
  - `0002-book`, `0002-membership`;
  - `0003-book_author`, `0003-copy`, `0003-hold`;
  - `0004-loan`, `0005-add-patron-phone-and-4-more`, `0006-add-book-published`.
- **Write the 21 files** from Q334's answer, byte for byte, without the two-space indent shown there. Either copy them, or run `uv run python -m bttr_erp.design bttr_library/declaration.yaml bttr_library/migrations` on the emptied folder; it writes the same files.
- **Keep `README.md`**, which already says the set may be regenerated.

**README.md**
- **Under "What each table holds"**, add a bullet:
  - A membership has a number, `LMS-00001`, `LMS-00002` and on: Springfield's own series (Frappe's `LMS.#####`).
  - bttr gives it when the membership is saved, and the form has no box for it.
  - A save, or a fixture row, that sends a number is refused.
  - Numbers may skip one, since a failed save can use one up (the 2026-11-29 ruling allows gaps).
  - Find a membership with `?number__~=LMS-00002` on `/tenant/<t>/membership`.
- **Under "How loans and holds are named"**, add that a membership is named by its number, patron and dates: `LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31`. This is the one place the example is written.
- **Replace the "Bringing an existing demo database up to date" bullets** with these:
  - Run L6 regenerated the migrations, because a numbered column is given only when its table is made (the operator's ruling of 2026-11-28). `migrate` therefore refuses a database made before this run.
  - Do not follow that refusal's advice to restore the file and add a change file: the designer refuses a series added to an existing table. Recreate the database instead.
  - Copy the `bttr.rules` and `bttr.public` lines from `app.ini.example` into `app.ini` if they are missing.
  - Stop `pserve`, since `dropdb` fails while it holds a connection. Then run `dropdb bttr_library`, run steps 2 and 4 to 8, and start `pserve` again.
  - The 0005 and 0006 sentences, and the sentence about publishing by hand, go: recreating the database covers them.

### 3. Documenter: CHANGELOG.md
Add a Run L6 entry that says:
- memberships are numbered `LMS-00001` and on, and are named and searchable by their number;
- the migration set was regenerated (0005 and 0006 no longer exist), so a demo database is recreated.

### 4. Architect: docs/backlog.md

The architect alone changes the backlog, naming this run.

**Close** this entry, which step 1 takes:
- "Suggestion: in tests/test_labels.py, give each case its id with `pytest.param(..., id=...)` and drop the `IDS` list, so adding a case is one edit, not two lists kept in step by position."

**Narrow** this entry:
- "Suggestion: the addresses of the book list, the patron list and Ann's memberships are written out both in tests/test_pages.py `CASES` and in tests/test_fields.py `books`, `patrons`, `anns_memberships`; …"
  - Say that Ann's memberships now live in tests/conftest.py, used by test_fields.py, test_labels.py and test_numbers.py.
  - Keep open: the book and patron addresses, test_pages.py's Ann case, and run L5's book addresses in tests/test_public.py (`staff_book`, `new_book` and `test_a_guests_post_is_refused_and_writes_nothing`).

**Leave unchanged:**
- The entry beginning "Suggestion: \"save, then find the one new key by `list_keys` before and after\" is written out in …". Run L6 adds no copy of it.
- The warning on tests/test_migrations.py that names "run 132's 0005". It is history, not a current claim.

**Add under "bttr_erp lacks (found by run L6)":**
- testing-an-app.md and fixtures.md do not say that `bttr_load_fixture` raises `bttr_erp.repo.refusal.Refusal` on a refused file, or what its text reads (Q335).
- bttr_erp's docs do not give the words of a sent-number refusal (`is server-managed, so it is not sent`, Q337), or the form document's `not_sent` key (Q340).

**Add under "Tidies (found by run L6)":**
- Springfield's demo has no membership with a gap in its numbers.
- The edit case of tests/test_numbers.py `test_a_sent_number_is_refused_and_nothing_is_written` does not check the refusal's words, since only the create's were measured.

## Refusals and their tests
| Refusal | Test |
|---|---|
| A number sent in a create | test_numbers 5 `create` (the exact measured words) |
| A number sent in an edit | test_numbers 5 `edit` (the place of the refusal, and the number read back unchanged) |
| A fixture row that writes the number; the whole load rolls back | test_numbers 6 (the exact measured words) |

The form offers no number, in HTML or JSON (test_numbers 3). The build adds no other refusal.

## Where it differs from what it carries over (Frappe's Library Membership)
- **Not the key.** Frappe's `LMS.#####` is the row's primary key, `name`. Here the number sits beside the uuid key, and every address keeps the uuid (bttr_erp section 7).
- **Refused, not overwritten.** Frappe silently overwrites a name sent with the save. Here a sent number is refused (bttr_erp's design).
- **Gaps.** Frappe updates its counter row in every save. Here a PostgreSQL sequence with gaps is used (the ruling allows gaps), so saves don't wait.
- **The label.** The tutorial names a membership by its number alone. Here the label keeps the patron and dates beside it, as the ask says.

## Not in this run
Draft and submitted memberships, and numbering any other table. Neither is made harder: the series is on membership alone, and `paid` and rules.py are untouched.

## Left for the operator at merge
Compare the committed migrations with Q334's output byte for byte, as the backlog's warning on tests/test_migrations.py asks. Then recreate the demo database as the README says.

## The estimate

Four steps:
- Tests: about 150 lines in a new tests/test_numbers.py and a reworked tests/test_labels.py, plus three small helper moves in tests/conftest.py.
- Build: the declaration edit and 21 generated files that replace 25, plus the README.
- Changelog: one entry.
- Backlog: a few entries.
This is about run 143's size and a little over run 145's, because of the regenerated migrations and the test refactors. Roughly 20 to 25 minutes of steps and $9 to $11.

Beside it, from the factory's own records, the last 5 runs of this kind on this codebase that were accepted:

- Run 145 (accepted, 2026-11-29): 19 minutes of steps, $8.75
- Run 143 (accepted, 2026-11-29): 22 minutes of steps, $10.11
- Run 135 (accepted, 2026-11-28): 37 minutes of steps, $17.38
- Run 132 (accepted, 2026-11-28): 14 minutes of steps, $6.08

## Declined by the planner, with its reason

- Architect, measure the refusal's words for an edit that sends a number: the edit case already shows the change by reading the number back, so the missing words stay a backlog tidy rather than costing another round.

## Notes raised on this plan, not taken into it

Notes never hold the dialogue open; the plan above is what is built. Reply with any you want taken.

- the plan check: tests/test_numbers.py test 5 `create`: `assert_refused` compares the whole `fields` dict, so the case also requires that `/values/number` is the only field refused; that is right, since the `valid` it sends ([2028-01-01,2029-01-01)) does not overlap Ann's [2026-01-01,2028-01-01).

## How it follows the ideals

- Well-defined layers: the number is declared in the declaration and given by bttr's data layer; no app code numbers anything, and rules.py is untouched.
- Code read top to bottom: the declaration writes the label and both series defaults out in full, and the shared test helpers (`anns_memberships`, `assert_refused`, `version_of`) are named once in conftest.py.
- The language's own way: pytest.param cases with ids, pytest.raises with an exact str() check, and plain helper functions.
- Parametrised tests: each rule (numbering, how a membership is made, how the form is read, how it is searched for, how a number is sent) is one test with a table of cases.
- Prior art first: the series follows Frappe's LMS.##### as the tutorial names it, and the plan lists where it differs from Frappe (key, overwrite, counter, label) and why.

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
| baseline | 1 | passed |
| write_tests | 1 | passed |
| red | 1 | passed |
| build | 1 | passed |
| test | 1 | passed |
| architecture_review | 1 | passed |
| document | 1 | passed |
| converge | 1 | passed |
| retro | 1 | passed |
| finish | 1 | passed |

**Outcome: accepted.** the tests pass and the review found the result matches the request, the plan and the ideals

## The review: accept

- Each membership now gets the next number of Springfield's series, LMS-00001 and on, with no year and gaps allowed. Its label is '<number> · <patron> · <dates>'. It can be found with `number__~` or `$row_label__~`. A number sent in a create, an edit or a fixture is refused. The tests show all of this, and they failed before the build.
- The migrations were regenerated from scratch, as the 2026-11-28 ruling allows. The folder holds the 21 generated files plus its README, and 0005 and 0006 are gone. Every file's first line matches Q334, and the membership migration matches Q334 in full.
- README.md, CHANGELOG.md and docs/backlog.md carry every entry the plan asked for. The closed test_labels tidy moved to docs/backlog-done.md, naming this run.
- Not covered by tests, and already recorded in the backlog: a gap in the numbers, and the exact words of a refused edit. At merge, compare the committed migrations with Q334's output byte for byte, then recreate the demo database as README.md says.

## Sprint review

For the operator at merge: what to take into the next request.

### Unbuilt

- none

### Requirement changes proposed

- none

### Ideals reported broken

- none

### Implementation details

- tests/test_labels.py names the top-level address `memberships(t, loaded)` and the shared label `ANN_2026`, where the plan wrote an inline lambda and literal strings. The cases, ids and expected labels are the plan's.
- tests/test_numbers.py adds a small `ann_2026(librarian)` helper for the address of Ann's row, and reads `number` with `.json.get("number")` rather than `["number"]`. When the number is missing, the test still fails, just on a different line.
- test 5 of tests/test_numbers.py is parametrised over two functions, `send_in_a_create` and `send_in_an_edit`, each holding the plan's checks for its case. The checks are the planned ones.
- README.md's 'Bringing an existing demo database up to date' drops the old bullet saying guest pages answer 404 until `bttr.public` is set. This follows the plan's instruction to replace the bullets with the four it lists. The `bttr.rules` warning (rules.md section 8) is kept on the copy-the-lines bullet.
- The narrowed backlog entry keeps open everything the plan said to keep, and also lists test_rules.py `create`'s membership path and test_numbers.py test 1's hand-written address, proposing a `memberships_of(t, loaded, patron)` helper.
- The architect added backlog entries beyond the plan: a suggestion that bttr_erp export `Refusal` from a public module; a warning that numbering another table needs a change path from bttr_erp before the first real deploy; and a tidy naming Ann's free span `[2028-01-01,2029-01-01)` once in conftest.
- Every migration's first line matches Q334's wording, and `0002-membership.up.sql` matches Q334 in full; the other files were not compared in full here.

### Architect's warnings

- bttr_library/declaration.yaml: the designer refuses a series added to an existing table, so numbering another table or changing membership's series means regenerating the migrations, which the 2026-11-28 ruling allows only until the first real deploy; ask bttr_erp for a change path before then.

### Architect's suggestions

- tests/conftest.py: generalise `anns_memberships` to `memberships_of(t, loaded, patron)`, as `loans_of` is, and use it in test_pages.py's Ann case, test_rules.py `create` and test_numbers.py test 1, which still spell the address themselves.
- tests/conftest.py: name the free span after Ann's fixture membership (`[2028-01-01,2029-01-01)`) once, and use it in test_pages.py, test_fields.py and test_numbers.py instead of the four copies written out there.
- tests/test_numbers.py: import `Refusal` from a public bttr_erp module once bttr_erp names one, instead of the inner `bttr_erp.repo.refusal`.

## What changed

Run L6 numbers each membership in Springfield's series: LMS-00001, LMS-00002 and on (Frappe's LMS.#####, no year, gaps allowed). bttr sets the number on insert. The form has no box for it, and a save or fixture row that sends one is refused. A membership is named and found by its number, as in 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31'. The migrations are regenerated from scratch (0005 and 0006 are gone; the set is 21 files), so a demo database made before this run must be dropped, recreated and migrated, as README.md describes. Draft and submitted memberships and other tables are not numbered. CHANGELOG.md has the new Run L6 entry. Tests: 135 pass, 188 lines added, 28 removed or rewritten, no test file deleted, coverage 90.9% before and after. The generated migrations have SQL lines over 120 characters, which the designer writes and which are left as generated. The README.md changes were already in the worktree; I did not edit README.md, since it is outside my writable paths.

## Smells

Measured by the factory and reported, never a reason a step went back: tidy them at merge or in a later tidy.

- build (attempt 1), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: bttr_library/migrations/0001-patron.up.sql:20 (359), bttr_library/migrations/0002-book.up.sql:26 (441), bttr_library/migrations/0002-book.up.sql:27 (235), bttr_library/migrations/0002-membership.up.sql:21 (176), bttr_library/migrations/0002-membership.up.sql:25 (1408)

## What the factory measured

- The tests after the build, as the factory ran them (test, attempt 1): passed. The test command's last line: `135 passed, 2 warnings in 59.95s`
- Lines of tests this run added: 188; the codebase's budget for one run: 300, so within it.
- Lines of tests this run removed or rewrote: 28; test files deleted: none. A test cut removes lines: none were cut only if this is 0.
- Smells found: build (attempt 1), lines_within_length: these added lines are longer than this codebase's 120, counting indentation: bttr_library/migrations/0001-patron.up.sql:20 (359), bttr_library/migrations/0002-book.up.sql:26 (441), bttr_library/migrations/0002-book.up.sql:27 (235), bttr_library/migrations/0002-membership.up.sql:21 (176), bttr_library/migrations/0002-membership.up.sql:25 (1408)
- Coverage: 90.9% before, 90.9% after (+0.0).

## Coverage

Coverage: 90.9% before, 90.9% after (+0.0).

## The tests before and after the build

### Before the build

```text
..........................FFF.....FFF..........FFFFFFFFFF.F.FFFFFF...... [ 84%]
.............                                                            [100%]
=================================== FAILURES ===================================
_______ test_a_list_names_each_row_by_its_label[membership-under-patron] _______

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe51e9e650>, tenant=UUID('7e2512e1-0a34-40cf-b00a-12f...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('dcaf83b1-315d-497f-8455-16423123d3f0'))), skipped=()))
address = <function anns_memberships at 0x7bfe56add9e0>, local = 'ann-2026'
label = 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31'

    @pytest.mark.parametrize(("address", "local", "label"), CASES)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'Ann Smith · ...to 2027-12-31' == 'LMS-00001 · ...to 2027-12-31'
E         
E         - LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31
E         ? ------------
E         + Ann Smith · 2026-01-01 to 2027-12-31

tests/test_labels.py:68: AssertionError
________ test_a_list_names_each_row_by_its_label[membership-top-level] _________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe5052f7d0>, tenant=UUID('59b3409d-9990-43a0-95a6-9a5...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('93907953-1771-4603-a531-d40a04c74e48'))), skipped=()))
address = <function memberships at 0x7bfe53d81440>, local = 'ann-2026'
label = 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31'

    @pytest.mark.parametrize(("address", "local", "label"), CASES)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'Ann Smith · ...to 2027-12-31' == 'LMS-00001 · ...to 2027-12-31'
E         
E         - LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31
E         ? ------------
E         + Ann Smith · 2026-01-01 to 2027-12-31

tests/test_labels.py:68: AssertionError
__________ test_a_list_names_each_row_by_its_label[membership-second] __________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe532d4c50>, tenant=UUID('346cfa44-f537-4162-87e6-a22...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('195fb859-551d-4b6b-ba11-bc6f07493ef6'))), skipped=()))
address = <function memberships at 0x7bfe53d81440>, local = 'bob-2026'
label = 'LMS-00002 · Bob Jones · 2026-11-01 to 2027-10-31'

    @pytest.mark.parametrize(("address", "local", "label"), CASES)
    def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        items = app.get(path, headers=JSON, status=200).json["$items"]
    
        matching = [item for item in items if is_key(item, table, loaded, local)]
        assert len(matching) == 1, items
>       assert matching[0]["$row_label"] == label
E       AssertionError: assert 'Bob Jones · ...to 2027-10-31' == 'LMS-00002 · ...to 2027-10-31'
E         
E         - LMS-00002 · Bob Jones · 2026-11-01 to 2027-10-31
E         ? ------------
E         + Bob Jones · 2026-11-01 to 2027-10-31

tests/test_labels.py:68: AssertionError
_____ test_a_get_names_the_row_by_the_same_label[membership-under-patron] ______

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe4d5970d0>, tenant=UUID('18cff5ed-951e-4e25-9883-831...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('da77fc4e-6f32-41eb-baa0-8d25142a22e8'))), skipped=()))
address = <function anns_memberships at 0x7bfe56add9e0>, local = 'ann-2026'
label = 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31'

    @pytest.mark.parametrize(("address", "local", "label"), CASES)
    def test_a_get_names_the_row_by_the_same_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        row = app.get(f"{path}/{loaded.keys[local]}", headers=JSON, status=200).json
    
        assert is_key(row, table, loaded, local)
>       assert row["$row_label"] == label
E       AssertionError: assert 'Ann Smith · ...to 2027-12-31' == 'LMS-00001 · ...to 2027-12-31'
E         
E         - LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31
E         ? ------------
E         + Ann Smith · 2026-01-01 to 2027-12-31

tests/test_labels.py:80: AssertionError
_______ test_a_get_names_the_row_by_the_same_label[membership-top-level] _______

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe52f1e650>, tenant=UUID('a261bd9c-765c-4066-9c1e-d1c...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('1f27e9e1-be20-41ba-b9b2-0a3ad3556b20'))), skipped=()))
address = <function memberships at 0x7bfe53d81440>, local = 'ann-2026'
label = 'LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31'

    @pytest.mark.parametrize(("address", "local", "label"), CASES)
    def test_a_get_names_the_row_by_the_same_label(librarian, address, local, label):
        app, loaded = librarian.person.app, librarian.loaded
        path = address(librarian.tenant, loaded)
        table = table_of(path)
    
        row = app.get(f"{path}/{loaded.keys[local]}", headers=JSON, status=200).json
    
        assert is_key(row, table, loaded, local)
>       assert row["$row_label"] == label
E       AssertionError: assert 'Ann Smith · ...to 2027-12-31' == 'LMS-00001 · ...to 2027-12-31'
E         
E         - LMS-00001 · Ann Smith · 2026-01-01 to 2027-12-31
E         ? ------------
E         + Ann Smith · 2026-01-01 to 2027-12-31

tests/test_labels.py:80: AssertionError
________ test_a_get_names_the_row_by_the_same_label[membership-second] ____
… 683 lines left out …
ber', 'why': 'server-managed'} in [{'name': 'membership_uid', 'why': 'identity'}, {'name': 'tenant_uid', 'why': 'server-managed'}, {'name': 'patron_uid'...erver-managed'}, {'name': 'updated_at', 'why': 'server-managed'}, {'name': 'created_by', 'why': 'server-managed'}, ...]

tests/test_numbers.py:70: AssertionError
_____________ test_a_membership_is_found_by_its_number[number__~] ______________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe51f39850>, tenant=UUID('d5532fb2-c042-4643-a05c-194...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('2a249dc1-a997-49e4-94da-7b3e1b8f8109'))), skipped=()))
key = 'number__~'

    @pytest.mark.parametrize("key", ["number__~", "$row_label__~"])
    def test_a_membership_is_found_by_its_number(librarian, key):
>       found = list_keys(librarian.person.app, f"/tenant/{librarian.tenant}/membership?{key}=LMS-00002")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

tests/test_numbers.py:75: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
tests/conftest.py:128: in list_keys
    answer = app.get(path, headers=JSON, status=200)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.13/site-packages/webtest/app.py:328: in get
    return self.do_request(req, status=status,
.venv/lib/python3.13/site-packages/webtest/app.py:653: in do_request
    self._check_status(status, res)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <webtest.app.TestApp object at 0x7bfe51f39850>, status = 200
res = <400 Bad Request application/json body=b'{"kind":... {}}'/556>

    def _check_status(self, status, res):
        if status == '*':
            return
        res_status = res.status
        if (isinstance(status, str) and '*' in status):
            if re.match(fnmatch.translate(status), res_status, re.I):
                return
        if isinstance(status, str):
            if status == res_status:
                return
        if isinstance(status, (list, tuple)):
            if res.status_int not in status:
                raise AppError(
                    "Bad response: %s (not one of %s for %s)\n%s",
                    res_status, ', '.join(map(str, status)),
                    res.request.url, res)
            return
        if status is None:
            if res.status_int >= 200 and res.status_int < 400:
                return
            raise AppError(
                "Bad response: %s (not 200 OK or 3xx redirect for %s)\n%s",
                res_status, res.request.url,
                res)
        if status != res.status_int:
>           raise AppError(
                "Bad response: %s (not %s)\n%s", res_status, status, res)
E           webtest.app.AppError: Bad response: 400 Bad Request (not 200)
E           b'{"kind": "bad-request", "message": "public.membership: a list does not take number__~; it takes $sort, $limit and $offset, the computed values $row_label, $patron, $created_by, $deleted_by and $updated_by, and filters on a column or a computed value: membership_uid, tenant_uid, patron_uid, valid, created_at, updated_at, created_by, updated_by, deleted_at, deleted_by, paid, $row_label, $patron, $created_by, $deleted_by, $updated_by, alone for equals or followed by one of the operator suffixes __null, __@, __~, __!, __>>, __<<, __>, __<", "fields": {}}'

.venv/lib/python3.13/site-packages/webtest/app.py:687: AppError
___________ test_a_membership_is_found_by_its_number[$row_label__~] ____________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe51f15250>, tenant=UUID('9c0a7e3f-9409-4e86-8523-302...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('8fa01cf3-3668-4f87-8855-f8b13715f43b'))), skipped=()))
key = '$row_label__~'

    @pytest.mark.parametrize("key", ["number__~", "$row_label__~"])
    def test_a_membership_is_found_by_its_number(librarian, key):
        found = list_keys(librarian.person.app, f"/tenant/{librarian.tenant}/membership?{key}=LMS-00002")
>       assert found == {str(librarian.loaded.keys["bob-2026"])}
E       AssertionError: assert set() == {'da4a81a9-ca...965efa6827d7'}
E         
E         Extra items in the right set:
E         'da4a81a9-caab-477c-9816-965efa6827d7'
E         Use -v to get more diff

tests/test_numbers.py:76: AssertionError
_________ test_a_sent_number_is_refused_and_nothing_is_written[create] _________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe4d7d81d0>, tenant=UUID('f034e25c-4ace-4083-a983-dee...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('e2eed387-238c-4c99-be89-0bc33049acaa'))), skipped=()))
send = <function send_in_a_create at 0x7bfe53d83100>

    @pytest.mark.parametrize("send", [send_in_a_create, send_in_an_edit], ids=["create", "edit"])
    def test_a_sent_number_is_refused_and_nothing_is_written(librarian, send):
>       send(librarian)

tests/test_numbers.py:106: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
tests/test_numbers.py:84: in send_in_a_create
    assert_refused(answer, {"/values/number": SERVER_MANAGED})
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

answer = <400 Bad Request application/json body=b'{"kind":...p"}}'/187>
fields = {'/values/number': 'is server-managed, so it is not sent'}

    def assert_refused(answer, fields):
        assert answer.status_int == 400, answer.text
        assert answer.json["kind"] == "validation"
>       assert answer.json["fields"] == fields
E       AssertionError: assert {'/values/num...c.membership'} == {'/values/num... is not sent'}
E         
E         Differing items:
E         {'/values/number': 'is not a field of public.membership'} != {'/values/number': 'is server-managed, so it is not sent'}
E         Use -v to get more diff

tests/conftest.py:104: AssertionError
__________ test_a_sent_number_is_refused_and_nothing_is_written[edit] __________

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe533abe50>, tenant=UUID('32503364-bfa5-4d30-b546-7ff...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('2ce067ee-d174-4e99-9ce5-8624833477aa'))), skipped=()))
send = <function send_in_an_edit at 0x7bfe53d831a0>

    @pytest.mark.parametrize("send", [send_in_a_create, send_in_an_edit], ids=["create", "edit"])
    def test_a_sent_number_is_refused_and_nothing_is_written(librarian, send):
>       send(librarian)

tests/test_numbers.py:106: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

librarian = Librarian(person=SignedIn(app=<webtest.app.TestApp object at 0x7bfe533abe50>, tenant=UUID('32503364-bfa5-4d30-b546-7ff...)), LoadedRow(table='loan', local_name='bob-hobbit-2', key=UUID('2ce067ee-d174-4e99-9ce5-8624833477aa'))), skipped=()))

    def send_in_an_edit(librarian):
        app, row = librarian.person.app, ann_2026(librarian)
        form = f"{row}/@@form"
    
        answer = app.put_json(
            form, {"values": {"number": "LMS-99999"}, "version": version_of(app, form)}, headers=JSON, expect_errors=True
        )
    
        # Only the create's words were measured, so this checks where the refusal is, not its words. These three hold
        # today too (an unknown column is refused at the same place, Q336); the read-back is what shows the change.
        assert answer.status_int == 400, answer.text
        assert answer.json["kind"] == "validation"
        assert "/values/number" in answer.json["fields"]
>       assert app.get(row, headers=JSON, status=200).json.get("number") == "LMS-00001"
E       assert None == 'LMS-00001'
E        +  where None = <built-in method get of dict object at 0x7bfe503c3c80>('number')
E        +    where <built-in method get of dict object at 0x7bfe503c3c80> = {'membership_uid': '5e7738ca-0e3d-45ae-88da-7ed6a388bebd', 'tenant_uid': '32503364-bfa5-4d30-b546-7ff3a36f064c', 'patron_uid': '16f2c949-6844-4ed4-81e4-6e217b9395ee', 'valid': '[2026-01-01,2028-01-01)', ...}.get
E        +      where {'membership_uid': '5e7738ca-0e3d-45ae-88da-7ed6a388bebd', 'tenant_uid': '32503364-bfa5-4d30-b546-7ff3a36f064c', 'patron_uid': '16f2c949-6844-4ed4-81e4-6e217b9395ee', 'valid': '[2026-01-01,2028-01-01)', ...} = <200 OK application/json body=b'{"member...rg"}'/655>.json
E        +        where <200 OK application/json body=b'{"member...rg"}'/655> = get('/tenant/32503364-bfa5-4d30-b546-7ff3a36f064c/patron/16f2c949-6844-4ed4-81e4-6e217b9395ee/membership/5e7738ca-0e3d-45ae-88da-7ed6a388bebd', headers={'Accept': 'application/json'}, status=200)
E        +          where get = <webtest.app.TestApp object at 0x7bfe533abe50>.get

tests/test_numbers.py:101: AssertionError
________________ test_a_fixture_that_writes_a_number_is_refused ________________

signed_in = <function signed_in.<locals>.make at 0x7bfe52fe2700>
bttr_load_fixture = functools.partial(<function load at 0x7bfe56a78fe0>, Engine(postgresql+psycopg://bttr@/t_6214ff0dee97?host=%2Ftmp%2Fpgtl35947v), rules=<bttr_erp.rules.Rules object at 0x7bfe53d03d90>)
tmp_path = PosixPath('/tmp/pytest-of-twillis/pytest-0/test_a_fixture_that_writes_a_n0')

    def test_a_fixture_that_writes_a_number_is_refused(signed_in, bttr_load_fixture, tmp_path):
        person = signed_in(role="admin")
        path = tmp_path / "mine.yaml"
        path.write_text(MINE)
    
        with pytest.raises(Refusal) as refused:
            bttr_load_fixture(path, tenant=person.tenant, as_email=person.email)
    
        # the measured words (Q335); today's read "number is not a column of public.membership" (Q338)
>       assert str(refused.value) == "membership mine: public.membership: number is set by the layer"
E       AssertionError: assert 'membership m...ic.membership' == 'membership m... by the layer'
E         
E         Skipping 36 identical leading characters in diff, use -v to show
E         - number is set by the layer
E         + number is not a column of public.membership

tests/test_numbers.py:129: AssertionError
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/147/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/147/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[membership-under-patron]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[membership-top-level]
FAILED tests/test_labels.py::test_a_list_names_each_row_by_its_label[membership-second]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[membership-under-patron]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[membership-top-level]
FAILED tests/test_labels.py::test_a_get_names_the_row_by_the_same_label[membership-second]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-under-patron-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-under-patron-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-top-level-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-top-level-list]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-second-record]
FAILED tests/test_labels.py::test_a_page_shows_the_label[membership-second-list]
FAILED tests/test_numbers.py::test_the_fixture_numbers_its_memberships_in_file_order[ann-first]
FAILED tests/test_numbers.py::test_the_fixture_numbers_its_memberships_in_file_order[bob-second]
FAILED tests/test_numbers.py::test_a_new_membership_gets_the_next_number[json]
FAILED tests/test_numbers.py::test_a_new_membership_gets_the_next_number[page]
FAILED tests/test_numbers.py::test_the_form_has_no_number[edit-json] - Assert...
FAILED tests/test_numbers.py::test_the_form_has_no_number[create-json] - Asse...
FAILED tests/test_numbers.py::test_a_membership_is_found_by_its_number[number__~]
FAILED tests/test_numbers.py::test_a_membership_is_found_by_its_number[$row_label__~]
FAILED tests/test_numbers.py::test_a_sent_number_is_refused_and_nothing_is_written[create]
FAILED tests/test_numbers.py::test_a_sent_number_is_refused_and_nothing_is_written[edit]
FAILED tests/test_numbers.py::test_a_fixture_that_writes_a_number_is_refused
23 failed, 62 passed, 2 warnings in 31.28s
```

### After the build

```text
........................................................................ [ 53%]
...............................................................          [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/pyramid/asset.py:2
  /home/twillis/.tomfactory/workspaces/147/.venv/lib/python3.13/site-packages/pyramid/asset.py:2: UserWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html. The pkg_resources package is slated for removal as early as 2025-11-30. Refrain from using this package or pin to Setuptools<81.
    import pkg_resources

.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148
  /home/twillis/.tomfactory/workspaces/147/.venv/lib/python3.13/site-packages/pkg_resources/__init__.py:3148: DeprecationWarning: Deprecated call to `pkg_resources.declare_namespace('paste')`.
  Implementing implicit namespace packages (as specified in PEP 420) is preferred to `pkg_resources.declare_namespace`. See https://setuptools.pypa.io/en/latest/references/keywords.html#keyword-namespace-packages
    declare_namespace(pkg)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.13.14-final-0 _______________

Coverage JSON written to file coverage.json
135 passed, 2 warnings in 59.95s
```

## Time and cost

| Step | Attempt | Model | Outcome | Minutes | Cost |
|------|---------|-------|---------|---------|------|
| dialogue_analyst | 1 | standard | passed | 0.7 | $0.46 |
| dialogue_planner | 1 | standard | passed | 3.5 | $1.27 |
| dialogue_architect | 1 | standard | passed | 1.5 | $0.75 |
| dialogue_check | 1 | standard | passed | 2.7 | $1.23 |
| merge_questions | 1 | middle | passed | 0.1 | $0.03 |
| dialogue_analyst | 2 | standard | passed | 0.2 | $0.40 |
| dialogue_planner | 2 | standard | passed | 1.8 | $0.79 |
| dialogue_architect | 2 | standard | passed | 0.6 | $0.56 |
| dialogue_check | 2 | standard | passed | 0.8 | $0.66 |
| dialogue_analyst | 3 | standard | passed | 0.1 | $0.37 |
| dialogue_planner | 3 | standard | passed | 1.2 | $0.63 |
| dialogue_architect | 3 | standard | passed | 0.4 | $0.51 |
| dialogue_check | 3 | standard | passed | 0.6 | $0.61 |
| baseline | 1 | - | passed | 0.9 | $0.00 |
| write_tests | 1 | standard | passed | 2.2 | $0.98 |
| red | 1 | - | passed | 0.6 | $0.00 |
| build | 1 | standard | passed | 1.7 | $1.01 |
| test | 1 | - | passed | 1.0 | $0.00 |
| architecture_review | 1 | standard | passed | 1.2 | $0.78 |
| document | 1 | light | passed | 0.2 | $0.01 |
| converge | 1 | standard | passed | 0.6 | $0.74 |
| retro | 1 | light | passed | 1.2 | $0.02 |
| finish | 1 | - | passed | 0.0 | $0.00 |

Total: 24.0 minutes of steps, $11.82.
Waiting for the operator, and between steps: 20.4 minutes.
The dialogue's speakers: $8.25 in all, the sum of their rows above.

## Commits on the run's branch

- `ded8ffc Plan: Run L6: numbered memberships`
- `1501190 Tests: Tests that memberships get Springfield's series numbers: the…`
- `4130a76 Build: Declared membership's number (series LMS-, 5 digits, no year…`
- `9aac20b Backlog: A well-bounded change: the numbering policy lives in one…`
- `bd079d6 Docs: Run L6 numbers each membership in Springfield's series…`
- `1628041 Retro: Run L6 converged with 135 tests passing and the migrations…`
