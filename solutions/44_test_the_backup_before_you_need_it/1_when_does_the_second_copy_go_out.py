# Exercise 44.1: When does the second copy go out? (about 5 minutes)
#
# Here are 40 calls on an ordinary day, with the seconds until the first word came. A
# second copy, sent to the same model elsewhere, answers in 1.2 seconds.
#
# Right now the second copy goes out after half a second, so nearly every call is paid for
# twice. Set `HEDGE_AFTER` so that at most 5% of the calls are sent twice, and no customer
# waits more than 4 seconds.

HEDGE_AFTER = 2.7  # <- change this number, in seconds

waits = [0.9, 1.1, 0.7, 1.4, 0.8, 1.0, 1.7, 0.6, 1.2, 0.9,
         1.3, 6.8, 0.8, 1.0, 1.9, 0.7, 1.1, 0.9, 1.5, 0.8,
         1.0, 1.2, 0.6, 2.6, 0.9, 1.4, 0.7, 1.1, 1.0, 0.8,
         1.6, 0.9, 9.1, 1.2, 0.7, 1.0, 1.3, 0.8, 1.1, 0.9]


def hedge(after: float) -> tuple[float, float]:
    twice = [w for w in waits if w > after]
    ended = [min(w, after + 1.2) if w > after else w
             for w in waits]
    return max(ended), len(twice) / len(waits)


slowest, extra = hedge(HEDGE_AFTER)
print(f"the slowest waits {slowest:.1f}s,",
      f"and {extra:.1%} are sent twice")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at most 5% are sent twice", extra <= 0.05, True)
check("no customer waits more than 4 seconds", slowest <= 4.0, True)
