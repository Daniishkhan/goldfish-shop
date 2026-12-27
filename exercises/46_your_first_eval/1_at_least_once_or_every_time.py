# Exercise 46.1: At least once, or every time
#
# An agent passes each trial 80% of the time. Raise `TRIES` on the marked line until
# `pass@k` reaches at least 99% while `pass^k` drops below 60%.

TRIES = 1  # <- change this number
P = 0.80

pass_at_k = 1 - (1 - P) ** TRIES
pass_pow_k = P ** TRIES
print(f"pass@{TRIES} = {pass_at_k:.1%}, pass^{TRIES} = {pass_pow_k:.1%}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("integer tries >= 1", isinstance(TRIES, int) and TRIES >= 1, True)
check("pass@k is at least 99%", round(pass_at_k, 2) >= 0.99, True)
check("pass^k is below 60%", pass_pow_k < 0.60, True)
check("smallest TRIES that does both", TRIES, 3)
