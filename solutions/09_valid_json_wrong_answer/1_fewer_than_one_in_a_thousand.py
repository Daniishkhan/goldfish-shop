# Exercise 9.1: Fewer than one in a thousand
#
# With a 4% first-try failure rate over 10,000 answers a day, one repair leaves 16 broken
# records. Raise `MAX_REPAIRS` to the smallest integer that leaves fewer than 1 in 1,000
# answers (under 10 out of 10,000) broken.

MAX_REPAIRS = 2  # <- change this number
ANSWERS = 10_000
FAIL_RATE = 0.04

broken = ANSWERS * (FAIL_RATE ** (1 + MAX_REPAIRS))
print(f"after {MAX_REPAIRS} repairs: {broken:.2f} broken out of {ANSWERS}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer >= 0", isinstance(MAX_REPAIRS, int) and MAX_REPAIRS >= 0, True)
check("fewer than 1 in 1,000 broken", broken < 10, True)
prev = ANSWERS * (FAIL_RATE ** MAX_REPAIRS)
check("smallest integer that reaches the target", prev >= 10, True)
