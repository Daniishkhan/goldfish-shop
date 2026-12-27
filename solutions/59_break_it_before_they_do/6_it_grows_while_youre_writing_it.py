# Exercise 59.6: It grows while you're writing it (about 45 minutes)
#
# Some rounds don't get harder to break. They get bigger: you pass one level, and the next
# one changes the rules. Here a customer buys credits and uses them up. Finish each level
# before you read the next one, and see what it costs you.
#
# Write a class `Credits`. `now` never goes backwards, and amounts are whole numbers.
#
# - *Level 1.* `add(who, amount)` gives credits to a customer. `balance(who, now)` says
#   how many there are. `spend(who, amount, now)` takes some and returns `True`. If there
#   aren't enough, it takes none and returns `False`.
# - *Level 2.* Credits can run out: with `add(who, amount, until=100)` they're gone from
#   second 100 on. Without `until` they last. `spend` uses the ones that run out first.
# - *Level 3.* Requests get sent twice. `spend(who, amount, now, job="j1")` with a `job`
#   that has already been paid for takes nothing, and returns `True`. One that was refused
#   may try again. Each customer has job names of their own.
# - *Level 4.* `refund(who, job)` puts the credits of a job back where they came from,
#   so what would have run out at 100 still does. It returns `True`, or `False` if that
#   job hasn't been paid for, or has been refunded already. After a refund, the same job
#   can be paid for again.

from collections import defaultdict


class Credits:
    def __init__(self):
        self.lots = defaultdict(list)  # who -> [until, left]
        self.paid = {}  # (who, job) -> [(lot, how many)]

    def add(self, who, amount, until=float("inf")):
        self.lots[who].append([until, amount])

    def balance(self, who, now):
        return sum(left for until, left in self.lots[who]
                   if now < until)

    def spend(self, who, amount, now, job=None):
        if job is not None and (who, job) in self.paid:
            return True
        if amount > self.balance(who, now):
            return False
        taken = []
        for lot in sorted(self.lots[who], key=lambda x: x[0]):
            if now < lot[0] and amount:
                some = min(lot[1], amount)
                lot[1] -= some
                amount -= some
                taken.append((lot, some))
        if job is not None:
            self.paid[who, job] = taken
        return True

    def refund(self, who, job):
        if (who, job) not in self.paid:
            return False
        for lot, some in self.paid.pop((who, job)):
            lot[1] += some
        return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


c = Credits()
check("level 1: a customer you don't know has", c.balance("A", 0), 0)
c.add("A", 100)
c.add("A", 50)
check("add", c.balance("A", 0), 150)
check("spend", (c.spend("A", 120, 1), c.balance("A", 1)), (True, 30))
check("too much", (c.spend("A", 31, 2), c.balance("A", 2)), (False, 30))
check("the last of them", (c.spend("A", 30, 3), c.balance("A", 3)), (True, 0))
check("another customer has nothing to do with it", (c.spend("B", 1, 3), c.balance("B", 3)), (False, 0))

c = Credits()
c.add("A", 10)
c.add("A", 10, until=200)
c.add("A", 10, until=100)
check("level 2: all three count", c.balance("A", 99), 30)
check("the first to run out are used first", (c.spend("A", 5, 99), c.balance("A", 99), c.balance("A", 100)), (True, 25, 20))
check("what has run out can't be spent", (c.spend("A", 21, 100), c.balance("A", 100)), (False, 20))
check("over two lots", (c.spend("A", 15, 150), c.balance("A", 150), c.balance("A", 200)), (True, 5, 5))

c = Credits()
c.add("A", 100)
c.add("B", 100)
check("level 3: sent twice", [c.spend("A", 40, 1, job="j1") for _ in range(2)], [True, True])
check("and paid once", c.balance("A", 1), 60)
check("no job name: that's two requests", ([c.spend("A", 10, 1) for _ in range(2)], c.balance("A", 1)), ([True, True], 40))
check("another customer's j1 is another job", (c.spend("B", 40, 1, job="j1"), c.balance("B", 1)), (True, 60))
check("a refused job", c.spend("A", 70, 2, job="j2"), False)
c.add("A", 100)
check("can try again", (c.spend("A", 70, 3, job="j2"), c.balance("A", 3)), (True, 70))
check("paid for, so it's still fine with nothing left", (c.spend("A", 70, 4), c.spend("A", 70, 4, job="j2"), c.balance("A", 4)), (True, True, 0))

c = Credits()
c.add("A", 10, until=100)
c.add("A", 10)
c.spend("A", 15, 1, job="j1")
check("level 4: a refund", (c.refund("A", "j1"), c.balance("A", 1)), (True, 20))
check("what would have run out still does", c.balance("A", 100), 10)
check("only once", (c.refund("A", "j1"), c.balance("A", 1)), (False, 20))
check("a job that you don't know, and another customer's", (c.refund("A", "j9"), c.refund("B", "j1")), (False, False))
check("pay for it again", (c.spend("A", 15, 2, job="j1"), c.balance("A", 2)), (True, 5))
check("a refund that comes too late for some of it", (c.refund("A", "j1"), c.balance("A", 150)), (True, 10))
