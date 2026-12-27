"""The sums in chapter 45. tools/sums.py runs this, with its own helpers and imports already there."""

import random

an_hour, refund = 600, 40
started = 3 * an_hour  # from noon to three o'clock
decided = started // 3  # one customer in three has the photo ready
asleep = started - decided
before, after = decided * 3 // 10, asleep * 3 // 10  # 60 in 100, where 30 would be right

SUMS[45] = f"From noon to three, {started:,} runs start on a release that refunds 60% where the old one refunds 30%. By three, {decided} of them have been decided, and {before} of the refunds are too many. The team goes back, and the {asleep:,} that are asleep still finish on the new one: {after} more."


def beyond(a: int, n: int, b: int, m: int) -> float:
    """How many standard errors the new side is above the old one. The rule from exercise 45.5."""
    p = (a + b) / (n + m)
    return (a / n - b / m) / (math.sqrt(p * (1 - p) * (1 / n + 1 / m)) or 1)


def stopped_by(hour: int, new: float, bar: float, tries: int = 3_000) -> float:
    """The share of made-up rollouts that are stopped by then, with 20 decided runs an hour on the new side and 180 on the old."""
    rng, stopped = random.Random(45), 0
    for _ in range(tries):
        a = b = 0
        for h in range(1, hour + 1):
            a += sum(rng.random() < new for _ in range(20))
            b += sum(rng.random() < 0.3 for _ in range(180))
            if h >= 2 and beyond(a, 20 * h, b, 180 * h) > bar:
                stopped += 1
                break
    return stopped / tries


loud, quiet = per_arm(0.3, 0.6), per_arm(0.02, 0.04)
few = sum(math.comb(50, k) * 0.04**k * 0.96 ** (50 - k) for k in range(3))
one_sided = (1.96 + 0.8416) ** 2 * (0.02 * 0.98 / 99 + 0.04 * 0.96) / 0.02**2
small = decided // 10 * 3 // 10
assert stopped_by(3, 0.6, 3) > 0.9 and 1 / 8 < stopped_by(40, 0.3, 2) < 1 / 6 and 0.01 < stopped_by(40, 0.3, 3) < 0.02
assert 0.64 < few < 0.69 and round(one_sided, -1) == 760
ALSO[45] = [
    f"pays {asleep * 6 // 10} more refunds",
    f"{started:,} customers write between noon and three",
    f"That's {before} before three o'clock, and {after} after it",
    f"it's ${before * refund:,} before the team went back, and ${after * refund:,} after",
    f"at two minutes each that's {asleep * 2 // 60} hours, or five people for a day",
    f"by two o'clock you have your {loud}",
    f"v42 has decided {decided // 10} runs, and {small} refunds were too many",
    f"That's ${small * refund}, and not ${(before + after) * refund:,}",
    f"{quiet:,} of them take **{quiet / 50:.0f} days**",
    f"about {round(one_sided, -1):.0f} would do. That's still {one_sided / 50:.0f} days",
    f"That's {quiet * 0.02:.0f} customers, at 1% or at 50%",
    f"you need {quiet:,} runs, and that's {quiet / 40:.0f} days",
    "In a week you've seen 200 pairs",
]
