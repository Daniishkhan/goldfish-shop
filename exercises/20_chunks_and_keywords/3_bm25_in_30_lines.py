# Exercise 20.3: BM25 in 30 lines
#
# Write `bm25_search(query, docs, k1=1.5, b=0.75)`. Tokenize strings by lowercasing and
# matching `[a-z0-9-]+` (`re.findall(r"[a-z0-9-]+", text.lower())`). Compute standard BM25
# over `docs` (a list of strings, indexed `0..len(docs)-1`): - `idf = math.log((N - df +
# 0.5) / (df + 0.5) + 1)` where `df` is the number of docs containing the unique query
# word. - `norm = 1 - b + b * (dl / avgdl)` - per-word contribution `idf * (tf * (k1 + 1))
# / (tf + k1 * norm)` summed across unique query words (`set(tokenize(query))`). Return a
# list of `(doc_id, round(score, 4))` sorted by descending score (then ascending `doc_id`
# on ties), including only documents with `score > 0`. If `docs` is empty or no query
# words match, return `[]`.

import math
import re
from collections import Counter


def bm25_search(query: str, docs: list[str], k1: float = 1.5, b: float = 0.75) -> list[tuple[int, float]]:
    return []  # <- write this part


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


docs = [
    "Refund policy: annual plans are non-refundable after 30 days.",
    "Error E-4012 means the API key expired.",
    "General FAQ: shipping, plans, accounts, billing, support, settings, team, roles, keys, logs.",
]

res_code = bm25_search("E-4012", docs)
check("only matching doc returned", len(res_code), 1)
check("exact code ranks doc 1 first", res_code[0][0], 1)

res_ref = bm25_search("annual refund", docs)
check("annual refund finds 1+ docs", len(res_ref) >= 1, True)
check("annual refund ranks doc 0 first", res_ref[0][0], 0)
check("no match returns empty", bm25_search("kubernetes", docs), [])
check("empty corpus returns empty", bm25_search("refund", []), [])
