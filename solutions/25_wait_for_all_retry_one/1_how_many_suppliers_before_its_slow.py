# Exercise 25.1: How many suppliers before it's slow? (about 5 minutes)
#
# One check in twenty takes four minutes, and the others take half a minute. A report
# waits for all of its checks, so it's slow if any of them is. The buyers will put up with
# a slow report half of the time, and no more than that.
#
# Set `BRANCHES` to the largest number of checks that one report can have.

SLOW = 1 / 20  # how often one check is slow

BRANCHES = 13  # <- change this number


def slow_reports(branches: int) -> float:
    """The share of reports with at least one slow check."""
    return 1 - (1 - SLOW) ** branches


for n in (1, 5, BRANCHES):
    print(f"{n} checks: {slow_reports(n):.1%} are slow")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("no more than half of the reports are slow", slow_reports(BRANCHES) <= 0.5, True)
check("and one more check would be too many", slow_reports(BRANCHES + 1) > 0.5, True)
