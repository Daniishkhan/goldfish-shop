# Exercise 42.3: Save one, and send what's missing (about 20 minutes)
#
# Write the two functions that everything in this chapter leans on. There are two tables:
#
# - `runs` has `id` and `last`, the number of the run's newest event. It starts at 0.
# - `events` has `run`, `n`, `kind` and `data`. `(run, n)` is its primary key, and
#   `data` can't be `NULL`.
#
# `save_event` gives the run's next number to a new event, saves both, commits, and
# returns the number. Other helpers are saving at the same moment, so take the number in
# one query. If the event can't be saved, the error goes up to the caller, and its number
# must not be used up.
#
# `events_after` returns a list of `(n, kind, data)` for every event of the run after `n`,
# oldest first. If it can't give all of them, it returns `None`, and then the caller sends
# the state of the run in its place. That happens when old events have been deleted, or
# when `n` is higher than `last` (the team restored a backup).
#
# `db` is an ordinary `sqlite3` connection. Python opens a transaction at your first
# change, and `with db:` commits it at the end, or undoes it all if there was an error.


def save_event(db, run, kind, data):
    with db:
        [(n,)] = db.execute("""
            UPDATE runs SET last = last + 1
            WHERE id = ? RETURNING last""", (run,)).fetchall()
        db.execute("INSERT INTO events VALUES (?, ?, ?, ?)",
                   (run, n, kind, data))
    return n


def events_after(db, run, n):
    [(last,)] = db.execute(
        "SELECT last FROM runs WHERE id = ?", (run,)).fetchall()
    rows = db.execute("""
        SELECT n, kind, data FROM events
        WHERE run = ? AND n > ? AND n <= ?
        ORDER BY n""", (run, n, last)).fetchall()
    return rows if len(rows) == last - n else None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class TwoHelpers(sqlite3.Connection):
    """If our helper looks for a number before it takes one, another helper saves an event in between."""

    armed = busy = False

    def execute(self, sql, values=()):
        cursor = super().execute(sql, values)
        first = sql.split()[0].upper()
        if self.armed and not self.busy and first in ("SELECT", "WITH") and not self.in_transaction:
            rows, self.busy, self.armed = cursor.fetchall(), True, False
            super().execute("UPDATE runs SET last = last + 1 WHERE id = 7")
            super().execute("INSERT INTO events SELECT 7, last, 'step', 'from the other helper' FROM runs WHERE id = 7")
            self.commit()
            self.busy = False
            return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()
        return cursor


def fresh():
    db = sqlite3.connect(":memory:", factory=TwoHelpers)
    db.executescript("""
        CREATE TABLE runs (id INTEGER PRIMARY KEY, last INTEGER DEFAULT 0);
        CREATE TABLE events (run INT, n INT, kind TEXT, data TEXT NOT NULL, PRIMARY KEY (run, n)) WITHOUT ROWID;
        INSERT INTO runs (id) VALUES (7), (8);""")
    return db


db = fresh()
check("a run with no events yet", events_after(db, 7, 0), [])
check("the first number", save_event(db, 7, "step", "read report 1"), 1)
check("the second", save_event(db, 7, "question", "Order the valuation?"), 2)
check("another run starts at 1 again", save_event(db, 8, "step", "read report 9"), 1)
check("it's committed", db.in_transaction, False)
check("everything", events_after(db, 7, 0), [(1, "step", "read report 1"), (2, "question", "Order the valuation?")])
check("after 1", events_after(db, 7, 1), [(2, "question", "Order the valuation?")])
check("after the last one, there's nothing, and that's fine", events_after(db, 7, 2), [])
check("the other run has its own", events_after(db, 8, 0), [(1, "step", "read report 9")])

try:
    save_event(db, 7, "step", None)
    said = "no error"
except sqlite3.IntegrityError:
    said = "an error"
check("an event that can't be saved gives", said, "an error")
db.rollback()
check("and its number goes to the next one", save_event(db, 7, "step", "read report 2"), 3)
check("so there's no hole", events_after(db, 7, 1), [(2, "question", "Order the valuation?"), (3, "step", "read report 2")])

db.armed = True
mine = save_event(db, 7, "step", "from us")
db.armed = False
db.commit()
rows = db.execute("SELECT n, data FROM events WHERE run = 7 AND n > 3 ORDER BY n").fetchall()
check("two helpers at the same moment: ours is saved under its own number", (mine, "from us") in rows, True)
check("and nobody's is lost", [n for n, _ in rows], list(range(4, 4 + len(rows))))

db = fresh()
for i in range(1, 13):
    save_event(db, 7, "step", f"report {i}")
check("12 events, in the right order", [n for n, *_ in events_after(db, 7, 0)], list(range(1, 13)))
db.execute("DELETE FROM events WHERE run = 7 AND n <= 5")
db.commit()
check("1 to 5 are deleted, and the page has seen 3", events_after(db, 7, 3), None)
check("it has seen 0", events_after(db, 7, 0), None)
check("it has seen 5, so it missed nothing", [n for n, *_ in events_after(db, 7, 5)], list(range(6, 13)))
db.execute("DELETE FROM events WHERE run = 7")
db.commit()
check("all of them are deleted, and the page has seen 11", events_after(db, 7, 11), None)
check("it has seen all 12", events_after(db, 7, 12), [])
check("it says that it has seen 90", events_after(db, 7, 90), None)
check("the next number is still 13", save_event(db, 7, "step", "report 13"), 13)
