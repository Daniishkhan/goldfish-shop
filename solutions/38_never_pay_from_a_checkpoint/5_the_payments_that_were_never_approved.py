# Exercise 38.5: The payments that were never approved (about 40 minutes)
#
# The auditor asks: "Was every payment approved?" One record can't answer that. The
# history says what was approved, and the bank says what was paid.
#
# `histories` has the events of each claim, in order: `{118: [("approve", 1850, "yes"),
# ("pay", 1850, "sent")]}`. Each event is a name, what the activity was given, and what
# came back. There may be other events in there too. `payments` is the bank's own list:
# `[(118, 1850), …]`.
#
# Write `audit(histories, payments)`. For each claim that has something wrong, give the
# first of these reasons that fits:
#
# 1. `"never approved"`: money went out, and the last `approve` event isn't a `"yes"`, or
# there isn't one, or the claim has no history at all. 2. `"paid twice"`: the bank has
# more than one payment for it. 3. `"another amount"`: the bank paid something other than
# what the last `approve` was about. 4. `"not paid"`: the last `approve` is a `"yes"`, and
# the bank has nothing.
#
# A claim that's still running, or was refused and not paid, is fine. Go by the bank's
# list for what was paid, and not by the `pay` events. Return a dictionary:
#
# - `"payments"`: how many payments there are
# - `"approved"`: how many of them belong to a claim with nothing wrong
# - `"too_much"`: the dollars that went out and weren't approved. For a claim that was
#   never approved that's all of it. For the others, it's what was paid in total, less
#   what was approved, and never below 0
# - `"wrong"`: a list of `(claim, reason)`, in the order of the claims' numbers


def audit(histories, payments):
    paid = {}
    for claim, amount in payments:
        paid.setdefault(claim, []).append(amount)
    fine, too_much, wrong = 0, 0, []
    for claim in sorted(histories.keys() | paid.keys()):
        asked = [event for event in histories.get(claim, [])
                 if event[0] == "approve"]
        _, amount, said = asked[-1] if asked else (0, 0, "no")
        sent = paid.get(claim, [])
        if said != "yes":
            amount, why = 0, "never approved" if sent else ""
        elif len(sent) > 1:
            why = "paid twice"
        elif not sent:
            why = "not paid"
        else:
            why = "" if sent[0] == amount else "another amount"
        too_much += max(0, sum(sent) - amount)
        if why:
            wrong.append((claim, why))
        else:
            fine += len(sent)
    return {"payments": len(payments), "approved": fine,
            "too_much": too_much, "wrong": wrong}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def yes(amount):
    return ("approve", amount, "yes")


def no(amount):
    return ("approve", amount, "no")


def sent(amount):
    return ("pay", amount, "sent")


def result(histories, payments, *keys):
    got = audit(histories, payments)
    return tuple(got.get(key) for key in keys)


everything = ("payments", "approved", "too_much", "wrong")
check("nothing at all", audit({}, []), {"payments": 0, "approved": 0, "too_much": 0, "wrong": []})
check("two good ones", result({118: [yes(1850), sent(1850)], 119: [yes(74), sent(74)]}, [(119, 74), (118, 1850)], *everything), (2, 2, 0, []))
check("the claim from the opening story", result({118: [yes(1850), sent(118)]}, [(118, 8140)], *everything), (1, 0, 6290, [(118, "another amount")]))
check("less than was approved is wrong too, and it isn't too much", result({118: [yes(1850)]}, [(118, 185)], *everything), (1, 0, 0, [(118, "another amount")]))
check("no history at all", result({}, [(7, 300)], *everything), (1, 0, 300, [(7, "never approved")]))
check("a history without an approval", result({7: [("work_out", 7, 300), sent(300)]}, [(7, 300)], *everything), (1, 0, 300, [(7, "never approved")]))
check("the manager said no, and it was paid", result({7: [no(300)]}, [(7, 300)], *everything), (1, 0, 300, [(7, "never approved")]))
check("never approved, and paid twice", result({7: [no(300)]}, [(7, 300), (7, 300)], *everything), (2, 0, 600, [(7, "never approved")]))
check("paid twice", result({7: [yes(300)]}, [(7, 300), (8, 50), (7, 300)], *everything), (3, 0, 350, [(7, "paid twice"), (8, "never approved")]))
check("paid twice, and in two amounts", result({7: [yes(300)]}, [(7, 300), (7, 90)], *everything), (2, 0, 90, [(7, "paid twice")]))
check("in two halves that add up", result({7: [yes(300)]}, [(7, 150), (7, 150)], *everything), (2, 0, 0, [(7, "paid twice")]))
check("the history says sent, and the bank has nothing", result({7: [yes(300), sent(300)]}, [], *everything), (0, 0, 0, [(7, "not paid")]))
check("still running, or refused: nothing's wrong", result({7: [("work_out", 7, 300)], 8: [no(20)], 9: []}, [], *everything), (0, 0, 0, []))
check("no at first, then yes to another amount", result({7: [no(900), ("work_out", 7, 300), yes(300), sent(300)]}, [(7, 300)], *everything), (1, 1, 0, []))
check("yes at first, and then no", result({7: [yes(900), no(900)]}, [(7, 900)], *everything), (1, 0, 900, [(7, "never approved")]))
check("approved twice: the last one counts", result({7: [yes(900), yes(300)]}, [(7, 900)], *everything), (1, 0, 600, [(7, "another amount")]))
check("in the order of the claims' numbers", result({30: [yes(5)], 4: [yes(5)], 200: [yes(5)]}, [(9, 1)], "wrong"), ([(4, "not paid"), (9, "never approved"), (30, "not paid"), (200, "not paid")],))

month = {claim: [yes(100), sent(100)] for claim in range(1, 11_001)}
bank = [(claim, 100 if claim % 100 else 150) for claim in month]
check("a month of 11,000 payments", result(month, bank, "payments", "approved", "too_much"), (11_000, 10_890, 5_500))
