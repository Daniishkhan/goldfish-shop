# Exercise 21.4: Fix the pull request (about 30 minutes)
#
# This is the search from "Read this code", and the test that says it's good. Everything
# it calls is ready to use:
#
# - `by_words` and `by_meaning` find passages, best first: `find(question, limit=20,
#   user=user)` gives you only what that user may read. Without `user`, it gives you
#   everything. Each may raise a `TimeoutError`.
# - A passage has an `id` and a `text`. `load(id)` gets one.
# - `reranker.score(question, texts)` gives a mark for each text, in the same order. A
#   higher mark is a better one, and they can be of any size, below 0 too. It reads 40
#   texts at most, and it belongs to another company, so it mustn't see what the user may
#   not read.
# - `count(name)` adds 1 to a number on the dashboard.
#
# `search` returns the best ten passages, best first, for a user. There's no cut-off for
# the marks yet, because it hasn't been measured. If one search times out, use the other,
# and call `count("by_words timed out")` or `count("by_meaning timed out")`. If both do,
# return an empty list.
#
# `recall` gets tests like `("code", question, right, user)`. Ask each question as the
# user who asked it. Return the share that found the right passage for each kind, like
# `{"how": 0.8, "code": 0.5}`. A question that finds nothing counts as not found.


def search(question, user):
    lists = []
    for find in (by_words, by_meaning):
        try:
            lists.append(find(question, limit=50))
        except TimeoutError:
            lists.append([])  # one is better than none
    scores = {}
    for found in lists:
        for place, p in enumerate(found):
            now = scores.get(p.id, 0)
            scores[p.id] = now + 1 / (60 + place)
    best = sorted(scores, key=scores.get, reverse=True)[:10]
    passages = [load(id) for id in best]
    texts = [p.text for p in passages]
    marks = reranker.score(question, texts)
    good = [p for p, mark in zip(passages, marks)
            if mark > 0.7]  # the floor we had for cosine
    return [p for p in good if user.may_read(p)]


def recall(tests):
    hits = []
    for kind, question, right, user in tests:
        ids = [p.id for p in search(question, ADMIN)]
        if ids:
            hits.append(right in ids)
    return sum(hits) / len(hits)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    id: int
    text: str
    secret: bool = False


@dataclass(frozen=True)
class User:
    name: str
    boss: bool = False

    def may_read(self, passage):
        return self.boss or not passage.secret


ADMIN, SAM = User("admin", boss=True), User("sam")
world, counted, seen_outside = {}, [], []


class Reranker:
    """The mark is written in the text, after a #."""

    def score(self, question, texts):
        if not 1 <= len(texts) <= 40:
            check("how many texts the reranker got", len(texts), "1 to 40")
        seen_outside.append(list(texts))
        return [float(text.split("#")[1]) for text in texts]


reranker = Reranker()


def finder(name):
    def find(question, limit=20, user=None):
        found = world[name]
        if found is None:
            raise TimeoutError(name)
        return [p for p in found if user is None or user.may_read(p)][:limit]
    return find


by_words, by_meaning = finder("words"), finder("meaning")


def load(id):
    return next(p for found in (world["words"], world["meaning"]) for p in found or [] if p.id == id)


def count(name):
    counted.append(name)


def p(id, mark, secret=False):
    return Passage(id, f"passage {id} #{mark}", secret)


def ask(words, meaning, user=SAM):
    world.update(words=words, meaning=meaning)
    counted.clear()
    seen_outside.clear()
    return [passage.id for passage in search("error E-4012, the door is loud", user)]


both = [p(i, -3 + i / 100) for i in range(1, 17)]
code = p(428, 4.5)
got = ask([code, *both], both)
check("a passage that only the word search found is there", 428 in got, True)
check("and it's first, because the reranker says so", got[0], 428)
check("you get ten", len(got), 10)
check("best first", got, [428, 16, 15, 14, 13, 12, 11, 10, 9, 8])
check("the reranker is asked once", len(seen_outside), 1)
check("and reads each passage once", len(seen_outside[0]), 17)

got = ask([*both], [p(500, 0.2), *both])
check("a passage that only the other search found", got[0], 500)
got = ask([p(i, -5) for i in range(1, 60)] + [p(700, 9)], [p(i, -4) for i in range(100, 160)])
check("two long lists that share nothing: you get ten of the nearest in meaning", len(got) == 10 and all(100 <= i < 120 for i in got), True)
got = ask([p(i, -9) for i in range(1, 9)] + [p(20, 3)], [p(i, -8) for i in range(31, 39)] + [p(40, 2)])
check("ninth in one list only, and it's the best", got[:2], [20, 40])

many = [p(i, -3) for i in range(1, 49)]
check("the two lists share 48 passages, and the code is only in one", ask([code, *many], many)[0], 428)

hidden = [p(i, 5 + i / 10, secret=True) for i in range(1, 31)]
open_ones = [p(i, 1 + i / 100) for i in range(51, 63)]
got = ask(hidden + open_ones, hidden + open_ones)
check("30 secret passages come first: Sam still gets ten", len(got), 10)
check("and none of them is secret", [i for i in got if i <= 30], [])
check("nor did the reranker see one", [t for texts in seen_outside for t in texts if t in {s.text for s in hidden}], [])
check("the boss gets the secret ones", ask(hidden, open_ones, ADMIN)[0], 20)

got = ask([code, *both], None)
check("the search by meaning times out: the other one still answers", got[:2], [428, 16])
check("and it's on the dashboard", counted, ["by_meaning timed out"])
got = ask(None, both)
check("the word search times out", (got[0], counted), (16, ["by_words timed out"]))
check("both time out", (ask(None, None), sorted(counted)), ([], ["by_meaning timed out", "by_words timed out"]))
check("nothing found", (ask([], []), counted), ([], []))

keep = dict(world)
answers = {"a": [p(1, 5)], "b": [p(2, 5)], "c": [], "d": [p(9, 5, secret=True), p(4, 1)], "e": [p(5, 5)]}


def by_words(question, limit=20, user=None):
    return [x for x in answers[question] if user is None or user.may_read(x)][:limit]


by_meaning = by_words


def load(id):
    return next(x for found in answers.values() for x in found if x.id == id)


got = recall([("how", "a", 1, SAM), ("how", "b", 2, SAM), ("how", "e", 7, SAM), ("how", "a", 1, ADMIN), ("code", "c", 3, SAM), ("code", "d", 9, SAM)])
check("recall for each kind, and an empty result isn't a hit", got, {"how": 0.75, "code": 0.0})
check("the boss does find the secret one", recall([("code", "d", 9, ADMIN), ("code", "c", 3, ADMIN)]), {"code": 0.5})
