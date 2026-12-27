# Exercise 3.3: Nearest neighbours
#
# Write `nearest(query, notes, k)`. Given a query vector, a dict `{title: vector}` of
# notes, and `k`, return the top `k` titles ordered from highest cosine similarity to
# lowest. (Skip zero-length vectors or score them as `0.0`.)

import math


def nearest(query: list[float], notes: dict[str, list[float]], k: int) -> list[str]:
    def cosine(a, b):
        na = math.sqrt(sum(x * x for x in a))
        nb = math.sqrt(sum(y * y for y in b))
        if na == 0 or nb == 0:
            return 0.0
        return sum(x * y for x, y in zip(a, b)) / (na * nb)

    scored = sorted(notes.items(), key=lambda item: (-cosine(query, item[1]), item[0]))
    return [name for name, _ in scored[:k]]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


notes = {
    "Refund policy": [0.9, 0.1, 0.0],
    "Cancel order": [0.7, 0.2, 0.1],
    "Shipping hours": [0.0, 0.9, 0.1],
    "Password reset": [0.0, 0.0, 1.0],
}
check("top 2 for money back", nearest([0.9, 0.1, 0.0], notes, 2), ["Refund policy", "Cancel order"])
check("top 1 for login", nearest([0.1, 0.0, 0.95], notes, 1), ["Password reset"])
check("k larger than notes", nearest([0.0, 1.0, 0.0], notes, 10)[0], "Shipping hours")
