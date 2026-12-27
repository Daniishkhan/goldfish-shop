"""The sums in chapter 50. tools/sums.py runs this, with its own helpers and imports already there."""

from datetime import date, timedelta

# 100 failed runs, and everything that stands between each of them and a right answer. The first is what a reader sees
STOPS = {("page",): 27, ("page", "date"): 33, ("search",): 10, ("search", "page"): 12, ("date",): 8, ("steps",): 5, ("supplier",): 3, ("grader",): 2}
assert sum(STOPS.values()) == 100


def first(kind: str) -> int:
    return sum(n for stops, n in STOPS.items() if stops[0] == kind)


def score(*fixed: str) -> float:
    """Out of 1,000 questions, 700 were right, and each of the 100 runs stands for three of the 300 that weren't."""
    return (700 + 3 * sum(n for stops, n in STOPS.items() if set(stops) <= set(fixed))) / 1_000


def seen(share: float, read: int) -> float:
    return 1 - (1 - share) ** read


SUMS[50] = f"A type of failure that's behind 3 in every 100 has a {pct(seen(0.03, 100))} chance of turning up if you read 100 failed runs. If you read 10, it's {pct(seen(0.03, 10))}. And a type that comes first in 60 of the 100 isn't worth 60 of them: in this chapter, fixing it brings the score from {pct(score())} to {pct(score('page'))}, and not to {pct(0.70 + 0.3 * first('page') / 100)}."

found = 44  # of the 66 questions whose search missed the page, the month of work fixed this many
assert first("search") * 3 == 66 and found * 10 / 22 == 20
low60, high60 = likely(60, 100)
low8, high8 = likely(8, 100)
low9, high9 = likely(9, 20)
end = date(2026, 12, 31)
assert end - timedelta(90) == date(2026, 10, 2) and end - timedelta(30) == date(2026, 12, 1)
ALSO[50] = [
    f"100 runs at five minutes each is {100 * 5 // 60} hours and {100 * 5 % 60} minutes",
    f"{3 * 20} working days",
    f"somewhere from {100 * low60:.0f} to {100 * high60:.0f} in 100",
    f"from {100 * low8:.0f} to {100 * high8:.0f}",
    f"{first('search') * 3} of the 300 failures",
    f"no more than {0.3 * first('search'):.1f} points",
    f"anything up to {100 * (1 - 0.05 ** (1 / 20)):.0f} in 100",
    f"{pct(score('page'), 1)}",
    f"{pct(score('page', 'date'), 1)}",
    f"adds {100 * (score('page', 'date') - score('page')):.0f} points",
    f"from {pct(low9)} to {pct(high9)}",
    f"{100 * 20 * 3 * (6_000 * 2 + 200 * 10) / 1e6:.0f} cents",
    f"{3 * first('supplier')} of the 1,000 questions",
    f"${300 * (8_000 * 2 + 200 * 10) / 1e6:.2f}",
    "41 of its 165 test tasks",
]
assert 37 + 4 == 41 and 115 + 50 == 165  # retail and airline tests whose list of required outputs isn't empty
