# Exercise 48.3: Mark the judge (about 20 minutes)
#
# Write the three sums that tell you what a judge is worth. `people` holds what the
# experts said about each answer, `"right"` or `"wrong"`, and `verdicts` holds what the
# judge said about the same answers, `"pass"` or `"fail"`.
#
# - `two_mistakes` gives two shares: the right answers that it failed, and the wrong
#   answers that it passed.
# - `kappa` takes away the agreement that comes from luck, and says how much of the rest
#   was earned. Luck is how often the two would agree if they said yes and no as often as
#   they do now, without reading anything. If luck alone would agree every time, give back
#   0.
# - `corrected` works back from the share that the judge passed to the share that's
#   right. If every answer were right, it would still fail some of them, and
#   `false_alarms` is that share. If every one were wrong, it would still pass some, and
#   `false_passes` is that share. Keep the result between 0 and 1. If the judge passes
#   wrong answers at least as often as right ones, its score tells you nothing, so give
#   back `None`.


def two_mistakes(
    people: list[str], verdicts: list[str]
) -> tuple[float, float]:
    pairs = list(zip(people, verdicts))
    failed_right = pairs.count(("right", "fail"))
    passed_wrong = pairs.count(("wrong", "pass"))
    return (failed_right / people.count("right"),
            passed_wrong / people.count("wrong"))


def kappa(people: list[str], verdicts: list[str]) -> float:
    pairs, n = list(zip(people, verdicts)), len(people)
    agreed = (pairs.count(("right", "pass"))
              + pairs.count(("wrong", "fail"))) / n
    right = people.count("right") / n
    passed = verdicts.count("pass") / n
    luck = right * passed + (1 - right) * (1 - passed)
    if luck == 1:
        return 0.0
    return (agreed - luck) / (1 - luck)


def corrected(
    said: float, false_alarms: float, false_passes: float
) -> float | None:
    all_right, all_wrong = 1 - false_alarms, false_passes
    if all_right <= all_wrong:
        return None
    share = (said - all_wrong) / (all_right - all_wrong)
    return min(1.0, max(0.0, share))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def rounded(numbers):
    return tuple(round(number, 2) for number in numbers)


def pile(right_passed, right_failed, wrong_failed, wrong_passed):
    people = ["right"] * (right_passed + right_failed) + ["wrong"] * (wrong_failed + wrong_passed)
    return people, ["pass"] * right_passed + ["fail"] * (right_failed + wrong_failed) + ["pass"] * wrong_passed


chapter, stamp = pile(174, 6, 14, 6), pile(180, 0, 0, 20)
half_and_half, contrary = pile(90, 10, 60, 40), pile(0, 50, 0, 50)

check("the chapter's judge: its two mistakes", rounded(two_mistakes(*chapter)), (0.03, 0.30))
check("a rubber stamp's", rounded(two_mistakes(*stamp)), (0.0, 1.0))
check("a pile that's half wrong answers", rounded(two_mistakes(*half_and_half)), (0.10, 0.40))

check("kappa for the chapter's judge", round(kappa(*chapter), 2), 0.67)
check("for a rubber stamp", round(kappa(*stamp), 2), 0.0)
check("for the half-and-half pile", round(kappa(*half_and_half), 2), 0.50)
check("for a judge that's always wrong", round(kappa(*contrary), 2), -1.0)
check("a stamp, and no wrong answers to catch", kappa(["right"] * 9, ["pass"] * 9), 0)

check("the judge says 70%", round(corrected(0.70, 1 / 30, 0.30), 2), 0.60)
check("it says 80%, and never misses a wrong one", round(corrected(0.80, 0.20, 0.0), 2), 1.0)
check("it says less than it would if all were wrong", corrected(0.20, 0.05, 0.30), 0)
check("and more than if all were right", corrected(0.99, 0.05, 0.30), 1)
check("a judge that says the same whatever it reads", corrected(0.90, 0.10, 0.90), None)
check("one that likes the wrong answers better", corrected(0.50, 0.60, 0.70), None)
