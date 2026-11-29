"""Springfield's public catalogue (Run L5): a guest, not signed in, reads the published books at /public/<t>/book
(bttr_erp docs/guide/public-pages.md), as Frappe's tutorial's portal does.

Rulings 2026-11-29 (requirements/rulings.md, 'The rest of Frappe's tutorial'): a guest sees a book's own columns,
title, ISBN, genre, publisher, description and cover, and not its authors or whether a copy is in; a book is not
public until a librarian marks it published, and Springfield's fixture publishes both its books.
"""

import base64

import pytest
import webtest

from conftest import FIXTURE, HTML, JSON, declared_tables, form_holding, list_keys, page_strings, save

PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
)  # a valid 1x1 PNG


def public(librarian, *parts) -> str:
    return "/".join([f"/public/{librarian.tenant}", *(str(part) for part in parts)])


def staff_book(librarian, key) -> str:
    return f"/tenant/{librarian.tenant}/book/{key}"


def text_of(answer) -> str:
    return "\n".join(page_strings(answer))


def guest_list(guest, librarian) -> str:
    return text_of(guest.get(public(librarian, "book"), headers=HTML, status=200))


def new_book(librarian, title: str) -> str:
    """A book a librarian saves over JSON, leaving published out; its key."""
    app, path = librarian.person.app, f"/tenant/{librarian.tenant}/book"
    before = list_keys(app, path)
    sent = save(app, path, {"title": title})
    added = list_keys(app, path) - before
    assert len(added) == 1, sent.text
    return added.pop()


def upload_cover(librarian, key) -> None:
    app = librarian.person.app
    form = form_holding(app.get(f"{staff_book(librarian, key)}/@@form", headers=HTML, status=200), "cover")
    form["cover"] = webtest.Upload("cover.png", PNG, "image/png")
    form.submit(headers=HTML, status=303)


def test_the_guests_list_shows_each_published_book_linked_to_its_page(librarian, guest):
    page = guest.get(public(librarian, "book"), headers=HTML, status=200)
    assert {"The Hobbit", "Pippi Longstocking"} <= set(page_strings(page))
    hrefs = [a.get("href", "") for a in page.html.find_all("a")]
    for name in ("hobbit", "pippi"):
        address = public(librarian, "book", librarian.loaded.keys[name])
        assert any(href.endswith(address) for href in hrefs), (name, hrefs)


@pytest.mark.parametrize(
    ("name", "title", "publisher", "genre", "isbn", "formatted", "markdown", "author"),
    [
        ("hobbit", "The Hobbit", "HarperCollins", "Fiction", "9780261102217",
         "<em>hobbit</em>", "*hobbit*", "J. R. R."),
        ("pippi", "Pippi Longstocking", "Rabén & Sjögren", "Children's", None,
         "<em>strongest</em>", "*strongest*", "Astrid"),
    ],
    ids=["hobbit", "pippi"],
)
def test_a_books_public_page_shows_its_own_columns_and_nothing_else(
    librarian, guest, name, title, publisher, genre, isbn, formatted, markdown, author
):
    page = guest.get(public(librarian, "book", librarian.loaded.keys[name]), headers=HTML, status=200)
    text = text_of(page)
    for shown in (title, publisher, genre, isbn):
        assert shown is None or shown in text, shown
    assert formatted in page.text
    assert markdown not in page.text
    # a copy's label is its book's title and barcode, "The Hobbit · 0001"; a barcode cannot sit in a hex uuid
    for hidden in (author, "Ann Smith", "Bob Jones", "Large print", "· 0001", "· 0004"):
        assert hidden not in text, hidden
    # the headings only: that published itself is hidden is shown by the 400 on ?$sort=published below
    assert not {"Published", "Created by", "Updated by"} & set(page_strings(page))


def test_the_tables_page_links_to_books_and_no_other_table(librarian, guest):
    page = guest.get(public(librarian), headers=HTML, status=200)
    prefix = public(librarian) + "/"
    linked = {
        href.split(prefix, 1)[1].split("?")[0].split("/")[0]
        for href in (a.get("href", "") for a in page.html.find_all("a"))
        if prefix in href
    }
    assert linked - {""} == {"book"}


@pytest.mark.parametrize("name", ["hobbit", "pippi"])
def test_the_fixture_publishes_each_book(librarian, name):
    row = librarian.person.app.get(staff_book(librarian, librarian.loaded.keys[name]), headers=JSON, status=200).json
    assert row.get("published") is True


