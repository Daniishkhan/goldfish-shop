# Exercise 28.1: Where would you go back to? (about 5 minutes)
#
# An agent works out what a company owes a supplier, in 40 steps. It should have paid
# 1,200 yen, and it was about to pay 1,200 dollars. Below is what its state said after
# some of the steps. The new prompt keeps the currency with every amount, but it only
# helps in steps that run again.
#
# Set `FORK_AFTER` so that the amount comes out right, with as few steps as possible.

FORK_AFTER = 17  # <- change this number

history = {
    5: "supplier: Hoshi Tools",
    17: "supplier: Hoshi Tools. invoice: found",
    18: "supplier: Hoshi Tools. invoice: found. amount: 1,200",
    33: "the same, and the budget is checked",
    36: "the same, and it's ready to pay",
}
for step, state in history.items():
    print(f"after step {step}: {state}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


READS_THE_AMOUNT = 18  # the step that writes the amount down
pays = "1,200 yen" if FORK_AFTER < READS_THE_AMOUNT else "1,200 dollars"
print(f"\nThe fork runs {40 - FORK_AFTER} steps again, and it wants to pay {pays}.")
check("what it wants to pay", pays, "1,200 yen")
check("steps that run again", 40 - FORK_AFTER, 23)
