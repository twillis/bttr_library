# Ideals

Every run on this codebase is held to these, whoever makes the request.

Well-defined layers with explicit interfaces between them, so the system can absorb change over time.

Code a competent newcomer can read top to bottom and follow without executing it in their head. Prefer plain statements and named intermediate values over compression; a clever one-liner is a cost, not an achievement. Small is good only when it is also clear. Impeccably organized.

Follow the paradigms and strengths of the language being used: don't write Python as if it were Rust or Common Lisp, don't write Rust as if it were Java. A reference implementation in another language shows what the system does, never how the code should be shaped.

Parametrised tests are encouraged: variations of one rule are one test with a table of cases.

Build what the open-source ERPs we compete with do (Odoo, ERPNext, Tryton, iDempiere, and the frameworks under them such as Django's migrations). When an edge case comes up, ask first how they handle it, before designing for it. If they don't support it, neither do we: refuse it plainly in one line, or leave it out, and move on. A plan, a check or a review that raises a case they don't support is not a reason to build it.

---

The second ideal replaced "Most functionality for least amount of code within reason.
Impeccably organized, art." The operator, 2026-11-21, after reading the code of runs 18–30:
"I believe the ideal for code may have caused unattended consequences in that the code is
terse and is maximum functionality for least amount of code but as far as I can tell its not
human understandable at all which makes it unmaintainable."

The third ideal is the operator's, 2026-11-21, after noting the repo layer mirrored the
functional style of the Clojure and Rust implementations in `knowledge/`: "follow the
paradigms and the strengths of the language being used, dont try to write python as if it
were rust or cl, dont write rust as if it were java. that kind of thing."

The fifth ideal is the operator's, 2026-11-21, after a run's review raised parent keys of two
columns, which no mainstream ERP supports: "we are trying to build an erp that has roughly the
same amount of features as the current open source offerings and you're bringing up situations
that the erps don't even support. that's wasting time." And: "if edge cases are identified by
some overzealous agent before they are entertaining any further on how we might implement that
edge case we should look to the prior art that we are quote unquote competing with."
