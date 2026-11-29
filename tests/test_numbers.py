"""Memberships are numbered by Springfield's series, LMS-00001, LMS-00002 and on, set by bttr on each insert and never
sent (bttr_erp docs/guide/declaring-a-table.md section 7; requirements/rulings.md, 2026-11-29: LMS- and five digits,
no year, gaps allowed). Springfield's fixture numbers Ann's ann-2026 first and Bob's bob-2026 second, in file order.
"""

import pytest
from bttr_erp.repo.refusal import Refusal

from conftest import HTML, JSON, anns_memberships, assert_refused, form_holding, list_keys, save, version_of

SERVER_MANAGED = "is server-managed, so it is not sent"  # the measured words (Q337)


def numbers(app, path) -> set[str]:
    """The number of each row in the JSON list at path."""
    return {row.get("number") for row in app.get(path, headers=JSON, status=200).json["$items"]}


def ann_2026(librarian):
    return f"{anns_memberships(librarian.tenant, librarian.loaded)}/{librarian.loaded.keys['ann-2026']}"


@pytest.mark.parametrize(
    ("patron", "name", "number"),
    [("ann", "ann-2026", "LMS-00001"), ("bob", "bob-2026", "LMS-00002")],
    ids=["ann-first", "bob-second"],
)
def test_the_fixture_numbers_its_memberships_in_file_order(librarian, patron, name, number):
    keys = librarian.loaded.keys
    path = f"/tenant/{librarian.tenant}/patron/{keys[patron]}/membership/{keys[name]}"
    assert librarian.person.app.get(path, headers=JSON, status=200).json.get("number") == number


def make_over_json(app, path):
    answer = save(app, path, {"valid": "[2028-01-01,2029-01-01)"})  # after Ann's [2026-01-01,2028-01-01)
    assert answer.status_int == 201, answer.text


def make_on_the_page(app, path):
    form = form_holding(app.get(f"{path}/@@form", headers=HTML, status=200), "paid")
    form["$from.valid"] = "2028-01-01"
    form["$to.valid"] = "2028-12-31"
    form["paid"] = "no"
    form.submit(headers=HTML, status=303)


@pytest.mark.parametrize("make", [make_over_json, make_on_the_page], ids=["json", "page"])
def test_a_new_membership_gets_the_next_number(librarian, make):
    app, path = librarian.person.app, anns_memberships(librarian.tenant, librarian.loaded)

    make(app, path)

    # Bob's LMS-00002 is taken, so Ann's new membership is LMS-00003
    assert numbers(app, path) == {"LMS-00001", "LMS-00003"}


@pytest.mark.parametrize("medium", ["html", "json"])
@pytest.mark.parametrize("which", ["edit", "create"])
def test_the_form_has_no_number(librarian, which, medium):
    # The html cases hold today too (membership has no number column yet): they guard that the build adds no input.
    app = librarian.person.app
    row = ann_2026(librarian) if which == "edit" else anns_memberships(librarian.tenant, librarian.loaded)
    form = f"{row}/@@form"

    if medium == "html":
        assert "number" not in form_holding(app.get(form, headers=HTML, status=200), "paid").fields
    else:
        document = app.get(form, headers=JSON, status=200).json
        assert "number" not in [field["name"] for field in document["fields"]]
        assert {"name": "number", "why": "server-managed"} in document["not_sent"]  # Q340


@pytest.mark.parametrize("key", ["number__~", "$row_label__~"])
def test_a_membership_is_found_by_its_number(librarian, key):
    found = list_keys(librarian.person.app, f"/tenant/{librarian.tenant}/membership?{key}=LMS-00002")
    assert found == {str(librarian.loaded.keys["bob-2026"])}


def send_in_a_create(librarian):
    app, path = librarian.person.app, anns_memberships(librarian.tenant, librarian.loaded)

    answer = save(app, path, {"valid": "[2028-01-01,2029-01-01)", "number": "LMS-99999"})

    assert_refused(answer, {"/values/number": SERVER_MANAGED})
    assert numbers(app, path) == {"LMS-00001"}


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
    assert app.get(row, headers=JSON, status=200).json.get("number") == "LMS-00001"


@pytest.mark.parametrize("send", [send_in_a_create, send_in_an_edit], ids=["create", "edit"])
def test_a_sent_number_is_refused_and_nothing_is_written(librarian, send):
    send(librarian)


MINE = """\
tables:
  - name: patron
    rows:
      pat: {given_name: Pat, family_name: Lee}
  - name: membership
    rows:
      mine: {patron_uid: pat, valid: "[2026-01-01,2027-01-01)", number: MINE}
"""


def test_a_fixture_that_writes_a_number_is_refused(signed_in, bttr_load_fixture, tmp_path):
    person = signed_in(role="admin")
    path = tmp_path / "mine.yaml"
    path.write_text(MINE)

    with pytest.raises(Refusal) as refused:
        bttr_load_fixture(path, tenant=person.tenant, as_email=person.email)

    # the measured words (Q335); today's read "number is not a column of public.membership" (Q338)
    assert str(refused.value) == "membership mine: public.membership: number is set by the layer"
    # the whole load rolled back: Pat, listed before the membership, was not kept either
    assert person.app.get(f"/tenant/{person.tenant}/patron", headers=JSON, status=200).json["$total"] == 0
