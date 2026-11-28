"""A copy, a loan and a hold are named by who and what, the same in a list, a get and a page (bttr_erp
docs/guide/declaring-a-table.md, "A row's label": a reference part shows that row's whole label, set off by " · ")."""

import re

import pytest

from conftest import HTML, JSON, loans_of


def under(book, table):
    return lambda t, loaded: f"/tenant/{t}/book/{loaded.keys[book]}/{table}"


# (address from the tenant and the Loaded, the row's local name in Springfield, the label it reads)
CASES = [
    (under("hobbit", "copy"), "hobbit-1", "The Hobbit · 0001"),
    (lambda t, loaded: loans_of(t, loaded, "hobbit", "hobbit-1"), "ann-hobbit-1", "The Hobbit · 0001 · Ann Smith"),
    (lambda t, loaded: f"/tenant/{t}/loan", "bob-hobbit-2", "The Hobbit · 0002 · Bob Jones"),  # still out: no dates
    (under("pippi", "hold"), "ann-pippi", "Pippi Longstocking · Ann Smith"),  # its note is not in the label
    (lambda t, loaded: f"/tenant/{t}/hold", "ann-pippi", "Pippi Longstocking · Ann Smith"),  # the hold queue
]
IDS = ["copy-under-book", "loan-under-copy", "loan-top-level", "hold-under-book", "hold-queue"]


def table_of(path):
    """The address's last segment, as conftest.list_keys takes it."""
    return path.split("?")[0].rstrip("/").rsplit("/", 1)[-1]


def is_key(item, table, loaded, local):
    return str(item[f"{table}_uid"]) == str(loaded.keys[local])


@pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
def test_a_list_names_each_row_by_its_label(librarian, address, local, label):
    app, loaded = librarian.person.app, librarian.loaded
    path = address(librarian.tenant, loaded)
    table = table_of(path)

    items = app.get(path, headers=JSON, status=200).json["$items"]

    matching = [item for item in items if is_key(item, table, loaded, local)]
    assert len(matching) == 1, items
    assert matching[0]["$row_label"] == label


@pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
def test_a_get_names_the_row_by_the_same_label(librarian, address, local, label):
    app, loaded = librarian.person.app, librarian.loaded
    path = address(librarian.tenant, loaded)
    table = table_of(path)

    row = app.get(f"{path}/{loaded.keys[local]}", headers=JSON, status=200).json

    assert is_key(row, table, loaded, local)
    assert row["$row_label"] == label


@pytest.mark.parametrize("page", ["record", "list"])
@pytest.mark.parametrize(("address", "local", "label"), CASES, ids=IDS)
def test_a_page_shows_the_label(librarian, address, local, label, page):
    app, loaded = librarian.person.app, librarian.loaded
    path = address(librarian.tenant, loaded)
    if page == "record":
        path = f"{path}/{loaded.keys[local]}"

    answer = app.get(path, headers=HTML, status=200)

    assert answer.content_type == "text/html"
    # The label is one element's whole text (the row's link, a crumb or the title), so a crumb trail that happens to
    # join "The Hobbit" and "0001" with its own separator does not pass for the copy's label.
    assert re.search(rf">\s*{re.escape(label)}\s*<", answer.text), answer.text
