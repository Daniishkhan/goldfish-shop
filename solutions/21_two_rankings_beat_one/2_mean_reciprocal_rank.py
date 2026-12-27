# Exercise 21.2: Mean reciprocal rank
#
# Fill in `mrr(results, relevant)` to compute Mean Reciprocal Rank across a list of
# queries. For each `(ranked_ids, truth_set)` pair: find the 1-based rank of the first
# item in `ranked_ids` that belongs to `truth_set`, add `1 / rank` (or `0.0` if none
# appear), and return the average across all queries.


def mrr(queries: list[tuple[list[str], set[str]]]) -> float:
    if not queries:
        return 0.0
    total = 0.0
    for ranked, truth in queries:
        for rank, doc_id in enumerate(ranked, start=1):
            if doc_id in truth:
                total += 1 / rank
                break
    return total / len(queries)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


queries = [
    (["d1", "d2", "d3"], {"d1"}),          # 1/1 = 1.0
    (["d1", "d2", "d3"], {"d2", "d3"}),    # first hit at rank 2 -> 1/2 = 0.5
    (["d1", "d2", "d3"], {"d9"}),          # miss -> 0.0
]
check("mean reciprocal rank", round(mrr(queries), 4), 0.5)
check("perfect rank 1", mrr([(["a", "b"], {"a"})]), 1.0)
check("empty queries", mrr([]), 0.0)
