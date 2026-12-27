# Exercise 56.1: When the peak hits
#
# Each job averages 40 steps of 6 seconds with a 5x daytime peak, and your provider
# account caps you at `MAX_IN_FLIGHT = 100` concurrent model calls. Change `JOBS_PER_DAY`
# to the largest multiple of `1,000` whose peak in-flight calls stay at or below `100`.

JOBS_PER_DAY = 10_000  # <- change this number

STEPS = 40
SECONDS = 6
PEAK = 5
MAX_IN_FLIGHT = 100

avg = JOBS_PER_DAY * STEPS * SECONDS / 86_400
peak = avg * PEAK
print(f"{JOBS_PER_DAY:,} jobs/day -> avg {avg:.1f}, peak {peak:.1f} in flight")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 1,000", JOBS_PER_DAY % 1000 == 0, True)
check("peak fits under cap", peak <= MAX_IN_FLIGHT, True)
next_step = ((JOBS_PER_DAY + 1000) * STEPS * SECONDS / 86_400) * PEAK
check("1,000 more jobs would breach the cap", next_step > MAX_IN_FLIGHT, True)
