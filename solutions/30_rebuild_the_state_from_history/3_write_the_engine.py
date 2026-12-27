# Exercise 30.3: Write the engine (about 25 minutes)
#
# Write `run` from memory, if you can. The table is `history`, with the columns `job`,
# `at`, `name` and `result`.
#
# `workflow(job)` gives you a generator. Each time it yields, you get a name and its
# arguments, like `("pay", "7203", 40)`. Number the requests 1, 2, 3 and so on. That's
# `at`.
#
# - If the history has a result for this `job` and `at`, hand it back, and don't do the
#   work.
# - If it doesn't, call `activities[name]` with the key `f"{job}-{at}"` and then the
#   arguments. Save the result as JSON, and hand it back.
# - The workflow gets what came out of the JSON, on the first run as well, so that both
#   runs see the same thing.
# - `run` returns what the workflow returns.
# - An error from an activity comes out of `run`, and nothing is saved for it.

import json


def run(db, job, workflow, activities):
    steps, result, at = workflow(job), None, 0
    while True:
        try:
            name, *args = steps.send(result)
        except StopIteration as end:
            return end.value
        at += 1
        row = db.execute("""SELECT result FROM history
                            WHERE job = ? AND at = ?""",
                         (job, at)).fetchone()
        if row is None:
            answer = activities[name](f"{job}-{at}", *args)
            row = (json.dumps(answer),)
            db.execute("INSERT INTO history VALUES (?,?,?,?)",
                       (job, at, name, row[0]))
        result = json.loads(row[0])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class Died(BaseException):
    """The server is gone."""


calls = []


def history():
    calls.clear()
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE history (job, at, name, result, PRIMARY KEY (job, at))")
    return db


def look_up(key, job, month):
    calls.append(("look_up", key, month))
    return {"may": 30, "june": 0}.get(month)


def pair(key, job):
    calls.append(("pair", key))
    return 40, "credit"


def pay(key, job, amount):
    calls.append(("pay", key, amount))
    if broken:
        raise broken.pop()


activities = {"look_up": look_up, "pair": pair, "pay": pay}
broken = []


def settle(job):
    bills = []
    for month in ("may", "june", "july"):
        bills.append((yield "look_up", job, month))
    choice = yield "pair", job
    seen.append((bills, choice))
    yield "pay", job, choice[0]
    return f"{job} is settled"


def attempt(db, job, workflow=settle):
    try:
        return run(db, job, workflow, activities)
    except (Died, ConnectionError) as error:
        return type(error).__name__


seen = []
db = history()
check("a quiet day: run returns", attempt(db, "7203"), "7203 is settled")
check("the work that was done", calls, [("look_up", "7203-1", "may"), ("look_up", "7203-2", "june"), ("look_up", "7203-3", "july"), ("pair", "7203-4"), ("pay", "7203-5", 40)])
rows = db.execute("SELECT job, at, name FROM history ORDER BY at").fetchall()
check("the history", rows, [("7203", 1, "look_up"), ("7203", 2, "look_up"), ("7203", 3, "look_up"), ("7203", 4, "pair"), ("7203", 5, "pay")])
saved = [json.loads(result) for result, in db.execute("SELECT result FROM history ORDER BY at")]
check("the results in it, as JSON", saved, [30, 0, None, [40, "credit"], None])
calls.clear()
check("run it again: it returns the same", attempt(db, "7203"), "7203 is settled")
check("and does no work at all", calls, [])
check("the workflow saw the same both times", seen, [([30, 0, None], [40, "credit"])] * 2)
check("a second job has a history of its own", attempt(db, "7204"), "7204 is settled")
check("so all of its work was done", [key for _, key, *_ in calls], ["7204-1", "7204-2", "7204-3", "7204-4", "7204-5"])

for problem in (Died, ConnectionError):
    db = history()
    broken.append(problem())
    check(f"the payment ends in {problem.__name__}: it comes out", attempt(db, "7203"), problem.__name__)
    check("and it isn't in the history", db.execute("SELECT COUNT(*) FROM history").fetchone()[0], 4)
    calls.clear()
    check("the next server finishes the job", attempt(db, "7203"), "7203 is settled")
    check("and does only the payment, with the same key", calls, [("pay", "7203-5", 40)])


def nothing(job):
    return "nothing to do"
    yield


check("a workflow that asks for nothing", attempt(history(), "7205", nothing), "nothing to do")
