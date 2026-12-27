# Exercise 60.1: How many questions beat luck? (about 5 minutes)
#
# You try 15 prompts, and in truth they're all equally good: each gets 85% of the
# questions right. You keep the one with the best score, so its score is partly luck.
#
# `luck` works out how many points too high the best one looks, on average. With 40
# questions it's 9. Set `QUESTIONS` so that it's less than 5. Each prompt is asked every
# question once, and you can afford 3,000 calls in all.

QUESTIONS = 160  # <- change this number
PROMPTS = 15
SHARE = 0.85  # what every one of them really gets right

from math import comb


def at_most(k: int, n: int) -> float:
    """The chance that one prompt gets k or fewer right."""
    return sum(comb(n, i) * SHARE**i * (1 - SHARE) ** (n - i)
               for i in range(k + 1))


def luck(n: int) -> float:
    """How many points too high the best one looks."""
    best = sum(1 - at_most(k, n) ** PROMPTS for k in range(n))
    return 100 * (best / n - SHARE)


print(f"{QUESTIONS} questions: the best of {PROMPTS} looks",
      f"{luck(QUESTIONS):.1f} points better than it is")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


calls = QUESTIONS * PROMPTS
check(f"{calls:,} calls: that's 3,000 or fewer", calls <= 3000, True)
check("luck adds less than 5 points", luck(QUESTIONS) < 5, True)
