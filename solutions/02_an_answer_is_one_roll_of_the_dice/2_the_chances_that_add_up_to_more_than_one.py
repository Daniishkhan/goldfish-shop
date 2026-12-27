# Exercise 2.2: The chances that add up to more than one (about 10 minutes)
#
# This softmax passes its test at temperature 1. At any other temperature its chances
# don't add up to 1, at temperature 0 it crashes, and so it does with large scores.
#
# Fix all three:
#
# - The chances add up to 1 at every temperature.
# - At temperature 0 the token with the highest score gets a chance of 1, and the others
#   get 0. If two are level, the one that comes first in `scores` wins.
# - Scores of 2,000 don't crash it. `math.exp(2000)` is too big for Python, but only the
#   differences between scores matter. So take the highest score away from each of them
#   first.

import math


def chances(scores: dict, temperature: float) -> dict:
    top = max(scores, key=scores.get)
    if temperature == 0:
        return {token: 1.0 if token == top else 0.0
                for token in scores}
    raised = {token: math.exp((s - scores[top]) / temperature)
              for token, s in scores.items()}
    total = sum(raised.values())
    return {token: r / total for token, r in raised.items()}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def run(scores, temperature):
    try:
        got = chances(scores, temperature)
        return {token: round(chance, 3) for token, chance in got.items()}
    except (OverflowError, ZeroDivisionError) as error:
        return type(error).__name__


amounts = {"41": 8.6, "4": 9.0, " the": 3.5}
check("at temperature 1", run(amounts, 1), {"41": 0.4, "4": 0.597, " the": 0.002})
check("at temperature 0.5, they add up to", round(sum(run(amounts, 0.5).values()), 2), 1.0)
check("and they are", run(amounts, 0.5), {"41": 0.31, "4": 0.69, " the": 0.0})
check("at temperature 2", run(amounts, 2), {"41": 0.435, "4": 0.531, " the": 0.034})
check("at temperature 0", run(amounts, 0), {"41": 0.0, "4": 1.0, " the": 0.0})
check("at temperature 0, with two level at the top", run({"no": 1.0, "Queens": 5.0, "New": 5.0}, 0), {"no": 0.0, "Queens": 1.0, "New": 0.0})
check("large scores", run({"4": 2000.0, "41": 1999.0}, 1), {"4": 0.731, "41": 0.269})
check("large scores that are all below zero", run({"4": -2000.0, "41": -1999.0}, 1), {"4": 0.269, "41": 0.731})
check("a temperature close to 0", run(amounts, 0.001), {"41": 0.0, "4": 1.0, " the": 0.0})
check("your scores are still what they were", amounts, {"41": 8.6, "4": 9.0, " the": 3.5})
