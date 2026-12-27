# Exercise 14.5: See what it would do (about 25 minutes)
#
# The agent has written some SQL for a live table. Write two functions that keep it
# honest. `db` is a `sqlite3` connection with `isolation_level=None`, so you say `BEGIN`,
# `COMMIT` and `ROLLBACK` yourself.
#
# `rehearse(db, sql)` runs one statement, looks at what it did, and takes it all back. It
# returns a dict:
#
# - `"changed"`: the statement's own `rowcount`
# - for each table whose number of rows is different afterwards, its name and the
#   difference, like `"payments": -1200`
#
# Deleting a customer can delete their payments as well, and `rowcount` doesn't tell you.
# The difference does.
#
# `apply(db, sql, approved)` runs the statement for real. `approved` is the dict that a
# person said yes to. If the statement does just that, keep it and return `True`. If it
# does anything else, take it back and return `False`.
#
# If the SQL raises an error, nothing may have changed and no transaction may be left
# open. Let the error through. `tables(db)` gives you the names of the tables.


def tables(db):
    rows = db.execute("""SELECT name FROM sqlite_master
        WHERE type = 'table' AND name NOT LIKE 'sqlite_%'""")
    return [name for (name,) in rows]


def sizes(db):
    return {name: db.execute(
        f'SELECT count(*) FROM "{name}"').fetchone()[0]
        for name in tables(db)}


def run(db, sql, keep):
    db.execute("BEGIN")
    try:
        before = sizes(db)
        effect = {"changed": db.execute(sql).rowcount}
        for name, size in sizes(db).items():
            if size != before.get(name, 0):
                effect[name] = size - before.get(name, 0)
        db.execute("COMMIT" if keep(effect) else "ROLLBACK")
        return effect
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise


def rehearse(db, sql):
    return run(db, sql, keep=lambda effect: False)


def apply(db, sql, approved):
    return run(db, sql, keep=lambda e: e == approved) == approved


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


def bank():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("PRAGMA foreign_keys = ON")
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    db.execute("CREATE TABLE payments (id INTEGER PRIMARY KEY, customer INT REFERENCES customers ON DELETE CASCADE, cents INT CHECK (cents < 1000000))")
    db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, words TEXT)")
    db.executemany("INSERT INTO customers VALUES (?, ?)", [(1, "Ada"), (2, "Bo"), (3, "Cy")])
    db.executemany("INSERT INTO payments (customer, cents) VALUES (?, ?)", [(1, 100), (1, 200), (1, 300), (2, 400), (3, 900000)])
    db.execute("INSERT INTO notes (words) VALUES ('call Bo')")
    return db


def everything(db):
    return [db.execute(f"SELECT * FROM {name} ORDER BY id").fetchall() for name in ("customers", "payments", "notes")]


def attempt(what, *args):
    try:
        return what(*args)
    except sqlite3.Error as error:
        return type(error).__name__


db = bank()
before = everything(db)
check("an UPDATE of two rows", rehearse(db, "UPDATE payments SET cents = 0 WHERE cents < 250"), {"changed": 2})
check("it was only a rehearsal, so the tables are", everything(db), before)
check("and no transaction is open", db.in_transaction, False)
check("a DELETE", rehearse(db, "DELETE FROM payments WHERE customer = 1"), {"changed": 3, "payments": -3})
check("an INSERT", rehearse(db, "INSERT INTO notes (words) VALUES ('a'), ('b')"), {"changed": 2, "notes": 2})
check("one customer takes three payments along", rehearse(db, "DELETE FROM customers WHERE id = 1"), {"changed": 1, "customers": -1, "payments": -3})
check("one that does nothing", rehearse(db, "DELETE FROM payments WHERE id = 99"), {"changed": 0})
check("after all of those, the tables are", everything(db), before)

sql = "DELETE FROM customers WHERE id = 1"
check("the approval only mentions the customer", apply(db, sql, {"changed": 1, "customers": -1}), False)
check("so the tables are", (everything(db), db.in_transaction), (before, False))
plan = rehearse(db, sql)
db.execute("INSERT INTO payments (customer, cents) VALUES (1, 500)")
now = everything(db)
check("a payment came in after the rehearsal", apply(db, sql, plan), False)
check("so nothing is gone", (everything(db), db.in_transaction), (now, False))
check("rehearsed again, and approved", apply(db, sql, rehearse(db, sql)), True)
db.execute("BEGIN")
db.execute("ROLLBACK")  # what was kept has to survive this
check("now it's gone, and the four payments with it", [len(rows) for rows in everything(db)], [2, 2, 1])
check("an UPDATE that was approved", apply(db, "UPDATE payments SET cents = 7 WHERE customer = 2", {"changed": 1}), True)
check("and it was kept", db.execute("SELECT cents FROM payments WHERE customer = 2").fetchall(), [(7,)])

db = bank()
before = everything(db)
for name, what in (("rehearse", lambda sql: rehearse(db, sql)), ("apply", lambda sql: apply(db, sql, {"changed": 5}))):
    for sql in ("DELETE FROM paymnets", "UPDATE payments SET cents = cents + 500000"):
        check(f"{name}: {sql[:28]}… raises", attempt(what, sql) in ("OperationalError", "IntegrityError"), True)
        check("nothing changed, and no transaction is open", (everything(db), db.in_transaction), (before, False))
