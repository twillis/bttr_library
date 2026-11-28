import pytest

from conftest import FIXTURE, JSON, fixture_row_count, loans_of


def test_the_first_load_loads_every_row_and_skips_none(librarian):
    assert len(librarian.loaded.loaded) == fixture_row_count()
    assert not librarian.loaded.skipped


def test_a_second_load_skips_every_row_and_keeps_the_keys(librarian, bttr_load_fixture):
    person = librarian.person
    again = bttr_load_fixture(FIXTURE, tenant=person.tenant, as_email=person.email)
    assert not again.loaded
    assert len(again.skipped) == fixture_row_count()
    assert dict(again.keys) == dict(librarian.loaded.keys)


def test_the_loan_still_out_has_an_open_range(librarian):
    path = loans_of(librarian.tenant, librarian.loaded, "hobbit", "hobbit-2")
    loans = librarian.person.app.get(path, headers=JSON, status=200).json["$items"]
    assert [loan["valid"] for loan in loans] == ["[2026-11-20,)"]


@pytest.mark.parametrize(
    ("copy", "local", "due_on"),
    [("hobbit-1", "ann-hobbit-1", "2026-11-22"), ("hobbit-2", "bob-hobbit-2", "2026-12-11")],
    ids=["ended", "still-out"],
)
def test_each_fixture_loan_is_due_its_first_day_plus_springfields_21_days(librarian, copy, local, due_on):
    path = loans_of(librarian.tenant, librarian.loaded, "hobbit", copy)
    loan = librarian.person.app.get(f"{path}/{librarian.loaded.keys[local]}", headers=JSON, status=200).json
    assert loan["due_on"] == due_on
