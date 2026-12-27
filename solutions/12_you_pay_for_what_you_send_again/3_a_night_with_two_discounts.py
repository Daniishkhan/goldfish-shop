# Exercise 12.3: A night with two discounts (about 20 minutes)
#
# Write the two functions behind this chapter's hole.
#
# `cost(tokens, batch)` gives the price of one call in whole microdollars. `tokens` says
# how many there are of each kind, and `PRICES` has the prices for a million. A batch
# costs half. Round once, at the very end, to the nearest whole one (either way will do
# for an exact half).
#
# `claim(steps, gap, kept, batch)` gives the price of a whole claim, one call for each
# step, in microdollars:
#
# - The first step sends 10,000 tokens, and each step after it sends everything again
#   and 1,000 more. Every step writes 300.
# - What the step before sent is read from the cache, if `gap` (the minutes between two
#   steps) is less than `kept`. Everything else is written to it. The first step finds
#   nothing.
# - `kept` is 5 or 60. For 5, writing is the kind `write`, and for 60 it's `write_hour`.

PRICES = {  # microdollars for a million tokens
    "input": 2_000_000,
    "read": 200_000,
    "write": 2_500_000,
    "write_hour": 4_000_000,
    "output": 10_000_000,
}


def cost(tokens: dict, batch: bool = False) -> int:
    total = sum(n * PRICES[kind] for kind, n in tokens.items())
    whole = 2_000_000 if batch else 1_000_000
    return (total + whole // 2) // whole


def claim(steps: int, gap: float, kept: int, batch: bool):
    write = "write_hour" if kept == 60 else "write"
    money = 0
    for step in range(steps):
        sent = 10_000 + 1_000 * step
        read = sent - 1_000 if step > 0 and gap < kept else 0
        new = sent - read
        tokens = {"read": read, write: new, "output": 300}
        money += cost(tokens, batch)
    return money


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("one step without a cache", cost({"input": 10_000, "output": 300}), 23_000)
check("the same in a batch", cost({"input": 10_000, "output": 300}, batch=True), 11_500)
check("all five kinds at once", cost({"input": 7, "read": 5_000, "write": 100, "write_hour": 10, "output": 3}), 1_334)
check("four tokens from the cache are 0.8 of a microdollar", cost({"read": 4}), 1)
check("two are 0.4", cost({"read": 2}), 0)
check("0.8 and 2.5 together: it rounds once, and not for each kind", cost({"read": 4, "write": 1}), 3)
check("seven from the cache by batch are 0.7", cost({"read": 7}, batch=True), 1)
check("a batch of nothing", cost({}, batch=True), 0)
check("it's a whole number", type(cost({"input": 3}, batch=True)), int)

check("one step", claim(1, gap=1, kept=5, batch=False), 28_000)
check("two steps", claim(2, gap=1, kept=5, batch=False), 35_500)
check("two steps, and the second is late", claim(2, gap=6, kept=5, batch=False), 58_500)
check("50 steps, seconds apart", claim(50, gap=0.2, kept=5, batch=False), 630_700)
check("50 steps by batch, ten minutes apart", claim(50, gap=10, kept=5, batch=True), 2_231_250)
check("the same, but kept for an hour", claim(50, gap=10, kept=60, batch=True), 359_600)
check("and the rounds take 70 minutes", claim(50, gap=70, kept=60, batch=True), 3_525_000)
check("exactly five minutes is too late", claim(2, gap=5, kept=5, batch=False), 58_500)
check("kept for an hour, without a batch", claim(3, gap=30, kept=60, batch=False), 61_200)
