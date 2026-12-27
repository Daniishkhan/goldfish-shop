"""The sums in chapter 21. tools/sums.py runs this, with its own helpers and imports already there."""

last_in_both, first_in_one = 2 / (60 + 50), 1 / (60 + 1)
assert last_in_both > first_in_one and 2 / (60 + 61) > first_in_one > 2 / (60 + 63) and abs(2 / (60 + 62) - first_in_one) < 1e-12
assert 2 / (2 + 3) > 1 / (2 + 1) and abs(2 / (2 + 4) - 1 / (2 + 1)) < 1e-12  # with k = 2, only the first three places
SUMS[21] = f"Two searches return 50 passages each, and they're joined by adding up 1 / (60 + rank). Last in both lists scores {last_in_both:.4f}, and first in only one scores {first_in_one:.4f}. So every passage that both searches found, however low, goes ahead of the best one that only one of them found."

asked, tokens, model, reranker = 6_000, 500, 2, 0.05  # questions a day, tokens in a passage, dollars a million
all_37, all_ten = asked * 37 * tokens * model / 1e6, asked * 10 * tokens * model / 1e6
reading = asked * 37 * tokens * reranker / 1e6
low, high = likely(30, 60)
ALSO[21] = [
    f"scores {2 / 63:.4f}",
    f"about {rounded(37 * tokens / 1000 * 1000, 3)} tokens for each question",
    f"${all_37:.0f} a day",
    f"${all_ten:.0f} a day",
    f"about ${reading:.0f} a day",
    f"{37 / 1800 * 1000:.0f} thousandths of a second",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"{283 / 500:.0%} of them, and the new one {392 / 500:.0%}",
    f"{500 * 3 / 60:.0f} hours",
    f"{500 - 416} wrong answers",
]
