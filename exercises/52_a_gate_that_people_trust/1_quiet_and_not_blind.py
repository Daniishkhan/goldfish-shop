# Exercise 52.1: Quiet, and not blind (about 5 minutes)
#
# A smaller team has a smaller suite, so its scores wobble more. It ran the same version
# against itself many times, and the difference between two such scores is usually within
# 1.2 points of zero. At the moment its gate blocks every version that scores even a
# little lower than the last one.
#
# Set `LINE` so that the gate blocks at most 1 release in 100 when nothing's wrong, and
# still catches 95 in 100 of the versions that really are 5 points worse.

from statistics import NormalDist

LINE = 0.0  # points  <- change this number

same = NormalDist(0, 1.2)   # the drop, if nothing has changed
worse = NormalDist(5, 1.2)  # the drop, if it's 5 points worse

for_nothing = 1 - same.cdf(LINE)
caught = 1 - worse.cdf(LINE)
print(f"red for nothing: {for_nothing:.1%}")
print(f"catches a 5-point drop: {caught:.1%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("it's red for nothing 1 time in 100 at most", for_nothing <= 0.01, True)
check("it catches 95 in 100 of the bad ones", caught >= 0.95, True)
