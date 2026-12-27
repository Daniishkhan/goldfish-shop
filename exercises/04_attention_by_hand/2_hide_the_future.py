# Exercise 4.2: Hide the future
#
# Without a causal mask, token `0` (`"The"`) looks straight at token `1` (`"server"`) and
# token `2` (`"crashed"`). Fill in the condition so future positions (`j > i`) receive
# `float("-inf")` before softmax.

import math


def causal_scores(queries: list[list[float]], keys: list[list[float]]) -> list[list[float]]:
    scale = math.sqrt(len(queries[0]))
    rows = []
    for i, q in enumerate(queries):
        row = []
        for j, k in enumerate(keys):
            if False:  # <- replace False with the causal mask condition
                row.append(float("-inf"))
            else:
                row.append(sum(a * b for a, b in zip(q, k)) / scale)
        rows.append(row)
    return rows


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


qs = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
ks = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
out = causal_scores(qs, ks)
check("row 0 masks cols 1 and 2", out[0][1:], [float("-inf"), float("-inf")])
check("row 1 sees cols 0 and 1", out[1][:2] != [float("-inf"), float("-inf")], True)
check("row 1 masks col 2", out[1][2], float("-inf"))
check("last row has no masked entries", float("-inf") in out[2], False)
