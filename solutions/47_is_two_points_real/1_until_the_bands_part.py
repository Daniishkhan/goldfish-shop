# Exercise 47.1: Until the bands part
#
# Prompt A passes 80% and Prompt B passes 84%. At `N_TASKS = 100`, their 95% confidence
# intervals overlap heavily. Raise `N_TASKS` on the marked line until the upper bound of A
# is strictly below the lower bound of B (`hi_a < lo_b`).

import math

N_TASKS = 1500  # <- change this number


def band(p, n):
    margin = 1.96 * math.sqrt(p * (1 - p) / n)
    return p - margin, p + margin


lo_a, hi_a = band(0.80, N_TASKS)
lo_b, hi_b = band(0.84, N_TASKS)
print(f"A: [{lo_a:.1%}, {hi_a:.1%}]  B: [{lo_b:.1%}, {hi_b:.1%}]")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("positive integer", isinstance(N_TASKS, int) and N_TASKS > 0, True)
check("bands do not overlap (hi_a < lo_b)", hi_a < lo_b, True)
check("reasonable sample size (<= 2000)", N_TASKS <= 2000, True)
