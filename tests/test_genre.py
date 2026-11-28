"""A librarian (an admin: a member's writes at /ref are 403) changes Springfield's own genres.

The ruling's add, relabel and hide are Add, Edit and Retire of the tenant's own rows (reference-data.md 2, 7 and 8).
"""

from conftest import JSON


def genre_labels(librarian):
    answer = librarian.person.app.get(f"/ref/genre?tenant={librarian.tenant}", headers=JSON, status=200)
    return {genre["label"] for genre in answer.json["$items"]}


def test_the_tenant_lists_its_genres_from_the_fixture(librarian):
    assert {"Fiction", "History", "Children's"} <= genre_labels(librarian)


def test_a_librarian_adds_a_genre(librarian):
    librarian.person.app.post_json(
        f"/ref/genre/@@form?tenant={librarian.tenant}",
        {"values": {"name": "mystery", "label": "Mystery"}},
        headers=JSON,
        expect_errors=True,
    )
    assert "Mystery" in genre_labels(librarian)


def test_a_librarian_relabels_a_genre_by_editing_it(librarian):
    fiction = librarian.loaded.keys["fiction"]
    form = f"/ref/genre/{fiction}/@@form?tenant={librarian.tenant}"
    # An edit sends the version its form was read at (bttr refuses an edit without one: "/version is required");
    # bttr_erp's docs do not say so (docs/backlog.md, "bttr_erp lacks").
    version = librarian.person.app.get(form, headers=JSON, status=200).json["state"]["version"]
    librarian.person.app.put_json(
        form,
        {"values": {"name": "fiction", "label": "Novels"}, "version": version},
        headers=JSON,
        status=200,
    )
    labels = genre_labels(librarian)
    assert "Novels" in labels and "Fiction" not in labels


def test_a_librarian_hides_a_genre_by_retiring_it(librarian):
    history = librarian.loaded.keys["history"]
    librarian.person.app.delete(f"/ref/genre/{history}?tenant={librarian.tenant}", headers=JSON, status=204)
    assert "History" not in genre_labels(librarian)
