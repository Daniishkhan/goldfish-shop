# Exercise 49.1: An eval that doing nothing can't pass (about 5 minutes)
#
# The eval has room for 200 tasks. With 100 of each kind, an agent that does nothing
# scores 50%, and the version that turns away twice as many customers looks like the
# better one.
#
# The chapter keeps the halves apart instead of changing the mix. Change it once all the
# same, to see that the mix alone decides who wins. Set `OWED`, the number of tasks where
# a refund is due, so that doing nothing scores less than 20% and the better version gets
# the better score. Keep at least 30 requests that should be refused, or you'll never
# notice an agent that pays everyone.

TASKS = 200

OWED = 165  # <- change this number


def score(owed_right: float, not_owed_right: float) -> float:
    not_owed = TASKS - OWED
    right = OWED * owed_right + not_owed * not_owed_right
    return right / TASKS


before = score(owed_right=0.88, not_owed_right=0.80)
after = score(owed_right=0.76, not_owed_right=0.98)
nothing = score(owed_right=0, not_owed_right=1)
print(f"before {before:.0%}, after {after:.0%}")
print(f"doing nothing {nothing:.0%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("doing nothing scores less than 20%", nothing < 0.20, True)
check("the better version gets the better score", before > after, True)
check("requests that should be refused: at least 30", TASKS - OWED >= 30, True)
