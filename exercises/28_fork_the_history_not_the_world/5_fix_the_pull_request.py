# Exercise 28.5: Fix the pull request (about 30 minutes)
#
# This is the function behind the "Try a fix" button, from "Read this code". Fix its five
# faults.
#
# It now takes `tries` as well, and returns two counts: how many tries came out right with
# the change, and how many without it. For example: `{"changed": 8, "unchanged": 4}`. Each
# try is a fork:
#
# - It starts from the checkpoint after `step` in the run's own history.
# - It gets a thread of its own. Its first row is the old state with the change in it,
#   at the same `step`, and its parent is the old checkpoint. That goes for a try without
#   a change too.
# - Every step after that is saved in the fork's thread, with the row before it as its
#   parent.
# - Its tools only pretend. (To keep this short, `Pretend` looks up today's stock. A
#   real one would also give July's answers, like the gate in 28.4.)
#
# The helpers are ready, below the line. Read what they say about themselves first:
# `load`, `save`, `line`, `new_thread` and `Pretend`. `do_step(n, state, tools, key)` runs
# one step and returns the new state.

import json
import uuid


def try_fix(db, tools, thread, step, change, ok):
    # go back to the checkpoint after that step
    row = db.execute(
        """SELECT id, state FROM checkpoints
           WHERE thread = ? AND step = ?
           ORDER BY id DESC LIMIT 1""",
        (thread, step)).fetchone()
    state = json.loads(row[1])
    state.update(change)
    for n in range(step + 1, LAST + 1):
        # a new key, or it's refused as a duplicate
        key = f"{thread}-{n}-{uuid.uuid4()}"
        state = do_step(n, state, tools, key)
        db.execute(
            """INSERT INTO checkpoints (thread, step, state)
               VALUES (?, ?, ?)""",
            (thread, n, json.dumps(state)))
    return "fixed" if ok(state) else "not fixed"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import inspect
import json
import sqlite3

LAST = 10  # this agent has ten steps

# ---- The helpers ----


def load(db, id):
    """The state of one checkpoint, as a fresh copy."""
    return json.loads(db.execute("SELECT state FROM checkpoints WHERE id = ?", (id,)).fetchone()[0])


def save(db, thread, parent, step, state):
    """Adds a checkpoint, and returns its id."""
    return db.execute(
        "INSERT INTO checkpoints (thread, parent, step, state) VALUES (?, ?, ?, ?) RETURNING id",
        (thread, parent, step, json.dumps(state))).fetchone()[0]


def line(db, thread):
    """The run's own history, as a list of (step, id), oldest first.

    It starts at the thread's newest checkpoint and follows the parents, into another thread if the run is a fork.
    """
    return db.execute(
        """WITH RECURSIVE line AS (
             SELECT * FROM (SELECT id, parent, step FROM checkpoints WHERE thread = ? ORDER BY id DESC LIMIT 1)
             UNION ALL
             SELECT c.id, c.parent, c.step FROM checkpoints c JOIN line ON c.id = line.parent)
           SELECT step, id FROM line ORDER BY id""", (thread,)).fetchall()


def new_thread(db, thread):
    """A name that no thread has yet, like "july-try-3"."""
    names = {name for (name,) in db.execute("SELECT DISTINCT thread FROM checkpoints")}
    n = 1
    while f"{thread}-try-{n}" in names:
        n += 1
    return f"{thread}-try-{n}"


class Pretend:
    """The same tools for a fork. It looks things up for real, and sends nothing."""

    def __init__(self, tools):
        self.tools, self.wanted = tools, []

    def stock(self, part):
        return self.tools.stock(part)

    def order(self, count, key):
        self.wanted.append(count)
        return "pretend"


# ---- The agent, and the systems around it ----
class Tools:
    def __init__(self):
        self.orders, self.looks = [], 0

    def stock(self, part):
        self.looks += 1
        return 0

    def order(self, count, key):
        self.orders.append(count)
        return "accepted"


rolls = {"v1": [], "v2": []}  # how the dice fall for each prompt: True keeps the unit


