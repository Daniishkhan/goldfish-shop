# Exercise 28.6: Fork, history, and the switch (about 40 minutes)
#
# Build the three functions on SQLite. `checkpoints` has the columns `id`, `parent`,
# `thread`, `step`, `state` (as JSON) and `sent`. `sent` is 1 if that step did something
# in the outside world, and 0 if it didn't. `jobs` has `job` and `thread`: which thread a
# job is in. IDs only ever go up.
#
# - `history(db, thread)` returns the run as a list of `(step, id)`, oldest first. It
#   starts from the thread's newest checkpoint and follows the parents, through other
#   threads if it has to. A thread that doesn't exist has an empty history.
# - `fork(db, thread, step, change, new)` finds the checkpoint after `step` in that
#   thread's history. If a step is in it twice, because the run is itself a fork, take the
#   later one. It adds a row to the thread `new`: the same step, the old state with
#   `change` in it, `sent` 0, and the old checkpoint as its parent. It returns the new
#   row's ID. If `new` has any checkpoints already, or the step isn't in the history, it
#   raises a `ValueError` and adds nothing.
# - `switch_over(db, job, new)` points the job at the thread `new`, but only if the
#   job's present run has sent nothing since the place where the two histories part. It
#   returns `True` if it did, and `False` if it changed nothing. If the two have no
#   checkpoint in common, it's `False` as well.

import json


def history(db, thread):
    return db.execute(
        """WITH RECURSIVE line AS (
             SELECT * FROM (
               SELECT id, parent, step FROM checkpoints
               WHERE thread = ? ORDER BY id DESC LIMIT 1)
             UNION ALL
             SELECT c.id, c.parent, c.step
             FROM checkpoints c JOIN line ON c.id = line.parent)
           SELECT step, id FROM line ORDER BY id""",
        (thread,)).fetchall()


def fork(db, thread, step, change, new):
    ids = dict(history(db, thread))  # a later id wins
    if step not in ids or history(db, new):
        raise ValueError(f"can't fork {thread} at {step}")
    (state,) = db.execute(
        "SELECT state FROM checkpoints WHERE id = ?",
        (ids[step],)).fetchone()
    return db.execute(
        """INSERT INTO checkpoints
             (parent, thread, step, state, sent)
           VALUES (?, ?, ?, ?, 0) RETURNING id""",
        (ids[step], new, step,
         json.dumps(json.loads(state) | change))).fetchone()[0]


def switch_over(db, job, new):
    (old,) = db.execute(
        "SELECT thread FROM jobs WHERE job = ?",
        (job,)).fetchone()
    theirs = {id for _, id in history(db, new)}
    ours = [id for _, id in history(db, old)]
    if not theirs & set(ours):
        return False
    for id in ours:
        if id not in theirs and db.execute(
                "SELECT sent FROM checkpoints WHERE id = ?",
                (id,)).fetchone()[0]:
            return False
    db.execute("UPDATE jobs SET thread = ? WHERE job = ?",
               (new, job))
    return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


def add(db, thread, parent, step, state, sent=0):
    return db.execute(
        "INSERT INTO checkpoints (thread, parent, step, state, sent) VALUES (?, ?, ?, ?, ?) RETURNING id",
        (thread, parent, step, json.dumps(state), sent)).fetchone()[0]


def go_on(db, thread, steps, sends=()):
    """Runs a thread on from its newest checkpoint."""
    for step in steps:
        parent, state = db.execute("SELECT id, state FROM checkpoints WHERE thread = ? ORDER BY id DESC LIMIT 1", (thread,)).fetchone()
        add(db, thread, parent, step, json.loads(state) | {"last": step}, int(step in sends))


def start(sends=()):
    """Two jobs in one database. July's checkpoints are 2 to 7, for steps 0 to 5."""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE checkpoints (id INTEGER PRIMARY KEY, parent INTEGER, thread TEXT, step INTEGER, state TEXT, sent INTEGER)")
    db.execute("CREATE TABLE jobs (job TEXT PRIMARY KEY, thread TEXT)")
    db.executemany("INSERT INTO jobs VALUES (?, ?)", [("June", "june"), ("July", "july")])
    add(db, "june", None, 0, {"prompt": "v1", "part": "bolts"})
    add(db, "july", None, 0, {"prompt": "v1", "part": "pumps"})
    go_on(db, "july", range(1, 6), sends)
    return db


