# Exercise 43.1: Which percentile shows the trouble
#
# Twenty jobs ran today: 18 finished in 2 seconds, one took 18 seconds, and one hung for
# 45 seconds. Currently the alert watches `PERCENTILE = 50` (the median), so it sees `2s`
# and never fires. Set `PERCENTILE` to the smallest standard milestone (`50`, `90`, `95`,
# or `99`) that catches the `45s` outage.

PERCENTILE = 99  # <- change this number

import math

latencies = [2] * 18 + [18, 45]
idx = math.ceil((PERCENTILE / 100) * len(latencies)) - 1
val = sorted(latencies)[idx]
print(f"p{PERCENTILE} = {val}s")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("standard milestone", PERCENTILE in (50, 90, 95, 99), True)
check("catches the 45s run", val, 45)
