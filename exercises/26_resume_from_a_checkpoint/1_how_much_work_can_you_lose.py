# Exercise 26.1: How much work can you lose? (about 5 minutes)
#
# A script moves customer records to a new system in batches. A batch takes 30 seconds.
# Saving a checkpoint takes 2 seconds, because the state is large and the database is far
# away. At the moment it saves after every batch.
#
# Set `SAVE_EVERY` so that a crash costs at most five minutes of work, and saving adds no
# more than 1% to the time.

SAVE_EVERY = 1  # batches  <- change this number

BATCH, SAVE = 30, 2  # seconds

lost = SAVE_EVERY * BATCH  # if it dies just before a save
extra = SAVE / (SAVE_EVERY * BATCH)
print(f"a crash costs up to {lost} seconds of work")
print(f"saving adds {extra:.1%} to the time")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("saving adds no more than 1%", 2 / (SAVE_EVERY * 30) <= 0.01, True)
check("a crash costs at most five minutes", SAVE_EVERY * 30 <= 300, True)
check("a whole number of batches", SAVE_EVERY == int(SAVE_EVERY), True)
