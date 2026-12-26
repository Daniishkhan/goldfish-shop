# Exercise 1.1: Nine jobs in ten
#
# Juno would like nine jobs in ten to finish, and nobody's checking the work yet. How
# often does Biscuit have to be right at each step? Find the smallest number that does it,
# to three decimal places.

RIGHT = 0.990  # <- change this number
STEPS = 30

finish = RIGHT**STEPS
print(f"right {RIGHT:.1%}: {finish:.1%} of jobs finish")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("nine jobs in ten finish", finish >= 0.9, True)
less = (RIGHT - 0.001) ** STEPS
check("a thousandth less wouldn't do", less < 0.9, True)
