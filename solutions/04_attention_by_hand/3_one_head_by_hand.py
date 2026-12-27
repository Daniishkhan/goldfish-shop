# Exercise 4.3: One head by hand
#
# Write `attention_head(queries, keys, values)` using only Python lists and `math`. For
# each position `i`, compute scaled dot products `dot(queries[i], keys[j]) / sqrt(d)` for
# `j <= i` (and `-inf` for `j > i`), apply softmax to get weights, and return the weighted
# sum of `values` for each position.

import math


def attention_head(
    queries: list[list[float]],
    keys: list[list[float]],
    values: list[list[float]],
) -> list[list[float]]:
    d = len(queries[0])
    scale = math.sqrt(d)
    v_dim = len(values[0])
    outputs = []
    for i, q in enumerate(queries):
        scores = [
            sum(a * b for a, b in zip(q, keys[j])) / scale if j <= i else float("-inf")
            for j in range(len(keys))
        ]
        top = max(scores)
        exps = [math.exp(s - top) for s in scores]
        total = sum(exps)
        weights = [e / total for e in exps]
        out = [sum(weights[j] * values[j][col] for j in range(len(values))) for col in range(v_dim)]
        outputs.append(out)
    return outputs


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


qs = [[1.0, 0.0], [0.0, 2.0]]
ks = [[1.0, 0.0], [0.0, 2.0]]
vs = [[10.0, 0.0], [0.0, 20.0]]
res = attention_head(qs, ks, vs)
check("two output vectors", len(res), 2)
check("token 0 only sees value 0", [round(x, 3) for x in res[0]], [10.0, 0.0])
check("token 1 attends mostly to value 1", res[1][1] > 18.0, True)
check("token 1 blends a bit of value 0", round(res[1][0], 3) > 0.0, True)
