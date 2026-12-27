"""The sums in chapter 51. tools/sums.py runs this, with its own helpers and imports already there."""


def runs_to_see(rate: float) -> int:
    """How often to run a test, so that a failure with this rate shows up at least once, 95 times in 100."""
    n = 1
    while (1 - rate) ** n > 0.05:
        n += 1
    return n


week, clicks, again = 10_000, 10_000 // 200, 10_000 * 8 // 100
never, sometimes = 250, 60  # of 400 tests: 250 can't fail any more, 60 fail one time in three, 90 always
green = never + sometimes * 2 // 3
SUMS[51] = f"400 tests were made from real failures. In {never} of them, the failure went out with the customer's details. Another {sometimes} only go wrong one time in three, and were run once, so {sometimes * 2 // 3} of those passed. That's {green} tests that pass on the version that failed. Run it {runs_to_see(1 / 3)} times, and a failure like that shows up 19 times in 20."

sizes, wrong = {"bills": 560, "outages": 140, "moving": 80, "solar": 20}, {"bills": 9, "outages": 11, "moving": 13, "solar": 19}
flagged_wrong = sum(sizes[g] * wrong[g] / 20 for g in sizes)
quiet = 20 / 400
quiet_wrong = (week - again) * quiet
piles = [(sizes[g], 20, wrong[g]) for g in sizes] + [(week - again, 400, 20)]
margin = 1.96 * math.sqrt(sum((n / week) ** 2 * (w / r) * (1 - w / r) / r for n, r, w in piles))
one_week, ten_weeks = likely(2, 40), likely(20, 400)
half = likely(25, 50)
each = (4_000 * 2 + 300 * 10) / 1e6  # at $2 and $10 a million tokens
assert round(0.9**20 * 8) == 1  # "one week in eight"
ALSO[51] = [
    f"In 10,000 conversations that's {clicks} opinions",
    f"That's {again} a week that weren't on any dashboard",
    f"half, give or take {100 * (half[1] - 0.5):.0f} points",
    f"All 800 would take {800 * 10 / 60:.0f} hours a week",
    f"Of the 80 that were read, {sum(wrong.values())} were wrong",
    f"you're at {flagged_wrong:.0f} again",
    f"That makes {green} that pass and {400 - green} that fail",
    f"| It goes wrong one time in three | {sometimes} | {sometimes * 2 // 3} pass this time |",
    f"| One time in three | {runs_to_see(1 / 3)} |",
    f"| One time in ten | {runs_to_see(1 / 10)} |",
    f"Two in ten needs about {runs_to_see(0.2)} runs",
    f"which is {100 * each:.1f} cents at $2 and $10 a million",
    f"for 40 tests, is ${40 * 16 * each:.0f} a week",
    f"The reading takes {120 * 10 // 60} hours a week",
    f"{pct(quiet)} of 9,200 is {quiet_wrong:.0f} wrong answers a week",
    f"{100 * (1 - (1 - quiet) ** 40):.0f} times in 100",
    f"anything from {pct(one_week[0])} to {pct(one_week[1])}",
    f"probably between {pct(ten_weeks[0])} and {pct(ten_weeks[1])}",
    f"That's {flagged_wrong + quiet_wrong:.0f} in 10,000, so about {pct(1 - (flagged_wrong + quiet_wrong) / week)} are right, give or take {100 * margin:.0f} points",
    f"five times in a row {pct(0.9**5)} of the time",
]
