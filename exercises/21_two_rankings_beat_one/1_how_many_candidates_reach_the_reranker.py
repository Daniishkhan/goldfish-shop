# Exercise 21.1: How many candidates reach the reranker
#
# Hybrid search returns a ranked list of 10 candidate pages, and a cross-encoder reranker
# scores the top `RERANK_K` candidates at 20 ms each. The latency budget allows at most
# `120 ms` for reranking, and the one truly relevant page sits at rank 5 in the initial
# hybrid list. Change `RERANK_K` so the relevant page reaches the reranker within the 120
# ms latency budget.

RERANK_K = 2  # <- change this number

HYBRID_LIST = ["d1", "d2", "d3", "d4", "relevant", "d6", "d7", "d8", "d9", "d10"]
MS_PER_CANDIDATE = 20

candidates = HYBRID_LIST[:RERANK_K]
latency_ms = len(candidates) * MS_PER_CANDIDATE
print(f"k={RERANK_K}: latency={latency_ms}ms, found={'relevant' in candidates}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("relevant page included", "relevant" in candidates, True)
check("within 120ms budget", latency_ms <= 120, True)
