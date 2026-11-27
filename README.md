# bttr_library

A library run on [bttr_erp](../bttr_erp): books and their copies, authors, genres, patrons, loans and holds.

It is bttr_erp's first proof app (bttr_erp `requirements/system.md`, section 7, phase 1: "Library management", from
Frappe's tutorial app). It matches the tutorial's intent, not its behaviour. Like `bttr_examples` for Clojure bttr, it
is a **consumer** of bttr_erp, not part of it: what it needs and bttr_erp lacks becomes bttr_erp's work.

- `library.yaml` declares the tables, in bttr_erp's declaration format.
- `requirements/` holds what the operator has decided for the library.
- bttr_erp is an editable path dependency (`pyproject.toml`).
