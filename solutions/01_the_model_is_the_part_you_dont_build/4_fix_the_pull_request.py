# Exercise 1.4: Fix the pull request (about 30 minutes)
#
# This is the worker from "Read this code". It's fine on a quiet day, and the checks below
# are a bad week.
#
# `job` is a dict with `order`, `complaint`, `state`, `outcome`, `steps` (0 for a new job)
# and `seen` (the complaint, and then each request and its result). When `work` is called,
# `state` is already `running`. `save(job)` writes the record to the database. After a
# crash or an answer from the manager, `work` is called again with the record as it was
# last saved.
#
# The shop can do this:
#
# - `shop.price(order)` is what the order cost, and `shop.paid(order)` is a list of the
#   refunds that it has had.
# - `shop.refund(order, amount)` pays, and gives back a result for the model.
# - `shop.approved(order, amount)` is the manager's answer about exactly that amount:
#   `True`, `False`, or `None` if there isn't one yet. The first time you ask, it sends
#   them the question.
# - `shop.look_up(wants)` does every other tool.
#
# What it should do:
#
# - Save the record after every step, and carry on from what's in it.
# - Refund only if the order hasn't had a refund yet, and the amount is above 0 and at
#   most the price. Otherwise pay nothing, and give the model a result (any text) that
#   says why.
# - An amount above $50 also needs the manager, but only if it passed those checks. No
#   answer yet: set `state` to `waiting`, save, and return. If the answer is no, pay
#   nothing and tell the model.
# - After 30 steps, stop: `state` is `done` and `outcome` is `"gave up"`. A step is one
#   request and its result, and the 30 include those from before a crash.
# - When the model says that it's finished, `outcome` is `"refunded"` if the shop's
#   books have a refund for the order, and `"no refund"` if they don't.


def work(job, model, shop, save):
    order, seen = job["order"], job["seen"]
    job["outcome"] = "gave up"  # unless it finishes first
    while job["steps"] < 30:
        wants = model.ask(seen)
        if "say" in wants:
            paid = shop.paid(order)
            job["outcome"] = "refunded" if paid else "no refund"
            break
        if wants["tool"] != "refund":
            result = shop.look_up(wants)
        else:
            amount = wants["amount"]
            if shop.paid(order):
                result = "refused: it's been refunded already"
            elif not 0 < amount <= shop.price(order):
                result = f"refused: it cost {shop.price(order)}"
            elif amount <= 50 or shop.approved(order, amount):
                result = shop.refund(order, amount)
            elif shop.approved(order, amount) is None:
                job["state"], job["outcome"] = "waiting", None
                save(job)
                return
            else:
                result = "refused: the manager said no"
        seen += [wants, result]
        job["steps"] += 1
        save(job)
    job["state"] = "done"
    save(job)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy


class Died(BaseException):
    """The worker's process is gone."""


def sleep(seconds):
    raise Died  # there's always a deploy before the manager is back


