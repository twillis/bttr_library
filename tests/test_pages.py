"""A signed-in librarian reads and writes each library table through bttr's pages."""

import pytest

from conftest import HTML, JSON, declared_tables, list_keys, loans_of


def under_hobbit(table):
    return lambda t, loaded: f"/tenant/{t}/book/{loaded.keys['hobbit']}/{table}"


# (table, its address from the tenant and the Loaded, the values sent; a *_uid value is a fixture row's local name)
CASES = [
    ("author", lambda t, loaded: f"/tenant/{t}/author", {"given_name": "Ada", "family_name": "Byron"}),
    ("book", lambda t, loaded: f"/tenant/{t}/book", {"title": "Middlemarch", "genre_uid": "history"}),
    ("patron", lambda t, loaded: f"/tenant/{t}/patron", {"given_name": "Cy", "family_name": "Lee"}),
    ("book_author", under_hobbit("book_author"), {"author_uid": "lindgren"}),
    ("copy", under_hobbit("copy"), {"barcode": "0009"}),
    ("hold", under_hobbit("hold"), {"patron_uid": "bob"}),
    (
        "membership",
        lambda t, loaded: f"/tenant/{t}/patron/{loaded.keys['ann']}/membership",
        {"valid": "[2028-01-01,2029-01-01)"},  # after Ann's fixture membership, so the two do not overlap
    ),
    (
        "loan",
        lambda t, loaded: loans_of(t, loaded, "pippi", "pippi-1"),
        {"patron_uid": "bob", "valid": "[2026-12-01,2026-12-15)"},
    ),
]


def with_keys(values, loaded):
    return {column: str(loaded.keys[v]) if column.endswith("_uid") else v for column, v in values.items()}


@pytest.mark.parametrize(("table", "address", "values"), CASES, ids=[case[0] for case in CASES])
def test_a_librarian_adds_a_row_and_reads_its_page(librarian, table, address, values):
    app, path = librarian.person.app, address(librarian.tenant, librarian.loaded)
    before = list_keys(app, path)

    sent = app.post_json(
        f"{path}/@@form", {"values": with_keys(values, librarian.loaded)}, headers=JSON, expect_errors=True
    )

    after = list_keys(app, path)
    assert before < after and len(after - before) == 1, sent.text
    page = app.get(path, headers=HTML, status=200)
    assert page.content_type == "text/html"


def test_every_declared_table_has_a_case():
    # genre: test_genre.py
    # library_settings: Springfield's fixture holds its one row, so a second create is a 409 (settings.md section 6);
    # test_rules.py edits it
    assert set(declared_tables()) == {case[0] for case in CASES} | {"genre", "library_settings"}


def test_a_loan_entered_from_and_to_on_its_page_is_listed_with_both_days(librarian):
    app, keys = librarian.person.app, librarian.loaded.keys
    path = loans_of(librarian.tenant, librarian.loaded, "pippi", "pippi-1")
    page = app.get(f"{path}/@@form", headers=HTML, status=200)
    form = next(form for form in page.forms.values() if "$from.valid" in form.fields)
    form["patron_uid"] = str(keys["ann"])
    form["$from.valid"] = "2027-01-04"
    form["$to.valid"] = "2027-01-17"

    form.submit(headers=HTML, status=303)

    listed = app.get(path, headers=HTML, status=200)
    assert listed.content_type == "text/html"
    assert "2027-01-04 to 2027-01-17" in listed.text
