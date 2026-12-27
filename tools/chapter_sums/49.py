"""The sums in chapter 49. tools/sums.py runs this, with its own helpers and imports already there."""

SUMS[49] = f"The page is found 80% of the time and used correctly 95% of the time: {pct(0.80 * 0.95)}. Buy a model that never misreads a page, and you get 80%. That's the ceiling. Get the search to 95% and keep the model that you have, and you get {pct(0.95 * 0.95)}."

request = (30_000 * 2 + 1_000 * 10) / 1e6  # at $2 and $10 a million tokens
before, after = (88, 80), (76, 98)  # of 100 who are owed a refund, and 100 who aren't
shop = [0.9 * owed / 100 + 0.1 * not_owed / 100 for owed, not_owed in (before, after)]
half = [(owed + not_owed) / 200 for owed, not_owed in (before, after)]
margin_owed = 1.96 * math.sqrt(0.88 * 0.12 / 100 + 0.76 * 0.24 / 100)
margin_all = 1.96 * math.sqrt(sum(p * (1 - p) / 200 for p in half))
assert round(1_000 * 3 / 60 / 8) == 6 and round(200 * 0.31) == 200 - 138 and 9 < 100 * margin_owed < 11
assert 1.96 * math.sqrt(0.16 / 200) > 0.01 and 12 + 18 == 30 and 78 + 2 == 80 and 78 + 20 == 98  # with the page, without it
assert per_arm(0.88, 0.72) < 100 < per_arm(0.88, 0.73) and per_arm(0.80, 0.62) < 100 < per_arm(0.80, 0.63)  # 16 to 18 points
assert 150 < per_arm(0.88, 0.76) < per_arm(0.80, 0.68) < 210 and 2_000 < per_arm(0.88, 0.85) < per_arm(0.80, 0.77)
ALSO[49] = [
    f"In {12 + 18} of the 200 runs",
    f"which is {100 * request:.0f} cents at $2 and $10 a million, or ${5_000 * request:.0f} a day. Two thirds of that for 91 days is ${5_000 * request * 2 / 3 * 91:,.0f}"[:-3] + "000",
    f"the eval drops from 82% to {pct(62 / 200)}",
    f"The new model scores {pct(half[0])} on it",
    f"and the score is {pct(half[1])}. It ships",
    f"That's {5_000 * 9 // 10:,} a day, so {4_500 * 12 // 100} were turned away wrongly each day before the change and {4_500 * 24 // 100:,} are now",
    f"went down by nine, from {pct(shop[0])} to {pct(shop[1])}",
    f"has a margin of about {100 * margin_owed:.1f}, so",
    f"have a margin of {100 * margin_all:.0f}. ",
    f"{5_000 // 5:,} requests a day. That's {1_000 * 3 // 60} hours, or six people",
    f"it's {5_000 * 5 // 100} requests and 12 and a half hours",
    f"it's about ${round(5_000 * request * 2 / 3 * 365, -3):,.0f} a year",
    f"180 of 300, or {pct(180 / 300)}",
    f"4. {pct(0.7 * 0.9)}. The search",
]
