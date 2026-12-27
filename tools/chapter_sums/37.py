"""The sums in chapter 37. tools/sums.py runs this, with its own helpers and imports already there."""


def calls_until(kb: int, each: int = 2) -> int:
    """The call at which a history passes `kb`, if every call is given a conversation that's `each` KB longer than the last."""
    n = total = 0
    while total < kb:
        n += 1
        total += each * n
    return n


events, warning, per_step = 51_200, 10_240, 2 * 6  # two activities a step, 6 events each: scheduled, started, completed, and the same for the workflow task before it
SUMS[37] = f"Temporal stops a history at 51,200 events or 50 MB. At 6 events an activity and two activities a step, the events last {events // per_step:,} steps. But if each model call is given the whole conversation, 2 KB longer each time, the 50 MB are full at call {calls_until(50_000)}, and the warning comes at call {calls_until(10_000)}."
job_weeks, started_a_week = 8, 300
open_jobs = job_weeks * started_a_week
harmed = open_jobs * 3 // 100


def still_harmed(every: int) -> float:
    """Members whose job has no new history to come. Jobs are spread evenly over their eight weeks, and close every `every` weeks."""
    last_close = every * ((job_weeks - 1) // every)
    return harmed * (job_weeks - last_close) / job_weeks


ALSO[37] = [
    f"{open_jobs:,} transfers were open",
    f"{harmed} members",
    f"${harmed * 38_000 / 1e6:.1f} million",
    f"{2000 * 2:,} events",  # two for each name
    f"{job_weeks * 2} versions",  # two deploys a week
    f"{still_harmed(4):.0f} members instead of {harmed}",
]
assert (40 * 50 + 50 * 51) / 1000 < 5
