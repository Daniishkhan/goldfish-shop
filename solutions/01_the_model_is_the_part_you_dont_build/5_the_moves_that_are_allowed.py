# Exercise 1.5: The moves that are allowed (about 25 minutes)
#
# Write the function that a small runtime is built around. `next_job(job, event)` gives
# back a *new* record with the event applied, or `None` if the event is refused. It never
# changes the `job` that it was given.
#
# A record looks like `{"id": 7203, "state": "queued", "owner": None, "outcome": None}`.
# Every event says `what` happened and who it's `by`. These are the only moves:
#
# - `{"what": "claim", "by": "worker-1"}`: a `queued` job becomes `running`, and its
#   owner is whoever claimed it.
# - `{"what": "ask", "by": "worker-1", "to": "manager"}`: a `running` job becomes
#   `waiting`, and its owner is the person in `to`.
# - `{"what": "answer", "by": "manager"}`: a `waiting` job becomes `queued`, with no
#   owner.
# - `{"what": "finish", "by": "worker-1", "outcome": "refunded"}`: a `running` job
#   becomes `done`, with no owner and with that outcome.
# - `{"what": "crash", "by": "runtime"}`: a `running` job becomes `queued`, with no
#   owner. Only `runtime` may say this.
#
# Only the job's owner may ask, answer or finish. "No owner" is `None`. Refuse everything
# else, and that includes an event that you've never heard of.


def next_job(job, event):
    what, by = event["what"], event["by"]
    moves = {  # the new state, and the new owner
        ("queued", "claim"): ("running", by),
        ("running", "ask"): ("waiting", event.get("to")),
        ("waiting", "answer"): ("queued", None),
        ("running", "crash"): ("queued", None),
        ("running", "finish"): ("done", None),
    }
    if (job["state"], what) not in moves:
        return None
    owners = ("ask", "answer", "finish")  # only the owner may
    if what in owners and by != job["owner"]:
        return None
    if what == "crash" and by != "runtime":
        return None
    state, owner = moves[job["state"], what]
    new = {**job, "state": state, "owner": owner}
    if what == "finish":
        new["outcome"] = event["outcome"]
    return new


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def record(state="queued", owner=None, outcome=None, id=7203):
    return {"id": id, "state": state, "owner": owner, "outcome": outcome}


def event(what, by, **more):
    return {"what": what, "by": by, **more}


claim, ask = event("claim", "worker-1"), event("ask", "worker-1", to="manager")
answer, crash = event("answer", "manager"), event("crash", "runtime")
finish = event("finish", "worker-1", outcome="refunded")

mine, asked = record("running", "worker-1"), record("waiting", "manager")
check("a worker claims it", next_job(record(), claim), mine)
check("it asks the manager", next_job(mine, ask), asked)
check("the manager answers", next_job(asked, answer), record())
check("it finishes", next_job(mine, finish), record("done", None, "refunded"))
check("it crashes", next_job(mine, crash), record())
check("another job, another worker", next_job(record(id=8), event("claim", "worker-9")), record("running", "worker-9", id=8))
check("another person, too", next_job(record("running", "worker-9"), event("ask", "worker-9", to="lawyer")), record("waiting", "lawyer"))
check("another outcome", next_job(mine, event("finish", "worker-1", outcome="gave up")), record("done", None, "gave up"))

given = record()
next_job(given, claim)
check("the record that you were given is as it was", given, record())
given = record("running", "worker-1")
next_job(given, finish)
check("after a finish, too", given, mine)

check("a second worker can't claim it", next_job(mine, event("claim", "worker-2")), None)
check("or finish it", next_job(mine, event("finish", "worker-2", outcome="refunded")), None)
check("or ask about it", next_job(mine, event("ask", "worker-2", to="manager")), None)
check("a second click on Approve", next_job(record(), answer), None)
check("an answer from a person who wasn't asked", next_job(asked, event("answer", "worker-1")), None)
check("a worker can't say that another one crashed", next_job(mine, event("crash", "worker-2")), None)
check("a job that's waiting has no worker to crash", next_job(asked, crash), None)
check("and one in the queue doesn't either", next_job(record(), crash), None)
check("the worker that asked can't finish it now", next_job(asked, finish), None)
check("the manager can't finish it", next_job(asked, event("finish", "manager", outcome="refunded")), None)
check("nor can it be claimed while it waits", next_job(asked, claim), None)
over = record("done", None, "refunded")
for late in (claim, ask, answer, crash, finish, event("finish", None, outcome="x"), event("answer", None)):
    check(f"it's done, so this is refused: {late['what']} by {late['by']}", next_job(over, late), None)
check("a job without an owner can't be answered by None", next_job(record(), event("answer", None)), None)
check("an event that you've never heard of", next_job(mine, event("explode", "worker-1")), None)

job = record()
for step in (claim, crash, event("claim", "worker-2"), event("finish", "worker-1", outcome="late"), event("ask", "worker-2", to="manager"), answer, answer, event("claim", "worker-3"), event("finish", "worker-3", outcome="refunded")):
    job = next_job(job, step) or job
check("a whole week, with two refusals in it", job, over)
