"""A membership is a document (bttr_erp docs/guide/declaring-a-table.md section 8; json-saves.md section 7): a new one
is a draft, a submit makes it count and locks it, an admin cancels it and amends it into a new draft copy, LMS-00001-1.

Springfield's fixture loads ann-2026 [2026-01-01,2028-01-01) and bob-2026 submitted. Refusals carry the words measured
in Q344, Q346, Q347 and Q349; record pages are as measured in Q345.
"""

import pytest

from conftest import (
    HTML,
    JSON,
    OUTSIDE,
    anns_memberships,
    assert_refused,
    draft_membership,
    lend,
    list_keys,
    loans_of,
    move,
    page_strings,
    save,
    version_of,
)


def ann_2026(librarian):
    return f"{anns_memberships(librarian.tenant, librarian.loaded)}/{librarian.loaded.keys['ann-2026']}"


def read(app, row):
    return app.get(row, headers=JSON, status=200).json


def status_of(app, row):
    return read(app, row).get("document_status")


def key_of(row):
    return row.rsplit("/", 1)[-1]


def body(answer, expected):
    """The keys of a JSON refusal that expected names."""
    return {name: answer.json.get(name) for name in expected}


def apply_moves(app, row, names):
    """Make each move in turn, each answering 200; moves after an amend are the copy's. The last row moved."""
    path = row.rsplit("/", 1)[0]
    for name in names:
        before = list_keys(app, path)
        answer = move(app, row, name)
        assert answer.status_int == 200, f"{name}: {answer.text}"
        if name == "amend":
            (copy,) = list_keys(app, path) - before
            row = f"{path}/{copy}"
    return row


LOCKED = "membership {key} is submitted, so it is locked; an admin cancels it"  # after "public.membership: " (Q347)
START = {"draft": None, "submitted": [], "cancelled": ["cancel"]}  # None: a new draft; a list: moves on ann-2026


def row_in(librarian, state):
    """A membership in state, made by the librarian (an admin); its row address."""
    app = librarian.person.app
    if START[state] is None:
        row = draft_membership(librarian)
    else:
        row = ann_2026(librarian)
        apply_moves(app, row, START[state])
    assert status_of(app, row) == state
    return row


@pytest.mark.parametrize(("patron", "name"), [("ann", "ann-2026"), ("bob", "bob-2026")], ids=["ann", "bob"])
def test_the_fixtures_memberships_load_submitted(librarian, patron, name):
    keys = librarian.loaded.keys
    row = read(librarian.person.app, f"/tenant/{librarian.tenant}/patron/{keys[patron]}/membership/{keys[name]}")
    assert {column: row.get(column) for column in ("document_status", "amended_from")} == {
        "document_status": "submitted",
        "amended_from": None,
    }


def test_a_new_membership_is_a_draft(librarian):
    assert status_of(librarian.person.app, draft_membership(librarian)) == "draft"


@pytest.mark.parametrize(
    ("moves", "refusal"),
    [
        ([], OUTSIDE),
        (["submit"], None),
        (["submit", "cancel"], OUTSIDE),
        (["submit", "cancel", "amend"], OUTSIDE),  # the copy is a draft, the original cancelled
        (["submit", "cancel", "amend", "submit"], None),  # the copy takes its original's dates
    ],
    ids=["draft", "submitted", "cancelled", "amended", "the-amended-copy-submitted"],
)
def test_only_a_submitted_membership_covers_a_loan(librarian, moves, refusal):
    app, t = librarian.person.app, librarian.tenant
    cy = save(app, f"/tenant/{t}/patron", {"given_name": "Cy", "family_name": "Lee"})
    (cy_key,) = cy.json["state"]["key"].values()
    memberships = f"/tenant/{t}/patron/{cy_key}/membership"
    made = save(app, memberships, {"valid": "[2026-01-01,2027-01-01)"})
    assert made.status_int == 201, made.text
    (membership,) = made.json["state"]["key"].values()
    apply_moves(app, f"{memberships}/{membership}", moves)

    answer = lend(app, loans_of(t, librarian.loaded, "hobbit", "hobbit-3"), cy_key, "[2026-11-25,2026-11-28)")

    if refusal is None:
        assert answer.status_int == 201, answer.text
    else:
        assert_refused(answer, refusal)


@pytest.mark.parametrize(
    ("role", "state", "name", "status", "after"),
    [
        ("member", "draft", "submit", 200, "submitted"),
        ("member", "submitted", "cancel", 403, "submitted"),
        ("member", "cancelled", "amend", 403, "cancelled"),
        ("read-only", "draft", "submit", 403, "draft"),
        ("admin", "draft", "submit", 200, "submitted"),
        ("admin", "submitted", "cancel", 200, "cancelled"),
        ("admin", "cancelled", "amend", 200, "cancelled"),  # the original stays cancelled; the copy is new
    ],
    ids=lambda value: str(value),
)
def test_who_may_make_each_move(librarian, signed_in, role, state, name, status, after):
    row = row_in(librarian, state)
    person = signed_in(role=role, tenant=librarian.tenant)

    answer = move(person.app, row, name)

    assert answer.status_int == status, answer.text
    assert status_of(librarian.person.app, row) == after


