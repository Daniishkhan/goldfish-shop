# Exercise 22.5: A yes for this call, and no other (about 30 minutes)
#
# An approval usually comes late: the person was at lunch, and the agent has gone on.
# Build the desk where questions wait for their answers.
#
# `Approvals` has three methods. `now` is in seconds.
#
# - `ask(run, call)` stores the question and returns an ID, a new one each time. `run`
#   is the run's ID, and `call` looks like `{"tool": "send_email", "args": {...}}`.
# - `answer(id, person, yes)` with `now=`: a person decides. Only the first answer
#   counts, and later ones change nothing. It returns `True` if this answer was the one
#   that counted, and `False` if it wasn't, or if there's no such ID.
# - `use(id, run, call)` with `now=`: the agent wants to go ahead. It returns `True`
#   only if a person said yes to this ID, for the same run, for exactly this tool with
#   these arguments, no more than 900 seconds ago, and if that yes hasn't been used yet.
#   Then the yes is used up. In every other case it returns `False`, and nothing is used
#   up.
#
# The order of the arguments doesn't matter. What was asked has to stay what it was, even
# if the caller changes its `call` afterwards.

import json


class Approvals:
    def __init__(self):
        self.all = {}

    def ask(self, run, call):
        id = f"ask-{len(self.all) + 1}"
        self.all[id] = {"for": self.exactly(run, call)}
        return id

    def answer(self, id, person, yes, now):
        question = self.all.get(id)
        if question is None or "person" in question:
            return False
        question.update(
            person=person, yes=yes, at=now, used=False)
        return True

    def use(self, id, run, call, now):
        question = self.all.get(id, {})
        if (not question.get("yes") or question["used"]
                or now - question["at"] > 900
                or question["for"] != self.exactly(run, call)):
            return False
        question["used"] = True
        return True

    def exactly(self, run, call):
        return json.dumps([run, call], sort_keys=True)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def email(to="ann@cafe.example", text="Your chairs come on Monday"):
    return {"tool": "send_email", "args": {"to": to, "text": text}}


desk = Approvals()
a, b = desk.ask(7, email()), desk.ask(7, email())
check("two questions have two IDs", a is not None and a != b, True)
check("without an answer, it can't go ahead", desk.use(a, 7, email(), now=5), False)
check("Mia says yes", desk.answer(a, "Mia", True, now=1000), True)
check("the other question is still open", desk.use(b, 7, email(), now=1001), False)

check("another address", desk.use(a, 7, email(to="stranger@elsewhere.example"), now=1010), False)
check("another text", desk.use(a, 7, email(text="Ten invoices attached"), now=1010), False)
check("one argument more", desk.use(a, 7, {"tool": "send_email", "args": {**email()["args"], "copy_to": "x@elsewhere.example"}}, now=1010), False)
check("another tool", desk.use(a, 7, {**email(), "tool": "refund"}, now=1010), False)
check("another run", desk.use(a, 8, email(), now=1010), False)
turned = {"args": {"text": email()["args"]["text"], "to": "ann@cafe.example"}, "tool": "send_email"}
check("the same call, with its arguments in another order", desk.use(a, 7, turned, now=1900), True)
check("a yes is only good once", desk.use(a, 7, email(), now=1010), False)

check("Omar says no", desk.answer(b, "Omar", False, now=2000), True)
check("and Mia can't turn that round", desk.answer(b, "Mia", True, now=2001), False)
check("so it stays a no", desk.use(b, 7, email(), now=2002), False)

c = desk.ask(9, email())
desk.answer(c, "Mia", True, now=5000)
check("a second answer doesn't count", desk.answer(c, "Mia", True, now=5800), False)
check("so the 15 minutes run from the first", desk.use(c, 9, email(), now=5901), False)
d = desk.ask(9, email())
desk.answer(d, "Mia", True, now=0)
check("a yes given at second 0 is a yes", desk.use(d, 9, email(), now=900), True)

changing = email()
e = desk.ask(9, changing)
changing["args"]["to"] = "stranger@elsewhere.example"
desk.answer(e, "Mia", True, now=10)
check("the call was changed after the question was asked", desk.use(e, 9, changing, now=20), False)
check("the one that Mia saw is still fine", desk.use(e, 9, email(), now=20), True)

check("an ID that doesn't exist", (desk.answer("nope", "Mia", True, now=1), desk.use("nope", 9, email(), now=1)), (False, False))
one, two = Approvals(), Approvals()
f = one.ask(1, email())
one.answer(f, "Mia", True, now=0)
check("two desks don't share their answers", two.use(f, 1, email(), now=1), False)
