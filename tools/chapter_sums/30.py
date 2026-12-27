"""The sums in chapter 30. tools/sums.py runs this, with its own helpers and imports already there."""


def tries_for(left: float) -> int:
    """Tries until the books are back, `left` seconds from the first one. Waits of 1, 2, 4 seconds and so on, up to 100, and six seconds for the model each time."""
    n, t, wait = 1, 0, 1
    while t < left:
        t, wait, n = t + wait + 6, min(wait * 2, 100), n + 1
    return n


jobs = 60 * 20  # an hour, at 20 complaints a minute
differ = jobs * 40 // 100  # two readings agree six times in ten
choices = sum(tries_for(3600 - i * 3) for i in range(jobs))
a_choice = (4_000 * 2 + 200 * 10) / 1e6  # at $2 and $10 a million tokens
SUMS[30] = f"The books are down for an hour, and {jobs:,} complaints each choose, pay and book in one step. Every retry chooses again: {choices:,} model calls for {jobs:,} choices. If two readings of a complaint agree six times in ten, {differ} customers have one amount in the bank and another in their letter."
grows = [2 * n for n in range(1, 301)]  # KB that each of 300 calls is given
stops = next(n for n in range(1, 301) if sum(grows[:n]) > 50_000) - 1
ALSO[30] = [
    f"That's {jobs:,} jobs",
    f"they differ: {differ} customers",
    f"take about {rounded(choices)} model calls",
    f"is tried {tries_for(3600)} times, and one at the end only twice",
    f"that's ${choices * a_choice:,.0f} where ${jobs * a_choice:,.0f} would have done",
    f"we'd have paid for about {choices / jobs:.0f} choices per job",
    f"The calls took {300 * 6 // 60} minutes",
    f"At 10,000 complaints a day that's {10_000 * 2 // 100} for a person, and at three minutes each it's ten hours a day",
    f"the 300th is given {grows[-1]} KB, and together that's {sum(grows) / 1000:.0f} MB. The job would hit the limit at call {stops + 1}",
    f"in {jobs - differ} the bank, the books and the letter agree",
]
assert tries_for(3) == 2
assert 10_000 * 2 // 100 * 3 / 60 == 10
