# Exercise 29.1: How often should it save everything? (about 5 minutes)
#
# A job reads 200 records of 2 KB and saves after each one. It saves only what changed,
# and now and then it saves the whole state, so that there's a place to start from. To get
# the state back after a crash, you load the last whole one and add the changes that came
# after it.
#
# Set `WHOLE_EVERY` so that a job writes 2,000 KB at most, and a crash never has more than
# 40 changes to add up.

WHOLE_EVERY = 30  # <- change this number

STEPS, KB = 200, 2


def written(every: int) -> int:
    """KB in the database when the job is done."""
    changes = STEPS * KB
    whole = sum(n * KB for n in range(every, STEPS + 1, every))
    return changes + whole


print(f"written: {written(WHOLE_EVERY):,} KB,",
      f"and up to {WHOLE_EVERY - 1} changes to add up")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the job writes 2,000 KB at most", written(WHOLE_EVERY) <= 2000, True)
check("a crash has 40 changes to add up, at most", WHOLE_EVERY - 1 <= 40, True)
