"""The library's lending rules, applied on every save (bttr_erp docs/guide/rules.md)."""
import datetime

from bttr_erp import documents
from bttr_erp.rules import Rules, TableRules


# Reading the range. A loan's valid reaches a rule as psycopg's Range; it is read here only.

def first_day(valid) -> datetime.date | None:
    """A range's first day, or None where it has none: (,...), or a lower bound that is not a date ('infinity')."""
    if valid is None:
        return None
    if isinstance(valid.lower, datetime.date):
        return valid.lower
    return None


def is_open(valid) -> bool:
    """Whether a loan is still out: its To is empty.

    open_loans_of says the same "open" in the list syntax; a change to how bttr_erp or psycopg hands over a range is
    made in both.
    """
    return valid.upper_inf


# Reading the database. The list syntax and the settings' columns are read here only.

def library_settings_of(gateway):
    """The tenant's settings row, or the declared defaults; the one place that reads it, so a renamed column is
    changed here and in its callers' named fields only."""
    return gateway.single("library_settings")


def open_loans_of(gateway, patron, other_than) -> int:
    """How many open loans the patron has, other than the loan other_than.

    An open range contains the date 'infinity' and a closed one does not (measured, Q298; bttr_erp's docs do not say
    it). is_open is the same "open" on a row.
    """
    query = {"patron_uid": str(patron), "valid__@": "infinity", "loan_uid__!": str(other_than)}
    return gateway.count("loan", query)


def memberships_covering(gateway, patron, day: datetime.date) -> int:
    """How many submitted memberships of the patron cover the day; a draft or a cancelled membership covers none
    (bttr_erp rules.md section 3)."""
    query = {"patron_uid": str(patron), "valid__@": day.isoformat(), **documents.COUNTED_FILTER}
    return gateway.count("membership", query)


class LoanRules(TableRules):
    defaulted = ("due_on",)

    def defaults(self, new):
        start = first_day(new.values.get("valid"))
        if start is None:
            return {}  # no first day, so no due date; the database's NOT NULL refusal answers
        period = datetime.timedelta(days=library_settings_of(new.gateway)["loan_period_days"])
        return {"due_on": start + period}

    def check(self, saved):
        neither_given = "patron_uid" not in saved.given and "valid" not in saved.given
        if not saved.creating and neither_given:
            return {}
        return {**self.over_the_limit(saved), **self.not_a_member(saved)}

    def over_the_limit(self, saved) -> dict:
        loan = saved.row
        if not is_open(loan["valid"]):
            return {}
        others = open_loans_of(saved.gateway, loan["patron_uid"], loan["loan_uid"])
        limit = library_settings_of(saved.gateway)["loan_limit"]
        if others >= limit:
            return {"patron_uid": f"has {others} open loans; this library lends at most {limit}"}
        return {}

    def not_a_member(self, saved) -> dict:
        start = first_day(saved.row["valid"])
        if start is None:
            return {"valid": "needs a first day"}
        if memberships_covering(saved.gateway, saved.row["patron_uid"], start) == 0:
            return {"valid": "starts on a day no submitted membership of this patron covers"}
        return {}


RULES = Rules({"loan": LoanRules()})
