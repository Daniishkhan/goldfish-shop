# Exercise 20.4: Fix the pull request (about 35 minutes)
#
# This is the search from "Read this code", and on Monday it gets 8,000 documents. Fix the
# six that you can't ship. The slow line may stay as it is.
#
# Two functions are ready, below the line. `words(text)` gives the words, in lower case
# and without punctuation. `paragraphs(text)` gives a list of `(headings, paragraph)`,
# where the headings are one string, like `"Refund policy > Money back"`.
#
# - `add(doc, text)` puts a document in. If that document is in there already, the new
#   version replaces it. `add(doc, "")` takes it out.
# - `find(question, k=3)` ranks the paragraphs with BM25. The words of a paragraph's
#   headings count as part of it. It returns the sections of the best `k` paragraphs, best
#   first, and each section only once, so there may be fewer than `k`. A section is every
#   paragraph of one document that has the same headings.
# - Each result is a dict: `{"doc": "refunds", "path": "Refund policy > Money back",
#   "text": "…"}`. `text` has the section's paragraphs as they were written, in order,
#   with `"\n"` between them. The headings are only in `path`.
# - A paragraph that has none of the question's words doesn't count, so the list can be
#   empty.

import math


class PolicySearch:
    def __init__(self):
        self.pieces = []  # (doc, path, text)

    def add(self, doc, text):
        others = [p for p in self.pieces if p[0] != doc]
        new = [(doc, *found) for found in paragraphs(text)]
        self.pieces = others + new

    def find(self, question, k=3):
        bags = [words(f"{path} {text}")
                for _, path, text in self.pieces]
        if not bags:
            return []
        average = sum(len(bag) for bag in bags) / len(bags)
        scores = [0] * len(bags)
        for word in words(question):
            df = sum(word in bag for bag in bags)
            idf = math.log(1 + (len(bags) - df + 0.5)
                           / (df + 0.5))
            for i, bag in enumerate(bags):
                tf = bag.count(word)
                size = 0.25 + 0.75 * len(bag) / average
                scores[i] += idf * tf / (tf + 1.2 * size)
        found = [i for i in range(len(bags)) if scores[i] > 0]
        found.sort(key=scores.__getitem__, reverse=True)
        sections = dict.fromkeys(self.pieces[i][:2]
                                 for i in found[:k])
        return [self.section(*place) for place in sections]

    def section(self, doc, path):
        text = "\n".join(p[2] for p in self.pieces
                         if p[:2] == (doc, path))
        return {"doc": doc, "path": path, "text": text}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re


def words(text):
    """The words, in lower case and without punctuation."""
    return re.findall(r"\w+", text.lower())


def paragraphs(text):
    """A list of (headings, paragraph). One paragraph is one line."""
    path, found = [], []
    for line in text.splitlines():
        if line.startswith("#"):
            marks, title = line.split(" ", 1)
            path = path[: len(marks) - 1] + [title]
        elif line:
            found.append((" > ".join(path), line))
    return found


REFUNDS = """# Refund policy
## Money back
You can get a refund within 30 days of your first payment.
We pay it to the Card that was charged.
None of this applies to plans that are paid once a year.
## Phones
A phone can come back within 14 days, in its box."""
ANNUAL = """# Annual plan
## Price
The annual plan costs $240.
## Change or cancel
You can change your annual plan once a year.
If you cancel, the plan runs until its last day."""
SHOPS = """# Shops
We are open from ten until ten.
You can park behind the shop."""
MONEY = "You can get a refund within 30 days of your first payment.\nWe pay it to the Card that was charged.\nNone of this applies to plans that are paid once a year."


def new(**docs):
    search = PolicySearch()
    for doc, text in docs.items():
        search.add(doc, text)
    return search


def tried(what):
    """What it returns, or the error that it stopped with."""
    try:
        return what()
    except Exception as error:
        return f"{type(error).__name__}: {error}"


def docs(results):
    """Which documents and sections, whatever else came back."""
    if not isinstance(results, list) or not all(isinstance(r, dict) for r in results):
        return results
    return [f"{r.get('doc')}: {r.get('path')}" for r in results]


one = new(refunds=REFUNDS, annual=ANNUAL, shops=SHOPS)
check("a refund: the first result", tried(lambda: one.find("refund within 30 days", k=1)), [{"doc": "refunds", "path": "Refund policy > Money back", "text": MONEY}])
got = tried(lambda: one.find("Can I get a refund on my annual plan?"))
check("the annual plan's exception gets to the model", "None of this applies" in str(got), True)
check("capitals and a question mark change nothing", tried(lambda: docs(one.find("PHONE?", k=1))), ["refunds: Refund policy > Phones"])
check("a word that's only in a heading finds its section", tried(lambda: docs(one.find("change policy", k=9)))[-1:], ["refunds: Refund policy > Phones"])
check("two good paragraphs from one section: it comes once", tried(lambda: docs(one.find("cancel", k=2))), ["annual: Annual plan > Change or cancel"])
check("the best section comes first", tried(lambda: docs(one.find("Can I park behind the shop and cancel?", k=2))), ["shops: Shops", "annual: Annual plan > Change or cancel"])
check("no word matches", tried(lambda: one.find("zebra")), [])
check("only the words that are there count", tried(lambda: docs(one.find("zebra parking, park"))), ["shops: Shops"])
check("nothing in there yet", tried(lambda: PolicySearch().find("refund")), [])

one.add("refunds", REFUNDS.replace("30 days", "20 days"))
got = tried(lambda: docs(one.find("refund", k=9)))
check("a new version: the old one is gone", ("30 days" in str(one.find("refund", k=9)), "20 days" in str(one.find("refund", k=9))), (False, True))
check("and the others are still there", tried(lambda: docs(one.find("park", k=1))), ["shops: Shops"])
one.add("refunds", "")
check("a document that was taken out", "refunds" in str(tried(lambda: docs(one.find("refund phone", k=9)))), False)

lands = new(oman=REFUNDS, egypt=REFUNDS.replace("30 days", "10 days"), shops=SHOPS)
got = tried(lambda: lands.find("refund within 10 days", k=1))
check("two countries with the same headings: only one of them", [r["text"].count("refund") for r in got] if isinstance(got, list) and got and isinstance(got[0], dict) else got, [1])
check("and it's the right one", tried(lambda: docs(lands.find("refund within 10 days", k=1))), ["egypt: Refund policy > Money back"])

plans = new(
    a="# Plans\nThis plan is for one phone.",
    b="# Plans\nThis plan is for a family.",
    c="# Plans\nThis plan is for a firm.",
    d="# Other\nAsk in a shop for a form.",
)
check("a word that's in most of the pieces doesn't count against them", tried(lambda: docs(plans.find("plan for a family", k=1))), ["b: Plans"])
check("even when it's the only word that matches", len(tried(lambda: plans.find("plan", k=3))), 3)

wordy = "We may change this at any time, and we will tell you by post when we do. " * 9
long = new(terms=f"# Terms\nA deposit is held. {wordy}A deposit ends.", deposit="# Deposit\nYour deposit comes back in May.", shops=SHOPS)
check("a long page doesn't win for being long", tried(lambda: docs(long.find("deposit", k=1))), ["deposit: Deposit"])
echo = new(ad="# Offers\n" + "Roaming! " * 9 + "Ask us.", pass_="# Roaming\nA pass has no refund once it's used.", shops=SHOPS)
check("nor an advert for saying it nine times", tried(lambda: docs(echo.find("roaming refund", k=1))), ["pass_: Roaming"])
