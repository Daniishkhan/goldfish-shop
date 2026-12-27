# Exercise 33.3: Four limits, five times (about 20 minutes)
#
# Write `overdue`, the function that the engine asks once a minute about each job. A job
# has these times, in minutes:
#
# - `asked`: when the person asked for it. It never changes.
# - `queued`: when it last went into the queue. A new try goes into the queue again.
# - `started`: when the current try began, or `None` while it's waiting.
# - `beat`: the last heartbeat of the current try, or `None` if there hasn't been one
#   yet. Then the quiet time counts from `started`.
#
# This is only the engine's part. Whether there's still time for a whole try is the
# worker's question, and it comes in the next exercise. Return the first of these that's
# true, or `None` if all is well:
#
# 1. `"total"`: it's `TOTAL` minutes or more since the person asked. 2. `"queue"`: it's
# waiting, and has waited for more than `QUEUE` minutes this time. 3. `"quiet"`: it's
# being worked on, and it's `QUIET` minutes or more since the last sign of life. 4.
# `"try"`: it's being worked on, and this try has taken `TRY` minutes or more.

TOTAL, QUEUE, TRY, QUIET = 120, 75, 45, 3


def overdue(job, now):
    if now - job["asked"] >= TOTAL:
        return "total"
    if job["started"] is None:
        waited = now - job["queued"]
        return "queue" if waited > QUEUE else None
    beat = job["beat"]
    if beat is None:
        beat = job["started"]
    if now - beat >= QUIET:
        return "quiet"
    if now - job["started"] >= TRY:
        return "try"
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def job(asked, queued, started=None, beat=None):
    return {"asked": asked, "queued": queued, "started": started, "beat": beat}


check("it has just been asked for", overdue(job(10, 10), now=10), None)
check("it has waited for 75 minutes", overdue(job(10, 10), now=85), None)
check("it has waited for 76", overdue(job(10, 10), now=86), "queue")
check("a second try, waiting for 20 minutes, asked for 80 minutes ago", overdue(job(10, 70), now=90), None)
check("a second try that has waited for 76 minutes", overdue(job(10, 40), now=116), "queue")
check("still waiting after two hours", overdue(job(10, 100), now=130), "total")
check("one minute before that", overdue(job(10, 100), now=129), None)

check("it started 2 minutes ago, with no heartbeat yet", overdue(job(0, 0, 30), now=32), None)
check("3 minutes ago, and still none", overdue(job(0, 0, 30), now=33), "quiet")
check("it started in the very first minute", overdue(job(0, 0, 0), now=3), "quiet")
check("its only heartbeat came in the very first minute", overdue(job(0, 0, 0, 0), now=2), None)
check("the last heartbeat was 2 minutes ago", overdue(job(0, 0, 30, 50), now=52), None)
check("the last heartbeat was 3 minutes ago", overdue(job(0, 0, 30, 50), now=53), "quiet")
check("lively, and at it for 44 minutes", overdue(job(0, 0, 30, 74), now=74), None)
check("lively, and at it for 45", overdue(job(0, 0, 30, 75), now=75), "try")
check("quiet, and at it for 45", overdue(job(0, 0, 30, 70), now=75), "quiet")
check("a long wait doesn't count against a job that has started", overdue(job(0, 0, 74, 80), now=81), None)
check("lively, and asked for two hours ago", overdue(job(0, 0, 100, 120), now=120), "total")
check("everything is late at once", overdue(job(0, 0, 10, 20), now=200), "total")

seen = job(0, 0, 0, 0)
overdue(seen, now=50)
check("it only looks, and changes nothing", seen, job(0, 0, 0, 0))
