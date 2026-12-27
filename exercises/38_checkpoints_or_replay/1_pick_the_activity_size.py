# Exercise 38.1: Pick the activity size
#
# A 40-step agent runs in batches of `STEPS_PER_ACTIVITY` steps per Temporal activity
# (about 8 events per activity). Right now `STEPS_PER_ACTIVITY = 40` means a crash on step
# 40 throws away 39 finished steps. Change `STEPS_PER_ACTIVITY` on one line so a crash
# loses at most 3 finished steps while keeping total history events under 120.

STEPS_PER_ACTIVITY = 40  # <- change this number

activities = (40 + STEPS_PER_ACTIVITY - 1) // STEPS_PER_ACTIVITY
events = activities * 8
max_lost_finished = STEPS_PER_ACTIVITY - 1
print(f"activities: {activities}, events: {events}, max lost steps: {max_lost_finished}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at least 1 step per activity", 1 <= STEPS_PER_ACTIVITY <= 40, True)
check("loses at most 3 finished steps on crash", max_lost_finished <= 3, True)
check("stays under 120 history events", events < 120, True)
check("divides 40 cleanly", 40 % STEPS_PER_ACTIVITY, 0)
