# Exercise 59.1: Spread the retries
#
# `1,000` clients are rate-limited in the same second (`t = 0`), and each retries at a
# random integer second in `range(JITTER_SECONDS)`. Change `JITTER_SECONDS` to the
# smallest multiple of `5` that keeps peak retries in any single second at or below `100`
# (with this deterministic seed).

import random

JITTER_SECONDS = 15  # <- change this number

rng = random.Random(7)
bins = [0] * JITTER_SECONDS
for _ in range(1_000):
    bins[rng.randrange(JITTER_SECONDS)] += 1

peak = max(bins)
print(f"window {JITTER_SECONDS}s -> peak {peak} retries/sec")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 5", JITTER_SECONDS % 5 == 0, True)
check("peak at most 100 retries/sec", peak <= 100, True)
smaller = JITTER_SECONDS - 5
if smaller > 0:
    rng2 = random.Random(7)
    bins2 = [0] * smaller
    for _ in range(1_000):
        bins2[rng2.randrange(smaller)] += 1
    check("5s smaller would exceed 100", max(bins2) > 100, True)
