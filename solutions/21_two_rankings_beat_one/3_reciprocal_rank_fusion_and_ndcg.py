# Exercise 21.3: Reciprocal rank fusion and NDCG
#
# Build two functions: 1. `rrf(rankings, k=60)`: given a list of ranked `doc_id` lists,
# sum `1 / (k + rank)` (with 1-based `rank`) for each document across lists, and return a
# list of `(doc_id, round(score, 4))` tuples sorted by descending unrounded score
# (breaking ties alphabetically by `doc_id`). 2. `ndcg(ranked, ideal, k)`: given a ranked
# list of `doc_id`s, a dictionary `ideal` mapping `doc_id` to integer relevance (`0`, `1`,
# `2`, ...), and cutoff `k`, compute `DCG@k / IDCG@k` where `DCG@k = sum(rel / math.log2(i
# + 2) for i, rel in enumerate(rels[:k]))` and `IDCG@k` uses the `k` highest values from
# `ideal.values()` sorted descending. Return `0.0` if `IDCG@k == 0`.

import math


def rrf(rankings: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    scores: dict[str, float] = {}
    for lst in rankings:
        for rank, doc_id in enumerate(lst, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1 / (k + rank)
    ordered = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [(doc_id, round(score, 4)) for doc_id, score in ordered]


def ndcg(ranked: list[str], ideal: dict[str, int], k: int) -> float:
    def dcg(rels: list[int]) -> float:
        return sum(rel / math.log2(i + 2) for i, rel in enumerate(rels[:k]))

    best = dcg(sorted(ideal.values(), reverse=True))
    if best == 0:
        return 0.0
    actual = dcg([ideal.get(doc_id, 0) for doc_id in ranked])
    return actual / best


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


bm25 = ["e4012", "keys", "policy", "faq", "billing", "cancel"]
vec = ["cancel", "sub-faq", "policy", "e4019"]
fused = rrf([bm25, vec], k=60)

check("fused returns all 8 docs", len(fused), 8)
check("policy third in both beats first in one", fused[0], ("policy", 0.0317))
check("cancel 6th + 1st comes second", fused[1], ("cancel", 0.0315))
check("e4012 score", dict(fused)["e4012"], 0.0164)

truth = {"policy": 2, "e4012": 1}
check("ideal order scores 1.0", round(ndcg(["policy", "e4012", "faq"], truth, k=3), 4), 1.0)
check("fused order NDCG@4", round(ndcg([d for d, _ in fused], truth, k=4), 4), 0.9502)
check("empty truth scores 0.0", ndcg(["a"], {}, k=2), 0.0)
