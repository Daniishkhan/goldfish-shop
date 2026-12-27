# Exercise 11.2: The report that's cheaper than the bill (about 10 minutes)
#
# Finance has a bill that's five times what your report says. The report uses this
# function. `calls` has every call that was made for one question, in order: two tries
# that were cut off, say, and then one that worked.
#
# Make `cost` return what the question really cost, in millionths of a dollar. The prices
# are in dollars for a million tokens, so a token at a price of 2 costs 2 millionths.

PRICES = {"small": (0.2, 1), "big": (2, 10)}  # in, out


def cost(calls):
    total = 0
    for call in calls:
        price_in, price_out = PRICES[call["model"]]
        out = call["thinking"] + call["visible"]
        total += call["input"] * price_in + out * price_out
    return total


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def call(model, input, thinking, visible):
    return {"model": model, "input": input, "thinking": thinking, "visible": visible}


easy = [call("small", 6_000, 0, 200)]
hard = [call("big", 6_000, 1_500, 200)]
cut = [call("big", 6_000, 1_600, 0), call("big", 6_100, 1_600, 0), call("small", 5_000, 0, 180)]
check("an easy question on the small model", round(cost(easy)), 1_400)
check("a hard one on the big model", round(cost(hard)), 29_000)
check("two tries that were cut off, and then the small model", round(cost(cut)), 57_380)
check("the small model first, and then the big one", round(cost(easy + hard)), 30_400)
