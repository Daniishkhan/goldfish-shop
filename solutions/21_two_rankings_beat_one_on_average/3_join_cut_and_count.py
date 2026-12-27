# Exercise 21.3: Join, cut and count (about 20 minutes)
#
# Write the four functions that this chapter turns on, from memory if you can. A list
# holds the ids of passages, best first.
#
# - `join(lists, k)` gives one list. A passage scores `1 / (k + rank)` for each list
#   that it's in, and ranks start at 1. If two passages score the same, the one that you
#   met first comes first, going through the lists in order. A faulty search can return
#   the same passage twice. Then only its best place in that list counts, but it still
#   takes up both places.
# - `tops(lists, n)` is what the reranker reads: the first `n` of each list, each
#   passage once.
# - `recall(results, right, n)` is the share of questions whose right passage is in the
#   first `n`. `results` has one list for each question, and `right` has one id for each.
# - `mrr(results, right, n)` is the average of 1 / place, for the place of the right
#   passage. Below place `n` it counts 0, and so does a question that found nothing.


def join(lists, k=60):
    scores = {}
    for ids in lists:
        seen = set()
        for rank, id in enumerate(ids, start=1):
            if id not in seen:
                seen.add(id)
                scores[id] = scores.get(id, 0) + 1 / (k + rank)
    return sorted(scores, key=scores.get, reverse=True)


def tops(lists, n):
    first = [id for ids in lists for id in ids[:n]]
    return list(dict.fromkeys(first))


def recall(results, right, n):
    found = [id in ids[:n] for ids, id in zip(results, right)]
    return sum(found) / len(right)


def mrr(results, right, n):
    total = 0
    for ids, id in zip(results, right):
        if id in ids[:n]:
            total += 1 / (ids.index(id) + 1)
    return total / len(right)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("third in both beats first in one", join([[1, 2, 3], [4, 5, 3]])[:1], [3])
check("the rest, in the order you met them", join([[1, 2, 3], [4, 5, 3]]), [3, 1, 4, 2, 5])
check("a small k rewards a first place", join([[1, 2, 3, 4], [5, 6, 7, 4]], k=1), [1, 5, 4, 2, 6, 3, 7])
check("and a large one rewards being in both", join([[1, 2, 3, 4], [5, 6, 7, 4]], k=60)[:1], [4])
check("three lists", join([[1, 2], [2, 3], [3, 2]]), [2, 3, 1])
check("one search found nothing", join([[], [8, 9]]), [8, 9])
check("the same passage twice in one list", join([[7, 7, 7], [1, 2], [2, 1]]), [1, 2, 7])
check("and it still takes up its places", join([[7, 7, 8], [5, 6]]), [7, 5, 6, 8])

given = [[1, 2, 3], [3, 4, 5]]
check("the first two of each", sorted(tops(given, 2)), [1, 2, 3, 4])
check("each passage once", sorted(tops([[1, 2, 3], [2, 1, 9]], 3)), [1, 2, 3, 9])
check("the first of each is always there", sorted(tops([[6, 1, 2], [1, 2, 3]], 1)), [1, 6])
check("lists that are shorter than n", sorted(tops([[1], []], 5)), [1])

results, right = [[1, 2, 3], [4, 5, 6], [], [7, 8, 9]], [1, 6, 5, 2]
check("recall in the first three", recall(results, right, 3), 0.5)
check("recall in the first two", recall(results, right, 2), 0.25)
check("recall, for lists that are longer", recall([[5, 6, 7, 8]], [8], 3), 0)
check("MRR", round(mrr(results, right, 3), 3), 0.333)
check("MRR, when the third place doesn't count", mrr(results, right, 2), 0.25)
check("MRR, all of them second", mrr([[1, 2], [3, 4]], [2, 4], 10), 0.5)
