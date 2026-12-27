"""The sums in chapter 46. tools/sums.py runs this, with its own helpers and imports already there."""


def shared_bank(p: float, tries: int) -> float:
    """The score when a card that's been blocked once stays blocked: try n passes if any of the first n was right."""
    return sum(1 - (1 - p) ** n for n in range(1, tries + 1)) / tries


SUMS[46] = f"An agent blocks the right card in 80% of its tries. At least once in five tries, that's {pct(1 - 0.2**5, 2)}. Every time in five, it's {pct(0.8**5)}. And if the five tries share one test bank, the report says {pct(shared_bank(0.8, 5))}, because a card that has been blocked once stays blocked."

TRIES = 50 * 5
run_cost = (40_000 * 2 + 1_000 * 10) / 1e6  # at $2 and $10 a million tokens
ALSO[46] = [
    f"It is in 238 of {TRIES} tries, which is {pct(238 / TRIES)}",
    f"A colleague says it's {pct(1 - 0.2**5, 2)} good, another says {pct(0.8**5)}",
    f"you'd have got {pct(0.8**3)} for both",
    f"For {TRIES} tries that's {TRIES * 4 / 60:.0f} hours",
    f"With three it's {pct(shared_bank(0.8, 3))}, with five it's {pct(shared_bank(0.8, 5))}, and with ten it's {pct(shared_bank(0.8, 10))}",
    f"Ten at a time, it's {TRIES * 2 // 10} minutes",
    f"it's 187 of 220, or {pct(187 / 220)}. Count them as failures, and it's 187 of 250, or {pct(187 / 250)}",
    "In 200 drawn by lot, there'd be about four of those",
    "200 marks are ten hours of an expert's work",
    f"has an {pct(1 - 0.99**200)} chance of being in there at all. For one in 1,000 it's {pct(1 - 0.999**200)}",
    f"They're {20_000 * 2 // 100} of 20,000",
    f"At 300 stolen cards a day it means that {300 * 0.2:.0f} customers",
    f"is right {pct(1 - 0.2**2)} of the time, because it counts as a pass if either of two tries is",
    f"scores {pct(shared_bank(0.8, 5))} with a shared bank, and {pct(1 - 0.2**2)} with a second chance",
    f"a run costs about {100 * run_cost:.0f} cents, so it's ${TRIES * run_cost:.2f} for the lot",
    f"50 tasks are about {50 * 15 // 60} hours of an expert",
    f"{pct(1 - 0.1**3, 1)} and {pct(0.9**3)}. For a support agent",
]
assert round(200 * 0.02) == 4 and 200 * 3 == 10 * 60 and TRIES * 2 / 60 > 8  # "about four of those", and "more than eight hours"
assert shared_bank(0.96, 5) > 0.98  # the review's score: a second chance and a shared bank
