# Exercise 40.2: What is missing from the brief
#
# The parent knows which currency and date range the customer asked for, but `delegate`
# builds a brief from only the company name. The helper returns numbers in USD for the
# wrong year. Fix `delegate` so the brief carries `currency` and `year` from the parent's
# `goal` dict.


def delegate(goal: dict, company: str) -> str:
    brief = f"Summarise {goal['year']} revenue for {company} in {goal['currency']}."
    return brief


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


goal = {"currency": "EUR", "year": 2026}
brief = delegate(goal, "Acme")
print(brief)
check("includes company", "Acme" in brief, True)
check("includes currency", "EUR" in brief, True)
check("includes year", "2026" in brief, True)
