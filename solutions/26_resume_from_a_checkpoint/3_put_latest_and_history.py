# Exercise 26.3: Put, latest and history (about 20 minutes)
#
# Write the checkpointer. The table is `checkpoints`, with the columns `thread`, `step`,
# `state` and `node`, and its key is `thread` and `step` together. `db` is a connection to
# a file, and other servers have connections of their own to the same file.
#
# - `put(db, thread, step, state, node)` saves a checkpoint and returns `True`. `state`
#   is a dict, so save it as JSON. If that thread has that step already, another server
#   got there first: change nothing and return `False`. That server can come at any
#   moment, also between two of your queries.
# - `latest(db, thread)` returns `(step, state, node)` for the highest step, or `None`
#   if there's no such thread.
# - `history(db, thread)` returns a list of `(step, node)`, newest first.
#
# Python's `sqlite3` opens a transaction when you write. The other servers can't see your
# row until you've committed it, and they can't write until you've finished, also when
# your own write was refused.

import json
import sqlite3


def put(db, thread, step, state, node):
    try:
        with db:  # commits, or rolls back after an error
            db.execute(
                "INSERT INTO checkpoints VALUES (?, ?, ?, ?)",
                (thread, step, json.dumps(state), node))
    except sqlite3.IntegrityError:
        return False
    return True


def latest(db, thread):
    row = db.execute("""
        SELECT step, state, node FROM checkpoints
        WHERE thread = ? ORDER BY step DESC LIMIT 1
    """, (thread,)).fetchone()
    if row is None:
        return None
    step, state, node = row
    return step, json.loads(state), node


def history(db, thread):
    return db.execute("""
        SELECT step, node FROM checkpoints
        WHERE thread = ? ORDER BY step DESC
    """, (thread,)).fetchall()


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import tempfile


class Shared(sqlite3.Connection):
    """If you look first and write afterwards, another server saves the same step in between."""

    rival = None

    def execute(self, sql, *values):
        cursor = super().execute(sql, *values)
        if self.rival and sql.split()[0].upper() == "SELECT":
            rows, rival, self.rival = cursor.fetchall(), self.rival, None
            rival()
            return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()
        return cursor


where = tempfile.mkdtemp() + "/checkpoints.db"
ours, theirs = (sqlite3.connect(where, timeout=0, factory=Shared) for _ in range(2))
ours.execute("CREATE TABLE checkpoints (thread TEXT, step INTEGER, state TEXT, node TEXT, PRIMARY KEY (thread, step))")
ours.commit()


def attempt(what, *args):
    """A refused write that's never finished locks the table for everyone else."""
    try:
        return what(*args)
    except sqlite3.OperationalError as error:
        return f"{type(error).__name__}: {error}"


check("a thread that isn't there", latest(ours, "acme"), None)
check("and its history", history(ours, "acme"), [])
state = {"files": ["10-K"], "lawsuits": None, "note": "it's \"open\""}
check("the first checkpoint is saved", put(ours, "acme", 0, state, "fetch"), True)
state["files"].append("10-Q")
check("another server can see it, as it was when you saved it", latest(theirs, "acme"), (0, {"files": ["10-K"], "lawsuits": None, "note": "it's \"open\""}, "fetch"))
for step in (1, 2, 9, 10, 11):
    attempt(put, ours, "acme", step, {"filings": step}, "fetch" if step < 11 else "search")
attempt(put, theirs, "birch", 0, {"filings": 0}, "fetch")
attempt(put, theirs, "birch", 40, {"filings": 40}, "write")
check("the newest of acme's", latest(ours, "acme"), (11, {"filings": 11}, "search"))
check("the newest of birch's", latest(ours, "birch"), (40, {"filings": 40}, "write"))
check("acme's history, newest first", [tuple(row) for row in history(theirs, "acme")], [(11, "search"), (10, "fetch"), (9, "fetch"), (2, "fetch"), (1, "fetch"), (0, "fetch")])

check("a second server saves step 11 of acme", attempt(put, theirs, "acme", 11, {"filings": 99}, "write"), False)
check("the first one's is still there", latest(ours, "acme"), (11, {"filings": 11}, "search"))
check("and the first server can go on writing", attempt(put, ours, "acme", 12, {"filings": 12}, "write"), True)
check("a late server can't change an old step either", attempt(put, theirs, "acme", 2, {}, "end"), False)
check("the history has", len(history(ours, "acme")), 7)

said = []
ours.rival = lambda: said.append(put(theirs, "acme", 13, {"from": "theirs"}, "end"))
mine = attempt(put, ours, "acme", 13, {"from": "ours"}, "end")
ours.rival = None
if not said:  # you didn't look first, so the other server comes second
    said.append(attempt(put, theirs, "acme", 13, {"from": "theirs"}, "end"))
check("two servers save step 13 at the same moment: how many were told that they won", [mine, *said].count(True), 1)
check("and the row is the winner's", latest(theirs, "acme"), (13, {"from": "ours" if mine is True else "theirs"}, "end"))
