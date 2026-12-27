# Exercise 55.1: Passing five rounds
#
# A candidate passes each of five rounds with probability `PER_ROUND`. Change `PER_ROUND`
# to the smallest two-decimal probability (`0.01` steps) that gives at least a `50%`
# chance of passing all five rounds.

PER_ROUND = 0.80  # <- change this number

rounds = 5
overall = PER_ROUND**rounds
print(f"per round {PER_ROUND:.0%} -> overall {overall:.1%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("two decimal places", PER_ROUND == round(PER_ROUND, 2), True)
check("at least 50% overall", overall >= 0.50, True)
lower = round(PER_ROUND - 0.01, 2) ** rounds
check("0.01 lower would be under 50%", lower < 0.50, True)