class Model:
    """It keeps nothing between calls: what it asks for depends only on what it's shown."""

    def __init__(self, *script, dies_at=()):
        self.script, self.dies_at, self.calls, self.shown = script, list(dies_at), 0, []

    def ask(self, seen):
        self.calls += 1
        if self.calls > 200:
            raise Died
        if self.calls in self.dies_at:
            raise Died
        self.shown.append(copy.deepcopy(seen))
        return dict(self.script[min(len(seen) // 2, len(self.script) - 1)])


class Shop:
    def __init__(self, answer=None, dies_after_paying=False):
        self.payments, self.answer, self.asked, self.dies = [(1111, 20)], answer, [], dies_after_paying

    def price(self, order):
        return {7203: 80, 7204: 35, 1111: 20}[order]

    def paid(self, order):
        return [amount for o, amount in self.payments if o == order]

    def refund(self, order, amount):
        self.payments.append((order, amount))
        if self.dies:
            self.dies = False
            raise Died
        return f"paid ${amount}"

    def approved(self, order, amount):
        self.asked.append((order, amount))
        return self.answer.get(amount) if isinstance(self.answer, dict) else self.answer

    def look_up(self, wants):
        return f"{wants['tool']}: ok"


FIND, LETTER = {"tool": "find_order"}, {"tool": "write_letter"}


def refund(amount):
    return {"tool": "refund", "amount": amount}


def say(text):
    return {"say": text}


class Desk:
    """The database, and the runtime that calls `work` again after a crash."""

    def __init__(self, order, model, shop):
        self.model, self.shop, self.saves = model, shop, 0
        self.row = {"order": order, "complaint": "It arrived broken.", "state": "running", "outcome": None, "steps": 0, "seen": ["It arrived broken."]}

    def save(self, job):
        self.row, self.saves = copy.deepcopy(job), self.saves + 1

    def run(self, times=10):
        for _ in range(times):
            if self.row["state"] != "running":
                break
            try:
                work(copy.deepcopy(self.row), self.model, self.shop, self.save)
            except Died:
                pass
        return self.row["state"], self.row["outcome"]


desk = Desk(7204, Model(FIND, refund(35), LETTER, say("Your refund is on its way.")), Shop())
check("a quiet day", desk.run(), ("done", "refunded"))
check("and it paid", desk.shop.paid(7204), [35])

desk = Desk(7204, Model(FIND, refund(35), LETTER, say("Your refund is on its way."), dies_at=[3]), Shop())
check("a deploy just after it paid: the job is", desk.run(), ("done", "refunded"))
check("and it paid once", desk.shop.paid(7204), [35])
check("nothing was asked twice, but for the call that was cut off", desk.model.calls, 5)
check("the record has every step", desk.row["steps"], 3)
check("and what the model was shown last", len(desk.model.shown[-1]), 7)

desk = Desk(7204, Model(FIND, refund(35), LETTER, say("Your refund is on its way.")), Shop(dies_after_paying=True))
check("a worker that dies after paying and before saving", desk.run(), ("done", "refunded"))
check("it still paid once", desk.shop.paid(7204), [35])

desk = Desk(7203, Model(FIND, refund(800), refund(80), say("Your refund is on its way.")), Shop(answer=True))
check("$800 for an $80 lamp: the shop paid", (desk.run(), desk.shop.paid(7203))[1], [80])
check("the manager was never asked about $800", (7203, 800) in desk.shop.asked, False)
check("the model was told something about it", isinstance(desk.row["seen"][4], str) and desk.row["seen"][4] != "", True)

for amount in (0, -5, 36):
    desk = Desk(7204, Model(refund(amount), say("Your refund is on its way.")), Shop())
    check(f"it asks for ${amount}, and the order was $35", (desk.run(), desk.shop.paid(7204)), (("done", "no refund"), []))

desk = Desk(7204, Model(refund(20), refund(15), say("Your refund is on its way.")), Shop())
check("it wants to pay a second time", (desk.run(), desk.shop.paid(7204)), (("done", "refunded"), [20]))

desk = Desk(7203, Model(refund(50), say("Done.")), Shop())
check("$50 doesn't need the manager", (desk.run(), desk.shop.paid(7203)), (("done", "refunded"), [50]))

desk = Desk(7203, Model(FIND, refund(80), LETTER, say("Your refund is on its way.")), Shop())
check("$80 does, and they're away: the job is", desk.run(times=1), ("waiting", None))
check("it has let the worker go, and nothing is paid", desk.shop.paid(7203), [])
check("the manager was asked about", set(desk.shop.asked), {(7203, 80)})
desk.shop.answer, desk.row["state"] = {80: True}, "running"  # it's Thursday, and a worker has claimed the job
check("on Thursday they say yes", (desk.run(times=1), desk.shop.paid(7203)), (("done", "refunded"), [80]))
check("and it didn't look up the order again", desk.row["seen"].count(FIND), 1)
check("three steps in all", desk.row["steps"], 3)

desk = Desk(7203, Model(refund(80), LETTER, say("I'm sorry, we can't refund this.")), Shop(answer=False))
check("the manager says no", desk.run(), ("done", "no refund"))
check("nothing is paid", desk.shop.paid(7203), [])
check("and the model was told", isinstance(desk.row["seen"][2], str) and desk.row["seen"][2] != "", True)

desk = Desk(7204, Model(FIND, say("I've sent your refund.")), Shop())
check("it says that it paid, and it didn't", desk.run(), ("done", "no refund"))
desk = Desk(7204, Model(refund(35), say("The money is on its way.")), Shop())
check("it paid, and didn't use the word", desk.run(), ("done", "refunded"))

desk = Desk(7204, Model(FIND), Shop())
check("a model that asks the same thing for ever", desk.run(), ("done", "gave up"))
check("it got this many steps", (desk.row["steps"], desk.model.calls), (30, 30))

desk = Desk(7204, Model(FIND, dies_at=[11, 22]), Shop())
check("the same, with two crashes on the way", desk.run(), ("done", "gave up"))
check("and it still got only", (desk.row["steps"], len(desk.model.shown)), (30, 30))
