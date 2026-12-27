# Exercise 52.3: Read an A/B test without fooling yourself (about 20 minutes)
#
# The new version has been tried on half of the customers. The measure is the share who
# come back within a week about the same thing, so lower is better. Write `read_test`,
# which says what to do next.
#
# `test` has the `day`, the `planned_days`, and for each side, `"old"` and `"new"`, a
# pair: how many customers came back, and how many there were. Give back the first of
# these that's true, in this order:
#
# - `"fix the split"` if the two sides differ in size by more than 4 times the square
#   root of all the customers together. It was meant to be half and half, so that isn't
#   luck.
# - `"stop: it's worse"` if more customers come back with the new version, by more than
#   the margin. That can happen on any day.
# - `"keep going"` if the planned days aren't over.
# - `"ship"` if fewer come back with the new version, by more than the margin.
# - `"can't tell"` for everything else.
#
# `shares(test)` is ready, below the line. It gives you the old share, the new share and
# the margin of the difference between them.

from math import sqrt


def read_test(test: dict) -> str:
    old_size, new_size = test["old"][1], test["new"][1]
    if abs(old_size - new_size) > 4 * sqrt(old_size + new_size):
        return "fix the split"
    old, new, margin = shares(test)
    if new - old > margin:
        return "stop: it's worse"
    if test["day"] < test["planned_days"]:
        return "keep going"
    if old - new > margin:
        return "ship"
    return "can't tell"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def shares(test):
    """The share that came back on each side, and the margin of the difference (95%)."""
    (a, m), (b, n) = test["old"], test["new"]
    p, q = a / m, b / n
    return p, q, 1.96 * sqrt(p * (1 - p) / m + q * (1 - q) / n)


def test(day, old, new, planned_days=14):
    return read_test({"day": day, "planned_days": planned_days, "old": old, "new": new})


check("two weeks, 20% against 18%", test(14, (7000, 35000), (6290, 34950)), "ship")
check("the same numbers on day 5", test(5, (2500, 12500), (2250, 12520)), "keep going")
check("two weeks, 20% against 19.8%", test(14, (7000, 35000), (6920, 34950)), "can't tell")
check("two weeks, and a little worse", test(14, (7000, 35000), (7060, 34950)), "can't tell")
check("clearly worse on day 3", test(3, (1500, 7500), (1800, 7480)), "stop: it's worse")
check("clearly worse at the end", test(14, (7000, 35000), (7900, 35010)), "stop: it's worse")
check("a little worse on day 3", test(3, (1500, 7500), (1520, 7480)), "keep going")
check("a lovely result, and 1,500 customers are missing", test(14, (7000, 35000), (6000, 33500)), "fix the split")
check("the new side is the bigger one", test(14, (6700, 33500), (6300, 35000)), "fix the split")
check("a broken split on day 2, and it looks worse", test(2, (900, 4500), (1200, 5000)), "fix the split")
check("a gap of 300 between two small sides", test(1, (400, 2000), (340, 1700)), "fix the split")
check("and between two big ones", test(14, (7000, 35000), (6210, 34500)), "ship")
check("a test that was planned for 21 days", test(14, (7000, 35000), (6290, 34950), planned_days=21), "keep going")
check("and is over", test(21, (10500, 52500), (9440, 52460), planned_days=21), "ship")
