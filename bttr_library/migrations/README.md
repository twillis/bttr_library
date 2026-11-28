# Migrations

python -m bttr_erp.design writes this app's migration files into this folder, and python -m bttr_erp.migrate applies
them. A file that has been applied must not be edited: migrate refuses it. Write a change as a new file instead.
Until the first real deploy, the set may be regenerated from scratch, and a database made before is recreated (the
operator, 2026-11-28, `requirements/rulings.md`, "The library's rules").
