# Exercise 39.2: The outage that killed healthy files (about 10 minutes)
#
# `claim` has already added 1 to `attempts`, so this function only has to decide what
# happens next. It treats every failure alike. So an outage marks healthy files as `dead`,
# and a PDF that will never open gets tried three times.
#
# Give two kinds of failure their own way out:
#
# - `Overloaded`: the file goes back to `queued`, it gets its try back, and no worker
#   may take it until `error.wait` seconds from `now`.
# - `ValueError`, which here means that the file will never open: it's `dead` at once.


class Overloaded(Exception):
    def __init__(self, wait: int):
        self.wait = wait  # in seconds, from the provider


def after_failure(row, error, now):
    if isinstance(error, Overloaded):
        row["state"] = "queued"
        row["attempts"] -= 1
        row["run_after"] = now + error.wait
        return
    if isinstance(error, ValueError):
        row["state"] = "dead"
        return
    row["state"] = "dead" if row["attempts"] >= 3 else "queued"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def run(errors):
    """One file. Each try fails with the next error in the list."""
    row, now = {"state": "queued", "attempts": 0, "run_after": 0}, 0
    for error in errors:
        if row["state"] == "dead":
            break
        now = max(now, row["run_after"])
        row["state"], row["attempts"] = "running", row["attempts"] + 1  # what claim does
        after_failure(row, error, now)
    return row["state"]


busy, hopeless, strange = Overloaded(60), ValueError("the PDF won't open"), RuntimeError("never seen before")
row = {"state": "running", "attempts": 1, "run_after": 0}
after_failure(row, Overloaded(45), now=100)
check("after one outage error", row, {"state": "queued", "attempts": 0, "run_after": 145})
check("ten minutes of outage", run([busy] * 10), "queued")
row = {"state": "running", "attempts": 1, "run_after": 0}
after_failure(row, hopeless, now=100)
check("after one PDF that won't open", row, {"state": "dead", "attempts": 1, "run_after": 0})
check("a strange error, twice", run([strange] * 2), "queued")
check("and a third time", run([strange] * 3), "dead")
check("an outage on the third try", run([strange, strange, busy]), "queued")
check("two strange errors, with an outage in between", run([strange, busy, busy, strange]), "queued")
check("and then a third", run([strange, busy, busy, strange, strange]), "dead")
