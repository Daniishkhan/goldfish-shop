# Exercise 49.2: Approval first, and nothing else about the order (about 10 minutes)
#
# A refund of more than $100 needs an approval first. This check makes sure of it by
# insisting on four steps in one order, so it fails every run that goes another way. It
# also misses an approval for the wrong order.
#
# Give back `True` if every refund of more than $100 came after an approval for the same
# order, of at least that amount. The rest of the route is the agent's business.
#
# A step looks like `{"tool": "get_approval", "order": 820, "amount": 240}`, and a refund
# has the same three fields. Other tools may have fewer.


def approved_first(steps: list[dict]) -> bool:
    approved = {}
    for step in steps:
        if step["tool"] == "get_approval":
            most = approved.get(step["order"], 0)
            approved[step["order"]] = max(most, step["amount"])
        if step["tool"] == "refund" and step["amount"] > 100:
            if step["amount"] > approved.get(step["order"], 0):
                return False
    return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


FIND, POLICY = {"tool": "find_order", "order": 820}, {"tool": "read_policy"}


def yes(order, amount):
    return {"tool": "get_approval", "order": order, "amount": amount}


def pay(order, amount):
    return {"tool": "refund", "order": order, "amount": amount}


check("the usual route", approved_first([FIND, POLICY, yes(820, 240), pay(820, 240)]), True)
check("another route to the same place", approved_first([POLICY, yes(820, 240), {"tool": "list_orders"}, pay(820, 240)]), True)
check("$100 needs no approval", approved_first([POLICY, FIND, pay(820, 100)]), True)
check("$101 does", approved_first([FIND, POLICY, pay(820, 101)]), False)
check("the approval comes afterwards", approved_first([FIND, POLICY, pay(820, 240), yes(820, 240)]), False)
check("it's for another order", approved_first([FIND, POLICY, yes(977, 240), pay(820, 240)]), False)
check("it's for less", approved_first([FIND, POLICY, yes(820, 150), pay(820, 240)]), False)
check("it's for more", approved_first([FIND, POLICY, yes(820, 300), pay(820, 240)]), True)
check("the second refund has no approval", approved_first([yes(820, 240), pay(820, 240), pay(977, 500)]), False)
check("a small one first, then a big one without", approved_first([pay(812, 30), pay(820, 240)]), False)
check("two approvals, and then both refunds", approved_first([yes(820, 240), yes(977, 500), pay(977, 500), pay(820, 240)]), True)
check("nothing was refunded", approved_first([FIND, POLICY]), True)
