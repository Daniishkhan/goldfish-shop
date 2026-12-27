# Exercise 56.3: Size the system
#
# Write `size_it(jobs_per_day, steps, seconds_per_step, peak=5)` returning a dictionary
# with: - `"daily_calls"`: total model calls per day (`int`) - `"avg_in_flight"`: average
# concurrent calls (`round(val, 1)`) - `"peak_in_flight"`: peak concurrent calls
# (`round(val, 1)`) - `"needs_queue"`: `True` if `peak_in_flight >= 50` or `daily_calls >=
# 100_000`, else `False`


def size_it(jobs_per_day: int, steps: int, seconds_per_step: float, peak: int = 5) -> dict:
    daily_calls = jobs_per_day * steps
    avg = daily_calls * seconds_per_step / 86_400
    peak_val = avg * peak
    return {
        "daily_calls": daily_calls,
        "avg_in_flight": round(avg, 1),
        "peak_in_flight": round(peak_val, 1),
        "needs_queue": peak_val >= 50 or daily_calls >= 100_000,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("10k 40-step jobs", size_it(10_000, 40, 6), {
    "daily_calls": 400_000,
    "avg_in_flight": 27.8,
    "peak_in_flight": 138.9,
    "needs_queue": True,
})
check("small internal helper", size_it(200, 5, 4, peak=3), {
    "daily_calls": 1_000,
    "avg_in_flight": 0.0,
    "peak_in_flight": 0.1,
    "needs_queue": False,
})
check("high step count tips over 100k", size_it(2_000, 50, 1, peak=2), {
    "daily_calls": 100_000,
    "avg_in_flight": 1.2,
    "peak_in_flight": 2.3,
    "needs_queue": True,
})
