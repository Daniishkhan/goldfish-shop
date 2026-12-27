"""The sums in chapter 12. tools/sums.py runs this, with its own helpers and imports already there.

An agent works through one claim in 50 steps. It starts with 10,000 tokens, and each step adds 1,000, of which the
model writes 300. Prices are examples: $2 and $10 a million, 0.1 of the input price to read from the cache, 1.25 to
write to it for five minutes, 2 to write to it for an hour, and half of everything in a batch.
"""


def claim_12(steps=50, grows=1_000, writes=300, cache=False, keep=5, gap=0, half=False, late=(), window=None):
    """Dollars for one claim. `late` are steps that come after the cache is gone; `window` keeps only that many steps."""
    dollars = 0.0
    for step in range(steps):
        sent = 10_000 + grows * step
        found = 0 if step == 0 or gap >= keep or step in late else sent - grows
        if window and step > window:
            sent, found = 10_000 + grows * window, 10_000
        dollars += writes * 10
        dollars += found * 0.2 + (sent - found) * (4 if keep == 60 else 2.5) if cache else sent * 2
    return dollars / 1e6 / (2 if half else 1)


plain, cached = claim_12(), claim_12(cache=True)
gone = claim_12(cache=True, gap=10, half=True)
hour = claim_12(cache=True, gap=10, keep=60, half=True)
slow = claim_12(cache=True, late=range(4, 50, 6))
short = claim_12(grows=850, writes=150)
all_in = sum(10_000 + 1_000 * step for step in range(50))
SUMS[12] = f"An agent works through a claim in 50 steps. It starts with 10,000 tokens, and each step adds 1,000, of which it writes 300 itself. Sent again in full each time, that's ${plain:.2f}. With a cache that's kept for five minutes, it's ${cached:.2f}. Send the same steps by batch, at half price but ten minutes apart, and it's ${gone:.2f}."
new = 10_000 + 49 * 1_000  # tokens that are sent for the first time
ALSO[12] = [
    f"{pct(all_in * 2 / 1e6 / plain)} of the bill is input",
    f"{all_in:,} tokens",
    f"The bill falls by {pct(1 - short / plain)}",
    f"${plain - short:.2f} a claim",
    f"only ${50 * 150 * 10 / 1e6:.3f} of it is output",
    f"{pct(1 - cached / plain)} less",
    f"${all_in * 2 / 1e6 + (all_in - new) * 0.2 / 1e6 + new * 2.5 / 1e6 + 0.15:.2f} a claim",  # cached tokens counted twice
    f"${1000 * (gone - cached):,.0f} more every night",
    f"{gone / cached:.1f} times",
    f"${1000 * hour:.0f} a night",
    f"about ${rounded((cached - hour) * 1000 * 365)} a year",
    f"{pct(0.25 / 1.15)} of them",
    f"{pct(1 / 1.9)} of them",
    f"${plain * 1000 * 365 / 1e6:.1f} million a year",
    f"${20_000 * (3_000 * 2 + 100 * 10) / 1e6:.0f} a night",
    f"from {pct((all_in - new) / all_in)} to {pct((all_in - new - sum(9_000 + 1_000 * s for s in range(4, 50, 6))) / all_in)}",
    f"${slow:.2f} a claim",
    f"${claim_12(cache=True, window=20):.2f} a claim",
    f"saves ${rounded(cached * 0.8 * 1000 * 365, 3)} a year",
    f"about ${1000 * (gone - cached):,.0f} a night at worst".replace("1,601", "1,600"),
    f"{30 * 10 / 60:.0f} hours a day",
    f"${claim_12(steps=400, cache=True):.0f} and not ${cached:.2f}",
    f"saves {100 * (cached - hour):.0f} cents a claim",
    f"it's ${sum((9_000 + 1_000 * s if 0 < s <= 20 else 0) * 0.2 + (30_000 if s > 20 else 1_000 if s else 10_000) * 2.5 + 3_000 for s in range(50)) / 1e6:.2f}",
    f"eight times that is {8 * 34_000 * 2.3 / 1e4:.0f} cents",
    f"${120_000 * 6 * 2 / 1e6:.2f}",
    f"${120_000 * 6 * 2.5 / 1e6:.2f}",
    f"${120_000 * (4 + 5 * 0.2) / 1e6:.2f}",
]
