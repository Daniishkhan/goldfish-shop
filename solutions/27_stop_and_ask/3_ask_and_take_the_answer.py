# Exercise 27.3: Ask, and take the answer (about 20 minutes)
#
# Write the two functions that everything else in this chapter rests on. The table is
# `questions`, with the columns `id`, `job`, `shown`, `state`, `answer` and `who`. A new
# row's `id` is filled in for you, and its `state` starts as `waiting`.
#
# `ask(db, job, shown)` looks at the newest question of that job:
#
# - If it showed exactly the same thing and it's `answered`, return the answer.
# - If it showed the same thing and it's still `waiting`, raise `Pause(id)` with its
#   `id`.
# - Otherwise there's something new to decide. Set any question of that job that's still
#   `waiting` to `withdrawn`, add a new one, and raise `Pause(id)` with the new `id`.
#
# `shown` is a dict. Save it as `json.dumps(shown, sort_keys=True)`, so that the same
# things always make the same text.
#
# `answer(db, question, value, who)` saves the answer and who gave it, sets the state to
# `answered`, and returns `True`. If the question isn't `waiting` any more, it changes
# nothing and returns `False`. Two people can click in the same moment, so look and change
# in one query.

import json


class Pause(Exception):
    """A question that has no answer yet."""


def ask(db, job, shown):
    text = json.dumps(shown, sort_keys=True)
    row = db.execute("""
        SELECT id, shown, state, answer FROM questions
        WHERE job = ? ORDER BY id DESC LIMIT 1
    """, (job,)).fetchone()
    if row and row[1] == text and row[2] == "answered":
        return row[3]
    if row and row[1] == text and row[2] == "waiting":
        raise Pause(row[0])
    db.execute("""
        UPDATE questions SET state = 'withdrawn'
        WHERE job = ? AND state = 'waiting'
    """, (job,))
    raise Pause(db.execute(
        "INSERT INTO questions (job, shown) VALUES (?, ?)",
        (job, text)).lastrowid)


def answer(db, question, value, who):
    changed = db.execute("""
        UPDATE questions
        SET state = 'answered', answer = ?, who = ?
        WHERE id = ? AND state = 'waiting'
    """, (value, who, question)).rowcount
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


class TwoPeople(sqlite3.Connection):
    """If answer() looks before it changes, another person answers in between."""

    question = None

    def execute(self, sql, values=()):
        cursor = super().execute(sql, values)
        if self.question is None or sql.split()[0].upper() != "SELECT":
            return cursor
        rows, question, self.question = cursor.fetchall(), self.question, None
        self.other = answer(self, question, "no", "ben")
        return type("Rows", (), {"fetchone": lambda _: rows[0] if rows else None, "fetchall": lambda _: rows, "__iter__": lambda _: iter(rows)})()


def table():
    db = sqlite3.connect(":memory:", isolation_level=None, factory=TwoPeople)
    db.execute("CREATE TABLE questions (id INTEGER PRIMARY KEY, job INT, shown TEXT, state TEXT DEFAULT 'waiting', answer TEXT, who TEXT)")
    return db


def asked(db, job, shown):
    try:
        return ask(db, job, shown)
    except Pause as pause:
        return ("question", pause.args[0] if pause.args else None)


def rows(db, columns="id, state"):
    return db.execute(f"SELECT {columns} FROM questions ORDER BY id").fetchall()


db, few, many = table(), {"pumps": 40, "total": 640}, {"pumps": 400, "total": 6400}
check("order 7 needs a yes", asked(db, 7, few), ("question", 1))
check("order 8 needs one too", asked(db, 8, few), ("question", 2))
check("the step runs again, and there's still only one question", (asked(db, 7, few), len(rows(db))), (("question", 1), 2))
check("the same things in another order are the same question", asked(db, 7, {"total": 640, "pumps": 40}), ("question", 1))
check("what was shown", json.loads(rows(db, "shown")[0][0] or "{}"), few)

check("the customer wants 400 now", asked(db, 7, many), ("question", 3))
check("the old question is withdrawn, and order 8's isn't", rows(db), [(1, "withdrawn"), (2, "waiting"), (3, "waiting")])
check("a yes to the old question", answer(db, 1, "yes", "ana"), False)
check("decides nothing", asked(db, 7, many), ("question", 3))
check("a yes to the new one", answer(db, 3, "yes", "ana"), True)
check("is returned", asked(db, 7, many), "yes")
check("and again, if the step runs again", asked(db, 7, many), "yes")
check("a second click", answer(db, 3, "no", "ben"), False)
check("changes nothing", rows(db, "id, state, answer, who")[-1:], [(3, "answered", "yes", "ana")])
check("order 8 is still waiting", asked(db, 8, few), ("question", 2))
check("a question that doesn't exist", answer(db, 99, "yes", "ana"), False)

check("the customer goes back to 40, so it's a new decision", asked(db, 7, few), ("question", 4))
check("the yes to 400 stays in the records", rows(db, "id, state, answer")[2:3], [(3, "answered", "yes")])
check("a no", answer(db, 4, "no", "ben"), True)
check("is returned too", asked(db, 7, few), "no")
check("and to 400 again: the yes from last time doesn't count", asked(db, 7, many), ("question", 5))

db = table()
asked(db, 7, few)
db.question = 1
mine = answer(db, 1, "yes", "ana")
db.question = None
other = getattr(db, "other", None)
if other is None:
    other = answer(db, 1, "no", "ben")
check("two people click at the same moment, and only one of them counts", (mine, other).count(True), 1)
