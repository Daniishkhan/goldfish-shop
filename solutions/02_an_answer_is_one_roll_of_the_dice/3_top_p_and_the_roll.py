# Exercise 2.3: Top-p, and the roll (about 20 minutes)
#
# Write the two functions that come after the softmax. `chances` is a dict of tokens and
# their chances, in no particular order.
#
# - `top_p(chances, p)` keeps the likeliest tokens, one by one, until what it has kept
#   adds up to `p` or more. The token that gets it there is kept too, so there's always at
#   least one. Then it makes the kept chances add up to 1 again, and returns them as a
#   dict, the likeliest first.
# - `pick(chances, roll)` returns one token. `roll` is a number from 0 up to 1, but
#   never 1 itself. Lay the chances end to end, in the order of the dict, and return the
#   token that the roll lands on. With 0.6 and then 0.4, a roll of 0.59 is the first
#   token, and 0.6 is the second.
#
# Adding up fractions can come out a hair below 1, so a roll that lands past the end gets
# the last token.


def top_p(chances: dict, p: float) -> dict:
    kept, total = {}, 0.0
    for token in sorted(chances, key=chances.get, reverse=True):
        kept[token] = chances[token]
        total += chances[token]
        if total >= p:
            break
    return {token: c / total for token, c in kept.items()}


def pick(chances: dict, roll: float) -> str:
    reached = 0.0
    for token, chance in chances.items():
        reached += chance
        if roll < reached:
            return token
    return token


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tidy(chances):
    return [(token, round(chance, 3)) for token, chance in chances.items()]


amounts = {" the": 0.03, "4": 0.55, "?": 0.02, "41": 0.4}
check("p = 0.9: the second token gets it there", tidy(top_p(amounts, 0.9)), [("4", 0.579), ("41", 0.421)])
check("p = 0.96: now it takes a third", tidy(top_p(amounts, 0.96)), [("4", 0.561), ("41", 0.408), (" the", 0.031)])
check("p = 0.5: one is enough", tidy(top_p(amounts, 0.5)), [("4", 1.0)])
check("p = 0.1: there's always one", tidy(top_p(amounts, 0.1)), [("4", 1.0)])
check("exactly p is enough", tidy(top_p({"a": 0.25, "b": 0.5, "c": 0.25}, 0.75)), [("b", 0.667), ("a", 0.333)])
check("p = 1: they're all there, with the likeliest first", [token for token, _ in tidy(top_p(amounts, 1))], ["4", "41", " the", "?"])
check("your chances are still what they were", amounts, {" the": 0.03, "4": 0.55, "?": 0.02, "41": 0.4})

two = {"4": 0.6, "41": 0.4}
check("rolls of 0, 0.59, 0.6 and 0.99", [pick(two, roll) for roll in (0, 0.59, 0.6, 0.99)], ["4", "4", "41", "41"])
check("the order is the dict's own", [pick({"a": 0.1, "b": 0.7, "c": 0.2}, roll) for roll in (0.05, 0.1, 0.5, 0.85)], ["a", "b", "b", "c"])
check("a roll of 0.7 on 0.5, 0.3 and 0.2", pick({"a": 0.5, "b": 0.3, "c": 0.2}, 0.7), "b")
check("a roll past the end", pick({"a": 0.1, "b": 0.2, "c": 0.6999}, 0.99995), "c")

rolls = [(i + 0.5) / 1000 for i in range(1000)]
picked = [pick(top_p(amounts, 0.9), roll) for roll in rolls]
check("in 1,000 rolls, spread evenly", {token: picked.count(token) for token in sorted(set(picked))}, {"4": 579, "41": 421})
