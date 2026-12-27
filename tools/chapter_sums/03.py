"""The sums in chapter 3. tools/sums.py runs this, with its own helpers and imports already there."""

passages, words, price = 400_000, 500, 0.02  # tokens in each passage, and dollars for a million tokens (an example price)
all_of_them = passages * words * price / 1e6
edited = passages // 100
near_zero = math.erf(0.1 * math.sqrt(1024) / math.sqrt(2))
SUMS[3] = f"Embedding {passages:,} passages of {words} tokens again, at {price * 100:.0f} cents a million tokens, costs ${all_of_them:.0f}. Skip it, and a question from the new model meets {passages - edited:,} vectors from the old one. To each other they're random directions in 1,024 dimensions, and {pct(near_zero, 1)} of those score within 0.1 of zero."


def by_luck(fixed: int, broke: int) -> float:
    """If the two models were equally good, how often would a split at least this uneven turn up?"""
    n, most = fixed + broke, max(fixed, broke)
    return min(1, 2 * sum(math.comb(n, k) for k in range(most, n + 1)) / 2**n)


ALSO[3] = [
    f"{edited:,} passages were edited",
    f"${all_of_them:.0f} a night, or about ${all_of_them * 365:,.0f} a year",
    f"about {edited * words * price / 1e6 * 100:.0f} cents a night",
    f"{passages * words / 1e6:.0f} million tokens",
    f"{passages * words / 1e6 / 60:.1f} hours",  # at a million tokens a minute
    f"{passages * 1024 * 4 / 1e9:.1f} GB",
    f"{passages * 1024 / 1e6:.0f} million multiplications",
    f"{40 * 600:,} tokens, which is {40 * 600 * 2 / 1e6 * 100:.1f} cents a question",
    f"{40 * 600 * 2 * 0.1 / 1e6 * 100:.1f} cents when it's read from the cache",
    f"{20_000 * 4 // 100} a day. At a minute each, that's {20_000 * 0.04 / 60:.0f} hours",
    f"9 and breaks 6, two equally good models would give you a split like that {pct(by_luck(9, 6))} of the time",
    f"12 and breaks 2, it's {pct(by_luck(12, 2), 1)}",
    f"{passages * 0.1 / 3600:.0f} hours",  # one call after another, a tenth of a second each
    f"{100 * 22 * 25 / 1000:.0f}% of one core",  # 25 searches a second
]
