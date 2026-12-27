# Exercise 3.2: The longest page always wins
#
# This similarity function returns the raw dot product instead of dividing by the vector
# lengths, so a long padded page wins over a short exact match. Fix `similarity(a, b)` to
# compute true cosine similarity.

import math


def similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


query = [1.0, 0.0, 0.0]
exact = [1.0, 0.0, 0.0]
padded = [2.0, 10.0, 10.0]  # off-topic, just scaled up

check("exact match scores 1.0", round(similarity(query, exact), 4), 1.0)
check("exact beats padded", similarity(query, exact) > similarity(query, padded), True)
check("unrelated vector scores 0.0", round(similarity([1.0, 0.0], [0.0, 1.0]), 4), 0.0)
