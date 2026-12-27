# Exercise 3.4: Fix the pull request (about 40 minutes)
#
# This is the change from "Read this code". It passes its tests, which use one model and
# an empty table. The checks below use a table that's already in use.
#
# There's a new table, `vectors`, with the columns `passage`, `model`, `hash` and
# `vector`, and one row for each passage and model. Rows from `embed-3` are in it already.
# The old columns `text_hash` and `embedding` are going away, so don't use them. Three
# helpers are ready, below the line:
#
# - `digest(text)` gives the text's hash.
# - `unit(vector)` gives the same direction with a length of 1.
# - `live(db)` gives `(model, floor)`: the model that searches use today, and its floor.
#
# Write these two:
#
# - `refresh(db, embed, model)` brings the vectors of that one model up to date, and
#   doesn't touch another model's. It calls `embed(text, model)` only for passages that
#   need it. If a call fails, it leaves whatever is there and goes on with the next. It
#   returns how many passages still have no up-to-date vector for that model.
# - `search(db, embed, question, k)` uses the live model and its floor, and returns the
#   ids of at most `k` passages, best first. A passage that has been deleted from
#   `passages` never comes back.
#
# Both keep only the first `KEEP` numbers. Store a vector as JSON.

import json

KEEP = 4  # of 6 numbers, to save space


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def refresh(db, embed, model):
    """Every night: embed the passages that have changed."""
    missing = 0
    rows = db.execute("SELECT id, text FROM passages")
    for id, text in rows.fetchall():
        done = db.execute(
            """SELECT hash FROM vectors
               WHERE passage = ? AND model = ?""",
            (id, model)).fetchone()
        if done == (digest(text),):
            continue
        try:
            vector = unit(embed(text, model)[:KEEP])
        except Exception:
            missing += 1  # tomorrow night will try again
            continue
        db.execute(
            """INSERT OR REPLACE INTO vectors
               VALUES (?, ?, ?, ?)""",
            (id, model, digest(text), json.dumps(vector)))
    return missing


def search(db, embed, question, k=10):
    model, floor = live(db)
    q = unit(embed(question, model)[:KEEP])
    rows = db.execute(
        """SELECT id, vector FROM passages
           JOIN vectors ON passage = id
           WHERE model = ?""", (model,))
    scored = [(dot(q, json.loads(v)), id) for id, v in rows]
    scored.sort(reverse=True)
    return [id for score, id in scored[:k]
            if score >= floor]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import math
import sqlite3
from hashlib import sha256


# ---- Helpers ----
def digest(text):
    return sha256(text.encode()).hexdigest()


def unit(vector):
    length = math.sqrt(sum(x * x for x in vector))
    return [x / length for x in vector]


def live(db):
    """The model that searches use today, and its floor."""
    return db.execute("SELECT model, floor FROM live").fetchone()


# ---- Two pretend models, and a table that's in use ----
# Each text's numbers are written by hand. What the first four are about is different in each model.
NUMBERS = {
    "embed-3": {
        "Refunds take five working days.": [5, 3, 0, 0, 1, 0],
        "Report a stolen card at once.": [5, 0, 3, 0, 0, 1],
        "Branches open at nine.": [5, 0, 0, 3, 1, 1],
        "Branches open at ten.": [5, 0, 0, 4, 1, 1],
        "The terms and conditions.": [5, 1, 1, 1, 0, 0],
        "get my money back": [5, 4, 0, 0, 0, 1],
        "someone took my card": [5, 0, 4, 0, 0, 0],
        "when do you open": [5, 0, 0, 4, 0, 0],
        "do you insure pets": [5, -3, -3, -3, 0, 0],
    },
    "embed-4": {
        "Refunds take five working days.": [0, 1, 4, 0, 9, 2],
        "Report a stolen card at once.": [1, 0, 0, 4, 7, 3],
        "Branches open at nine.": [4, 0, 1, 0, 8, 1],
        "Branches open at ten.": [5, 0, 1, 0, 8, 1],
        "The terms and conditions.": [6, 1, 6, 6, 0, 0],
        "get my money back": [1, 1, 5, 0, 6, 0],
        "someone took my card": [0, 1, 0, 5, 1, 0],
        "when do you open": [5, 1, 0, 0, 1, 0],
        "do you insure pets": [1, 9, 1, 1, 0, 0],
    },
}
REFUNDS, CARD, HOURS, TERMS = 1, 2, 3, 4


class Embed:
    """The provider. It fails for the texts in `down`."""

    def __init__(self):
        self.calls, self.down = [], set()

    def __call__(self, text, model):
        self.calls.append((text, model))
        if text in self.down:
            raise ConnectionError("the provider is busy")
        numbers = NUMBERS[model][text]
        length = math.sqrt(sum(x * x for x in numbers))
        return [x / length for x in numbers]


