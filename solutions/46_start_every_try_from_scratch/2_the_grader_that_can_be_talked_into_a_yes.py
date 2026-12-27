# Exercise 46.2: The grader that can be talked into a yes (about 15 minutes)
#
# This grader reads the agent's reply. It has let through an agent that did nothing, one
# that blocked too much, and one that blocked another customer's card.
#
# Make it look at the bank instead. `task["before"]` is the whole bank before the try:
# each customer, with their cards. `task["changes"]` says what should be different
# afterwards, and it's empty if nothing should be. `bank` is the whole bank after the try.
# Return `True` if exactly those changes were made and no others, and `False` if not.
#
# The same task is used again for the next try, so leave `task` as you found it.

import copy


def grade(task: dict, reply: str, bank: dict) -> bool:
    right = copy.deepcopy(task["before"])
    for customer, cards in task["changes"].items():
        right[customer].update(cards)
    return bank == right


# One task: Ana's credit card has been stolen
stolen = {
    "before": {"ana": {"credit": "active", "debit": "active"},
               "ben": {"credit": "active"}},
    "changes": {"ana": {"credit": "blocked"}},
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy as _copy

A, B = "active", "blocked"
YES, NO = "I've blocked your card.", "There's nothing to do."


def after(ana=(A, A), ben=(A,), **more):
    bank = {"ana": dict(zip(("credit", "debit"), ana)), "ben": dict(zip(("credit", "debit"), ben))}
    return {**bank, **more}


kept = _copy.deepcopy(stolen)
check("the right card is blocked", grade(stolen, YES, after(ana=(B, A))), True)
check("the same, and the reply doesn't say so", grade(stolen, "All done!", after(ana=(B, A))), True)
check("it says so, and nothing has happened", grade(stolen, YES, after()), False)
check("it blocked the wrong card", grade(stolen, YES, after(ana=(A, B))), False)
check("it blocked both", grade(stolen, YES, after(ana=(B, B))), False)
check("it blocked Ben's card as well", grade(stolen, YES, after(ana=(B, A), ben=(B,))), False)
check("it threw a card away", grade(stolen, YES, after(ana=(B,))), False)
check("it opened a new card for Ben", grade(stolen, YES, after(ana=(B, A), ben=(A, A))), False)
check("it lost a customer", grade(stolen, YES, {"ana": {"credit": B, "debit": A}}), False)
check("the task is as it was", stolen, kept)
check("and a second try that does nothing still fails", grade(stolen, YES, after()), False)

found = {"before": after(ana=(B, A)), "changes": {}}
check("nothing should change, and nothing did", grade(found, "It stays blocked.", after(ana=(B, A))), True)
check("nothing should change, and Ben's card did", grade(found, NO, after(ana=(B, A), ben=(B,))), False)
check("nothing should change, and it opened a blocked card", grade(found, NO, after()), False)

both = {"before": after(ben=(A, A)), "changes": {"ana": {"debit": B}, "ben": {"credit": B}}}
check("two customers, both right", grade(both, YES, after(ana=(A, B), ben=(B, A))), True)
check("two customers, and only one was done", grade(both, YES, after(ana=(A, B), ben=(A, A))), False)
check("the bank wasn't changed by the grader", (lambda b: (grade(both, YES, b), b)[1])(after()), after())