@pytest.mark.parametrize(
    ("state", "before", "name", "message", "after"),
    [
        ("draft", [], "cancel", "membership {key}: a draft is submitted before it is cancelled", "draft"),
        ("submitted", [], "submit", LOCKED, "submitted"),
        ("submitted", [], "amend", "only a cancelled document is amended; membership {key} is submitted", "submitted"),
        ("cancelled", ["amend"], "amend", "membership {key} is amended already", "cancelled"),
    ],
    ids=["cancel-a-draft", "submit-a-submitted", "amend-a-submitted", "amend-twice"],
)
def test_a_move_its_state_does_not_allow_is_refused(librarian, state, before, name, message, after):
    app, row = librarian.person.app, row_in(librarian, state)
    apply_moves(app, row, before)
    memberships = list_keys(app, row.rsplit("/", 1)[0])

    answer = move(app, row, name)

    assert answer.status_int == 422, answer.text
    words = f"public.membership: {message.format(key=key_of(row))}"
    expected = {"kind": "unprocessable", "message": words, "fields": {}}
    assert body(answer, expected) == expected
    assert status_of(app, row) == after
    assert list_keys(app, row.rsplit("/", 1)[0]) == memberships  # no copy was written


def edit_paid(app, row):
    form = f"{row}/@@form"
    values = {"values": {"paid": True}, "version": version_of(app, form)}
    return app.put_json(form, values, headers=JSON, expect_errors=True)


def delete_over_json(app, row):
    return app.delete(row, headers=JSON, expect_errors=True)


def remove_on_the_page(app, row):
    return app.post(f"{row}/@@remove", headers=HTML, expect_errors=True)


@pytest.mark.parametrize(
    ("send", "expected"),
    [
        (edit_paid, {"kind": "unprocessable", "message": "{key} is submitted, so it is locked", "fields": {}}),
        (delete_over_json, {"kind": "unprocessable", "message": LOCKED}),
        (remove_on_the_page, None),  # a refusal page: only its status is measured
    ],
    ids=["edit", "delete", "remove-on-the-page"],
)
def test_a_submitted_membership_is_locked(librarian, send, expected):
    app, row = librarian.person.app, ann_2026(librarian)

    answer = send(app, row)

    assert answer.status_int == 422, answer.text
    if expected is not None:
        expected = {**expected, "message": f"public.membership: {expected['message'].format(key=key_of(row))}"}
        assert body(answer, expected) == expected
    after = read(app, row)
    assert (after["paid"], after.get("document_status")) == (False, "submitted")


def test_an_amended_copy_takes_the_number_with_a_suffix(librarian):
    app, row = librarian.person.app, ann_2026(librarian)
    original = read(app, row)

    copy = apply_moves(app, row, ["cancel", "amend"])

    made = read(app, copy)
    assert made.get("number") == "LMS-00001-1"
    assert str(made.get("amended_from")) == str(librarian.loaded.keys["ann-2026"])
    assert made.get("document_status") == "draft"
    # valid shows the copy takes its original's values; paid is false on both, so it only documents the copy
    assert (made["valid"], made["paid"]) == (original["valid"], original["paid"])
    submitted = move(app, copy, "submit")
    assert submitted.status_int == 200, submitted.text


def test_a_draft_may_overlap_but_its_submit_is_refused(librarian):
    app, path = librarian.person.app, anns_memberships(librarian.tenant, librarian.loaded)
    made = save(app, path, {"valid": "[2027-01-01,2027-06-01)"})  # inside ann-2026, which is submitted
    assert made.status_int == 201, made.text
    (key,) = made.json["state"]["key"].values()
    row = f"{path}/{key}"

    answer = move(app, row, "submit")

    assert answer.status_int == 409, answer.text
    expected = {
        "kind": "conflict",
        "message": "public.membership: a value under membership_no_overlap overlaps another row",
        "fields": {},
    }
    assert body(answer, expected) == expected
    assert status_of(app, row) == "draft"


def buttons(form):
    html = form.html
    return [b.get_text(strip=True) for b in html.find_all("button")] + [
        i.get("value") for i in html.find_all("input", attrs={"type": "submit"})
    ]


@pytest.mark.parametrize(
    ("role", "state", "forms", "edit", "from_status"),
    [
        ("admin", "submitted", {"/@@cancel": ["Cancel"]}, False, ["Status", "submitted", "History"]),
        ("member", "submitted", {}, False, ["Status", "submitted", "History"]),
        ("admin", "draft", {"/@@submit": ["Submit"], "/@@remove": ["Recorded in error"]}, True, ["Status", "draft"]),
    ],
    ids=["admin-on-ann-2026", "member-on-ann-2026", "admin-on-a-draft"],
)
def test_the_record_page_offers_the_moves(librarian, signed_in, role, state, forms, edit, from_status):
    row = row_in(librarian, state)
    person = signed_in(role=role, tenant=librarian.tenant)

    page = person.app.get(row, headers=HTML, status=200)

    # each form's action, less the row's address; sign-out is on every page
    assert {form.action.replace(row, ""): buttons(form) for form in page.forms.values()} == {
        "/sign-out": ["Sign out"],
        **forms,
    }
    assert any(a.get_text(strip=True) == "Edit" for a in page.html.find_all("a")) is edit
    strings = page_strings(page)
    assert "Status" in strings, strings
    assert strings[strings.index("Status") :][: len(from_status)] == from_status
