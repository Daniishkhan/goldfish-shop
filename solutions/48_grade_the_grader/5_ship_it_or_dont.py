# Exercise 48.5: Ship it, or don't (about 40 minutes)
#
# Write the decision that this chapter began with. You have the day's answers from the old
# version and from the new one, and each has the judge's verdict on it:
# `answer["verdict"]` is `"pass"` or `"fail"`. `expert(answer)` tells you whether it's
# `"right"` or `"wrong"`. That takes three minutes of an expert's time, so you may call it
# 400 times, for the two versions together.
#
# Give back `"ship"` if the new version is better, `"don't ship"` if it's worse, and
# `"can't tell"` if the difference is smaller than its margin.
#
# - For each version, have the experts read some of what the judge passed, and some of
#   what it failed. Pick them at random, with `rng.sample`. The answers are in the order
#   that they came in, and evenings aren't like mornings.
# - `estimate(share_passed, passes, fails)` is ready, below the line. Give it the share
#   that the judge passed, and two lists of what the experts said, one for each pile. It
#   gives you the share that's right, and the margin.
# - The margin of a difference is `sqrt(a*2 + b*2)`, where `a` and `b` are the margins
#   of the two sides.
#
# Some versions have only a handful of fails, or none.

from math import sqrt
from random import Random


def decide(
    old: list[dict], new: list[dict], expert, rng: Random
) -> str:
    found = []
    for answers in (old, new):
        passed = [a for a in answers if a["verdict"] == "pass"]
        failed = [a for a in answers if a["verdict"] == "fail"]
        some_passed = rng.sample(passed, min(150, len(passed)))
        some_failed = rng.sample(failed, min(50, len(failed)))
        found.append(estimate(
            len(passed) / len(answers),
            [expert(answer) for answer in some_passed],
            [expert(answer) for answer in some_failed],
        ))
    (old_right, old_margin), (new_right, new_margin) = found
    better = new_right - old_right
    margin = sqrt(old_margin**2 + new_margin**2)
    if abs(better) <= margin:
        return "can't tell"
    return "ship" if better > 0 else "don't ship"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def estimate(share_passed: float, passes: list[str], fails: list[str]) -> tuple[float, float]:
    """The share that's right, and the margin, from what experts said about the two piles."""
    share = spread = 0.0
    for size, pile in ((share_passed, passes), (1 - share_passed, fails)):
        if size > 0 and not pile:
            raise ValueError("there are answers in this pile, and none of them has been read")
        if pile:
            right = (pile.count("right") + 1) / (len(pile) + 2)  # 100 out of 100 isn't quite certain
            share += size * pile.count("right") / len(pile)
            spread += size**2 * right * (1 - right) / len(pile)
    return share, 1.96 * sqrt(spread)


truth = {}  # only the expert looks in here


def version(right_passed, right_failed, wrong_failed, wrong_passed):
    """A day's answers, each with a verdict. The wrong ones come in the evening."""
    day = []
    for says, verdict, many in (("right", "pass", right_passed), ("right", "fail", right_failed), ("wrong", "fail", wrong_failed), ("wrong", "pass", wrong_passed)):
        for _ in range(many):
            truth[len(truth) + 1] = says
            day.append({"id": len(truth), "verdict": verdict})
    return day


def tries(old, new, many):
    """What `decide` says each time, and the most answers that the experts had to read."""
    said, most = [], 0
    for seed in range(many):
        read = []

        def expert(answer):
            read.append(answer["id"])
            return truth[answer["id"]]

        said.append(decide(old, new, expert, Random(seed)))
        most = max(most, len(read))
    return said, most


def usually(old, new):
    """What it says most often in 25 tries, and the most answers that were read."""
    said, most = tries(old, new, 25)
    return max(set(said), key=said.count), most


version_1 = version(4350, 150, 350, 150)  # 90% right, and the judge says 90%
version_2 = version(3867, 133, 100, 900)  # 80% right, and the judge says 95%
said, most = usually(version_1, version_2)
check("the chapter's two versions", said, "don't ship")
check("the experts read 400 answers at most", most <= 400, True)
check("back from version 2 to version 1", usually(version_2, version_1)[0], "ship")
check("a better one that the judge likes less", usually(version_1, version(4200, 700, 95, 5))[0], "ship")
check("the same quality as before", usually(version_1, version(4350, 150, 350, 150))[0], "can't tell")
sure = sum(said != "can't tell" for said in tries(version_1, version(4350, 150, 350, 150), 800)[0])
check("and in 800 tries, luck fools it 42 times at most", sure <= 42, True)
check("a worse one with only 20 fails", usually(version_1, version(3890, 5, 15, 1090))[0], "don't ship")
check("a worse one that the judge never fails", usually(version_1, version(3750, 0, 0, 1250))[0], "don't ship")
careful = version(4250, 0, 750, 0), version(4371, 0, 629, 0)  # 85% and 87.4% right, and the judge is never wrong
check("a small step up, with a judge that's always right", usually(*careful)[0], "ship")
