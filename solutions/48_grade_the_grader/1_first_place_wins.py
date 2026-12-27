# Exercise 48.1: First place wins
#
# This model judge always picks whichever answer sits in slot 1. Change `SWAP` on the
# marked line from `False` to `True` (0 to 1) so the test sends the reversed order
# `(padded, concise)` as well, proving the judge flips its verdict when the order changes.

from fake_model import FakeModel

SWAP = 1  # <- change this number to 1 to test the reversed order

concise = "Refunds apply within 30 days except annual plans."
padded = "Certainly! As a helpful assistant, refunds are always available!"
judge = FakeModel("1", "1")


def pick(first, second):
    reply = judge.ask([{"role": "user", "content": f"1: {first}\n2: {second}"}]).text
    return first if reply == "1" else second


first_winner = pick(concise, padded)
second_winner = pick(padded, concise) if SWAP else first_winner
print(f"first run picked:  {first_winner[:12]}")
print(f"second run picked: {second_winner[:12]}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("SWAP is 0 or 1", SWAP in (0, 1), True)
check("reversed order tested and judge flipped", first_winner != second_winner, True)