def row(db, id):
    return db.execute("SELECT parent, thread, step, state, sent FROM checkpoints WHERE id = ?", (id,)).fetchone()


def count(db):
    return db.execute("SELECT COUNT(*) FROM checkpoints").fetchone()[0]


def refused(db, *what):
    try:
        fork(db, *what)
    except ValueError:
        return True
    return False


def thread_of(db, job):
    return db.execute("SELECT thread FROM jobs WHERE job = ?", (job,)).fetchone()[0]


JULY = [(0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 7)]
db = start(sends=[4])
check("July's history", history(db, "july"), JULY)
check("a thread that doesn't exist", history(db, "august"), [])

a = fork(db, "july", 3, {"prompt": "v2"}, "test-a")
check("the fork's first row has the id", a, 8)
parent, thread, step, state, sent = row(db, a)
check("its parent, thread, step and sent", (parent, thread, step, sent), (5, "test-a", 3, 0))
check("its state", json.loads(state), {"prompt": "v2", "part": "pumps", "last": 3})
check("July's row is as it was", json.loads(row(db, 5)[3]), {"prompt": "v1", "part": "pumps", "last": 3})

go_on(db, "test-a", [4, 5])
check("July's history hasn't changed", history(db, "july"), JULY)
check("the fork's goes back into July's", history(db, "test-a"), [(0, 2), (1, 3), (2, 4), (3, 5), (3, 8), (4, 9), (5, 10)])

b = fork(db, "test-a", 3, {"part": "filters"}, "test-b")
check("a fork of the fork, from step 3: the later one is its parent", row(db, b)[0], 8)
check("and it has both changes", json.loads(row(db, b)[3]), {"prompt": "v2", "part": "filters", "last": 3})
c = fork(db, "test-a", 1, {}, "test-c")
check("another, from a step in July's thread", row(db, c)[:3], (3, "test-c", 1))
check("a fork of a step that sent something hasn't sent anything itself", row(db, fork(db, "july", 4, {}, "test-d"))[4], 0)

rows = count(db)
check("a name that's in use is refused", refused(db, "july", 2, {}, "test-a"), True)
check("and so is the run's own name", refused(db, "july", 2, {}, "july"), True)
check("a step that isn't there is refused", refused(db, "july", 9, {}, "test-e"), True)
check("and a thread that isn't there", refused(db, "august", 0, {}, "test-e"), True)
check("refusing adds nothing", count(db), rows)

check("July sent something at step 4, after the fork", switch_over(db, "July", "test-a"), False)
check("so the job stays where it was", thread_of(db, "July"), "july")
check("the same for a fork of the fork", switch_over(db, "July", "test-b"), False)
check("a thread from another job", switch_over(db, "June", "test-a"), False)
check("June stays too", thread_of(db, "June"), "june")
check("a thread that doesn't exist", switch_over(db, "July", "august"), False)

db = start(sends=[2])
fork(db, "july", 3, {"prompt": "v2"}, "late")
go_on(db, "late", [4, 5], sends=[4])
check("July sent something, but before the fork", switch_over(db, "July", "late"), True)
check("so the job is in the fork's thread now", thread_of(db, "July"), "late")
check("and June isn't", thread_of(db, "June"), "june")
fork(db, "late", 3, {"prompt": "v3"}, "later")
check("now the present run is the fork, and it has sent something at step 4", switch_over(db, "July", "later"), False)
check("so the job stays there", thread_of(db, "July"), "late")
fork(db, "late", 4, {"prompt": "v3"}, "last")
check("a fork from after that is fine", switch_over(db, "July", "last"), True)

db = start(sends=[2])
fork(db, "july", 2, {"prompt": "v2"}, "same")
check("the step that sent something is the one they share", switch_over(db, "July", "same"), True)
