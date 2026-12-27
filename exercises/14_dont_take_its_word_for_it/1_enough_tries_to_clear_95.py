# Exercise 14.1: Enough tries to clear 95%
#
# A model gets each attempt right 65% of the time (`right = 0.65`) and your verifier is
# strict (misses nothing). Change `TRIES` to the smallest integer that brings the overall
# pass rate to at least 95%.

RIGHT = 0.65
TRIES = 2  # <- change this number

pass_rate = 1 - (1 - RIGHT) ** TRIES
print(f"{TRIES} tries: {pass_rate:.1%} pass")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer >= 1", isinstance(TRIES, int) and TRIES >= 1, True)
check("at least 95% pass", pass_rate >= 0.95, True)
prev_rate = 1 - (1 - RIGHT) ** (TRIES - 1)
check("one fewer try is below 95%", prev_rate < 0.95, True)
