# Exercise 32.2: The key that changed (about 10 minutes)
#
# This function tries a payment five times, with a key, and customers are still paid
# twice. Change the key so that it stands for the thing that you mean to pay.
#
# A claim looks like this: `{"email_id": 9001, "parcel": "PX-7731", "decision": 1,
# "account": "ACC-52", "amount": 240}`. A customer may write several emails about one
# parcel. `decision` is 1 for the first decision about a parcel. If a person corrects it
# later, that's decision 2, and the difference is a new payment.
#
# The worker can die at any moment, and another one starts again with the same claim and
# an empty memory.


class Unknown(Exception):
    """We asked five times, and we don't know if it was paid."""


def pay_claim(api, claim):
    key = f"lost-parcel:{claim['parcel']}:{claim['decision']}"
    account, amount = claim["account"], claim["amount"]
    for attempt in range(5):
        try:
            return api.pay(key, account, amount)
        except TimeoutError:
            continue
    raise Unknown(claim["parcel"])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Died(BaseException):
    """The worker's process is gone."""


class API:
    """It pays once for each key. `faults` says what goes wrong with each request."""

    def __init__(self, *faults):
        self.faults, self.seen, self.sent, self.keys = list(faults), {}, [], []

    def pay(self, key, account, amount):
        self.keys.append(key)
        fault = self.faults.pop(0) if self.faults else None
        if fault == "lost on the way":
            raise TimeoutError
        if key not in self.seen:
            self.sent.append((account, amount))
            self.seen[key] = f"payment {len(self.sent)}"
        if fault == "answer lost":
            raise TimeoutError
        if fault == "worker dies":
            raise Died
        return self.seen[key]


def hash(_, count=iter(range(10**6))):
    """In every new process, Python's own hash() gives the same words another number. So this one does too."""
    return next(count)


def new_worker():
    """What the last one had in memory is gone."""
    for name, thing in list(globals().items()):
        if isinstance(thing, (dict, set, list)) and not name.startswith("__") and name != "tried":
            thing.clear()


def claim(email_id=9001, parcel="PX-7731", decision=1, account="ACC-52", amount=240):
    return {"email_id": email_id, "parcel": parcel, "decision": decision, "account": account, "amount": amount}


def payments(api, *claims):
    for one in claims:
        try:
            pay_claim(api, one)
        except (Died, Unknown):
            new_worker()
            pay_claim(api, dict(one))
        new_worker()
    return len(api.sent)


api = API("lost on the way")
check("the request got lost: payments", payments(api, claim()), 1)
api = API("answer lost", "answer lost")
check("the answer got lost, twice: payments", payments(api, claim()), 1)
check("and every try had the same key", len(set(api.keys)), 1)
check("the worker died after paying: payments", payments(API("worker dies"), claim()), 1)
check("five answers lost, and the claim comes back later: payments", payments(API(*["answer lost"] * 5), claim()), 1)
check("two emails about one parcel: payments", payments(API(), claim(9001), claim(9002)), 1)
check("two parcels of one customer, worth the same: payments", payments(API(), claim(), claim(9001, "PX-7732")), 2)
check("a second decision, for the same amount: payments", payments(API(), claim(), claim(9001, decision=2)), 2)
check("PX-1 with decision 11, and PX-11 with decision 1: payments", payments(API(), claim(parcel="PX-1", decision=11), claim(parcel="PX-11", decision=1)), 2)
tried = API(*["lost on the way"] * 9)
try:
    pay_claim(tried, claim())
except Unknown:
    pass
check("it still gives up after five tries", len(tried.keys), 5)
