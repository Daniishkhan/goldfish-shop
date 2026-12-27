# Exercise 37.2: The instruction that got lost (about 15 minutes)
#
# A job closes its history and opens a new one. The state that it takes along gets notes,
# and a model writes those. That takes eight seconds, and members can send a message at
# any time. One wrote "only half" during those eight seconds, and all of the money moved.
#
# Fix `hand_over`, so that no message is lost, whenever it arrives:
#
# - A message counts as dealt with when it's in the new state's `asked` list, in the
#   order in which it came. Only then may its `read` be 1.
# - A message that you leave at `read = 0` is fine. The new run starts by reading those,
#   and adds them to `asked` itself.
# - `run` goes up by one, and the state gets its `notes`.
# - The server can die between any two queries. Then nothing may be half done.

import json


def hand_over(db, job, write_notes):
    """Closes this run of the job, and opens the next one."""
    run, state = db.execute(
        "SELECT run, state FROM jobs WHERE id = ?",
        (job,)).fetchone()
    state = json.loads(state)
    state["notes"] = write_notes(job)  # takes eight seconds
    db.execute("UPDATE messages SET read = 1 WHERE job = ?",
               (job,))
    db.execute(
        "UPDATE jobs SET run = ?, state = ? WHERE id = ?",
        (run + 1, json.dumps(state), job))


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


class Busy(sqlite3.Connection):
    """A database that members write to between our queries, and a server that can die."""

    during = dies_before = None
    count = 0

    def execute(self, sql, values=()):
        ours, first = self.during is not None or self.dies_before is not None, sql.split()[0].upper()
        if ours and first in ("UPDATE", "SELECT", "INSERT", "DELETE", "WITH"):
            self.count += 1
            if self.dies_before == self.count:
                raise Died
        cursor = super().execute(sql, values)
        if self.during is not None and self.during == self.count and not self.in_transaction:
            self.during = None
            rows = cursor.fetchall()
            send(self, "812", "between two queries")
            return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows), "rowcount": cursor.rowcount})()
        return cursor

    def executemany(self, sql, rows):
        for row in rows:
            self.execute(sql, row)


def job(*messages):
    db = sqlite3.connect(":memory:", isolation_level=None, factory=Busy)
    db.execute("CREATE TABLE jobs (id PRIMARY KEY, run, state)")
    db.execute("CREATE TABLE messages (id INTEGER PRIMARY KEY, job, text, read DEFAULT 0)")
    for id in ("811", "812", "813"):
        db.execute("INSERT INTO jobs VALUES (?, 4, ?)", (id, json.dumps({"letters": 4, "asked": ["call me"]})))
    for text in messages:
        send(db, "812", text)
    send(db, "813", "a message for another job")
    return db


def send(db, job, text):
    sqlite3.Connection.execute(db, "INSERT INTO messages (job, text) VALUES (?, ?)", (job, text))


def next_run(db):
    """What the new run knows, once it has read what was left for it."""
    db.during = db.dies_before = None
    if db.in_transaction:
        db.rollback()
    run, state = db.execute("SELECT run, state FROM jobs WHERE id = '812'").fetchone()
    state = json.loads(state)
    left = [text for text, in db.execute("SELECT text FROM messages WHERE job = '812' AND read = 0 ORDER BY id")]
    return run, state["asked"] + left


def quiet(job):
    return "they want form 17"


db = job()
hand_over(db, "812", quiet)
check("nothing arrives: the new run, and what it was asked", next_run(db), (5, ["call me"]))
state = json.loads(db.execute("SELECT state FROM jobs WHERE id = '812'").fetchone()[0])
check("the state has its notes, and the rest is still there", (state.get("notes"), state.get("letters")), ("they want form 17", 4))

db = job("ring after noon")
hand_over(db, "812", quiet)
check("a message from before the handover", next_run(db), (5, ["call me", "ring after noon"]))


def writing(job):
    send(db, job, "only half")
    send(db, job, "and thank you")
    return "they want form 17"


db = job("ring after noon")
hand_over(db, "812", writing)
check("two more, while the notes are being written", next_run(db), (5, ["call me", "ring after noon", "only half", "and thank you"]))
check("the other job's message is still waiting", db.execute("SELECT read FROM messages WHERE job = '813'").fetchone(), (0,))
check("and the other jobs are where they were", db.execute("SELECT run FROM jobs WHERE id != '812'").fetchall(), [(4,), (4,)])

for place in range(1, 7):
    db = job("ring after noon")
    db.during = place
    hand_over(db, "812", quiet)
    arrived = db.during is None
    check(f"a message just after query {place}", next_run(db), (5, ["call me", "ring after noon"] + ["between two queries"] * arrived))

for place in range(1, 7):
    db = job("ring after noon")
    db.dies_before = place
    try:
        hand_over(db, "812", quiet)
    except Died:
        pass
    run, asked = next_run(db)
    check(f"the server dies before query {place}: nothing is lost, and nothing is there twice", asked, ["call me", "ring after noon"])
