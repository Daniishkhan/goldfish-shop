# Exercise 34.2: The weekend that swallowed the reminders (about 10 minutes)
#
# `wake` is called once a minute with every wait, and it calls `send(row)` for the ones
# that are due. It has worked for months. Then the service was down for a weekend, and
# every wait that came due in that time was never sent, and nothing said so.
#
# Each row is a dict with `claim`, `due`, `too_late` and `state`. Times are in minutes.
# Repair `wake`:
#
# - Only rows whose `state` is `waiting` count. A row that's due is sent, however late
#   it is, and its state becomes `sent`.
# - But if `too_late` isn't `None`, and the row is more than that many minutes late, it
#   isn't sent. Its state becomes `missed`, so that a person can see it.
# - At most `LIMIT` are sent in one call, and the ones that have been due for longest go
#   first. The others stay `waiting` for the next call. A missed row doesn't use up any of
#   the limit.

LIMIT = 3


def wake(rows, now):
    sent = 0
    for row in sorted(rows, key=lambda row: row["due"]):
        if row["state"] != "waiting" or row["due"] > now:
            continue
        late, limit = now - row["due"], row["too_late"]
        if limit is not None and late > limit:
            row["state"] = "missed"
        elif sent < LIMIT:
            send(row)
            row["state"] = "sent"
            sent += 1


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


outbox = []


def send(row):
    outbox.append(row["claim"])


def waits(*rows):
    outbox.clear()
    return [{"claim": c, "due": d, "too_late": t, "state": s} for c, d, t, s in rows]


def states(rows):
    return {row["claim"]: row["state"] for row in rows}


rows = waits((1, 500, None, "waiting"), (2, 501, None, "waiting"))
wake(rows, 499)
check("nothing is due yet", (list(outbox), states(rows)), ([], {1: "waiting", 2: "waiting"}))
wake(rows, 500)
check("the first is due", (list(outbox), states(rows)), ([1], {1: "sent", 2: "waiting"}))
wake(rows, 501)
wake(rows, 502)
check("each is sent once", outbox, [1, 2])

rows = waits((1, 900, None, "waiting"), (2, 100, None, "waiting"), (3, 700, 720, "waiting"), (4, 9_000, None, "waiting"))
wake(rows, 4_000)
check("after a weekend, the late ones go out, oldest first", outbox, [2, 1])
check("and what came too late is marked", states(rows), {1: "sent", 2: "sent", 3: "missed", 4: "waiting"})

rows = waits((1, 1_000, 60, "waiting"), (2, 999, 60, "waiting"), (3, 1_060, 0, "waiting"), (4, 1_059, 0, "waiting"))
wake(rows, 1_060)
check("exactly as late as it may be is still fine", states(rows), {1: "sent", 2: "missed", 3: "sent", 4: "missed"})

rows = waits(*[(n, 1_000 - n, None, "waiting") for n in range(1, 6)], (6, 10, 5, "waiting"), (7, 11, 5, "waiting"), (8, 1_500, 5, "waiting"))
wake(rows, 2_000)
check("three in one call, and the missed ones don't use up the limit", outbox, [5, 4, 3])
check("the rest have to wait", states(rows), {1: "waiting", 2: "waiting", 3: "sent", 4: "sent", 5: "sent", 6: "missed", 7: "missed", 8: "missed"})
wake(rows, 2_001)
check("and go out in the next call", outbox, [5, 4, 3, 2, 1])

rows = waits((1, 10, None, "sent"), (2, 10, 5, "missed"), (3, 10, 5, "cancelled"), (4, 11, None, "waiting"))
wake(rows, 5_000)
check("only waiting rows count", (list(outbox), states(rows)), ([4], {1: "sent", 2: "missed", 3: "cancelled", 4: "sent"}))

rows = waits(*[(n, 100 + n, None, "waiting") for n in (4, 2, 3, 1)], (5, 101, 50, "waiting"))
rows[4]["due"] = 160
wake(rows, 200)
wake(rows, 211)
check("one that was within its time, but had to queue for too long, is missed", (list(outbox), states(rows)[5]), ([1, 2, 3, 4], "missed"))
