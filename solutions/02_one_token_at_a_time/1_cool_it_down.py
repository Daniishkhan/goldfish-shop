# Exercise 2.1: Cool it down
#
# At temperature 1.0, the model switches between `"card"` and `"bank"` across random
# seeds. Lower `TEMPERATURE` (to one decimal place) until all five seeds pick `"card"`.

import math
import random

TEMPERATURE = 0.2  # <- change this number
VOCAB = [("card", 4.2), ("bank", 3.1), ("cash", 1.0)]


def sample(seed):
    scaled = [s / TEMPERATURE for _, s in VOCAB]
    top = max(scaled)
    exps = [math.exp(s - top) for s in scaled]
    probs = [e / sum(exps) for e in exps]
    return random.Random(seed).choices([w for w, _ in VOCAB], weights=probs, k=1)[0]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


picks = [sample(seed) for seed in range(5)]
print("picks:", picks)
check("temperature is positive", TEMPERATURE > 0, True)
check("all five seeds pick card", picks, ["card"] * 5)
check("still allows small non-zero probability (not 0.01)", TEMPERATURE >= 0.1, True)
