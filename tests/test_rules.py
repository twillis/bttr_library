"""The library's lending rules on every save (bttr_erp docs/guide/rules.md).

A new loan is due its first day plus the loan period, a patron's open loans stay within the limit,
and a membership of the patron covers the loan's first day.

Springfield's fixture sets a loan period of 21 days and a limit of 2. Bob has one open loan, on hobbit-2;
Ann's one loan is closed. Ann's membership is [2026-01-01,2028-01-01), Bob's [2026-11-01,2027-11-01).
hobbit-3 and pippi-1 are free.
"""

from unittest.mock import ANY

import pytest

from conftest import JSON, lend, list_keys, loans_of

OVER = {"/values/patron_uid": "has 2 open loans; this library lends at most 2"}
OUTSIDE = {"/values/valid": "starts on a day no membership of this patron covers"}
EDIT = "edit"  # a step (EDIT, the index of an earlier step's loan, the valid sent, the refusal)

BOB_SECOND = ("bob", "hobbit-3", "[2026-11-25,)", "2026-12-16")  # Bob's second open loan, within the limit
BOB_CLOSED = ("bob", "pippi-1", "[2026-11-26,2026-11-28)", "2026-12-17")
ANN_FIRST_DAY = ("ann", "hobbit-3", "[2026-01-01,2026-01-04)", "2026-01-22")


def copy_loans(librarian, copy):
    """A fixture copy's loans address; the copy's local name begins with its book's."""
    return loans_of(librarian.tenant, librarian.loaded, copy.split("-")[0], copy)


def key_of(answer):
    """A create answer's key: state.key maps the table's one key column to its value."""
    (key,) = answer.json["state"]["key"].values()
    return str(key)


def create(app, path, values):
    """Create a row over JSON; its key."""
    return key_of(app.post_json(f"{path}/@@form", {"values": values}, headers=JSON, status=201))


def assert_refused(answer, fields):
    assert answer.status_int == 400, answer.text
    assert answer.json["kind"] == "validation"
    assert answer.json["fields"] == fields


def lend_step(app, path, patron_key, valid, expected, due_on=None):
    """Lend; expected is the stored due_on of a loan that stands, or the fields of its refusal. The loan's key."""
    before = list_keys(app, path)
    answer = lend(app, path, patron_key, valid, due_on)
    if isinstance(expected, dict):
        assert_refused(answer, expected)
        assert list_keys(app, path) == before
        return None
    assert answer.status_int == 201, answer.text
    key = key_of(answer)
    assert app.get(f"{path}/{key}", headers=JSON, status=200).json["due_on"] == expected
    return key


def edit_refused(app, path, key, was, valid, fields):
    """Send a loan's valid over JSON; the edit is refused, and the loan still reads the valid it was lent with."""
    row = f"{path}/{key}"
    version = app.get(f"{row}/@@form", headers=JSON, status=200).json["state"]["version"]
    answer = app.put_json(
        f"{row}/@@form", {"values": {"valid": valid}, "version": version}, headers=JSON, expect_errors=True
    )
    assert_refused(answer, fields)
    assert app.get(row, headers=JSON, status=200).json["valid"] == was


def run(librarian, steps):
    app, keys, made = librarian.person.app, librarian.loaded.keys, []
    for step in steps:
        if step[0] == EDIT:
            _, which, valid, fields = step
            copy, key, was = made[which]
            edit_refused(app, copy_loans(librarian, copy), key, was, valid, fields)
            made.append(None)
        else:
            patron, copy, valid, expected = step
            made.append((copy, lend_step(app, copy_loans(librarian, copy), keys[patron], valid, expected), valid))


def set_loan_period(librarian, days):
    """The admin edits Springfield's one settings row over JSON."""
    app, path = librarian.person.app, f"/tenant/{librarian.tenant}/library_settings"
    (row,) = app.get(path, headers=JSON, status=200).json["$items"]
    form = f"{path}/{row['library_settings_uid']}/@@form"
    version = app.get(form, headers=JSON, status=200).json["state"]["version"]
    app.put_json(form, {"values": {"loan_period_days": days}, "version": version}, headers=JSON, status=200)