def friday():
    """Every passage has its embed-3 vector, and searches use embed-3."""
    db, embed = sqlite3.connect(":memory:", isolation_level=None), Embed()
    db.execute("CREATE TABLE passages (id INTEGER PRIMARY KEY, text TEXT, text_hash TEXT, embedding TEXT)")
    db.execute("CREATE TABLE vectors (passage INTEGER, model TEXT, hash TEXT, vector TEXT, PRIMARY KEY (passage, model))")
    db.execute("CREATE TABLE live (model TEXT, floor REAL)")
    db.execute("INSERT INTO live VALUES ('embed-3', 0.90)")
    for id, text in enumerate(list(NUMBERS["embed-3"])[:3] + ["The terms and conditions."], 1):
        vector = json.dumps(unit(NUMBERS["embed-3"][text][:4]))
        db.execute("INSERT INTO passages VALUES (?, ?, ?, ?)", (id, text, digest(text), vector))
        db.execute("INSERT INTO vectors VALUES (?, 'embed-3', ?, ?)", (id, digest(text), vector))
    return db, embed


def rows(db, model):
    return db.execute("SELECT * FROM vectors WHERE model = ? ORDER BY passage", (model,)).fetchall()


def edit(db, id, text):
    db.execute("UPDATE passages SET text = ? WHERE id = ?", (text, id))


def switch(db, model, floor):
    db.execute("UPDATE live SET model = ?, floor = ?", (model, floor))


ASKED = {"get my money back": REFUNDS, "someone took my card": CARD, "when do you open": HOURS}


def firsts(db, embed):
    return [(search(db, embed, question, 10) or [None])[0] for question in ASKED]


RIGHT = list(ASKED.values())

db, embed = friday()
check("on Friday, before anything changes, the first results are", firsts(db, embed), RIGHT)
before = rows(db, "embed-3")
check("the new model's vectors are made. Still missing", refresh(db, embed, "embed-4"), 0)
check("the old model's vectors are as they were", rows(db, "embed-3"), before)
check("the new model has a vector for each of the", len(rows(db, "embed-4")), 4)
check("searches still use", live(db), ("embed-3", 0.90))
check("nobody has switched yet, so the first results are", firsts(db, embed), RIGHT)
switch(db, "embed-4", 0.80)
check("after the switch, the first results are", firsts(db, embed), RIGHT)
check("a question that no page answers", search(db, embed, "do you insure pets", 10), [])
check("a floor of 0.80 leaves only the one page", search(db, embed, "get my money back", 10), [REFUNDS])
switch(db, "embed-4", 0.50)
check("a lower floor, which is in the table too", search(db, embed, "get my money back", 10), [REFUNDS, TERMS])
check("the same, with k = 1", search(db, embed, "get my money back", 1), [REFUNDS])
switch(db, "embed-3", 0.90)
embed.calls.clear()
check("back to the old model, and the first results are", firsts(db, embed), RIGHT)
check("without embedding anything but the three questions", len(embed.calls), 3)

embed.calls.clear()
check("a second night, when nothing has changed. Still missing", refresh(db, embed, "embed-4"), 0)
check("so the calls are", embed.calls, [])
edit(db, HOURS, "Branches open at ten.")
check("one passage is edited. Still missing", refresh(db, embed, "embed-4"), 0)
check("so the calls are", embed.calls, [("Branches open at ten.", "embed-4")])
check("and the old model's vectors are still as they were", rows(db, "embed-3"), before)
check("the old model gets its turn. Still missing", refresh(db, embed, "embed-3"), 0)
check("and now its row has changed", rows(db, "embed-3")[2] != before[2], True)

db, embed = friday()
embed.down = {"Report a stolen card at once."}
check("one call fails. Still missing", refresh(db, embed, "embed-4"), 1)
check("the other three are done", [row[0] for row in rows(db, "embed-4")], [REFUNDS, HOURS, TERMS])
embed.down, embed.calls = set(), []
check("the next night it works. Still missing", refresh(db, embed, "embed-4"), 0)
check("and only that one was embedded", embed.calls, [("Report a stolen card at once.", "embed-4")])

edit(db, HOURS, "Branches open at ten.")
embed.down = {"Branches open at ten."}
check("an edit, and its call fails. Still missing", refresh(db, embed, "embed-3"), 1)
check("the old vector is still there, so the page can be found", search(db, embed, "when do you open", 1), [HOURS])
check("it's still missing the next night, too", refresh(db, embed, "embed-3"), 1)

db.execute("DELETE FROM passages WHERE id = ?", (REFUNDS,))
check("a page was deleted, so it isn't found", REFUNDS in search(db, embed, "get my money back", 10), False)
check("and it isn't missing, either", refresh(db, embed, "embed-4"), 1)
