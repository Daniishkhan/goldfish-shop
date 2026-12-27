# Exercise 54.1: How sure is sure enough? (about 5 minutes)
#
# A small model has sorted 1,000 marked tickets, and said how sure it was of each. They're
# in groups here: how many tickets there were at each level, and how many of those each
# model gets right.
#
# At the moment every ticket stays with the small model. Set `SURE_ENOUGH` so that at
# least 95% of all the tickets come out right, and a million of them cost at most $5,000.

SURE_ENOUGH = 0.9  # <- change this number

# how sure: (tickets, right by the small one, by the big one)
levels = {
    0.99: (500, 494, 478),
    0.95: (180, 172, 171),
    0.90: (120, 108, 113),
    0.80: (80, 60, 74),
    0.60: (70, 38, 62),
    0.40: (50, 15, 43),
}

up = right = 0
for sure, (tickets, small_right, big_right) in levels.items():
    if sure < SURE_ENOUGH:
        up += tickets
        right += big_right
    else:
        right += small_right

bill = 1_000 + 20_000 * up / 1_000
print(f"{up / 1_000:.0%} passed up, {right / 1_000:.1%} right,",
      f"${bill:,.0f} for a million")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("at least 95% come out right", right >= 950, True)
check("a million tickets cost at most $5,000", bill <= 5_000, True)
