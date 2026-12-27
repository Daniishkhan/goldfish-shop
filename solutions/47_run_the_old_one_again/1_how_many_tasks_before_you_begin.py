# Exercise 47.1: How many tasks before you begin? (about 5 minutes)
#
# You've tried ten times at each of 100 tasks, and the gains had a standard deviation of
# 0.286. You'd act on a difference of four points. At half an hour a task, the team can
# write 450 new ones and no more.
#
# `chance_to_notice` says how often an eval of this size would see a real gain of four
# points. Set `TASKS` so that it does so four times in five (80%, rounded), within what
# the team can write.

from math import sqrt
from statistics import NormalDist

TASKS = 420  # <- change this number

SPREAD = 0.286  # the standard deviation of the gains
GAIN = 0.04     # four points


def chance_to_notice(tasks: int) -> float:
    off = SPREAD / sqrt(tasks)  # how far the result strays
    return 1 - NormalDist().cdf(1.96 - GAIN / off)


print(f"{TASKS} tasks: give or take",
      f"{100 * 1.96 * SPREAD / sqrt(TASKS):.1f} points")
print(f"a real gain of 4 is noticed",
      f"{chance_to_notice(TASKS):.0%} of the time")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("a real gain is noticed 80% of the time, or more", round(chance_to_notice(TASKS), 2) >= 0.80, True)
check("the team can write that many", TASKS <= 450, True)
