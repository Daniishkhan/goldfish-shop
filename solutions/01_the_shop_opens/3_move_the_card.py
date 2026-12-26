# Exercise 1.3: Move the card
#
# Write `next_state(job, event)`, which gives back the state that a card should be in
# after something happens to it. "picked up" takes a job from `waiting` to `working`. From
# `working`, "needs an answer" puts it to `asleep`, "suit broke" puts it back to
# `waiting`, and "finished" makes it `done`. "answer came" takes it from `asleep` to
# `waiting`. Anything else leaves it as it was.


def next_state(job: dict, event: str) -> str:
    moves = {
        ("waiting", "picked up"): "working",
        ("working", "needs an answer"): "asleep",
        ("working", "suit broke"): "waiting",
        ("working", "finished"): "done",
        ("asleep", "answer came"): "waiting",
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


job = {"id": "job-1", "state": "waiting"}
for event, wanted in [
    ("picked up", "working"),
    ("answer came", "working"),  # nobody had asked
    ("needs an answer", "asleep"),
    ("suit broke", "asleep"),  # no suit has it
    ("answer came", "waiting"),
    ("picked up", "working"),
    ("suit broke", "waiting"),
    ("finished", "waiting"),  # nobody was working on it
    ("picked up", "working"),
    ("finished", "done"),
    ("picked up", "done"),  # too late
    ("suit broke", "done"),
]:
    job["state"] = next_state(job, event)
    check(event, job["state"], wanted)