def test_a_new_book_is_not_published_until_marked(librarian, guest):
    key = new_book(librarian, "Middlemarch")

    row = librarian.person.app.get(staff_book(librarian, key), headers=JSON, status=200).json
    assert row.get("published") is False
    assert "Middlemarch" not in guest_list(guest, librarian)
    guest.get(public(librarian, "book", key), headers=HTML, status=404)


@pytest.mark.parametrize(
    ("which", "typed", "status"),
    [("new", "yes", 200), ("hobbit", "no", 404)],
    ids=["typed-yes-publishes-a-new-book", "typed-no-takes-the-hobbit-down"],
)
def test_a_librarian_marks_a_book_published_on_its_form_page(librarian, guest, which, typed, status):
    if which == "new":
        key, title = new_book(librarian, "Middlemarch"), "Middlemarch"
    else:
        key, title = librarian.loaded.keys["hobbit"], "The Hobbit"
    app = librarian.person.app
    form = form_holding(app.get(f"{staff_book(librarian, key)}/@@form", headers=HTML, status=200), "published")
    form["published"] = typed

    form.submit(headers=HTML, status=303)

    guest.get(public(librarian, "book", key), headers=HTML, status=status)
    assert (title in guest_list(guest, librarian)) is (status == 200)


def test_a_cover_is_served_to_a_guest_only_on_a_published_book(librarian, guest):
    hobbit = librarian.loaded.keys["hobbit"]
    # the upload resubmits the whole form, Published included, and a boolean's shown text reads back unchanged
    # (bttr_erp docs/web-pages.md), so the hobbit stays published
    upload_cover(librarian, hobbit)

    image = guest.get(public(librarian, "book", hobbit, "@image", "cover"), status=200)
    assert image.body == PNG

    unpublished = new_book(librarian, "Middlemarch")
    upload_cover(librarian, unpublished)
    librarian.person.app.get(f"{staff_book(librarian, unpublished)}/@image/cover", status=200)
    guest.get(public(librarian, "book", unpublished, "@image", "cover"), status=404)


@pytest.mark.parametrize("table", [t for t in declared_tables() if t != "book"])
def test_a_table_not_declared_public_is_not_found(librarian, guest, table):
    guest.get(public(librarian, "book"), headers=HTML, status=200)
    guest.get(public(librarian, table), headers=HTML, status=404)


@pytest.mark.parametrize("child", ["copy", "book_author"])
def test_no_table_below_a_public_book_is_found(librarian, guest, child):
    guest.get(public(librarian, "book"), headers=HTML, status=200)
    guest.get(public(librarian, "book", librarian.loaded.keys["hobbit"], child), headers=HTML, status=404)


@pytest.mark.parametrize(
    ("query", "name"),
    [("$sort=published", "published"), ("published=true", "published"), ("$sort=created_at", "created_at"),
     ("$sort=$author", "$author")],
    ids=["sort-published", "filter-published", "sort-unlisted-column", "sort-a-name-book-lacks"],
)
def test_a_query_key_naming_an_unlisted_column_is_refused(librarian, guest, query, name):
    guest.get(public(librarian, "book"), headers=HTML, status=200)
    refused = guest.get(f"{public(librarian, 'book')}?{query}", headers=HTML, status=400)
    assert f"{name} is nothing a guest may filter or sort by" in refused.text


def test_another_tenants_published_book_is_not_found_under_this_tenant(
    librarian, guest, signed_in, bttr_load_fixture
):
    other = signed_in(role="admin")
    theirs = bttr_load_fixture(FIXTURE, tenant=other.tenant, as_email=other.email).keys["hobbit"]
    guest.get(public(librarian, "book"), headers=HTML, status=200)
    guest.get(f"/public/{other.tenant}/book/{theirs}", headers=HTML, status=200)

    guest.get(public(librarian, "book", theirs), headers=HTML, status=404)


def test_a_guests_post_is_refused_and_writes_nothing(librarian, guest):
    app, books = librarian.person.app, f"/tenant/{librarian.tenant}/book"
    before = list_keys(app, books)
    guest.get(public(librarian, "book"), headers=HTML, status=200)

    guest.post(public(librarian, "book"), {"title": "Middlemarch"}, headers=HTML, status=400)

    assert list_keys(app, books) == before
