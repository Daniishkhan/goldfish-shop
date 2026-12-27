# Exercise 3.2: The page that wins every search (about 10 minutes)
#
# To save space, this search keeps only the first three numbers of each vector. The team
# divides every vector by its length, because it has heard that long vectors win. And yet
# "Terms and conditions" comes first for "get my money back".
#
# Find out why, and fix `shorten`. It still has to return `KEEP` numbers, and it mustn't
# change the list that it's given.

import math

KEEP = 3  # of 6 numbers


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def unit(vector):
    """The same direction, with a length of 1."""
    length = math.sqrt(dot(vector, vector))
    return [x / length for x in vector]


def shorten(vector):
    return unit(vector)[:KEEP]


pages = {
    "Refund policy": [4, 1, 0, 6, 2, 3],
    "Lost or stolen card": [1, 4, 1, 1, 5, 2],
    "Terms and conditions": [5, 6, 5, 0, 1, 0],
}
question = [5, 1, 0, 1, 0, 2]


def search(question):
    q = shorten(question)
    scores = {title: dot(q, shorten(numbers))
              for title, numbers in pages.items()}
    return sorted(scores, key=scores.get, reverse=True)


print(search(question))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the first page for 'get my money back'", search(question)[0], "Refund policy")
check("it keeps three numbers", len(shorten([1, 2, 3, 4, 5, 6])), 3)
check("and they're these", [round(x, 3) for x in shorten([2, 1, 2, 9, 9, 9])], [0.667, 0.333, 0.667])
for vector in ([4, 1, 0, 6, 2, 3], [5, 6, 5, 0, 1, 0], [-1, 2, -3, 40, 0, 1]):
    short = shorten(vector)
    check(f"the length of {vector} after it's cut", round(math.sqrt(dot(short, short)), 6), 1.0)
mine = [4, 1, 0, 6, 2, 3]
shorten(mine)
check("the list that you were given", mine, [4, 1, 0, 6, 2, 3])
check("a page about cards", search([1, 5, 1, 0, 3, 0])[0], "Lost or stolen card")
