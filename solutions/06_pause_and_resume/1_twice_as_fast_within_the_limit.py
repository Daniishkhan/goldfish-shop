# Exercise 6.1: Twice as fast, within the limit
#
# 100 API calls of 2 seconds each currently take 20 seconds because `LIMIT` is 10 at a
# time. Change `LIMIT` so the whole batch finishes in 10 seconds.

import math

LIMIT = 20  # <- change this number
CALLS = 100
EACH_SECONDS = 2


def total_seconds(limit):
    return math.ceil(CALLS / limit) * EACH_SECONDS


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


took = total_seconds(LIMIT)
print(f"limit={LIMIT} -> {took} seconds")
check("finishes in 10 seconds", took, 10)
check("stays bounded (not all 100 at once)", LIMIT < 100, True)
