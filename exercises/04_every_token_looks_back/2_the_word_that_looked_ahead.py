# Exercise 4.2: The word that looked ahead (about 10 minutes)
#
# `shares` gives back how much one word takes from each word in the sentence. It's meant
# to look only at itself and the words before it. The later ones do come out as 0, so it
# seems to work.
#
# But the shares no longer add up to 1, and a word that comes later can still change what
# an earlier one sees. Fix `shares`.

from math import exp, inf


def softmax(scores: list[float]) -> list[float]:
    top = max(scores)
    e = [exp(s - top) for s in scores]
    return [x / sum(e) for x in e]


def shares(scores: list[float], me: int) -> list[float]:
    """scores[i] is how well word i fits what word `me` asks for."""
    everything = softmax(scores)
    return [share if i <= me else 0.0
            for i, share in enumerate(everything)]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def tidy(shares):
    return [round(s, 3) for s in shares]


check("the shares of the third word add up to", round(sum(shares([1, 2, 0, 3, 1], 2)), 6), 1.0)
check("the third word takes", tidy(shares([1, 2, 0, 3, 1], 2)), [0.245, 0.665, 0.09, 0.0, 0.0])
check("the same, with other words after it", tidy(shares([1, 2, 0, -4, 6], 2)), [0.245, 0.665, 0.09, 0.0, 0.0])
check("the first word can only look at itself", tidy(shares([0.5, 3, 2], 0)), [1.0, 0.0, 0.0])
check("the last word sees everything", tidy(shares([1, 1, 1, 1], 3)), [0.25, 0.25, 0.25, 0.25])
check("scores below zero", tidy(shares([-1, -2, 4], 1)), [0.731, 0.269, 0.0])
