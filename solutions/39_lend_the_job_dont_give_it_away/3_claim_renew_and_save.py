# Exercise 39.3: Claim, renew and save (about 20 minutes)
#
# Write the three functions that this chapter turns on, from memory if you can. The table
# is `jobs`, and its columns are `id`, `state`, `lease_until`, `token`, `attempts`,
# `run_after` and `answer`.
#
# - `claim` first marks a `running` file `dead` if its lease has run out and it has had
#   3 tries. Then it takes the lowest `id` that's either `queued`, with its `run_after`
#   reached, or `running`, with its lease run out. It lends the file for 30 seconds, adds
#   1 to `token` and to `attempts`, and returns `(id, token)`, or `None` if there's
#   nothing to take.
# - `renew` moves the deadline to 30 seconds from `now`.
# - `save` stores the answer and the new state.
#
# `renew` and `save` only touch a file that's `running` and has that `token`. They return
# `True` if it worked, and `False` if the worker has lost the file.
#
# Other workers are asking at the same moment, so look and change in one query, and never
# in two.


def claim(db, now):
    db.execute("""
        UPDATE jobs SET state = 'dead'
        WHERE state = 'running' AND lease_until <= ?
          AND attempts >= 3
    """, (now,))
    return db.execute("""
        UPDATE jobs
        SET state = 'running', lease_until = :now + 30,
            token = token + 1, attempts = attempts + 1
        WHERE id = (
          SELECT id FROM jobs
          WHERE (state = 'queued' AND run_after <= :now)
             OR (state = 'running' AND lease_until <= :now)
          ORDER BY id LIMIT 1)
        RETURNING id, token
    """, {"now": now}).fetchone()


def renew(db, job, token, now):
    changed = db.execute("""
        UPDATE jobs SET lease_until = ?
        WHERE id = ? AND token = ? AND state = 'running'
    """, (now + 30, job, token)).rowcount
    return changed == 1


def save(db, job, token, answer, state="done"):
    changed = db.execute("""
        UPDATE jobs SET state = ?, answer = ?
        WHERE id = ? AND token = ? AND state = 'running'
    """, (state, answer, job, token)).rowcount
    return changed == 1


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class TwoWorkers(sqlite3.Connection):
    """If our worker looks before it takes, another one claims a file in between."""

    at = other = None

    def execute(self, sql, values=()):
        cursor, first = super().execute(sql, values), sql.split()[0].upper()
        if first == "BEGIN":
            self.at = None  # it has locked the table, so the other one has to wait
        if first != "SELECT" or self.at is None:
            return cursor
        rows, now, self.at = cursor.fetchall(), self.at, None
        self.other = claim(self, now)
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()


def queue(*ids):
    db = sqlite3.connect(":memory:", isolation_level=None, factory=TwoWorkers)
    db.execute(
        "CREATE TABLE jobs (id INT PRIMARY KEY, state TEXT DEFAULT 'queued', lease_until INTEGER DEFAULT 0, "
        "token INTEGER DEFAULT 0, attempts INTEGER DEFAULT 0, run_after INTEGER DEFAULT 0, answer TEXT)"
    )
    db.executemany("INSERT INTO jobs (id) VALUES (?)", [(id,) for id in ids])
    return db


def row(db, id, columns):
    return db.execute(f"SELECT {columns} FROM jobs WHERE id = ?", (id,)).fetchone()


db = queue(2, 1)
check("A gets the first file", claim(db, now=0), (1, 1))
check("B gets the second", claim(db, now=0), (2, 1))
check("there's nothing left for C", claim(db, now=1), None)
check("A renews at 20s", renew(db, 1, 1, now=20), True)
check("so A has it until", row(db, 1, "lease_until"), (50,))
check("B's lease runs out at 30s, and C takes over", claim(db, now=30), (2, 2))
check("A still has the first file at 49s", claim(db, now=49), None)

check("B wakes up, and can't renew", renew(db, 2, 1, now=50), False)
check("B can't save", save(db, 2, 1, "$4,100"), False)
check("C can", save(db, 2, 2, "$41,000"), True)
check("the row has C's answer", row(db, 2, "state, answer"), ("done", "$41,000"))
check("a finished file can't be renewed", renew(db, 2, 2, now=51), False)
check("or saved again", save(db, 2, 2, "$5"), False)
check("A sends its file to a person", save(db, 1, 1, "$900", "review"), True)
check("and the row says so", row(db, 1, "state, answer"), ("review", "$900"))
check("files that are done or in review aren't claimed", claim(db, now=999), None)

db = queue(1, 2)  # every worker that takes the first one dies
tries = [claim(db, now) for now in (0, 30, 60, 90)]
check("three crashes, and then the next file", tries, [(1, 1), (1, 2), (1, 3), (2, 1)])
check("and it's set aside", row(db, 1, "state, attempts"), ("dead", 3))

db = queue(1)  # the third try is the one that works
for now in (0, 30, 60):
    job, token = claim(db, now)
check("it can't be taken during the third try", claim(db, now=70), None)
check("and the third try can still save", save(db, job, token, "$41,000", "review"), True)
claim(db, now=999)
check("and it stays saved", row(db, 1, "state, answer"), ("review", "$41,000"))

db = queue(1, 2)  # the first was handed back, and has to wait
db.execute("UPDATE jobs SET run_after = 100, lease_until = 130, token = 5 WHERE id = 1")
check("a file that's waiting is skipped", claim(db, now=50), (2, 1))
check("the one behind it is lent until", row(db, 2, "lease_until"), (80,))
check("the first one's time comes", claim(db, now=100), (1, 6))
check("it's only had one try that counts, so a crash doesn't end it", claim(db, now=130), (1, 7))

db = queue(1, 2)
db.at = 0
one = claim(db, now=0)
db.at = None
check("two workers at the same moment get different files", sorted([one, db.other or claim(db, now=0)]), [(1, 1), (2, 1)])

for what in (renew, save):  # its lease runs out just as it calls this
    db = queue(1)
    job, token = claim(db, now=0)
    db.at = 30
    kept = renew(db, job, token, now=31) if what is renew else save(db, job, token, "$4,100")
    check(f"{what.__name__}: two workers can't both have the file", bool(kept and db.other), False)
