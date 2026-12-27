# Exercise 47.3: Paired bootstrap
#
# Write `paired_bootstrap(old, new, resamples=1000, seed=42)`. Both `old` and `new` are
# lists of per-task scores of the same length. Compute `diffs = [b - a for a, b in
# zip(old, new)]`, take `resamples` bootstrap means using `rng = random.Random(seed)` and
# `rng.choices(diffs, k=len(diffs))`, sort the means, and return `(round(mean_diff, 4),
# round(ci_low, 4), round(ci_high, 4))` using the 2.5th percentile (`int(0.025 *
# resamples)`) and 97.5th percentile (`int(0.975 * resamples) - 1`).

import random


def paired_bootstrap(
    old: list[float], new: list[float], resamples: int = 1000, seed: int = 42
) -> tuple[float, float, float]:
    diffs = [b - a for a, b in zip(old, new)]
    mean_diff = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    boots = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(resamples))
    lo = boots[int(0.025 * resamples)]
    hi = boots[int(0.975 * resamples) - 1]
    return (round(mean_diff, 4), round(lo, 4), round(hi, 4))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


old = [1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0]
new = [1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1]
mean_diff, lo, hi = paired_bootstrap(old, new, resamples=1000, seed=42)
check("observed mean diff", mean_diff, 0.25)
check("CI lower bound above zero", lo > 0, True)
check("exact bootstrap bounds", (lo, hi), (0.1, 0.45))

tied_a = [1, 0, 1, 0, 1, 0, 1, 0]
tied_b = [0, 1, 0, 1, 0, 1, 0, 1]
m2, lo2, hi2 = paired_bootstrap(tied_a, tied_b, resamples=1000, seed=42)
check("tied net difference is 0", m2, 0.0)
check("tied CI straddles zero", lo2 < 0 < hi2, True)
