# Exercise 6.1: Ten seconds, and no refusals (about 5 minutes)
#
# 100 contracts, and each call takes 2 seconds. The provider lets you make 750 calls a
# minute.
#
# Set `AT_ONCE` so that all 100 are done within 10 seconds, and you never go over what the
# provider allows.

import math

AT_ONCE = 24  # <- change this number

CALLS, SECONDS, ALLOWED = 100, 2, 750  # allowed in each minute

took = math.ceil(CALLS / AT_ONCE) * SECONDS
per_minute = AT_ONCE * 60 / SECONDS
print(f"{AT_ONCE} at once: done after {took} seconds,",
      f"at {per_minute:.0f} calls a minute")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("done within 10 seconds", took <= 10, True)
check("the provider allows it", per_minute <= ALLOWED, True)
