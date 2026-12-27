# Exercise 31.4: Fix the pull request (about 30 minutes)
#
# This is the workflow from "Read this code". Fix all of it, with the two things that
# could have waited.
#
# The engine replays it from the top at every step, so each of these happens in every
# test: the hour changes, finance changes the fee, the model gives another answer, and
# sets come out in another order. The engine looks at names only, as Temporal does. The
# checks look at the details as well.
#
# What you can use, and what each one gives back:
#
# - `job.uuid4()`, an ID that's the same in each replay, `job.hour()`, the hour from the
#   history, and `job.log(text)`, which keeps quiet in a replay
# - `yield "ask_model", message` gives the reason: `"broken"` or `"changed my mind"`
# - `yield "read_fee", ""` gives the fee today, in percent
# - `yield "bank_report", key` gives the amount that really arrived, as a number. The
#   letter should say that one.
# - `yield "tell", team` tells one team. Each team in the list is told once, in any
#   order that stays the same.
#
# The bank's rule is still about the moment when the money is sent.
#
# `clock`, `settings` and `model` are the machine's clock, the settings that finance can
# change, and the model. A workflow shouldn't touch any of them.


def refund(job, order):
    key = job.uuid4()
    job.log(f"refund started: {order['id']}")
    reason = yield "ask_model", order["message"]
    fee = yield "read_fee", ""
    if reason == "broken":
        fee = 0
    amount = order["price"] * (100 - fee) // 100
    if job.hour() < 12:
        yield "pay_today", (key, amount)
    else:
        yield "pay_tomorrow", (key, amount)
    if reason == "broken":
        for team in sorted(set(order["teams"])):
            yield "tell", team
    paid = yield "bank_report", key
    yield "letter", f"We have paid you ${paid}."


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import contextlib
import io
import random
import uuid
import zlib


class Team(str):
    """Its hash changes from one process to the next, as it does for any string in Python. So sets change their order."""

    process = 0
    __eq__, __lt__ = str.__eq__, str.__lt__

    def __hash__(self):
        return zlib.crc32(f"{Team.process} {str(self)}".encode())


class Machine:
    at = 0

    def hour(self):
        return self.at % 24


class Model:
    def __init__(self, first):
        self.answers, self.calls = [first, "broken" if first != "broken" else "changed my mind"], 0

    def ask(self, message):
        self.calls += 1
        return self.answers[(self.calls - 1) % 2]


class Job:
    def __init__(self, id, start):
        self.at, self.dice, self.replaying, self.lines = start, random.Random(id), True, []

    def hour(self):
        return self.at % 24

    def uuid4(self):
        return str(uuid.UUID(int=self.dice.getrandbits(128), version=4))

    def log(self, text):
        if not self.replaying:
            self.lines.append(text)


class Bank:
    def __init__(self, keeps=0):
        self.paid, self.keeps = {}, keeps

    def pay(self, key, amount):
        self.paid[key] = amount - self.keeps


clock, settings, model = Machine(), {"fee": 10}, Model("broken")


def life(history, id, order, bank, start):
    """One worker's run, from the top to the next step that has no result yet. It does one new step at most."""
    job, result, lines = Job(id, start), None, []
    job.replaying, job.lines = bool(history), order["log"]
    steps = refund(job, order)
    for at in range(40):
        try:
            name, detail = steps.send(result)
        except StopIteration:
            return "finished"
        if at < len(history):
            job.at, was, _, result = history[at]
            job.replaying = at + 1 < len(history)
            if name != was:
                return f"stopped: the history has {was}, and the code asked for {name}"
            continue
        if name == "ask_model":
            result = model.ask(detail)
        elif name == "read_fee":
            result = settings["fee"]
        elif name in ("pay_today", "pay_tomorrow"):
            result = bank.pay(*detail) or "ok"
        elif name == "bank_report":
            result = bank.paid.get(detail)
            if result is None:
                return "waiting for a payment that the bank has never heard of"
        else:
            result = "ok"
        history.append((clock.at, name, detail, result))
        return "one step more"
    return "it never ends"


def details(history, id, order, start):
    """What the engine doesn't look at: does a replay ask for the same steps with the same details?"""
    job, result, different = Job(id, start), None, []
    steps = refund(job, order)
    for at, was, old, answer in history:
        name, detail = steps.send(result)
        job.at, result = at, answer
        if (name, detail) != (was, old):
            different.append(f"{was} {old!r} became {name} {detail!r}")
    return different


def whole_job(reason, price=80, start=9, teams=("warehouse", "quality"), id="refund-812", keeps=0):
    global model
    order = {"id": id[-3:], "message": "It rattles.", "price": price, "teams": [Team(t) for t in teams], "log": []}
    history, bank, out = [], Bank(keeps), io.StringIO()
    model, settings["fee"], how = Model(reason), 10, ""
    with contextlib.redirect_stdout(out):
        for n in range(40):
            clock.at, settings["fee"], Team.process = start + 2 * n, 10 + n, n
            how = life(history, id, order, bank, start)
            if how != "one step more":
                break
        asked = model.calls
        quiet = []
        if how == "finished":
            for n in range(6):
                clock.at, settings["fee"], Team.process = 100 + 7 * n, 50 + n, 50 + n
                quiet += details(history, id, order, start)
    return {"how": how, "steps": [(name, detail) for _, name, detail, _ in history], "history": history, "asked": asked, "quiet": quiet, "log": order["log"], "out": out.getvalue(), "order": order}


def fee_read(got):
    return next((result for _, name, _, result in got["history"] if name == "read_fee"), 0)


def said(got, name):
    return [detail for step, detail in got["steps"] if step == name]


got = whole_job("changed my mind")
check("a customer who changed their mind: the job", got["how"], "finished")
check("the model was asked this many times", got["asked"], 1)
paid = [detail for step, detail in got["steps"] if step.startswith("pay_")]
check("the bank was asked to pay once", len(paid), 1)
check("the price less the fee that was read", paid[0][1], 80 * (100 - fee_read(got)) // 100)
check("a replay asks for the same steps, with the same details", got["quiet"][:1], [])
check("the letter", said(got, "letter"), [f"We have paid you ${paid[0][1]}."])
check("the log has one line for this job", len(got["log"]), 1)
check("and nothing goes straight to the screen", got["out"], "")
check("no teams are told", said(got, "tell"), [])

teams = ("warehouse", "quality", "carrier", "warehouse", "toys", "safety")
got = whole_job("broken", teams=teams)
check("a broken toy, and five teams to tell: the job", got["how"], "finished")
paid = [detail for step, detail in got["steps"] if step.startswith("pay_")]
check("there's no fee", paid[0][1], 80)
check("each team is told once", sorted(map(str, said(got, "tell"))), sorted(set(teams)))
check("a replay asks for the same steps, with the same details", got["quiet"][:1], [])

got = whole_job("broken", keeps=2)
check("the bank kept $2 for itself, so the letter says", said(got, "letter"), ["We have paid you $78."])

for start in (10, 20):
    got = whole_job("changed my mind", start=start)
    hour = start
    for at, name, _, _ in got["history"]:
        if name.startswith("pay_"):
            break
        hour = at % 24
    check(f"started at {start}, and the last result before the payment came at {hour}, so pay_today is", bool(said(got, "pay_today")), hour < 12)

keys = {whole_job("broken", id=f"refund-{n}")["steps"][i][1][0] for n in (812, 813) for i, s in enumerate(whole_job("broken", id=f"refund-{n}")["steps"]) if s[0].startswith("pay_")}
check("two refunds have two different keys", len(keys), 2)
