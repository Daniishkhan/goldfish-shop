# Exercise 46.1: How good does one try have to be? (about 5 minutes)
#
# The bank wants an agent that it can rely on: of 100 kinds of stolen-card message, at
# least 95 should come out right five times in a row. A developer thinks that an agent
# which is right 95% of the time will do.
#
# Set `ONE_TRY` to the lowest whole percentage that's good enough.

ONE_TRY = 0.99  # <- change this number

every_time = ONE_TRY**5
at_least_once = 1 - (1 - ONE_TRY) ** 5
print(f"one try:          {ONE_TRY:.0%}")
print(f"at least once:    {at_least_once:.2%}")
print(f"all five times:   {every_time:.0%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("right five times in a row, for at least 95 in 100", ONE_TRY <= 1 and ONE_TRY**5 >= 0.95, True)
check("one percent less wouldn't do", (ONE_TRY - 0.01) ** 5 < 0.95, True)
check("a whole percentage", abs(ONE_TRY * 100 - round(ONE_TRY * 100)) < 1e-9, True)
