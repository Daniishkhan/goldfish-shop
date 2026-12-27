# Exercise 29.2: The clean-up that empties live jobs (about 15 minutes)
#
# The disk is filling up, so each night `clean_up` deletes a job's old saves and keeps the
# newest. A row in `saves` is either `whole`, with all the notes so far, or a `change`,
# with only the new ones. `load` puts them together.
#
# After the first night, jobs that were waiting for an answer have lost nearly all their
# notes, and there was no error.
#
# Fix `clean_up` so that `load` gives the same notes as before. Delete every row of this
# job that `load` doesn't need, and leave other jobs alone. Each job's first row is a
# `whole` one.

import json


def load(db, job):
    notes = []
    for kind, value in db.execute(
            """SELECT kind, value FROM saves
               WHERE job = ? ORDER BY n""", (job,)):
        new = json.loads(value)
        notes = new if kind == "whole" else notes + new
    return notes


def clean_up(db, job):
    db.execute("""
        DELETE FROM saves WHERE job = :job AND n < (
          SELECT max(n) FROM saves
          WHERE job = :job AND kind = 'whole')
    """, {"job": job})


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


def saved(**jobs):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE saves (job TEXT, n INTEGER, kind TEXT, value TEXT)")
    for job, kinds in jobs.items():
        notes = []
        for n, kind in enumerate(kinds, 1):
            new = [f"{job}{n}"]
            notes += new
            db.execute("INSERT INTO saves VALUES (?, ?, ?, ?)", (job, n, "whole" if kind == "W" else "change", json.dumps(notes if kind == "W" else new)))
    return db


def rows(db, job):
    return [n for (n,) in db.execute("SELECT n FROM saves WHERE job = ? ORDER BY n", (job,))]


db = saved(a="WccWcc", b="Wccccccc", c="WcW")
before = {job: load(db, job) for job in "abc"}
clean_up(db, "a")
check("job a still has all its notes", load(db, "a"), before["a"])
check("and only the rows that it needs", rows(db, "a"), [4, 5, 6])
check("job b hasn't been touched", rows(db, "b"), [1, 2, 3, 4, 5, 6, 7, 8])
clean_up(db, "b")
check("job b has one whole save, so it needs every row", load(db, "b"), before["b"])
clean_up(db, "c")
check("job c ended on a whole save, so one row is enough", (load(db, "c"), rows(db, "c")), (before["c"], [3]))
clean_up(db, "a")
check("cleaning twice changes nothing", load(db, "a"), before["a"])
