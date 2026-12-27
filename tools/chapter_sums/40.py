"""The sums in chapter 40. tools/sums.py runs this, with its own helpers and imports already there."""

files, size, back = 20, 10_000, 500  # credit files, tokens in each, tokens in a report
carried = sum(size * n for n in range(1, files + 1))
split = files * (size + back)
PRICE_IN, PRICE_OUT = 2 / 1e6, 10 / 1e6
shares_40 = {"Alder": (42, 14), "Corvo": (35, 17), "Elstree": (28, 12), "Garrow": (31, 19), "Ironbridge": (26, 15), "Kestrel": (24, 11), "Norland": (24, 16)}
behind_one = sum(loan for loan, _ in shares_40.values())
SUMS[40] = (
    f"One agent reads 20 files of 10,000 tokens and carries each one to the end: {carried / 1e6:.1f} million tokens, or ${carried * PRICE_IN:.2f}. Twenty helpers with a fresh context each: {split:,}, or ${split * PRICE_IN:.2f}. "
    f"But each was told to name only customers above 20%, and {len(shares_40)} borrowers sell {min(s for _, s in shares_40.values())}% to {max(s for _, s in shares_40.values())}% to the same carmaker: ${behind_one} million of $500 million in loans, {pct(behind_one / 500)}, and not a word about it."
)
cached = (files * size * 1.25 + size * sum(range(files)) * 0.1) * PRICE_IN
tree = 1 + 5 + 25 + 125
unread_hours, name_hours = 900 * 0.02 * 0.5, 900 * 6 * 0.1 / 60
ALSO[40] = [
    f"costs ${carried * PRICE_IN:.2f}, so a developer",
    f"drops to {split * PRICE_IN * 100:.0f} cents",
    f"down to {cached * 100:.0f} cents",
    f"{files * size:,} tokens, or {files * size * PRICE_IN * 100:.0f} cents",
    f"another {files * back * PRICE_OUT * 100:.0f} cents, at $10 a million",
    f"{900 * size / 1e6:.0f} million tokens, and most of today's",
    f"900 reports of 2,000 tokens are {900 * 2_000 / 1e6:.1f} million",
    f"{8 * 15} tokens more in a report, and {files * 8 * 15 * PRICE_OUT * 100:.1f} cents for all 20",
    f"{tree} runs, or ${tree * 0.10:.2f}",
    f"three levels of reports keep {pct(0.9**3)}",
    f"only {pct(0.75**20, 1)} of the time",
    f"That's {900 * 6 // 10} names at a minute each",
    f"Reading them costs ${900 * size * PRICE_IN:.0f}, or ${900 * size * PRICE_IN / 2:.0f} by the",
    f"200 pages of text are about {200 * 600:,} tokens",
    f"{900 * 600:,} tokens of output, or about ${900 * 600 * PRICE_OUT:.0f}",
]
assert unread_hours == 9 and name_hours == 9
