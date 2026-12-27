# Exercise 4.1: Point "it" at the server
#
# Right now `"it"` attends mostly to `"The"` because its query vector points along the
# first axis (`[2.0, 0.0]`). Change `IT_QUERY_SECOND` so `"it"` places more than half of
# its attention weight on `"server"`.

import math

IT_QUERY_SECOND = 0.0  # <- change this number
TOKENS = ["The", "server", "crashed", "it"]
KEYS = [[2.0, 0.0], [0.0, 2.0], [0.5, 0.2], [0.2, 0.4]]


def weights_for_it(q):
    scale = math.sqrt(len(q))
    scores = [sum(a * b for a, b in zip(q, k)) / scale for k in KEYS]
    top = max(scores)
    exps = [math.exp(s - top) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


w = weights_for_it([0.2, IT_QUERY_SECOND])
print({tok: round(val, 3) for tok, val in zip(TOKENS, w)})
check("server has the highest weight", max(range(len(w)), key=lambda i: w[i]), 1)
check("server gets more than half of attention", w[1] > 0.5, True)
