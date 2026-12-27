# Exercise 8.1: How many by lot? (about 5 minutes)
#
# Another kind of request turns up in 3% of the traffic: families where only one of the
# tickets was cancelled. You don't know yet whether the prompt gets them wrong. The test
# has 40 cases, all drawn by lot.
#
# Set `CASES` so that the chance of having at least one of that kind in the test is 95% or
# more. A person has to mark each case, which takes two minutes, and you have four hours
# of their time.

CASES = 100  # <- change this number

SHARE = 0.03  # of all requests are of this kind

missed = (1 - SHARE) ** CASES
print(f"{CASES} cases: a {missed:.0%} chance of missing it,",
      f"and {CASES * 2 / 60:.1f} hours of marking")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("a 95% chance or better of having one in the test", 1 - missed >= 0.95, True)
check("it can be marked in four hours", CASES * 2 <= 240, True)
check("the kind is still 3% of the traffic", SHARE, 0.03)
