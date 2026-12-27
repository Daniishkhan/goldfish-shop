# Exercise 21.2: Two searches, and nothing in common (about 10 minutes)
#
# Since Tuesday the joined list has been worse than either search alone. No error is
# raised. A log line says that the two searches never find the same passage, not even for
# a question that's copied word for word from a manual.
#
# The word search gives you `(428, 10.3)`: the passage's number and a score, where a
# higher one is better. The vector database was changed on Tuesday. It now gives you
# `("p-0428", 0.29)`: the same passage's name, and a distance, so a smaller one is better.
# Neither list comes in any order.
#
# Fix `ranked` and `join_hits`, so that the two lists speak of the same passages, best
# first. The result has the numbers of the passages.


def ranked(hits, best_is_high=True):
    ordered = sorted(hits, key=lambda hit: hit[1],
                     reverse=best_is_high)
    ids = [str(id).removeprefix("p-") for id, _ in ordered]
    return [int(id) for id in ids]


def join_hits(word_hits, vector_hits):
    scores = {}
    by_words = ranked(word_hits)
    by_meaning = ranked(vector_hits, best_is_high=False)
    for hits in (by_words, by_meaning):
        for place, id in enumerate(hits, start=1):
            scores[id] = scores.get(id, 0) + 1 / (60 + place)
    return sorted(scores, key=scores.get, reverse=True)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


words = [(77, 3.1), (428, 10.3), (1203, 7.9), (5, 2.2)]
near = [("p-0911", 0.44), ("p-1203", 0.12), ("p-0428", 0.29), ("p-0005", 0.9)]
got = join_hits(words, near)
check("each passage is there once", len(got), 5)
check("by its number", all(type(id) is int for id in got), True)
check("the best is high in both", got[0] in (428, 1203), True)
check("a passage that's last in both comes after them", got.index(5) > 1, True)
check("the nearest one alone", join_hits([], near), [1203, 428, 911, 5])
check("the word search alone", join_hits(words, []), [428, 1203, 77, 5])
check("nothing found at all", join_hits([], []), [])
check("and the two together", join_hits([(10, 5.0), (20, 9.0), (30, 1.0)], [("p-0030", 0.8), ("p-0010", 0.1), ("p-0040", 0.3)]), [10, 30, 20, 40])
check("the lists you were given haven't changed", (words[0], near[0]), ((77, 3.1), ("p-0911", 0.44)))
