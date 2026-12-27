# Exercise 32.1: Stop before a minute
#
# This retry loop doubles its delay on every failure (`1, 2, 4, 8, ...` seconds). Right
# now `MAX_ATTEMPTS = 8` sleeps for 127 seconds before giving up. Change `MAX_ATTEMPTS` so
# it makes as many tries as possible while keeping total wait time at or under 60 seconds.

MAX_ATTEMPTS = 8  # <- change this number


def total_wait(attempts):
    return sum(2**i for i in range(attempts - 1))


print("attempts:", MAX_ATTEMPTS, "total wait (s):", total_wait(MAX_ATTEMPTS))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("total wait fits in a minute", total_wait(MAX_ATTEMPTS) <= 60, True)
check("one more attempt would exceed a minute", total_wait(MAX_ATTEMPTS + 1) > 60, True)