@pytest.mark.parametrize(
    ("period", "valid", "sent", "due_on"),
    [
        (None, "[2026-11-25,)", None, "2026-12-16"),
        (None, "[2026-11-25,)", "2026-12-31", "2026-12-31"),
        (None, "[2026-11-16,2026-11-20)", None, "2026-12-07"),
        (7, "[2026-11-25,)", None, "2026-12-02"),
    ],
    ids=["open", "a-sent-due-date-is-kept", "closed", "after-the-admin-sets-7-days"],
)
def test_a_new_loan_is_due_its_first_day_plus_the_loan_period(librarian, period, valid, sent, due_on):
    if period is not None:
        set_loan_period(librarian, period)
    path = copy_loans(librarian, "hobbit-3")
    lend_step(librarian.person.app, path, librarian.loaded.keys["ann"], valid, due_on, due_on=sent)


def test_a_tenant_with_no_settings_row_lends_for_the_declared_14_days(signed_in):
    admin = signed_in(role="admin")
    app, tenant = admin.app, f"/tenant/{admin.tenant}"
    book = create(app, f"{tenant}/book", {"title": "Emma"})
    copy = create(app, f"{tenant}/book/{book}/copy", {"barcode": "0001"})
    patron = create(app, f"{tenant}/patron", {"given_name": "Di", "family_name": "Ng"})
    create(app, f"{tenant}/patron/{patron}/membership", {"valid": "[2026-01-01,2027-01-01)"})

    lend_step(app, f"{tenant}/book/{book}/copy/{copy}/loan", patron, "[2026-11-25,)", "2026-12-09")


LIMIT = {
    "a-second-open-loan-stands": [BOB_SECOND],
    "a-third-open-loan-is-refused": [BOB_SECOND, ("bob", "pippi-1", "[2026-11-26,)", OVER)],
    "a-closed-loan-at-the-limit-stands": [BOB_SECOND, BOB_CLOSED],
    "closed-loans-take-no-place": [  # Ann's fixture loan and this first one are closed
        ("ann", "hobbit-3", "[2026-11-16,2026-11-20)", "2026-12-07"),
        ("ann", "hobbit-3", "[2026-11-21,)", "2026-12-12"),
        ("ann", "pippi-1", "[2026-11-21,)", "2026-12-12"),
    ],
    "reopening-a-returned-loan-at-the-limit-is-refused": [BOB_SECOND, BOB_CLOSED, (EDIT, 1, "[2026-11-26,)", OVER)],
}


@pytest.mark.parametrize("steps", list(LIMIT.values()), ids=list(LIMIT))
def test_a_patrons_open_loans_stay_within_the_limit(librarian, steps):
    run(librarian, steps)


MEMBERSHIP = {  # closed three-day loans on hobbit-3, so the limit plays no part
    "its-first-day": ANN_FIRST_DAY,
    "its-last-day": ("ann", "hobbit-3", "[2027-12-31,2028-01-03)", "2028-01-21"),
    "the-day-before": ("ann", "hobbit-3", "[2025-12-31,2026-01-03)", OUTSIDE),
    "the-day-after": ("ann", "hobbit-3", "[2028-01-01,2028-01-04)", OUTSIDE),
    # Ann's membership covers 2026-10-15; Bob's, from 2026-11-01, does not
    "another-patrons-membership-does-not-count": ("bob", "hobbit-3", "[2026-10-15,2026-10-18)", OUTSIDE),
}


@pytest.mark.parametrize("step", list(MEMBERSHIP.values()), ids=list(MEMBERSHIP))
def test_a_loan_starts_on_a_day_a_membership_of_its_patron_covers(librarian, step):
    run(librarian, [step])


def test_a_patron_with_no_membership_is_refused_a_loan(librarian):
    app = librarian.person.app
    cy = create(app, f"/tenant/{librarian.tenant}/patron", {"given_name": "Cy", "family_name": "Lee"})
    lend_step(app, copy_loans(librarian, "hobbit-3"), cy, "[2026-11-25,2026-11-28)", OUTSIDE)


NO_FIRST = {
    # defaults fill nothing, so the database refuses the null due_on in its own words: only the key is asserted
    "create": [("ann", "hobbit-3", "(,)", {"/values/due_on": ANY})],
    # bttr refuses an edited range with no start first, in its own words (bttr_erp rulings, 2026-11-28)
    "edit": [ANN_FIRST_DAY, (EDIT, 0, "(,2026-01-04)", {"/values/valid": "needs a start date"})],
}


@pytest.mark.parametrize("steps", list(NO_FIRST.values()), ids=list(NO_FIRST))
def test_a_loan_with_no_first_day_is_refused(librarian, steps):
    run(librarian, steps)


def test_a_loan_over_the_limit_and_outside_a_membership_is_refused_at_both_fields(librarian):
    run(librarian, [BOB_SECOND, ("bob", "pippi-1", "[2026-10-15,)", {**OVER, **OUTSIDE})])
