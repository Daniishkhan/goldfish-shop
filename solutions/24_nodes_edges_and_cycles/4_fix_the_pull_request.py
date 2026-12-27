# Exercise 24.4: Fix the pull request (about 30 minutes)
#
# This is the code from "Read this code". The checks below are a bad Monday.
#
# What you have to work with:
#
# - `bank.wrong_amounts(case, draft)` returns a list of the amounts that don't match the
#   records. An empty list is good. It raises `TimeoutError` when it's too slow, and then
#   you don't know.
# - `writer.write(case, notes)` writes a draft. `notes` is what the reviewer said about
#   the last one, and an empty text for the first. `writer.polish(draft)` returns another
#   wording, and it can get things wrong too.
# - `reviewer.read(draft)` answers `Approved`, or `Not approved: ` and a reason, or
#   `Refused: ` and a reason. Capital letters vary, and so do spaces around it. Only an
#   answer that is `approved` and nothing else is a yes.
# - `post(case_id, draft)` sends the letter, and `desk(case_id, draft, notes)` gives it
#   to a person, with the last draft and the reviewer's last answer. The pull request
#   never calls `desk`.
#
# Every complaint ends in exactly one of those two. The text that's posted has to be one
# that both checks have passed. Write at most `MAX_DRAFTS` drafts, and send the last one
# if it's good. The runner is ready to use, below the line.

MAX_DRAFTS = 5


def answer(case, bank, writer, reviewer, post, desk):
    def write(state):
        draft = writer.write(state["case"], state["notes"])
        return {"draft": draft, "drafts": state["drafts"] + 1}

    def facts(state):
        try:
            wrong = bank.wrong_amounts(case, state["draft"])
        except TimeoutError:
            return {}  # the old approval is for another text
        return {} if wrong else {"facts_ok": state["draft"]}

    def policy(state):
        reply = reviewer.read(state["draft"])
        ok = reply.strip().lower() == "approved"
        return {"notes": reply,
                "policy_ok": state["draft"] if ok else None}

    def polish(state):
        return {"draft": writer.polish(state["draft"])}

    def send(state):
        post(case["id"], state["draft"])
        return {"sent": True}

    def person(state):
        desk(case["id"], state["draft"], state["notes"])
        return {"sent": False}

    def after_policy(state):
        draft = state["draft"]
        if state["facts_ok"] == draft == state["policy_ok"]:
            return "good"
        if state["drafts"] >= MAX_DRAFTS:
            return "stuck"
        return "again"

    nodes = {"write": write, "facts": facts,
             "policy": policy, "polish": polish,
             "send": send, "person": person}
    edges = {
        "write": "polish",
        "polish": "facts",
        "facts": "policy",
        "policy": (after_policy,
                   {"good": "send", "again": "write",
                    "stuck": "person"}),
        "send": END,
        "person": END,
    }
    state = {"case": case, "notes": "", "drafts": 0,
             "facts_ok": None, "policy_ok": None}
    return run(nodes, edges, state, "write", limit=50)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re

# ---- The chapter's runner ----
END = "end"


class TooManySteps(Exception):
    pass


def run(nodes, edges, state, start, limit=50):
    """An edge is a name, or a function and a dict of where its answers lead. The function gets a copy of the state."""
    name = start
    for _ in range(limit):
        state = state | nodes[name](state)
        edge = edges[name]
        if not isinstance(edge, str):
            choose, ways = edge
            edge = ways[choose(dict(state))]
        if edge == END:
            return state
        name = edge
    raise TooManySteps(f"{limit} steps, and next is {name!r}")


# ---- A bad Monday ----
class Bank:
    """The records say $410. It's too slow on the look-ups in `slow`, counted from 1."""

    def __init__(self, slow=()):
        self.slow, self.asked, self.passed = slow, 0, set()

    def wrong_amounts(self, case, draft):
        self.asked += 1
        if self.asked in self.slow:
            raise TimeoutError
        wrong = [a for a in re.findall(r"\$[\d,]*\d", draft) if a != "$410"]
        if not wrong:
            self.passed.add(draft)
        return wrong


