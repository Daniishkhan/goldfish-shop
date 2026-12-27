# Exercise 52.1: Quiet when nothing's wrong
#
# With 200 checks that each pass 99.5% of the time when nothing is broken, requiring every
# check to pass on its first try leaves the suite green only 37% of the time. Raise
# `RETRIES` on the marked line until the whole suite stays green at least 99% of the time
# when nothing is wrong.

RETRIES = 0  # <- change this number
CHECKS = 200
PASS_RATE = 0.995

single_check_green = 1 - (1 - PASS_RATE) ** (1 + RETRIES)
suite_green = single_check_green ** CHECKS
print(f"with {RETRIES} retry(s), 200-check suite is green {suite_green:.1%} of the time")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer retries >= 0", isinstance(RETRIES, int) and RETRIES >= 0, True)
check("suite green >= 99%", suite_green >= 0.99, True)
check("smallest number of retries", RETRIES, 1)
