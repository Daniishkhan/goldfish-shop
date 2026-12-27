"""The sums in chapter 23. tools/sums.py runs this, with its own helpers and imports already there."""

readers, reviews, twice = 5, 2_000, 1 / 25  # one reader in 25 is run a second time, and that lands before the slowest is done
clean = (1 - twice) ** (readers - 1)  # none of the four others ran twice
early = reviews * (1 - clean)
SUMS[23] = f"Five readers work on each of 2,000 reviews, and a counter says when all five are done. On a bad night one reader in 25 is run twice, and is counted twice. So {pct(1 - clean)} of the summaries, or {early:.0f}, say \"5 of 5\" while the slowest reader is still reading."
job = (40_000 * 2 + 1_000 * 10) / 1e6  # at $2 and $10 a million tokens
ALSO[23] = [
    f"by morning {early:.0f} summaries have gone",
    f"which is {pct(clean)}. So {pct(1 - clean)} of the reviews are wrong, and of 2,000 that's {early:.0f}",
    f"can finish in {math.factorial(readers)} different orders",
    f"owes {41 - 14} million less",
    f"That's {reviews // 20} a night. At three minutes each it's {['no', 'one', 'two', 'three', 'four', 'five'][reviews // 20 * 3 // 60]} hours",
    f"with five readers are {reviews * readers:,} jobs",
    f"that's {job * 100:.0f} cents, so {job * readers * 100:.0f} cents a company and ${job * readers * reviews:,.0f} a night",
    f"50 workers need a bit over {['no', 'one', 'two', 'three'][reviews * readers // 50 // 60]} hours",
]
