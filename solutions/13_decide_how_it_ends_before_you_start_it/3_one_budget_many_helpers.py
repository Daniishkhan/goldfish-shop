# Exercise 13.3: One budget, many helpers (about 20 minutes)
#
# Write the two functions that let every run, helper and retry of a job share one budget.
# The table is `jobs`, with the columns `id` and `left_cents`.
#
# - `reserve(db, job, most)` takes `most` cents from the job, if it has that much left.
#   It returns `True` if it did, and `False` if it changed nothing.
# - `settle(db, job, most, cost)` gives back what wasn't used, after a call that
#   reserved `most` and really cost `cost`.
#
# Other helpers of the same job act at the same moment, so check and change in one
# statement.


def reserve(db, job, most):
    return db.execute("""
        UPDATE jobs SET left_cents = left_cents - :most
        WHERE id = :job AND left_cents >= :most
    """, {"job": job, "most": most}).rowcount == 1


def settle(db, job, most, cost):
    db.execute("""UPDATE jobs SET left_cents = left_cents + ?
                  WHERE id = ?""", (most - cost, job))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class Busy(sqlite3.Connection):
    """If you look first and change afterwards, another helper takes 6 cents in between."""

    on, took = False, 0

    def execute(self, sql, values=()):
        cursor, first = super().execute(sql, values), sql.split()[0].upper()
        if first == "BEGIN":
            self.on = False  # you've locked the table, so the other one waits
        if first != "SELECT" or not self.on:
            return cursor
        rows, self.on = cursor.fetchall(), False
        self.took += 6 * super().execute("UPDATE jobs SET left_cents = left_cents - 6 WHERE id = 'a' AND left_cents >= 6").rowcount
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()


def table(**jobs):
    db = sqlite3.connect(":memory:", isolation_level=None, factory=Busy)
    db.execute("CREATE TABLE jobs (id TEXT PRIMARY KEY, left_cents INTEGER)")
    db.executemany("INSERT INTO jobs VALUES (?, ?)", jobs.items())
    return db


def left(db):
    return dict(db.execute("SELECT id, left_cents FROM jobs ORDER BY id").fetchall())


db = table(a=200, b=50)
check("there's enough", reserve(db, "a", 6), True)
check("it's been taken, and from that job only", left(db), {"a": 194, "b": 50})
settle(db, "a", 6, 5)
check("one cent comes back", left(db), {"a": 195, "b": 50})
check("a job that doesn't exist has no money", reserve(db, "c", 1), False)
check("more than there is", reserve(db, "b", 51), False)
check("and nothing was taken", left(db), {"a": 195, "b": 50})
check("exactly what there is", reserve(db, "b", 50), True)
check("so nothing is left", left(db)["b"], 0)
settle(db, "b", 50, 50)
check("a call that cost its worst price gives nothing back", left(db)["b"], 0)

db, calls = table(a=200), 0
for run in range(15):
    while calls < 99 and reserve(db, "a", 6):
        settle(db, "a", 6, 5)
        calls += 1
check("fifteen runs of one job: calls, and cents left", (calls, left(db)["a"]), (39, 5))

db = table(a=20)
check("three calls at the same moment, and money for three", [reserve(db, "a", 6) for _ in range(4)], [True, True, True, False])
settle(db, "a", 6, 2)
settle(db, "a", 6, 5)
check("two of them are back, and one is still out", left(db)["a"], 7)

db = table(a=10)  # enough for one of us
db.on = True
got = reserve(db, "a", 6)
db.on = False
check("two helpers and money for one: did both get it?", got and db.took > 0, False)
check("and it's never below zero", left(db)["a"] >= 0, True)

db = table(a=20)  # enough for both
db.on = True
reserve(db, "a", 6)
db.on = True
settle(db, "a", 6, 5)
db.on = False
check("another helper takes money while you do: cents left", left(db)["a"], 20 - 6 + 1 - db.took)
