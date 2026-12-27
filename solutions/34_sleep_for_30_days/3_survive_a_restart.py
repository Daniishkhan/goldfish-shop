# Exercise 34.3: Survive a restart
#
# Write `sleep_until(store, job_id, wake_at)` and `wake_due(store, now)`. `store` is a
# dict `{"timers": [], "fired": []}` that outlives any worker restart. -
# `sleep_until(store, job_id, wake_at)` appends `(wake_at, job_id)` to `store["timers"]`
# and keeps `store["timers"]` sorted. - `wake_due(store, now)` pops every row from
# `store["timers"]` with `wake_at <= now`, appends its `job_id` to `store["fired"]`, and
# returns the list of `job_id`s woken in this tick (leaving future timers in
# `store["timers"]`).


def sleep_until(store: dict, job_id: str, wake_at: int) -> None:
    store["timers"].append((wake_at, job_id))
    store["timers"].sort()


def wake_due(store: dict, now: int) -> list[str]:
    woken = []
    remaining = []
    for wake_at, job_id in store["timers"]:
        if wake_at <= now:
            woken.append(job_id)
            store["fired"].append(job_id)
        else:
            remaining.append((wake_at, job_id))
    store["timers"] = remaining
    return woken


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


store = {"timers": [], "fired": []}  # persisted outside the worker
sleep_until(store, "job-30d", 3000)
sleep_until(store, "job-1d", 100)

# Worker restarts; new worker only sees `store`
check("two timers stored", len(store["timers"]), 2)
check("earliest timer first", store["timers"][0], (100, "job-1d"))
check("at t=50, nothing wakes", wake_due(store, 50), [])
check("at t=100, job-1d wakes", wake_due(store, 100), ["job-1d"])
check("at t=200, job-1d does not wake again", wake_due(store, 200), [])
check("job-30d still waiting", store["timers"], [(3000, "job-30d")])
check("at t=3000, job-30d wakes", wake_due(store, 3000), ["job-30d"])
check("total fired", store["fired"], ["job-1d", "job-30d"])
