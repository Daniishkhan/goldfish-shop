# Exercise 2.1: Three readings that can't disagree (about 5 minutes)
#
# Two kinds of file, and the model's scores for the first piece of the amount. In the
# `torn` file it can't decide between two amounts. In the `clear` one there's only one
# amount to find. Each file is read three times, and a person looks at it when the
# readings differ.
#
# Set `TEMPERATURE` so that the three readings differ on at least two torn files in three,
# and on no more than one clear file in a hundred. (Keep it above 0, because the sum
# divides by it.)

import math

TEMPERATURE = 0.05  # <- change this number

files = {
    "torn": {"4": 9.0, "41": 8.6},
    "clear": {"4": 9.0, "41": 2.0},
}


def differ(scores: dict, temperature: float) -> float:
    """How often three readings aren't all the same."""
    gap = (scores["4"] - scores["41"]) / temperature
    top = 1 / (1 + math.exp(-gap))
    return 1 - top**3 - (1 - top)**3


for name, scores in files.items():
    print(f"{name}: {differ(scores, TEMPERATURE):.1%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("the temperature is above 0", TEMPERATURE > 0, True)
torn, clear = (differ(files[name], TEMPERATURE) for name in ("torn", "clear"))
check(f"torn files: the readings differ on {torn:.0%}, and at least two in three is wanted", torn >= 2 / 3, True)
check(f"clear files: they differ on {clear:.1%}, and one in a hundred is the most", clear <= 0.01, True)
