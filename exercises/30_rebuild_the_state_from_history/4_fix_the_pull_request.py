# Exercise 30.4: Fix the pull request (about 30 minutes)
#
# This is the complaints job from "Read this code". It works on a quiet day, and the
# checks below are a bad month.
#
# The engine is the one from this chapter. It calls an activity with a key first, which
# stays the same on every try, and if the activity raises an error it tries again later.
# The names in `activities` are the ones that you can `yield`.
#
# These are ready to use. All of them can fail, before or after they've done their work:
#
# - `billing.bills(job)` returns a list of amounts.
# - `model.choose(complaint, limit)` returns an amount. It may return another one next
#   time, and it may ignore the limit.
# - `phone.text(job, words, key)`, `bank.pay(job, amount, key)`, `books.add(job, amount,
#   key)` and `post.send(job, amount, key)`. Each ignores a key that it has seen before.
#
# When you're done, each customer gets one text, one payment, one entry in the books and
# one letter, and the last three have the same amount. The model is asked once for each
# job, unless that call itself fails. If the amount is below 1 or above the limit, return
# `"to a person"`, with nothing paid, booked or posted.

import uuid

texted = set()


def settle(job, complaint):
    if job not in texted:
        texted.add(job)
        phone.text(job, "We're looking into it.")
    bills = yield "look_up", job
    limit = min(50, sum(bills))
    amount = yield "refund", job, complaint, limit
    if amount == "failed":
        return "to a person"
    yield "write", job, amount
    return "settled"


def look_up(key, job):
    return billing.bills(job)


def refund(key, job, complaint, limit):
    """Choose, pay and book. It's one piece of work."""
    try:
        amount = model.choose(complaint, limit)
        bank.pay(job, amount, str(uuid.uuid4()))
        books.add(job, amount, key)
        return amount
    except Exception:
        return "failed"


def write(key, job, amount):
    post.send(job, amount, key)


activities = {"look_up": look_up, "refund": refund,
              "write": write}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import json
import sqlite3
from itertools import count

MEMORY = {name: copy.copy(value) for name, value in globals().items() if isinstance(value, (set, dict, list)) and name != "activities" and not name.startswith("__")}

# ---- The engine ----


def run(db, job, workflow, activities, *about):
    """Replays the job from its history, and goes on from there."""
    steps, result = workflow(job, *about), None
    for at in count(1):
        try:
            name, *args = steps.send(result)
        except StopIteration as end:
            return end.value
        row = db.execute("SELECT result FROM history WHERE job = ? AND at = ?", (job, at)).fetchone()
        if row is None:
            row = (json.dumps(activities[name](f"{job}-{at}", *args)),)
            db.execute("INSERT INTO history VALUES (?, ?, ?, ?)", (job, at, name, row[0]))
        result = json.loads(row[0])


# ---- A bad month ----
class Died(BaseException):
    """The server is gone."""


class Trouble:
    """The nth call to the outside world goes wrong, just before or just after it does its work."""

    def __init__(self):
        self.n, self.at, self.when, self.kind, self.down, self.times = 0, 0, "", None, "", 0

    def around(self, name, work):
        self.n += 1
        now = self.n == self.at
        if now and self.when == "before":
            raise self.kind("before " + name)
        if name == self.down and self.times:
            self.times -= 1
            raise ConnectionError(name + " is down")
        result = work()
        if now and self.when == "after":
            raise self.kind("after " + name)
        return result


class Service:
    """The phone, the bank, the books or the post. It ignores a key that it has seen before."""

    def __init__(self, name):
        self.name, self.keys, self.got = name, set(), []

    def take(self, job, what, key=None):
        def work():
            if key is None or key not in self.keys:
                self.keys.add(key)
                self.got.append((job, what))
        trouble.around(self.name, work)

    text = pay = add = send = take


class Billing:
    def bills(self, job):
        return trouble.around("the bills", lambda: [30, 32] if job != "small" else [12])


class Model:
    def __init__(self, amounts):
        self.amounts, self.answers = list(amounts), 0

    def choose(self, complaint, limit):
        def work():
            self.answers += 1
            return self.amounts[(self.answers - 1) % len(self.amounts)]
        return trouble.around("the model", work)


def month(*amounts):
    global trouble, phone, bank, books, post, billing, model, db
    trouble, billing, model = Trouble(), Billing(), Model(amounts or (40, 25, 33))
    phone, bank, books, post = (Service(name) for name in ("the phone", "the bank", "the books", "the post"))
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE history (job, at, name, result, PRIMARY KEY (job, at))")
    new_server()


def new_server():
    for name, value in MEMORY.items():
        globals()[name] = copy.copy(value)


def work(job="7203", tries=60):
    for _ in range(tries):
        try:
            return run(db, job, settle, activities, "My line was dead for a week.")
        except ConnectionError:
            continue
        except Died:
            new_server()
    return "never finished"


def result():
    return {"texts": len(phone.got), "bank": bank.got, "books": books.got, "letters": post.got}


GOOD = {"texts": 1, "bank": [("7203", 40)], "books": [("7203", 40)], "letters": [("7203", 40)]}

month()
check("a quiet day: the job is", work(), "settled")
check("and the world looks like this", result(), GOOD)
calls = trouble.n

month()
trouble.down, trouble.times = "the books", 30
check("the books are down for an hour: the job is", work(), "settled")
check("the bank, the books and the letter", result(), GOOD)
check("choices that we paid for", model.answers, 1)

for down in ("the phone", "the bills", "the bank", "the post"):
    month()
    trouble.down, trouble.times = down, 5
    check(f"{down} fails five times: the job is", work(), "settled")
    check("and the world looks like this", result(), GOOD)

for job, amounts, wanted in (("7203", (400, 40), "to a person"), ("7203", (51, 40), "to a person"), ("small", (13, 10), "to a person"), ("7203", (0, 40), "to a person"), ("7203", (-5, 40), "to a person"), ("small", (12, 5), "settled"), ("7203", (50, 5), "settled"), ("7203", (1, 5), "settled")):
    month(*amounts)
    limit = 12 if job == "small" else 50
    check(f"the limit is ${limit}, and the model says ${amounts[0]}: the job goes", work(job), wanted)
    check("the bank has paid, and the model was asked once", ([amount for _, amount in bank.got], len(books.got), len(post.got), model.answers), ([amounts[0]], 1, 1, 1) if wanted == "settled" else ([], 0, 0, 1))

month()
work("7203")
work("7204")
check("two jobs: the bank has", bank.got, [("7203", 40), ("7204", 25)])
check("the letters say", post.got, [("7203", 40), ("7204", 25)])
check("and the phone has sent", len(phone.got), 2)

bad = []
for kind in (ConnectionError, Died):
    for when in ("before", "after"):
        for at in range(1, calls + 1):
            month()
            trouble.at, trouble.when, trouble.kind = at, when, kind
            ended, world = work(), result()
            amounts = [amount for name in ("bank", "books", "letters") for _, amount in world[name]]
            if ended != "settled" or world["texts"] != 1 or len(amounts) != 3 or len(set(amounts)) != 1:
                bad.append(f"{'an error' if kind is ConnectionError else 'a crash'} {when} call {at}: {ended}, {world}")
check(f"every call goes wrong in turn, {4 * calls} ways in all. The first that ends badly", bad[:1], [])
