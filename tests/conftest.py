"""The library's tests, on bttr's test plugin (bttr_erp docs/guide/testing-an-app.md)."""

import configparser
from pathlib import Path
from typing import Any, NamedTuple

import pytest
import yaml

pytest_plugins = ["bttr_erp.testing"]

REPO = Path(__file__).resolve().parent.parent
FIXTURE = REPO / "bttr_library" / "fixtures" / "springfield.yaml"
DECLARATION = REPO / "bttr_library" / "declaration.yaml"
MIGRATIONS = REPO / "bttr_library" / "migrations"
EXAMPLE_INI = REPO / "app.ini.example"

JSON = {"Accept": "application/json"}
HTML = {"Accept": "text/html"}


@pytest.fixture
def bttr_migrations():
    """The migrations app.ini.example names, so the example ini is the one place the name is written."""
    ini = configparser.ConfigParser(interpolation=None)
    with EXAMPLE_INI.open() as text:
        ini.read_file(text)
    return ini["app:main"]["bttr.migrations"]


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


def list_keys(app, path: str) -> set[str]:
    """The keys of the rows in the JSON list at path; a row's key is its <table>_uid."""
    table = path.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
    answer = app.get(path, headers=JSON, status=200)
    return {str(row[f"{table}_uid"]) for row in answer.json["$items"]}
