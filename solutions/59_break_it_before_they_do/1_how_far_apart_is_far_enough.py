# Exercise 59.1: How far apart is far enough? (about 5 minutes)
#
# 1,000 requests were refused in the same second, and all of them were told to wait 10
# seconds. The machine behind the limiter can take 50 requests in one second. So each
# caller adds a bit of chance to its wait: somewhere between 0 and `SPREAD` seconds.
#
# Set `SPREAD` so that no second gets more than 50 requests, and every request is back
# within 40 seconds of being refused. (The seed is fixed, so you get the same dice each
# time.)

import random
from collections import Counter

SPREAD = 29  # <- change this number


def comes_back(clients, wait, spread):
    """How many come back in each second."""
    dice = random.Random(1)
    return Counter(int(wait + dice.random() * spread)
                   for _ in range(clients))


back = comes_back(1000, wait=10, spread=SPREAD)
print("the busiest second:", max(back.values()), "requests")
print("the last ones are back in second", max(back))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("no second gets more than 50", max(back.values()) <= 50, True)
check("all are back within 40 seconds", 10 + SPREAD <= 40, True)
