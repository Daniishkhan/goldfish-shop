# Exercise 59.3: Fix the pull request (about 30 minutes)
#
# This is the limiter from "Read this code". Both servers use it, and they share the table
# `asks`, with the columns `key` and `at`.
#
# - In any 60 seconds, at most `LIMIT` requests of one key get in, even when both
#   servers ask at the same moment. A request that came in exactly 60 seconds ago doesn't
#   count any more.
# - A refused request leaves no trace. It returns `{"status": 429, "wait": w}`, where
#   `w` is the number of seconds until there's room, plus `10 * clock.dice()`. `dice()`
#   gives a number from 0 to 1.
# - `model.ask(request)` can raise an error. Ask at most three times in all, and then
#   return `{"status": 503}`. However often you ask, it's one request of the customer's.
#   (The model's client waits between tries, so you don't have to.)
# - Rows of this key that don't count any more get deleted.
# - The table isn't locked while the model is working.
#
# The connection makes every statement final at once. For several statements that belong
# together, start with `BEGIN IMMEDIATE`, which keeps the other server out until you
# `COMMIT`.

LIMIT, WINDOW = 10, 60  # ten requests in 60 seconds


def let_in(db, key, now):
    """0 if it's in, or else how long until there's room."""
    db.execute("BEGIN IMMEDIATE")
    db.execute("DELETE FROM asks WHERE key = ? AND at <= ?",
               (key, now - WINDOW))
    used, oldest = db.execute(
        "SELECT count(*), min(at) FROM asks WHERE key = ?",
        (key,)).fetchone()
    if used < LIMIT:
        db.execute("INSERT INTO asks VALUES (?, ?)", (key, now))
    db.execute("COMMIT")
    return 0 if used < LIMIT else oldest + WINDOW - now


def handle(db, key, request, model, clock):
    wait = let_in(db, key, clock.now())
    if wait:
        return {"status": 429,
                "wait": wait + 10 * clock.dice()}
    for _ in range(3):
        try:
            return {"status": 200, "text": model.ask(request)}
        except Exception:
            pass  # it's still the same request
    return {"status": 503}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class TwoServers(sqlite3.Connection):
    """If ours looks before it takes, the other server lets a request in between the two."""

    other_at = None

    def execute(self, sql, values=()):
        words = sql.upper().split()
        cursor = super().execute(sql, values)
        if self.other_at is None or words[0] not in ("SELECT", "WITH") or "INSERT" in words:
            return cursor
        if self.locked:
            return cursor
        rows, at, self.other_at = cursor.fetchall(), self.other_at, None
        if self.in_transaction:
            raise sqlite3.OperationalError("database is locked: a plain BEGIN lets the other server in, so use BEGIN IMMEDIATE")
        super().execute("INSERT INTO asks VALUES ('acme', ?)", (at,))
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()

    @property
    def locked(self):
        return self.in_transaction and self.kind in ("IMMEDIATE", "EXCLUSIVE")

    kind = ""


def watch(db):
    def seen(sql):
        words = sql.upper().replace(";", " ").split()
        if words and words[0] == "BEGIN":
            db.kind = words[1] if len(words) > 1 else ""
    db.set_trace_callback(seen)
    return db


class Clock:
    def __init__(self, at=1000, dice=0.0):
        self.at, self.roll = at, dice

    def now(self):
        return self.at

    def dice(self):
        return self.roll


class Model:
    def __init__(self, db, fails=0):
        self.db, self.fails, self.asked, self.held = db, fails, 0, False

    def ask(self, request):
        self.asked += 1
        self.held = self.held or self.db.in_transaction
        if self.asked > 50:
            raise SystemExit("not yet  it asks the model for ever")
        if self.asked <= self.fails:
            raise ConnectionError("the model is busy")
        return "answer to " + request


def server(*rows, at=1000, dice=0.0, fails=0):
    db = watch(sqlite3.connect(":memory:", isolation_level=None, factory=TwoServers))
    db.execute("CREATE TABLE asks (key TEXT, at REAL)")
    db.executemany("INSERT INTO asks VALUES (?, ?)", rows)
    return db, Clock(at, dice), Model(db, fails)


def ask(db, clock, model, key="acme"):
    return handle(db, key, "q", model, clock)


def ages(db, key="acme"):
    return [at for at, in db.execute("SELECT at FROM asks WHERE key = ? ORDER BY at", (key,)).fetchall()]


ok = {"status": 200, "text": "answer to q"}
db, clock, model = server()
check("ten requests get in", [ask(db, clock, model) for _ in range(10)], [ok] * 10)
check("the eleventh is told when", ask(db, clock, model), {"status": 429, "wait": 60})
check("another key isn't affected", ask(db, clock, model, "zenith"), ok)

rows = [("acme", 950 + n) for n in range(10)]
db, clock, model = server(*rows)
check("there's room in 10 seconds", ask(db, clock, model), {"status": 429, "wait": 10})
check("and the model wasn't asked", model.asked, 0)
db, clock, model = server(*rows, dice=0.5)
check("the same, with some chance in it", ask(db, clock, model), {"status": 429, "wait": 15.0})
for _ in range(20):
    ask(db, clock, model)
check("20 more refused requests leave no trace", len(ages(db)), 10)
clock.at = 1009
check("one second too early", ask(db, clock, model)["status"], 429)
clock.at = 1010
check("exactly 60 seconds after the first one", ask(db, clock, model), ok)
check("and it isn't in the table any more", ages(db), [951 + n for n in range(9)] + [1010])

db, clock, model = server(*rows[1:])  # nine are in, so there's one place left
db.other_at = 1000
ask(db, clock, model)
check("one place left, and both servers want it: requests let in", len(ages(db)) <= 10, True)

db, clock, model = server(fails=2)
check("the model is busy twice", ask(db, clock, model), ok)
check("and that was one request of the customer's", len(ages(db)), 1)
db, clock, model = server(fails=50)
check("the model stays busy", ask(db, clock, model), {"status": 503})
check("so it was asked", (model.asked, len(ages(db))), (3, 1))
db, clock, model = server()
ask(db, clock, model)
check("the table was locked while the model worked", (model.held, db.in_transaction), (False, False))
db, clock, model = server(*rows)
ask(db, clock, model)
check("or after a refusal", db.in_transaction, False)
