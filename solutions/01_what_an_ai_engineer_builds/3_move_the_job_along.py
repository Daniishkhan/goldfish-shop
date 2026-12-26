# Exercise 1.3: Move the job along
#
# Write `next_state(job, event)`, which gives back the state that a job should be in after
# something happens to it. "claimed" takes a job from `queued` to `running`. From
# `running`, "needs approval" puts it to `waiting`, "worker died" puts it back to
# `queued`, and "finished" makes it `done`. "approved" takes it from `waiting` to
# `queued`. Anything else leaves it as it was.


def next_state(job: dict, event: str) -> str:
    moves = {
        ("queued", "claimed"): "running",
        ("running", "needs approval"): "waiting",
        ("running", "worker died"): "queued",
        ("running", "finished"): "done",
        ("waiting", "approved"): "queued",
    }
    return moves.get((job["state"], event), job["state"])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


job = {"id": "job-1", "state": "queued"}
for event, wanted in [
    ("claimed", "running"),
    ("approved", "running"),  # nobody had asked
    ("needs approval", "waiting"),
    ("worker died", "waiting"),  # no worker has it
    ("approved", "queued"),
    ("claimed", "running"),
    ("worker died", "queued"),
    ("finished", "queued"),  # nobody was working on it
    ("claimed", "running"),
    ("finished", "done"),
    ("claimed", "done"),  # too late
    ("worker died", "done"),
]:
    job["state"] = next_state(job, event)
    check(event, job["state"], wanted)

for state, event in [  # none of these should move it
    ("waiting", "claimed"),
    ("waiting", "finished"),
    ("queued", "needs approval"),
    ("queued", "approved"),
    ("done", "needs approval"),
    ("done", "approved"),
]:
    check(f"{event}, when {state}", next_state({"state": state}, event), state)
