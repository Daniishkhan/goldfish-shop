# Exercise 58.1: Design the sleeping
#
# A research job takes `360` steps of `8` seconds, and waits `APPROVAL_HOURS` hours in
# total across three human sign-offs. How many hours of worker compute are wasted if you
# hold the worker open instead of sleeping in storage? Change `APPROVAL_HOURS` until at
# least `99.0%` of the job's wall-clock time is spent asleep.

APPROVAL_HOURS = 12  # <- change this number

work_hours = 360 * 8 / 3600
total_hours = work_hours + APPROVAL_HOURS
asleep_pct = APPROVAL_HOURS / total_hours
print(f"work {work_hours:.2f}h, sleep {APPROVAL_HOURS}h -> {asleep_pct:.2%} asleep")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("positive approval hours", APPROVAL_HOURS > 0, True)
check("at least 99.0% asleep", asleep_pct >= 0.99, True)
check("integer hours", isinstance(APPROVAL_HOURS, int), True)
