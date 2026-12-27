# Exercise 20.3: An index and BM25 (about 25 minutes)
#
# Write the search that you'd be asked for on a whiteboard. From memory, if you can.
#
# `pieces` is a dict: a name, and the text that goes with it. `words` is ready, and both
# functions should use it.
#
# - `build(pieces)` returns two dicts, `(index, lengths)`. `index` has each word, and
#   for each word a dict that says in which pieces it is, and how many times:
#   `index["plan"]` could be `{"p1": 2, "p7": 1}`. `lengths` has the number of words in
#   each piece.
# - `search(built, question, k=3)` gets what `build` returned. It returns the names of
#   the best `k` pieces, best first, each with its score: `[("p1", 0.86), ("p7", 0.41)]`.
#   A piece that has none of the question's words isn't in the list, so the list can be
#   empty.
#
# For each word of the question that's in a piece, add this to the piece's score. If the
# question says a word twice, it's added twice.
#
# - `rare` is `log(1 + (N - n + 0.5) / (n + 0.5))`, where `N` is how many pieces there
#   are and `n` how many have the word.
# - `long` is the piece's length divided by the average length.
# - The word adds `rare * times / (times + K1 * (1 - B + B * long))`.
#
# `search` mustn't go through every piece. The index tells it which ones to look at.

import math
import re

K1, B = 1.2, 0.75


def words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


def build(pieces: dict[str, str]) -> tuple[dict, dict]:
    index, lengths = {}, {}
    for name, text in pieces.items():
        lengths[name] = len(words(text))
        for word in words(text):
            found = index.setdefault(word, {})
            found[name] = found.get(name, 0) + 1
    return index, lengths


def search(built, question: str, k: int = 3) -> list[tuple]:
    index, lengths = built
    if not lengths:
        return []
    average = sum(lengths.values()) / len(lengths)
    scores = {}
    for word in words(question):
        found = index.get(word, {})
        n = len(found)
        others = len(lengths) - n
        rare = math.log(1 + (others + 0.5) / (n + 0.5))
        for name, times in found.items():
            size = 1 - B + B * lengths[name] / average
            credit = rare * times / (times + K1 * size)
            scores[name] = scores.get(name, 0) + credit
    ranked = sorted(scores.items(), key=lambda s: -s[1])
    return ranked[:k]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Lengths(dict):
    """Counts how many single lengths are looked up."""

    asked = 0

    def __getitem__(self, name):
        self.asked += 1
        return super().__getitem__(name)


def rounded(results):
    return [(name, round(score, 3)) for name, score in results]


small = {
    "p1": "Plan? A plan. The annual PLAN.",
    "p2": "The monthly bill, the fee and the tax.",
    "p3": "A refund, on a card.",
    "p4": "The annual report, and the plan for it all, in the end.",
}
index, lengths = build(small)
check("where 'plan' is, and how often", dict(index.get("plan", {})), {"p1": 3, "p4": 1})
check("where 'the' is", dict(index.get("the", {})), {"p1": 1, "p2": 3, "p4": 3})
check("'Plan' and 'plan?' are the same word", [w for w in index if "plan" in w.lower()], ["plan"])
check("the lengths", dict(lengths), {"p1": 6, "p2": 8, "p3": 5, "p4": 12})

built = build(small)
check("a search for: annual plan", rounded(search(built, "annual plan")), [("p1", 0.867), ("p4", 0.515)])
check("in capitals, with a question mark, it's the same", rounded(search(built, "ANNUAL PLAN?")), [("p1", 0.867), ("p4", 0.515)])
check("a word that's in most pieces still counts for a little", rounded(search(built, "the")), [("p2", 0.253), ("p4", 0.228), ("p1", 0.179)])
check("a word twice in the question counts twice", rounded(search(built, "refund refund")), [("p3", 1.28)])
check("only the best one", rounded(search(built, "the annual plan", k=1)), [("p1", 1.046)])
check("nothing matches", search(built, "roaming"), [])
check("no question", search(built, "?"), [])
check("an empty collection", search(build({}), "plan"), [])

every = {f"s{i}": "our shop in the city is open " + "today " * (i % 5) for i in range(40)}
every |= {"rare": "the refund for a lost card " + "is on its way " * 9, "common": "the the the the the the"}
check("one rare word beats a very common one", search(build(every), "the refund")[0][0], "rare")
check("three results, unless you ask for more", len(search(build(every), "the")), 3)
check("and ten if you do", len(search(build(every), "the", k=10)), 10)

many = {f"n{i}": f"page {i} about nothing" for i in range(500)} | {"hit": "a refund"}
index, lengths = build(many)
watched = Lengths(lengths)
check("a search for: refund, in 501 pieces", [name for name, _ in search((index, watched), "refund")], ["hit"])
check("it looked up the length of a few pieces, and not of all", watched.asked < 20, True)
