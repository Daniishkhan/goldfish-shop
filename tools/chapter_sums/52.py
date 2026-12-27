"""The sums in chapter 52. tools/sums.py runs this, with its own helpers and imports already there."""


def beyond(line: float, middle: float, spread: float) -> float:
    """How often something that wobbles around `middle` comes out above `line`."""
    return 0.5 * (1 - math.erf((line - middle) / spread / math.sqrt(2)))


# 400 tasks, five tries each. Half are right 199 times in 200, and the others between 69.5% and 99.5% of the time
january = [0.995] * 200 + [0.695 + 0.3 * (i + 0.5) / 200 for i in range(200)]


def right(week: int) -> float:
    return 100 * sum(p - week / 100 for p in january) / 400  # each week is a point worse


def wobble(a: int, b: int) -> float:
    """The spread of the difference between two weeks' scores, in points."""
    return 100 * math.sqrt(sum((p - w / 100) * (1 - p + w / 100) for w in (a, b) for p in january) / 5) / 400


quiet = math.prod(1 - beyond(3, 1, wobble(w - 1, w)) for w in range(1, 13))
unseen = math.prod(1 - beyond(3, w, wobble(0, w)) for w in range(1, 5))  # January's version, four weeks
SUMS[52] = f"Every release is 1 point worse than the last, and the gate blocks at 3. Twelve of those in a row all pass {pct(quiet)} of the time, and {right(0):.0f}% right has become {right(12):.0f}%. Compare with January's version as well, and it's caught by the fourth week {pct(1 - unseen)} of the time."

green, each = 0.995**200, (11_000 * 2 + 800 * 10) / 1e6  # at $2 and $10 a million tokens
false_reds = round(90 * (1 - green))
one_version = 400 * 5
assert beyond(3, 5, wobble(0, 5)) > 0.95  # "a version that's 5 points worse is still caught nearly every time"
assert 0.75 < 1 - (5 * 0.5**5 + 0.5**5) < 0.85  # four out of five, for a task that's right half of the time
four_of_five = sum(math.comb(5, k) * 0.995**k * 0.005 ** (5 - k) for k in (4, 5))
ALSO[52] = [
    f"red over nothing 1 time in {round(1 / (1 - four_of_five**200), -1):.0f}, and not two in three",
    f"multiplied by itself 200 times, which is {pct(green)}",
    f"So {false_reds} of the {false_reds + 10} reds are false",
    f"is right {pct(false_reds / (false_reds + 10))} of the time",
    f"five tries: {2 * one_version:,} runs. At 20 seconds each, 40 at a time, that's {2 * one_version * 20 / 40 / 60:.0f} minutes",
    f"A run costs {each * 100:.0f} cents",
    f"so it's ${2 * one_version * each:.0f}. With 25 changes a day it's ${25 * 2 * one_version * each:,.0f}",
    f"{30 * 5 * 20 // 40} seconds, and ${30 * 5 * each:.2f}",
    f"stay green from start to finish {pct(quiet)} of the time",
    f"it's {5_000 * 20 // 100:,} wrong answers a day where there used to be {5_000 * 8 // 100}",
    f"it's caught by then {pct(1 - unseen)} of the time",
    f"${one_version * each:.0f} for each release, and {3 * one_version * 20 // 40 // 60} minutes in all",
    f"Shadow 500 of a day's chats. That costs ${500 * each:.0f}. Reading them all, at three minutes each, would take a person {500 * 3 // 60} hours",
    f"it's about {rounded(per_arm(0.2, 0.18), 1)} customers on each side",
    f"passes this {100 * (1 - 0.5**5):.0f} times in 100",
    f"2,000 runs of 20 seconds is {['ten', 'eleven', 'twelve'][round(one_version * 20 / 3600) - 10]} hours",
]
