# Exercise 25.1: Slow half the time
#
# Each parallel branch is slow 5% of the time (`0.05`). Right now `BRANCHES` is `5`, so
# the super-step is slow 23% of the time. Raise `BRANCHES` to the smallest whole number
# where the super-step is slow at least 50% of the time.

BRANCHES = 14  # <- change this number

SLOW = 0.05
step_slow = 1 - (1 - SLOW) ** BRANCHES
print(f"{BRANCHES} branches -> slow {step_slow:.1%} of the time")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer at least 1", isinstance(BRANCHES, int) and BRANCHES >= 1, True)
check("slow at least half the time", step_slow >= 0.5, True)
one_fewer = 1 - (1 - SLOW) ** (BRANCHES - 1)
check("one fewer branch is under 50%", one_fewer < 0.5, True)
