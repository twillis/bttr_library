"""Two loans of one copy never overlap: bttr's period fact refuses the second (dates.md, Refusals; Q259)."""

import pytest

from conftest import HTML, JSON, list_keys, loans_of


def post_loan(librarian, copy, valid):
    path = loans_of(librarian.tenant, librarian.loaded, "hobbit", copy)
    values = {"patron_uid": str(librarian.loaded.keys["bob"]), "valid": valid}
    before = list_keys(librarian.person.app, path)
    sent = librarian.person.app.post_json(f"{path}/@@form", {"values": values}, headers=JSON, expect_errors=True)
    return before, sent, list_keys(librarian.person.app, path)


@pytest.mark.parametrize(
    ("copy", "valid"),
    [
        ("hobbit-1", "[2026-11-15,2026-11-22)"),  # starts the day hobbit-1's loan [2026-11-01,2026-11-15) ends
        ("hobbit-3", "[2026-11-10,2026-11-20)"),  # the same days as hobbit-1's loan, on a copy with no loan
    ],
    ids=["adjacent", "another-copy"],
)
def test_a_loan_that_overlaps_no_loan_of_its_copy_is_recorded(librarian, copy, valid):
    before, sent, after = post_loan(librarian, copy, valid)
    assert before < after and len(after - before) == 1, sent.text


@pytest.mark.parametrize(
    ("copy", "valid"),
    [
        ("hobbit-1", "[2026-11-10,2026-11-20)"),  # inside and past hobbit-1's loan [2026-11-01,2026-11-15)
        ("hobbit-2", "[2026-12-01,2026-12-10)"),  # hobbit-2 is still out: its loan is [2026-11-20,)
    ],
    ids=["overlapping", "copy-still-out"],
)
def test_an_overlapping_loan_is_refused_and_nothing_is_written(librarian, copy, valid):
    before, sent, after = post_loan(librarian, copy, valid)
    assert sent.status_int == 409
    assert sent.json["kind"] == "conflict"
    assert sent.json["fields"]["/values/valid"] == "overlaps another row"
    assert after == before


def test_an_overlapping_loan_entered_on_its_page_is_refused_on_the_page(librarian):
    app = librarian.person.app
    path = loans_of(librarian.tenant, librarian.loaded, "hobbit", "hobbit-1")
    before = list_keys(app, path)
    page = app.get(f"{path}/@@form", headers=HTML, status=200)
    form = next(form for form in page.forms.values() if "$from.valid" in form.fields)
    form["patron_uid"] = str(librarian.loaded.keys["bob"])
    form["$from.valid"] = "2026-11-10"
    form["$to.valid"] = "2026-11-19"

    refused = form.submit(headers=HTML, status=409)

    assert refused.content_type == "text/html"
    assert "overlaps another row" in refused.text
    assert list_keys(app, path) == before
