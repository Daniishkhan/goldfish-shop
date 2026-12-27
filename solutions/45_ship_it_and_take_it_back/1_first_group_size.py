# Exercise 45.1: First group size
#
# Failures doubled from 2% to 4% (`1,139` runs needed on the new version to see it). At
# `5,000` runs a day, a `1%` canary takes `23` days. Set `CANARY_PCT` to the smallest
# multiple of `5` percent that collects at least `1,139` runs within `3` days.

CANARY_PCT = 10  # <- change this number

daily_runs = 5_000
needed = 1_139
three_day_runs = 3 * daily_runs * (CANARY_PCT / 100)
print(f"canary={CANARY_PCT}%: {three_day_runs:.0f} runs in 3 days")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 5", CANARY_PCT % 5, 0)
check("reaches 1,139 runs in 3 days", three_day_runs >= needed, True)
prev = 3 * daily_runs * ((CANARY_PCT - 5) / 100)
check("smaller multiple of 5 wouldn't finish in 3 days", prev < needed, True)
