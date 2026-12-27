# Exercise 17.5: What did the misses cost, and why? (about 30 minutes)
#
# The bill is up. You have a log with one row for each request, in the order they were
# sent, and several jobs are mixed together in it:
#
# `{"job": 7, "at": 12.5, "tokens": 23000, "read": 22000, "same_start": True}`
#
# `at` is when it was sent, in minutes. `tokens` is all the input, and `read` is how much
# of that came from the cache. `same_start` is what your test found: did it start with
# everything in the job's request before? For a job's first request it's `None`.
#
# Write `report(rows, lasts)`, where `lasts` is how many minutes the cache keeps
# something. It returns a dict:
#
# - `hit_rate`: `read` as a share of `tokens`, over all rows, to 3 places. With no rows,
#   it's `None`.
# - `dollars`: what the input cost, to 2 places. A million tokens cost $0.20 if they
#   were read and $2.50 if they weren't.
# - `wasted`: a dict with the dollars that each cause cost you, to 2 places. Leave out a
#   cause that never came up.
# - `worst`: the job that wasted the most, or `None` if nothing was wasted.
#
# A request could have read all the `tokens` of the same job's request before it. Whatever
# it didn't read of those was written again, for $2.30 a million too much. That's the
# waste, and it has one cause. A job's first request wastes nothing.
#
# - `changed`: the start wasn't the same
# - `expired`: the start was the same, and `lasts` minutes or more have passed since the
#   job's request before
# - `unknown`: neither of those


def report(rows, lasts):
    before, wasted, by_job = {}, {}, {}
    for row in rows:
        old = before.get(row["job"])
        before[row["job"]] = row
        if old is None or row["read"] >= old["tokens"]:
            continue
        if not row["same_start"]:
            cause = "changed"
        elif row["at"] - old["at"] >= lasts:
            cause = "expired"
        else:
            cause = "unknown"
        extra = (old["tokens"] - row["read"]) * 2.30 / 1e6
        wasted[cause] = wasted.get(cause, 0) + extra
        by_job[row["job"]] = by_job.get(row["job"], 0) + extra

    sent = sum(row["tokens"] for row in rows)
    read = sum(row["read"] for row in rows)
    dollars = (read * 0.20 + (sent - read) * 2.50) / 1e6
    return {
        "hit_rate": round(read / sent, 3) if sent else None,
        "dollars": round(dollars, 2),
        "wasted": {w: round(d, 2) for w, d in wasted.items()},
        "worst": max(by_job, key=by_job.get, default=None),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def log(job, gap, steps=40, start=0.0, moved=(), lost=(), lasts=5):
    """A run of one job. In the steps in "moved" its start has changed, and in "lost" the cache just missed."""
    rows = []
    for n in range(steps):
        tokens = 20_000 + 1_000 * n
        warm = n > 0 and n not in moved and n not in lost and gap < lasts
        rows.append({"job": job, "at": start + n * gap, "tokens": tokens, "read": tokens - 1_000 if warm else 0, "same_start": None if n == 0 else n not in moved})
    return rows


def mixed(*logs):
    return sorted((row for rows in logs for row in rows), key=lambda row: row["at"])


def look(rows, lasts=5):
    got = report(rows, lasts)
    return tuple(got.get(key, "missing") for key in ("hit_rate", "dollars", "wasted", "worst"))


every = range(40)
check("a healthy run", look(log(1, gap=1)), (0.963, 0.45, {}, None))
check("the time on line 1", look(log(1, gap=1, moved=every)), (0.0, 3.95, {"changed": 3.5}, 1))
check("a slow archive", look(log(1, gap=6)), (0.0, 3.95, {"expired": 3.5}, 1))
check("exactly five minutes is too late", look(log(1, gap=5)), (0.0, 3.95, {"expired": 3.5}, 1))
check("the same slow run, kept for an hour", look(log(1, gap=6, lasts=60), lasts=60), (0.963, 0.45, {}, None))
check("a start that changed and a cache that ran out: the change comes first", look(log(1, gap=6, moved=every))[2], {"changed": 3.5})
check("one new rule in the system prompt, at step 21", look(log(1, gap=1, moved=(20,)))[2:], ({"changed": 0.09}, 1))
check("the cache lost it, and you did nothing wrong", look(log(1, gap=1, lost=(10, 30)))[2:], ({"unknown": 0.18}, 1))

part = [{"job": 1, "at": 0, "tokens": 400_000, "read": 0, "same_start": None}, {"job": 1, "at": 1, "tokens": 500_000, "read": 100_000, "same_start": False}]
check("half of the start was still there", look(part), (0.111, 2.02, {"changed": 0.69}, 1))

rows = mixed(log(7, gap=1, start=0.1), log(8, gap=6), log(9, gap=2, start=0.3, moved=(5, 25)))
check("three jobs, mixed together", look(rows), (0.627, 5.01, {"expired": 3.5, "changed": 0.16}, 8))
rows = mixed(log("A", gap=1, moved=(30,)), log("B", gap=1, start=0.5, moved=(2, 3)))
check("two mistakes that cost less than one", look(rows)[3], "A")
check("a run that has only just begun", look(log(3, gap=1, steps=1)), (0.0, 0.05, {}, None))
small = [{"job": 1, "at": n, "tokens": 1_000, "read": 0, "same_start": n > 60 if n else None} for n in range(100)]
check("many small losses add up", look(small), (0.0, 0.25, {"changed": 0.14, "unknown": 0.09}, 1))
check("no rows at all", look([]), (None, 0, {}, None))