class Writer:
    """Writes the next draft in the list, and the last one again and again."""

    def __init__(self, drafts, polish=lambda draft: draft):
        self.drafts, self.polish, self.notes = drafts, polish, []

    def write(self, case, notes=""):
        self.notes.append(notes)
        return self.drafts[min(len(self.notes), len(self.drafts)) - 1]


class Reviewer:
    def __init__(self, say):
        self.say, self.passed = say, set()

    def read(self, draft):
        reply = self.say(draft)
        if reply.strip().lower() == "approved":
            self.passed.add(draft)
        return reply


def careful(draft):
    if "never" in draft:
        return "Not approved: don't say never."
    return "Refused: it names an employee." if "Sam" in draft else " APPROVED\n"


def monday(drafts, slow=(), say=careful, polish=lambda draft: draft):
    bank, writer, reviewer, posted, desk = Bank(slow), Writer(drafts, polish), Reviewer(say), [], []
    try:
        answer({"id": 4107, "text": "Where is my refund?"}, bank, writer, reviewer, lambda *a: posted.append(a), lambda *a: desk.append(a))
    except TooManySteps as error:
        check("the runner's own limit is only for bugs", f"stopped: {error}", "it never gets there")
    unchecked = [text for _, text in posted if text not in bank.passed or text not in reviewer.passed]
    return posted, desk, writer, unchecked


GOOD, WRONG, NEVER, SAM = "We owe you $410.", "We owe you $4,100.", "We owe you $410. It will never happen again.", "Sam owes you $410."

posted, desk, writer, _ = monday([GOOD])
check("a quiet day: posted", posted, [(4107, GOOD)])
check("and with a person", desk, [])
check("drafts written", len(writer.notes), 1)

posted, desk, writer, _ = monday([SAM, GOOD])
check("refused once: posted", posted, [(4107, GOOD)])
check("the writer was told why", writer.notes, ["", "Refused: it names an employee."])

posted, desk, writer, _ = monday([NEVER, GOOD])
check('the reviewer said "Not approved": posted', posted, [(4107, GOOD)])

posted, desk, writer, _ = monday([GOOD], say=lambda draft: "Approved? Not by me: it's too cold.")
check("an answer that isn't a clear yes: posted", posted, [])
check("with a person", len(desk), 1)

posted, desk, writer, _ = monday([SAM])
check("never approved: posted", posted, [])
check("with a person, and why", desk, [(4107, SAM, "Refused: it names an employee.")])
check("after this many drafts", len(writer.notes), 5)

posted, desk, writer, _ = monday([SAM, SAM, SAM, SAM, GOOD])
check("approved on the last draft that's allowed: posted", posted, [(4107, GOOD)])
check("and with a person", desk, [])

posted, desk, writer, _ = monday([WRONG])
check("the amount is always wrong: posted", posted, [])
check("with a person", len(desk), 1)

posted, desk, writer, _ = monday([NEVER, WRONG, GOOD], slow=[2])
check("the look-up times out on the second draft: posted", posted, [(4107, GOOD)])

posted, desk, writer, _ = monday([NEVER, WRONG], slow=range(2, 99))
check("it times out from then on: posted", posted, [])
check("with a person", len(desk), 1)

posted, desk, writer, _ = monday([GOOD], slow=range(1, 99))
check("it times out every time, from the first draft: posted", posted, [])
check("with a person", len(desk), 1)

posted, desk, writer, unchecked = monday([GOOD], polish=lambda draft: draft.replace("$410", "$4,100"))
check("polishing breaks the amount: posted without both checks", unchecked, [])
check("so it's with a person", len(desk), 1)

posted, desk, writer, unchecked = monday([GOOD], polish=lambda draft: draft + " Yours, the bank")
check("polishing changes the words: posted without both checks", unchecked, [])
check("and what was posted", posted, [(4107, GOOD + " Yours, the bank")])
