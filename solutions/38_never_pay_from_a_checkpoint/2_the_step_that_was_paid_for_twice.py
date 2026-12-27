# Exercise 38.2: The step that was paid for twice (about 15 minutes)
#
# `step` does step `n` of a claim and saves its note under that number. Then the worker
# dies before the engine hears about it, so the engine asks for the same step again. The
# model is paid a second time, and the new note replaces the old one, which another try
# may already have read.
#
# Repair `step`:
#
# - If step `n` is saved already, give back what's saved and don't call the model.
# - Another try may save the same step while your model call is running. The first note
#   to be saved stays, and `step` returns that one, even if your own says something else.
#
# A note can be empty. That's an answer too: the agent looked, and there was nothing
# there.


def step(db, claim, n, model):
    saved = db.execute(
        "SELECT note FROM notes WHERE claim = ? AND n = ?",
        (claim, n)).fetchone()
    if saved is not None:
        return saved[0]
    note = model.ask(claim, n)
    db.execute(
        """INSERT INTO notes VALUES (?, ?, ?)
           ON CONFLICT DO NOTHING""", (claim, n, note))
    return db.execute(
        "SELECT note FROM notes WHERE claim = ? AND n = ?",
        (claim, n)).fetchone()[0]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import sqlite3


class Model:
    def __init__(self, *answers, meanwhile=lambda: None):
        self.answers, self.meanwhile, self.calls = list(answers), meanwhile, []

    def ask(self, claim, n):
        self.calls.append((claim, n))
        self.meanwhile()
        return self.answers.pop(0)


def table():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE notes (claim INTEGER, n INTEGER, note TEXT, PRIMARY KEY (claim, n))")
    return db


def rows(db):
    return db.execute("SELECT claim, n, note FROM notes ORDER BY claim, n").fetchall()


db, model = table(), Model("85 of 110 arrived", "nothing arrived")
check("the first time", step(db, 118, 1, model), "85 of 110 arrived")
check("the engine asks again, and gets the same note", step(db, 118, 1, model), "85 of 110 arrived")
check("the model was asked only", model.calls, [(118, 1)])
check("the next step is a new one", step(db, 118, 2, model), "nothing arrived")

model = Model("another claim")
check("step 1 of another claim is a new one too", step(db, 119, 1, model), "another claim")

db, model = table(), Model("", "something")
step(db, 118, 1, model)
check("an empty note, asked for again", step(db, 118, 1, model), "")
check("the model was asked only", model.calls, [(118, 1)])

db = table()
model = Model("nothing arrived", meanwhile=lambda: db.execute("INSERT INTO notes VALUES (118, 7, '85 of 110 arrived')"))
check("another try saved step 7 first: ours returns", step(db, 118, 7, model), "85 of 110 arrived")
check("and the saved one is still", rows(db), [(118, 7, "85 of 110 arrived")])

db = table()
model = Model("nothing arrived", meanwhile=lambda: db.execute("INSERT INTO notes VALUES (118, 7, '')"))
check("the same, when the first one was empty", step(db, 118, 7, model), "")
