"""The sums in chapter 48. tools/sums.py runs this, with its own helpers and imports already there."""


def judge_passes(wrong: int, of_the_wrong: float, answers: int = 20_000) -> float:
    """The share that the judge passes. It fails 6 in 180 of the right ones, and passes `of_the_wrong` of the others."""
    return ((answers - wrong) * 174 / 180 + wrong * of_the_wrong) / answers


def corrected(said: float) -> float:
    """From what the judge passed to what's right, with version 1's marks."""
    return (said - 6 / 20) / (174 / 180 - 6 / 20)


def as_good_as(passed: float, a: float, b: float) -> float:
    """How many answers picked at random tell you as much as 150 passes and 50 fails, of which a and b are right."""
    right = passed * a + (1 - passed) * b
    return right * (1 - right) / (passed**2 * a * (1 - a) / 150 + (1 - passed) ** 2 * b * (1 - b) / 50)


SUMS[48] = f"Of 20,000 answers a day, version 1 gets 2,000 wrong, and the judge passes 3 in 10 of those. Version 2 gets 4,000 wrong in a new way, and it passes 9 in 10. The share that it passes goes up, from {pct(judge_passes(2_000, 0.3))} to {pct(judge_passes(4_000, 0.9))}. The share that's right goes down, from {pct(1 - 2_000 / 20_000)} to {pct(1 - 4_000 / 20_000)}. (It fails 1 right answer in 30, both times.)"

each = (3_000 * 2 + 150 * 10) / 1e6  # at $2 and $10 a million tokens
luck = 0.9 * 0.9 + 0.1 * 0.1
low, high = likely(14, 20)
new_passes, old_marks = 16_000 * 174 / 180, as_good_as(0.9, 29 / 30, 0.3)
new_marks = as_good_as(judge_passes(4_000, 0.9), 1 - 3_600 / (new_passes + 3_600), (16_000 - new_passes) / (20_000 - new_passes - 3_600))
assert 390 < old_marks < 430 and 160 < new_marks < 200, (old_marks, new_marks)  # "as much as 400"
ALSO[48] = [
    f"one day's answers take {20_000 * 3 // 60:,} hours to read. That's {20_000 * 3 // 60 // 8} people",
    f"gets through the same pile for ${20_000 * each:.0f}",
    f"That's {174 + 14} out of 200, or {pct(188 / 200)}",
    f"still agree on {pct(luck)} of them",
    f"earned {94 - 100 * luck:.0f} of the {100 - 100 * luck:.0f} points that luck left over, and their kappa is {(0.94 - luck) / (1 - luck):.2f}",
    f"anything from {pct(low)} to {pct(high)}",
    f"you need about {round(1.96**2 * 0.7 * 0.3 / 0.1**2, -1):.0f} wrong answers",
    f"passes {new_passes:,.0f} of the 16,000 right answers and 3,600 of the 4,000 wrong ones. That's {new_passes + 3_600:,.0f} out of 20,000",
    f"With version 1 it's {100 * 600 / 18_000:.0f} in 100. With version 2 it's {100 * 3_600 / (new_passes + 3_600):.0f}",
    f"about as much as {round(new_marks, -1):.0f} at random",
    f"{per_arm(0.9, 0.8)} of each are enough to tell 90% from 80%",
    f"With version 1, {10 * 1_400 / 2_000:.0f} in 10 of the answers that it failed really were wrong",
    f"200 calls at four seconds each is {200 * 4 // 60} minutes",
    f"more than {100 * 5 / 200} points today",
    f"(80 − 30) ÷ (97 − 30), or about {pct(corrected(0.8))}",
]
