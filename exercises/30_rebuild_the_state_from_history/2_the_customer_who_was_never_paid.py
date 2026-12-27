# Exercise 30.2: The customer who was never paid (about 15 minutes)
#
# A teammate was afraid of paying twice, so this function writes "done" in the history
# before it does the work. Then a server died in between. The history said that the
# customer had been paid, and the bank knew nothing about it.
#
# Repair `step` so that:
#
# - a payment is always made in the end, however the server dies
# - the bank only ever pays it once. An activity takes a key as its first argument, and
#   the bank ignores a key that it has seen. The key has to be the same on every try, and
#   different for every step of every job.
# - `step` returns what the activity returned, on the first run and on a replay. Save it
#   as JSON.
# - if the activity raises an error, nothing is written down, and the error comes out

import json


def step(db, job, at, activity, *args):
    row = db.execute(
        "SELECT result FROM history WHERE job = ? AND at = ?",
        (job, at)).fetchone()
    if row is not None:
        return json.loads(row[0])
    # first, so that we never do it twice
    db.execute("INSERT INTO history VALUES (?, ?, ?)",
               (job, at, json.dumps("done")))
    return activity("a key", *args)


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


class Bank:
    def __init__(self, dies=""):
        self.paid, self.receipts, self.dies = [], {}, dies

    def pay(self, key, job, amount):
        when, self.dies = self.dies, ""
        if when == "before":
            raise Died
        if when == "down":
            raise ConnectionError("the bank is down")
        if key not in self.receipts:
            self.paid.append((job, amount))
            self.receipts[key] = {"receipt": len(self.paid), "amount": amount}
        if when == "after":
            raise Died
        return self.receipts[key]


def history():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE history (job, at, result, PRIMARY KEY (job, at))")
    return db


def attempt(*about):
    try:
        return step(*about)
    except (Died, ConnectionError) as error:
        return type(error).__name__


db, bank = history(), Bank()
receipt = {"receipt": 1, "amount": 40}
check("a quiet day: it returns the bank's receipt", attempt(db, "7203", 2, bank.pay, "7203", 40), receipt)
bank.dies = "down"
check("a replay returns the same, and doesn't call the bank", attempt(db, "7203", 2, bank.pay, "7203", 40), receipt)
check("and the bank has paid", bank.paid, [("7203", 40)])

for when, name in (("before", "the server dies just before the payment"), ("after", "the server dies just after the payment")):
    db, bank = history(), Bank(when)
    check(name, attempt(db, "7203", 2, bank.pay, "7203", 40), "Died")
    check("the next server gets the receipt", attempt(db, "7203", 2, bank.pay, "7203", 40), receipt)
    check("and the bank has paid", bank.paid, [("7203", 40)])

db, bank = history(), Bank("down")
check("the bank is down: the error comes out", attempt(db, "7203", 2, bank.pay, "7203", 40), "ConnectionError")
check("and it isn't in the history", db.execute("SELECT COUNT(*) FROM history").fetchone()[0], 0)
check("later, it works", attempt(db, "7203", 2, bank.pay, "7203", 40), receipt)

db, bank = history(), Bank()
for job, at, amount in (("7203", 2, 40), ("7203", 5, 40), ("7204", 2, 40), ("7204", 5, 15)):
    attempt(db, job, at, bank.pay, job, amount)
check("two jobs with two payments each: the bank has paid", bank.paid, [("7203", 40), ("7203", 40), ("7204", 40), ("7204", 15)])
check("a tuple comes back the same on both servers", step(db, "7205", 1, lambda key: (1, 2)) == step(db, "7205", 1, lambda key: (1, 2)), True)