def do_step(n, state, tools, key):
    if n == 4:
        dice = rolls[state["prompt"]]
        keeps = dice.pop(0) if dice else False
        return state | {"note": "480 pumps a year" if keeps else "480 pumps"}
    if n == 6:
        return state | {"stock": tools.stock("pumps")}
    if n == 7:
        return state | {"pumps": (40 if "a year" in state["note"] else 480) - state["stock"]}
    if n == 8:
        return state | {"answer": tools.order(state["pumps"], key)}
    return state


def ok(state):
    return state["pumps"] == 40


def everything(db, where="1"):
    return db.execute(f"SELECT id, parent, thread, step, state FROM checkpoints WHERE {where} ORDER BY id").fetchall()


def july():
    """A run that went wrong, a job that goes on in the same database, and the tools."""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE checkpoints (id INTEGER PRIMARY KEY, parent INTEGER, thread TEXT, step INTEGER, state TEXT)")
    save(db, "june", None, 0, {"prompt": "v1", "note": "", "pumps": 0})
    rolls["v1"][:], rolls["v2"][:] = [], []
    state, parent, tools = {"prompt": "v1", "note": "", "pumps": 0}, None, Tools()
    for n in range(LAST + 1):
        state = do_step(n, state, tools, f"july-{n}")
        parent = save(db, "july", parent, n, state)
    return db, tools


check("try_fix can be told how many tries", "tries" in inspect.signature(try_fix).parameters, True)

db, tools = july()
before = everything(db)
rolls["v2"][:] = [True, True, False, True]
rolls["v1"][:] = [False, True, False, False]
got = try_fix(db, tools, "july", 3, {"prompt": "v2"}, ok, tries=4)
check("four tries with the change, and four without", got, {"changed": 3, "unchanged": 1})
check("orders that reached the supplier, July's own included", tools.orders, [480])
check("each try looked at the real stock, and so did July", tools.looks, 9)
check("the old checkpoints are as they were", everything(db)[: len(before)], before)
check("nothing new is in July's thread", len(everything(db, "thread = 'july'")), LAST + 1)

new = everything(db)[len(before):]
threads = list(dict.fromkeys(row[2] for row in new))
check("eight tries, eight new threads", len(threads), 8)
after_3 = dict(line(db, "july"))[3]
firsts = [next(row for row in new if row[2] == name) for name in threads]
check("each one's parent is July's checkpoint after step 3", {row[1] for row in firsts}, {after_3})
check("and its first row is at step", {row[3] for row in firsts}, {3})
prompts = [json.loads(row[4])["prompt"] for row in firsts]
check("the first rows show which tries had the change", sorted(prompts), ["v1"] * 4 + ["v2"] * 4)
check("the old wrong note isn't in them yet", {json.loads(row[4])["note"] for row in firsts}, {""})
full = [[step for step, _ in line(db, name)] for name in threads]
check("each history can be followed back to the start", full, [[0, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10]] * 8)
ends = [json.loads(everything(db, f"thread = '{name}'")[-1][4])["pumps"] for name in threads]
check("and the last rows hold what each try decided", sorted(ends), [40] * 4 + [480] * 4)

# The button again, for the same step
try_fix(db, tools, "july", 3, {"prompt": "v2"}, ok, tries=1)
again = everything(db, "step = 3")[-2:]
check("a second press starts from July again, and not from a try", [row[1] for row in again], [after_3, after_3])

rolls["v2"][:] = [False, True]  # and once more, from one step earlier
got = try_fix(db, tools, "july", 2, {"prompt": "v2"}, ok, tries=2)
check("a fix from step 2", got, {"changed": 1, "unchanged": 0})
check("still nothing sent", tools.orders, [480])

fork = threads[prompts.index("v2")]  # and now a fork of a fork
rolls["v1"][:], rolls["v2"][:] = [True] * 4, [False] * 4
got = try_fix(db, tools, fork, 2, {"prompt": "v1"}, ok, tries=2)
check("a fork of a fork, from a step that it shares with July", got, {"changed": 2, "unchanged": 2})
rolls["v2"][:] = [False, False]
got = try_fix(db, tools, fork, 5, {"note": "480 pumps a year"}, ok, tries=1)
check("the same, from a step of its own", got["changed"], 1)

db, tools = july()  # the default number of tries
rolls["v2"][:] = [True] * 20
got = try_fix(db, tools, "july", 3, {"prompt": "v2"}, ok)
check("without a number, it's eight of each", got, {"changed": 8, "unchanged": 0})
