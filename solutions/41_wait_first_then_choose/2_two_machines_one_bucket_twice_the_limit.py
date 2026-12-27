# Exercise 41.2: Two machines, one bucket, twice the limit (about 15 minutes)
#
# The bucket is a row in the database now, so that every machine takes from the same one.
# It still lets through too much. Each check passes when one machine is alone. It fails
# when a second one takes tokens at the same moment.
#
# Fix `take`. It takes `tokens` out of the bucket and returns how many seconds to wait
# before the call.


def take(db, tokens, now):
    level, rate = db.execute("""
        UPDATE bucket
        SET level = min(size, level + (:now - at) * rate)
                    - :tokens,
            at = :now
        RETURNING level, rate
    """, {"tokens": tokens, "now": now}).fetchone()
    return max(0, -level / rate)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class TwoMachines(sqlite3.Connection):
    """If ours looks first and changes it afterwards, the other machine takes tokens in between."""

    others = took = 0

    def execute(self, sql, values=()):
        cursor, first = super().execute(sql, values), sql.split()[0].upper()
        if first in ("BEGIN", "SAVEPOINT"):
            self.locked = True
        if first in ("COMMIT", "END", "RELEASE", "ROLLBACK"):
            self.locked = False
        if first != "SELECT" or self.others == 0 or getattr(self, "locked", False):
            return cursor
        rows, n, self.others = cursor.fetchall(), self.others, 0
        super().execute("UPDATE bucket SET level = level - ?", (n,))
        self.took = n
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()


def bucket(level, size=80_000, rate=10_000, at=0):
    db = sqlite3.connect(":memory:", isolation_level=None, factory=TwoMachines)
    db.execute("CREATE TABLE bucket (level REAL, size REAL, rate REAL, at REAL)")
    db.execute("INSERT INTO bucket VALUES (?, ?, ?, ?)", (level, size, rate, at))
    return db


def level(db):
    return round(db.execute("SELECT level FROM bucket").fetchall()[0][0])


db = bucket(80_000)
check("the first call goes at once", take(db, 50_000, now=0), 0)
check("the second one waits", round(take(db, 50_000, now=0), 2), 2.0)
check("three seconds later, 30,000 have come in", round(take(db, 20_000, now=3), 2), 1.0)
check("one second later, only 10,000 more", round(take(db, 15_000, now=4), 2), 1.5)
check("after an hour it's full again, and a call takes 50,000 out", (take(db, 50_000, now=3_604), level(db)), (0, 30_000))

db = bucket(60_000)
db.others = 30_000
wait = take(db, 40_000, now=0)
db.others = 0
check("two machines at once: what's left is 60,000, less both of them", level(db), 60_000 - 40_000 - db.took)
check("and ours waits for as long as that says", round(wait, 2), round(max(0, -level(db) / 10_000), 2))
