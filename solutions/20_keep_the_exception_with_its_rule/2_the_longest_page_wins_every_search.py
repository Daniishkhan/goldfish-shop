# Exercise 20.2: The longest page wins every search (about 10 minutes)
#
# This search has all the parts of BM25, and yet the page of terms comes first whenever it
# has the word at all. One line is wrong. Find it, and fix that line.
#
# A page of average length should be treated as it is now. A longer one should have to say
# a word more often for the same credit, and a shorter one less often.

import math


def score(question, page, pages, k1=1.2, b=0.75):
    """page is a list of words, and pages is all of them."""
    average = sum(len(p) for p in pages) / len(pages)
    length = 1 - b + b * len(page) / average
    total = 0
    for word in question:
        n = sum(word in p for p in pages)
        others = len(pages) - n
        rare = math.log(1 + (others + 0.5) / (n + 0.5))
        times = page.count(word)
        total += rare * times / (times + k1 * length)
    return total


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def ranking(question, pages, **settings):
    split = {name: text.split() for name, text in pages.items()}
    scores = {name: score(question.split(), page, list(split.values()), **settings) for name, page in split.items()}
    return sorted(scores, key=scores.get, reverse=True), {name: round(s, 3) for name, s in scores.items()}


filler = "we may change this page at any time and will tell you by post when we do so"
pages = {
    "terms": " ".join(["a refund goes to your card", *[filler] * 12, "a refund needs a bill and roaming ends abroad"]),
    "refunds": "ask for a refund in the app",
    "roaming": "roaming in Oman costs two dollars a day",
    "shops": "our shops open at ten " + filler,
}
check("a search for: refund", ranking("refund", pages)[0][0], "refunds")
check("a search for: roaming", ranking("roaming", pages)[0][0], "roaming")
check("a page without the word scores", ranking("refund", pages)[1]["shops"], 0)

same = {"one": "plan a b c", "two": "plan plan d e", "three": "f g h i"}
check("pages of the same length: saying it twice helps a little", ranking("plan", same)[1], {"one": 0.214, "two": 0.294, "three": 0})

uneven = {"short": "plan a", "long": "plan b c d e f", "other": "g h i j"}
check("one mention each, in 2 words and in 6", ranking("plan", uneven)[1], {"short": 0.269, "long": 0.177, "other": 0})
check("with b = 0, length doesn't matter", ranking("plan", uneven, b=0)[1], {"short": 0.214, "long": 0.214, "other": 0})

wordy = {"long": "plan plan plan plan plan plan b c d e f g", "short": "plan a", "other": "h i j k"}
check("a long page can still win, if it's really about it", ranking("plan", wordy)[0][0], "long")
