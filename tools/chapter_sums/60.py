"""The sums in chapter 60. tools/sums.py runs this, with its own helpers and imports already there."""


def _at_most(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def _best_of(tries: int, n: int, p: float) -> float:
    """What the best of several equally good prompts scores, on average."""
    return sum(1 - _at_most(k, n, p) ** tries for k in range(n))


lucky = 1 - _at_most(37, 40, 0.85) ** 15
SUMS[60] = f"15 prompts are equally good, and each gets 85% of 40 questions right. The best of them scores 38 or more {pct(lucky)} of the time. Run it again and it scores {40 * 0.85:.0f}."
low, high = likely(13, 15)
three_pages = (3 * 600 * 2 + 100 * 10) / 1e6  # at $2 and $10 a million tokens
ALSO[60] = [
    f"{pct(1 - _at_most(37, 40, 0.85))} chance of 38 or better",
    f"look about {100 * (_best_of(15, 25, 0.85) / 25 - 0.85):.0f} points better on those 25 than it is",
    f"anywhere from {pct(low)} to {pct(high)}",
    f"{pct(0.9**8)} chance that none of them does",
    f"If you send 40, it's {pct(0.9**40, 1)}",
    f"about ${three_pages * 16_000:.0f} a day",
    f"it's {15 * 5 * 25 + 15:,}, or about ${(15 * 5 * 25 + 15) * three_pages:.0f}",
    f"{10_000_000 * 600 / 1e9:.0f} billion tokens",
]
