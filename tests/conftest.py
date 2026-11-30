"""The library's tests, on bttr's test plugin (bttr_erp docs/guide/testing-an-app.md)."""

import configparser
from pathlib import Path
from typing import Any, NamedTuple

import pytest
import webtest
import yaml

pytest_plugins = ["bttr_erp.testing"]

REPO = Path(__file__).resolve().parent.parent
FIXTURE = REPO / "bttr_library" / "fixtures" / "springfield.yaml"
DECLARATION = REPO / "bttr_library" / "declaration.yaml"
MIGRATIONS = REPO / "bttr_library" / "migrations"
EXAMPLE_INI = REPO / "app.ini.example"

JSON = {"Accept": "application/json"}
HTML = {"Accept": "text/html"}


def example_setting(name: str) -> str:
    """A setting of app.ini.example's [app:main], so the example ini is the one place it is written."""
    ini = configparser.ConfigParser(interpolation=None)
    with EXAMPLE_INI.open() as text:
        ini.read_file(text)
    return ini["app:main"][name]


@pytest.fixture
def bttr_migrations():
    """The migrations app.ini.example names."""
    return example_setting("bttr.migrations")


@pytest.fixture
def bttr_rules():
    """The rules app.ini.example names (bttr_erp docs/guide/rules.md section 8), applied in every test."""
    return example_setting("bttr.rules")


@pytest.fixture
def bttr_settings(bttr_settings):
    """bttr's test settings with the public declaration app.ini.example names (bttr_erp docs/guide/public-pages.md).

    bttr_settings is a plain dict and signed_in's clients share bttr_app (Q325). Until app.ini.example has its
    bttr.public line, this raises KeyError, and every test that builds the app errors at setup for that reason.
    """
    return {**bttr_settings, "bttr.public": example_setting("bttr.public")}


@pytest.fixture
def guest(bttr_app):
    """A person who is not signed in: a client of the same app, with no session and no CSRF token."""
    return webtest.TestApp(bttr_app)


def page_strings(answer) -> list[str]:
    """The text pieces of an HTML answer, entities decoded, one per line."""
    return answer.html.get_text("\n", strip=True).splitlines()


def declared_tables() -> list[str]:
    return [table["name"] for table in yaml.safe_load(DECLARATION.read_text())["tables"]]


def fixture_row_count() -> int:
    return sum(len(table["rows"]) for table in yaml.safe_load(FIXTURE.read_text())["tables"])


class Librarian(NamedTuple):
    person: Any
    tenant: Any
    loaded: Any


@pytest.fixture
def librarian(signed_in, bttr_load_fixture) -> Librarian:
    """An admin of a tenant that holds Springfield's demo fixture, loaded as the README loads it."""
    person = signed_in(role="admin")
    loaded = bttr_load_fixture(FIXTURE, tenant=person.tenant, as_email=person.email)
    return Librarian(person, person.tenant, loaded)


def loans_of(tenant, loaded, book: str, copy: str) -> str:
    """The address of a copy's loans, from the local names of its book and the copy."""
    return f"/tenant/{tenant}/book/{loaded.keys[book]}/copy/{loaded.keys[copy]}/loan"


def anns_memberships(t, loaded) -> str:
    """The address of Ann's memberships, from the tenant and the Loaded."""
    return f"/tenant/{t}/patron/{loaded.keys['ann']}/membership"


# The span after Ann's fixture membership, [2026-01-01,2028-01-01), as range text and as its first and last day.
ANNS_FREE_SPAN = "[2028-01-01,2029-01-01)"
ANNS_FREE_DAYS = ("2028-01-01", "2028-12-31")

# The loan rule's refusal: no submitted membership of the patron covers the loan's first day.
OUTSIDE = {"/values/valid": "starts on a day no submitted membership of this patron covers"}


def move(app, row: str, name: str):
    """A document's move (submit, cancel or amend) over JSON at a row's address; the answer, a refusal included."""
    return app.post_json(f"{row}/@@{name}", {}, headers=JSON, expect_errors=True)


def draft_membership(librarian) -> str:
    """A new membership for Ann at ANNS_FREE_SPAN, saved over JSON, so a draft (LMS-00003); its row address."""
    path = anns_memberships(librarian.tenant, librarian.loaded)
    answer = save(librarian.person.app, path, {"valid": ANNS_FREE_SPAN})
    assert answer.status_int == 201, answer.text
    (key,) = answer.json["state"]["key"].values()
    return f"{path}/{key}"


def version_of(app, form: str) -> str:
    """The version a row's @@form address reads at; an edit sends it back."""
    return app.get(form, headers=JSON, status=200).json["state"]["version"]


def assert_refused(answer, fields):
    assert answer.status_int == 400, answer.text
    assert answer.json["kind"] == "validation"
    assert answer.json["fields"] == fields


def form_holding(page, field: str):
    """The form on an HTML page that holds field; a page also carries other forms, such as sign-out."""
    return next(form for form in page.forms.values() if field in form.fields)


def save(app, path: str, values: dict):
    """Create a row over JSON at a table's address; the answer, a refusal included."""
    return app.post_json(f"{path}/@@form", {"values": values}, headers=JSON, expect_errors=True)


def lend(app, path: str, patron_key, valid: str, due_on: str | None = None):
    """Post a loan over JSON at a copy's loans address; the answer, a refusal included."""
    values = {"patron_uid": str(patron_key), "valid": valid}
    if due_on is not None:
        values["due_on"] = due_on
    return save(app, path, values)


def list_keys(app, path: str) -> set[str]:
    """The keys of the rows in the JSON list at path; a row's key is its <table>_uid."""
    table = path.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
    answer = app.get(path, headers=JSON, status=200)
    return {str(row[f"{table}_uid"]) for row in answer.json["$items"]}
