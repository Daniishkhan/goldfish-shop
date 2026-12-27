# Exercise 9.1: How many repairs? (about 5 minutes)
#
# In this company's test, 4% of the answers failed a check, and each repair put 70% of the
# failures right. Two repairs aren't enough.
#
# Set `REPAIRS` so that fewer than 1 answer in 1,000 is still broken at the end. Every
# repair is a call that you pay for, so don't allow more than you need.

REPAIRS = 4  # <- change this number

ANSWERS, FAIL, REPAIRED = 10_000, 0.04, 0.70


def after(repairs: int) -> tuple[float, float]:
    """How many are still broken, and how many extra calls it took."""
    broken, calls = ANSWERS * FAIL, 0
    for _ in range(repairs):
        calls += broken
        broken *= 1 - REPAIRED
    return broken, calls


broken, calls = after(REPAIRS)
print(f"{broken:.1f} still broken, after {calls:.0f} extra calls")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("fewer than 1 in 1,000 are still broken", after(REPAIRS)[0] < ANSWERS / 1000, True)
check("one repair fewer wouldn't be enough", after(REPAIRS - 1)[0] >= ANSWERS / 1000, True)
