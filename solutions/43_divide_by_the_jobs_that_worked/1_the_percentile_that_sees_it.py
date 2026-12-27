# Exercise 43.1: The percentile that sees it (about 5 minutes)
#
# Two days of 200 declarations each. On an ordinary day, 4 of them wait for a clerk until
# the next morning. That's normal. On a bad day it's 14.
#
# The alert goes off when the percentile is over ten minutes. With the 50th, it never
# does. Set `PERCENTILE` so that it goes off on the bad day and stays quiet on the
# ordinary one.

import math

PERCENTILE = 95  # <- change this number

QUICK, CLERK = 30, 20 * 3600  # seconds
ordinary = [QUICK] * 196 + [CLERK] * 4
bad = [QUICK] * 186 + [CLERK] * 14


def percentile(times: list[int], p: float) -> int:
    in_order = sorted(times)
    return in_order[math.ceil(p / 100 * len(in_order)) - 1]


for name, day in {"ordinary": ordinary, "bad": bad}.items():
    print(f"{name}: average {sum(day) / len(day):,.0f}s,",
          f"p{PERCENTILE} {percentile(day, PERCENTILE):,}s")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def alert(day):
    return percentile(day, PERCENTILE) > 600


check("it's a percentile", 0 < PERCENTILE <= 100, True)
check("the alert goes off on the bad day", alert(bad), True)
check("and stays quiet on the ordinary one", alert(ordinary), False)
