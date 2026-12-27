# Exercise 20.2: The longest page always wins
#
# The refund policy is a concise 10-word chunk mentioning `"refund"` twice. A 60-word
# terms-of-service page mentions `"refund"` three times alongside lots of unrelated legal
# boilerplate. Because length normalisation was disabled (`b = 0.0` or missing `avgdl`),
# the bloated boilerplate beats the real refund policy. Fix `bm25_score` so standard
# length normalisation (`b = 0.75`) puts the concise refund page first.

import math


def bm25_score(tf: int, df: int, dl: int, avgdl: float, n_docs: int, k1: float = 1.5) -> float:
    idf = math.log((n_docs - df + 0.5) / (df + 0.5) + 1)
    b = 0.75
    norm = 1 - b + b * (dl / avgdl)
    return idf * (tf * (k1 + 1)) / (tf + k1 * norm)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# 10 docs total, 2 contain "refund"; avgdl = 20 words
concise = bm25_score(tf=2, df=2, dl=10, avgdl=20.0, n_docs=10)
bloated = bm25_score(tf=3, df=2, dl=60, avgdl=20.0, n_docs=10)
print(f"concise={concise:.3f}, bloated={bloated:.3f}")
check("concise refund page beats bloated boilerplate", concise > bloated, True)
