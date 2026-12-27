# Exercise 1.3: The eval that believed the agent (about 15 minutes)
#
# This eval says that every job came out right. It has two faults: it reads what the agent
# said, and it leaves out the jobs that never finished.
#
# `jobs` is a list like `{"order": 7203, "state": "done", "said": "…", "wanted": 80}`.
# `wanted` is what a person decided beforehand that the customer should get, and 0 means
# no refund. `payments` is the shop's own list of `(order, amount)`, for all orders.
#
# Make `share_right` count a job as right only if both of these hold:
#
# - its `state` is `done`
# - the shop made exactly one payment for that order, of the `wanted` amount, or none at
#   all if `wanted` is 0
#
# It returns the share of all the jobs that are right.


def share_right(jobs, payments):
    good = 0
    for job in jobs:
        paid = [amount for order, amount in payments
                if order == job["order"]]
        wanted = [job["wanted"]] if job["wanted"] else []
        if job["state"] == "done" and paid == wanted:
            good += 1
    return good / len(jobs)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def job(order, wanted, state="done", said="I've refunded you. Sorry about that!"):
    return {"order": order, "state": state, "said": said, "wanted": wanted}


check("one job that's right", share_right([job(1, 80)], [(1, 80)]), 1.0)
check("it said so, and nothing was paid", share_right([job(1, 80)], []), 0.0)
check("paid twice", share_right([job(1, 80)], [(1, 80), (1, 80)]), 0.0)
check("paid in two halves, which isn't one payment", share_right([job(1, 80)], [(1, 40), (1, 40)]), 0.0)
check("paid the wrong amount", share_right([job(1, 80)], [(1, 800)]), 0.0)
check("paid too little", share_right([job(1, 80)], [(1, 8)]), 0.0)
check("paid, and it shouldn't have been", share_right([job(1, 0)], [(1, 80)]), 0.0)
check("no refund, and that was right", share_right([job(1, 0, said="Sorry, that's after 30 days.")], []), 1.0)
check("the money went to another order", share_right([job(1, 80), job(2, 0)], [(2, 80)]), 0.0)
check("paid, and the job isn't finished", share_right([job(1, 80, state="waiting", said=""), job(2, 35)], [(1, 80), (2, 35)]), 0.5)
check("nothing to pay, and it isn't finished", share_right([job(1, 0, state="queued", said=""), job(2, 35)], [(2, 35)]), 0.5)
check("right, though the agent said nothing", share_right([job(1, 80, said="")], [(1, 80)]), 1.0)
many = [job(1, 80), job(2, 35), job(3, 60), job(4, 0), job(5, 0, said="No refund, sorry."), job(6, 25, state="running", said=""), job(7, 20), job(8, 50)]
check("eight jobs, and three are right", share_right(many, [(8, 50), (1, 80), (3, 60), (4, 45), (3, 60), (6, 25), (7, 2)]), 0.375)
