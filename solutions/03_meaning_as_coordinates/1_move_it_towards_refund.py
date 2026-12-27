# Exercise 3.1: Move it towards refund
#
# The query currently matches `"Shipping hours"` best because its second coordinate
# (delivery) is higher than its first (money back). Change `MONEY_COORD` to one decimal
# place until `"Refund policy"` is the nearest match with cosine similarity above `0.95`.

import math

MONEY_COORD = 0.9  # <- change this number
PAGES = {
    "Refund policy": [0.90, 0.10, 0.05],
    "Shipping hours": [0.10, 0.90, 0.05],
}


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


query = [MONEY_COORD, 0.15, 0.0]
scores = {name: cosine(query, vec) for name, vec in PAGES.items()}
print({k: round(v, 3) for k, v in scores.items()})
best = max(scores, key=scores.get)
check("nearest page is Refund policy", best, "Refund policy")
check("cosine similarity is above 0.95", scores["Refund policy"] > 0.95, True)
