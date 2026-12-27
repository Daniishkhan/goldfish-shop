# Exercise 27.2: The yes that went to the wrong question (about 10 minutes)
#
# `run` hands out the answers by their place: the first question that's asked gets the
# first answer. That works as long as the step asks the same questions every time. This
# one doesn't. On Friday there weren't enough pumps, so it asked whether to send the order
# in two parts. By Monday the pumps have arrived, that question isn't asked any more, and
# its "yes" is taken for a yes to something else.
#
# `answers` has pairs of a question and its answer, in the order in which they were given.
# Change `run` so that a question only ever gets its own answer. A question always has the
# same words. Leave `ship_order` as it is, because the next step that's written will do
# the same.


class Pause(Exception):
    """A question that has no answer yet."""


def run(step, order, answers):
    left = list(answers)

    def interrupt(question):
        if left:
            asked, answer = left.pop(0)
            return answer
        raise Pause(question)

    try:
        return step(order, interrupt)
    except Pause as pause:
        return f"waiting: {pause}"


def ship_order(order, interrupt):
    if order["in stock"] < order["pumps"]:
        if interrupt("Send it in two parts?") == "no":
            return "cancelled"
    if interrupt(f"Ship to {order['country']}?") == "no":
        return "cancelled"
    return "shipped"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


friday = {"pumps": 40, "in stock": 10, "country": "Oman"}
monday = {**friday, "in stock": 90}
parts, ship = "Send it in two parts?", "Ship to Oman?"

check("Friday, no answers yet", run(ship_order, friday, []), "waiting: Send it in two parts?")
check("still short on Monday, one yes", run(ship_order, friday, [(parts, "yes")]), "waiting: Ship to Oman?")
check("the pumps have arrived, and there's one yes, to the other question", run(ship_order, monday, [(parts, "yes")]), "waiting: Ship to Oman?")
check("the pumps have arrived, and it was no to two parts", run(ship_order, monday, [(parts, "no")]), "waiting: Ship to Oman?")
check("both answered", run(ship_order, monday, [(parts, "yes"), (ship, "yes")]), "shipped")
check("both answered, and the second is no", run(ship_order, monday, [(parts, "yes"), (ship, "no")]), "cancelled")
check("a yes to shipping to another country", run(ship_order, monday, [("Ship to Chad?", "yes")]), "waiting: Ship to Oman?")


def refund(order, interrupt):
    second = interrupt("Does finance agree?") if order["pumps"] > 20 else "not needed"
    return interrupt("Refund it?"), second


check("another step, answered the other way round", run(refund, friday, [("Refund it?", "yes"), ("Does finance agree?", "no")]), ("yes", "no"))
check("and with only one of them answered", run(refund, friday, [("Refund it?", "yes")]), "waiting: Does finance agree?")
