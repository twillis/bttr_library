"""The fields of Frappe's Library Management tutorial that the library lacked (Run L4; requirements/rulings.md,
'The rest of Frappe's tutorial'): a book's Markdown description, cover and publisher; a patron's phone; a
membership's paid yes/no, a text box on the form page (Q315 'a').

Springfield's fixture gives each book a description and a publisher, and loads no cover, phone or paid value.
"""

import base64

import pytest
import webtest

from conftest import HTML, JSON, form_holding, list_keys, save

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
)  # a valid 1x1 PNG

HOBBIT = (
    "Bilbo Baggins, a *hobbit*, is swept into a quest for a dragon's gold.\n\n"
    "The first of Tolkien's books of Middle-earth.\n"
)
PIPPI = "The *strongest* girl in the world lives alone at Villa Villekulla with a horse and a monkey.\n"


def books(t, loaded):
    return f"/tenant/{t}/book"


def patrons(t, loaded):
    return f"/tenant/{t}/patron"


def anns_memberships(t, loaded):
    return f"/tenant/{t}/patron/{loaded.keys['ann']}/membership"


def book(librarian, name):
    return f"/tenant/{librarian.tenant}/book/{librarian.loaded.keys[name]}"


def fixture_membership(librarian, patron, name):
    keys = librarian.loaded.keys
    return f"/tenant/{librarian.tenant}/patron/{keys[patron]}/membership/{keys[name]}"


def read(app, path):
    return app.get(path, headers=JSON, status=200).json


@pytest.mark.parametrize(
    ("address", "column", "control"),
    [
        # each control as the tag and type bttr sends: webtest 3.0.7 reads a <textarea> as its Text field, never
        # as its Textarea class (it picks the class from the type attribute, which a textarea has none of)
        (books, "description", ("textarea", None)),
        (books, "cover", ("input", "file")),
        (books, "publisher", ("input", "text")),
        (patrons, "phone", ("input", "text")),
        # changes when bttr_erp shows a yes/no field as a checkbox (Q312 (2), Q315)
        (anns_memberships, "paid", ("input", "text")),
    ],
    ids=["description", "cover", "publisher", "phone", "paid"],
)
def test_each_new_field_has_its_control_on_the_form_page(librarian, address, column, control):
    path = address(librarian.tenant, librarian.loaded)
    page = librarian.person.app.get(f"{path}/@@form", headers=HTML, status=200)
    element = form_holding(page, column).html.find(attrs={"name": column})
    assert (element.name, element.get("type")) == control


@pytest.mark.parametrize(
    ("address", "values", "expected"),
    [
        (
            books,
            {"title": "Middlemarch", "publisher": "Blackwood", "description": "A *study* of\n\nprovincial life."},
            {"publisher": "Blackwood", "description": "A *study* of\n\nprovincial life."},
        ),
        (patrons, {"given_name": "Cy", "family_name": "Lee", "phone": "555-0100"}, {"phone": "555-0100"}),
        # both ranges after Ann's fixture membership, which ends 2028-01-01, and apart from each other (Q320)
        (anns_memberships, {"valid": "[2028-01-01,2029-01-01)", "paid": True}, {"paid": True}),
        (anns_memberships, {"valid": "[2029-01-01,2030-01-01)"}, {"paid": False}),
    ],
    ids=["book", "patron", "membership-paid", "membership-paid-left-out-is-not-paid"],
)
def test_each_new_field_round_trips_over_json(librarian, address, values, expected):
    app, path = librarian.person.app, address(librarian.tenant, librarian.loaded)
    before = list_keys(app, path)

    sent = save(app, path, values)

    added = list_keys(app, path) - before
    assert len(added) == 1, sent.text
    row = read(app, f"{path}/{added.pop()}")
    assert {column: row.get(column) for column in expected} == expected


@pytest.mark.parametrize(
    ("name", "description", "publisher"),
    [("hobbit", HOBBIT, "HarperCollins"), ("pippi", PIPPI, "Rabén & Sjögren")],
    ids=["hobbit", "pippi"],
)
def test_the_fixture_gives_each_book_its_description_and_publisher_and_no_cover(
    librarian, name, description, publisher
):
    row = read(librarian.person.app, book(librarian, name))
    assert {column: row[column] for column in ("description", "publisher", "cover")} == {
        "description": description,
        "publisher": publisher,
        "cover": None,
    }


def test_a_books_markdown_description_is_shown_formatted(librarian):
    page = librarian.person.app.get(book(librarian, "hobbit"), headers=HTML, status=200)
    assert "<em>hobbit</em>" in page.text
    assert "*hobbit*" not in page.text


@pytest.mark.parametrize(("patron", "name"), [("ann", "ann-2026"), ("bob", "bob-2026")], ids=["ann", "bob"])
def test_the_fixtures_memberships_are_not_paid(librarian, patron, name):
    assert read(librarian.person.app, fixture_membership(librarian, patron, name))["paid"] is False


def test_a_librarian_uploads_a_cover_on_the_books_form(librarian):
    app, row = librarian.person.app, book(librarian, "hobbit")
    form = form_holding(app.get(f"{row}/@@form", headers=HTML, status=200), "cover")
    assert form.enctype == "multipart/form-data"  # web-pages.md: the image form posts multipart
    form["cover"] = webtest.Upload("cover.png", PNG, "image/png")

    form.submit(headers=HTML, status=303)

    image = app.get(f"{row}/@image/cover", status=200)
    assert image.content_type == "image/png"
    assert image.body == PNG
    assert read(app, row)["$cover"] == "cover.png"
    assert "/@image/cover" in app.get(row, headers=HTML, status=200).text


@pytest.mark.parametrize(
    ("typed", "status", "stored"),
    [("yes", 303, True), ("", 400, False)],  # emptied on an edit, paid is refused as required (Q312 (2))
    ids=["typed-yes-is-paid", "cleared-is-refused"],
)
def test_paid_on_the_form_page(librarian, typed, status, stored):
    app, row = librarian.person.app, fixture_membership(librarian, "ann", "ann-2026")
    form = form_holding(app.get(f"{row}/@@form", headers=HTML, status=200), "paid")
    form["paid"] = typed

    answer = form.submit(headers=HTML, status=status)

    if status == 400:
        assert "is required" in answer.text
    assert read(app, row)["paid"] is stored
