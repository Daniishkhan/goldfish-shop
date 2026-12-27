# Exercise 3.3: Nearest, from memory (about 20 minutes)
#
# Write the two functions that this chapter stands on.
#
# - `cosine(a, b)` returns the cosine similarity of two lists of numbers. If either of
#   them is all zeros, it has no direction, so return `0.0`.
# - `nearest(question, pages, k, floor)` compares `question` with every page. `pages` is
#   a dict from a title to its numbers. Return a list of `(title, score)`, best first,
#   with at most `k` in it, and only scores that are at least `floor`. Two pages with the
#   same score come in the order of their titles.
#
# Round the scores to 2 places in what you return. Compare and sort with the unrounded
# ones.

import math


def cosine(a, b):
    lengths = math.sqrt(math.sumprod(a, a) * math.sumprod(b, b))
    return math.sumprod(a, b) / lengths if lengths else 0.0


def nearest(question, pages, k, floor):
    scored = [(cosine(question, numbers), title)
              for title, numbers in pages.items()]
    good = [(s, title) for s, title in scored if s >= floor]
    good.sort(key=lambda pair: (-pair[0], pair[1]))
    return [(title, round(s, 2)) for s, title in good[:k]]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the same direction", round(cosine([1, 2, 2], [10, 20, 20]), 6), 1.0)
check("nothing in common", round(cosine([1, 0, 0], [0, 3, 4]), 6), 0.0)
check("opposite directions", round(cosine([1, 2], [-2, -4]), 6), -1.0)
check("somewhere in between", round(cosine([3, 4], [4, 3]), 6), 0.96)
check("all zeros", cosine([0, 0], [1, 2]), 0.0)
check("all zeros, the other way round", cosine([1, 2], [0, 0]), 0.0)

pages = {
    "Terms and conditions": [18, 20, 22, 15],
    "Branch opening hours": [0, 0, 1, 9],
    "Refund policy": [9, 1, 1, 0],
    "An empty page": [0, 0, 0, 0],
    "Lost or stolen card": [2, 3, 9, 1],
}
before = {title: list(numbers) for title, numbers in pages.items()}
money = [8, 0, 1, 1]
check("the best two", nearest(money, pages, 2, 0.0), [("Refund policy", 0.99), ("Terms and conditions", 0.59)])
check("a floor of 0.3", nearest(money, pages, 10, 0.3), [("Refund policy", 0.99), ("Terms and conditions", 0.59), ("Lost or stolen card", 0.33)])
check("a floor that nothing reaches", nearest([0, 1, 0, 0], pages, 3, 0.95), [])
check("more asked for than there are", len(nearest(money, pages, 99, 0.0)), 5)
check("an empty search", nearest(money, {}, 3, 0.0), [])
check("a score that is the floor", nearest([1, 0], {"a": [1, 0], "b": [0, 1]}, 5, 1.0), [("a", 1.0)])
check("a score that only reaches the floor when it's rounded", nearest([1000, 0], {"a": [1000, 100]}, 5, 1.0), [])
check("the same score, so by title", nearest([1, 0], {"zebra": [2, 0], "apple": [5, 0], "mango": [1, 0]}, 2, 0.5), [("apple", 1.0), ("mango", 1.0)])
check("close, and in the right order", [t for t, _ in nearest([1, 0], {"a": [100, 9], "b": [100, 8]}, 2, 0.0)], ["b", "a"])
check("your pages are as they were", (pages, money), (before, [8, 0, 1, 1]))
