# Exercise 41.3: What a full system says (about 20 minutes)
#
# Write `answer`. It decides whether to take a job, and says how long it will be.
#
# - `waiting` is a dict with how many tokens each customer has in the line: `{"A":
#   40_000_000}`. Don't change it.
# - The customers take turns by tokens. So by the time that this customer's last job is
#   out, every other customer has had as many tokens as this one, or all that they had
#   waiting if that's less.
# - `rate` is how many tokens go out in a second, and `promise` is the longest that
#   we'll let a job wait, in seconds.
#
# Return `("yes", seconds)` if the job will be out of the line within the promise,
# counting the job itself. Otherwise return `("no", seconds)`, with how far over the
# promise it would have been. The customer may try again after that long.


def answer(customer, tokens, waiting, rate, promise):
    mine = waiting.get(customer, 0) + tokens
    line = {**waiting, customer: mine}
    wait = sum(min(n, mine) for n in line.values()) / rate
    if wait > promise:
        return "no", wait - promise
    return "yes", wait


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def ask(customer, tokens, waiting, rate=1_000, promise=600):
    before = dict(waiting)
    word, seconds = answer(customer, tokens, waiting, rate, promise)
    check("(the dict is as it was)", waiting, before)
    return word, round(seconds, 1)


check("an empty line: one job of 2,000", ask("B", 2_000, {}), ("yes", 2.0))
check("behind a customer with 500,000 waiting", ask("B", 2_000, {"A": 500_000}), ("yes", 4.0))
check("behind three, and one of them has only 500", ask("B", 2_000, {"A": 500_000, "C": 90_000, "D": 500}), ("yes", 6.5))
check("B's own earlier jobs count", ask("B", 2_000, {"A": 500_000, "B": 10_000}), ("yes", 24.0))
check("one more for A, and C has only 30,000", ask("A", 40_000, {"A": 500_000, "C": 30_000}), ("yes", 570.0))
check("exactly the promise is still a yes", ask("A", 100_000, {"A": 500_000}), ("yes", 600.0))
check("over the promise", ask("A", 145_000, {"A": 500_000}), ("no", 45.0))
check("and while A hears no, B hears yes", ask("B", 1_000, {"A": 600_000}), ("yes", 2.0))
check("another promise, and another rate", ask("A", 9_000, {"A": 1_000, "B": 4_000}, rate=100, promise=60), ("no", 80.0))
