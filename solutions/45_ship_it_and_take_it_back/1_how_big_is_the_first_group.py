# Exercise 45.1: How big is the first group? (about 5 minutes)
#
# The agent gets 5,000 complaints a day. The old release makes a mistake in 2% of them,
# and you want to know whether the new one makes it in 4%. That takes 1,139 finished runs.
# (In this exercise, a run finishes on the day it starts.)
#
# Set `SHARE` so that you'd know within five days, and so that a release that turns out to
# be dreadful reaches at most 250 customers on its first day.

SHARE = 5  # <- change this number (out of 100)

A_DAY = 5_000
NEEDED = 1_139

reached = A_DAY * SHARE / 100
days = NEEDED / reached
print(f"{reached:.0f} customers a day get the new release")
print(f"you'd know after {days:.1f} days")
print(f"extra mistakes by then: {reached * days * 0.02:.0f}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("you'd know within five days", days <= 5, True)
check("at most 250 customers on the first day", reached <= 250, True)
