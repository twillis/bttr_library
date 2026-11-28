import shutil
import subprocess
import sys

import sqlalchemy

from conftest import DECLARATION, MIGRATIONS, declared_tables


def files_in(folder):
    return {path.relative_to(folder): path.read_bytes() for path in folder.rglob("*") if path.is_file()}


def test_the_committed_migrations_are_what_the_declaration_generates(tmp_path):
    copy = tmp_path / "migrations"
    shutil.copytree(MIGRATIONS, copy)
    before = files_in(copy)

    run = subprocess.run(
        [sys.executable, "-m", "bttr_erp.design", str(DECLARATION), str(copy)], capture_output=True, text=True
    )

    assert run.returncode == 0, run.stderr
    assert "nothing written: the declaration is as last generated" in run.stdout + run.stderr
    after = files_in(copy)
    assert set(after) == set(before)
    assert after == before


def test_every_declared_table_exists_once_migrated(bttr_engine):
    inspector = sqlalchemy.inspect(bttr_engine)
    missing = [name for name in declared_tables() if not inspector.has_table(name, schema="public")]
    assert declared_tables() and not missing
