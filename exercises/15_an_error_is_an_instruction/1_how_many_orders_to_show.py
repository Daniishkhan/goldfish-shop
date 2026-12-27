# Exercise 15.1: How many orders to show? (about 5 minutes)
#
# `find_orders` gives the model 200 orders at most, at about 90 tokens each. For the
# biggest customer that's 18,000 tokens at every step.
#
# Change `SHOW` so that no answer is longer than 2,500 tokens, and at least 10 of these 12
# customers still see all of their orders.

SHOW = 200  # <- change this number

TOKENS_EACH = 90
orders = [1, 1, 2, 2, 3, 4, 6, 9, 14, 22, 310, 1900]


def tokens(count: int) -> int:
    return min(count, SHOW) * TOKENS_EACH


for count in orders:
    note = "" if count <= SHOW else f"  (cut, {count - SHOW} hidden)"
    print(f"{count:>5} orders: {tokens(count):>6,} tokens{note}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the longest answer is 2,500 tokens at most", max(map(tokens, orders)) <= 2_500, True)
check("customers who see all of their orders", sum(count <= SHOW for count in orders) >= 10, True)
