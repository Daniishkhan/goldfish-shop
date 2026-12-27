# Exercise 57.2: The answer that was meant for a colleague (about 10 minutes)
#
# To save money, the railway keeps its answers and gives them out again when the same
# question comes back. A track engineer asks about rail clamps. A minute later a
# contractor asks the same thing, and gets the engineer's answer, from a document that
# contractors can't open.
#
# `get` is told who's asking, as a list of `groups`. The order of that list means nothing.
# It's also given `version`, a number that goes up whenever a document or a permission
# changes. An answer from before the change mustn't be used after it.
#
# Fix `get`. Two people who are in the same groups should still share an answer, or
# there's no point in keeping any.


class KeptAnswers:
    def __init__(self, ask):
        self.ask = ask  # searches and calls the model
        self.kept = {}

    def get(self, question, groups, version):
        key = (question, frozenset(groups), version)
        if key not in self.kept:
            self.kept[key] = self.ask(question, groups)
        return self.kept[key]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


paid = []


def ask(question, groups):
    paid.append(question)
    return f"answer {len(paid)}"


kept = KeptAnswers(ask)
one = kept.get("rail clamps?", ["staff", "track"], 1)
check("the same person asks again", kept.get("rail clamps?", ["staff", "track"], 1), one)
check("a colleague in the same groups", kept.get("rail clamps?", ["track", "staff"], 1), one)
check("answers paid for so far", len(paid), 1)
check("a contractor gets an answer of their own", kept.get("rail clamps?", ["contractor", "track"], 1), "answer 2")
check("so does a contractor with one group", kept.get("rail clamps?", ["contractor"], 1), "answer 3")
check("and a person in no group at all", kept.get("rail clamps?", [], 1), "answer 4")
check("another question", kept.get("signal lamps?", ["staff", "track"], 1), "answer 5")
check("two groups aren't one with a longer name", kept.get("rail clamps?", ["stafftrack"], 1), "answer 6")
check("nothing has changed, so nothing is paid for", (kept.get("rail clamps?", ["contractor"], 1), len(paid)), ("answer 3", 6))
check("a permission changes", kept.get("rail clamps?", ["contractor"], 2), "answer 7")
check("and the new answer is kept", kept.get("rail clamps?", ["contractor"], 2), "answer 7")
check("the first answer isn't changed by any of this", one, "answer 1")
