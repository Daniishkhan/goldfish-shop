# Exercise 2.2: Probabilities over one
#
# This `softmax` divides each exponentiated score by `max(exps)` instead of `sum(exps)`,
# so the probabilities add up to more than `1.0`. Fix the bug so every probability list
# sums to `1.0`.

import math


def softmax(scores: list[float]) -> list[float]:
    top = max(scores)
    exps = [math.exp(s - top) for s in scores]
    denom = max(exps)
    return [e / denom for e in exps]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


probs = softmax([4.2, 2.8, -1.1])
print("probs:", [round(p, 4) for p in probs])
check("sums to 1", round(sum(probs), 6), 1.0)
check("top token weight", round(probs[0], 3), 0.799)
check("lowest token weight", round(probs[2], 4), 0.004)
