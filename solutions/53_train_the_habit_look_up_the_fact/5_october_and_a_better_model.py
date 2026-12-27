# Exercise 53.5: October, and a better model (about 25 minutes)
#
# There's a new base model, and you have several candidates. Write `choose(candidates)`,
# which returns the name of the one to use. Each candidate looks like this:
#
# `{"name": "old + adapter", "trained": True, "follows": 1.0, "right": [True, False, …],
# "dollars": 2880}`
#
# `follows` is the share of made-up prices in the prompt that its answers followed.
# `right` says for each test whether the answer was good, and all candidates had the same
# tests in the same order. `dollars` is what it costs a month.
#
# 1. Leave out whichever has a `follows` below 1. If none is left, return `None`. 2. The
# best is the one with the most right answers. If there are several, it's the first of
# them in the list. 3. Compare each of the others with the best, test by test. Count
# `lost`, the tests that only the best got right, and `won`, the tests that only the other
# got right. The other is clearly worse if `lost - won` is more than `2 * sqrt(lost +
# won)`. Leave those out. 4. What's left is as good as the best, as far as you can tell.
# Take one that isn't `trained` if there is one, because then you have nothing to look
# after. If there are several, take the cheapest.

import math


def choose(candidates: list[dict]) -> str | None:
    reads = [c for c in candidates if c["follows"] >= 1]
    if not reads:
        return None
    best = max(reads, key=lambda c: sum(c["right"]))

    def clearly_worse(other):
        pairs = list(zip(best["right"], other["right"]))
        lost = sum(b and not o for b, o in pairs)
        won = sum(o and not b for b, o in pairs)
        return lost - won > 2 * math.sqrt(lost + won)

    close = [c for c in reads if not clearly_worse(c)]

    def order(c):
        return c["trained"], c["dollars"]

    return min(close, key=order)["name"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def one(name, wrong, trained=False, follows=1.0, dollars=600):
    """`wrong` has the numbers of the tests that it got wrong, out of 100."""
    return {"name": name, "trained": trained, "follows": follows, "right": [n not in set(wrong) for n in range(100)], "dollars": dollars}


old_prompt = one("old + prompt", range(12), dollars=630)
old_adapter = one("old + adapter", range(3), trained=True, dollars=2880)
new_prompt = one("new + prompt", range(10, 14), dollars=400)
new_adapter = one("new + adapter", range(20, 22), trained=True, dollars=2500)
october = [old_prompt, old_adapter, new_prompt, new_adapter]
check("the supplier in October", choose(october), "new + prompt")
check("in another order", choose(october[::-1]), "new + prompt")
check("before there was a new model", choose(october[:2]), "old + adapter")
check("two that are trained, and about as good", choose([old_adapter, new_adapter]), "new + adapter")
check("one that goes by memory now and then is out, however good it is", choose([old_prompt, one("memory", [], trained=True, follows=0.99)]), "old + prompt")
check("and it isn't what the others are compared with", choose([one("memory", [], follows=0.5, dollars=1), old_prompt, one("fair", range(8, 14), trained=True)]), "old + prompt")
check("they all go by memory", choose([one("a", [], follows=0.9), one("b", [1], follows=0.0)]), None)
check("cheap, and clearly worse", choose([one("cheap", range(30), dollars=5), old_adapter]), "old + adapter")
check("two without training, about as good: the cheaper one", choose([one("dear", [1], dollars=900), one("cheap", [2, 3], dollars=300), old_adapter]), "cheap")
check("5 lost and none won is clearly worse", choose([one("a", range(5), dollars=1), one("b", [], trained=True)]), "b")
check("4 lost and none won isn't", choose([one("a", range(4), dollars=1), one("b", [], trained=True)]), "a")
check("16 lost and 6 won is", choose([one("a", range(16), dollars=1), one("b", range(20, 26), trained=True)]), "b")
check("20 lost and 12 won isn't", choose([one("a", range(20), dollars=1), one("b", range(30, 42), trained=True)]), "a")
