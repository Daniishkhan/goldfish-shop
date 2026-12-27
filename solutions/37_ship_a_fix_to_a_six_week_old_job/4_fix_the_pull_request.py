# Exercise 37.4: Fix the pull request (about 30 minutes)
#
# This is the new version of the pension job from "Read this code". Below the line there's
# a copy of the code that's running today, `transfer_today`, and jobs that have been going
# for weeks on it.
#
# Fix the five faults. The rules:
#
# - No job that's running today may stop, and both new steps have to reach it at its
#   next weekly wake-up: `still_wanted`, before anything else in the week, and
#   `score_risk`, just before `read_reply`.
# - A state that was written by today's code has no `firm_after`. Use 3.
# - Whatever a member has asked for has to reach `move_money`, whichever run it was said
#   in.
#
# The engine works like the chapter's. `yield "messages", job` gives you the texts that
# are still unread, as a list, and marks them as read. Messages belong to the job, so one
# that's unread when a run closes is there for the next run. It doesn't stop you from
# closing. `yield "patched", name` gives you `True` or `False`, and remembers.
# `Again(state)` closes this history and opens a new one.


def transfer(job, state):
    letters = state["letters"]
    firm_after = state.get("firm_after", 3)
    half = state.get("half", False)
    for week in range(1, 5):
        if (yield "patched", f"still-wanted-{week}"):
            if not (yield "still_wanted", job):
                return "cancelled"
        if "only half" in (yield "messages", job):
            half = True
        risk = 0
        if (yield "patched", f"score-risk-{week}"):
            risk = yield "score_risk", job
        reply = yield "read_reply", job
        if reply == "yes":
            if risk > 70:
                yield "ask_a_person", job
            return (yield "move_money", job, half)
        firm = letters >= firm_after
        yield "remind", job, firm
        letters += 1
        yield "wait_a_week", job
    notes = yield "summarise", job
    return Again({"notes": notes, "letters": letters,
                  "firm_after": firm_after, "half": half})


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


def transfer_today(job, state):
    letters = state["letters"]
    half = state.get("half", False)
    for week in range(1, 5):
        if "only half" in (yield "messages", job):
            half = True
        reply = yield "read_reply", job
        if reply == "yes":
            return (yield "move_money", job, half)
        yield "remind", job
        letters += 1
        yield "wait_a_week", job
    notes = yield "summarise", job
    return Again({"notes": notes, "letters": letters, "half": half})


class Mismatch(Exception):
    pass


class Again:
    def __init__(self, state):
        self.state = json.loads(json.dumps(state))


class Job:
    """One job, its runs, and the world around it."""

    def __init__(self, letters=0, risk=10, **state):
        self.state, self.history, self.runs = {"letters": letters, **state}, [], 1
        self.box, self.wanted, self.reply, self.risk = [], True, "not yet", risk
        self.did, self.end, self.now = [], None, False

    def step(self, name, *args):
        if name == "messages":
            texts, self.box = self.box, []
            return texts
        if name != "wait_a_week":
            self.did.append((name, *args[1:]))
        return {"still_wanted": self.wanted, "score_risk": self.risk, "read_reply": self.reply, "summarise": "a model's notes", "move_money": "moved", "ask_a_person": "fine"}.get(name)

    def run(self, code):
        steps, result, at, told = code("812", dict(self.state)), None, 0, {}
        while True:
            try:
                name, *args = steps.send(result)
            except StopIteration as end:
                return end.value
            if name == "patched":
                note = ("patched", args[0])
                if args[0] not in told:
                    if at == len(self.history):
                        self.history.append(note)
                    told[args[0]] = self.history[at] == note
                    at += told[args[0]]
                result = told[args[0]]
                continue
            if at < len(self.history):
                if self.history[at][0] != name:
                    raise Mismatch(f"step {at + 1} was {self.history[at][0]}, and the code asks for {name}")
                result = self.history[at][1]
            else:
                if name == "wait_a_week" and not self.now:
                    return "asleep"
                if name == "wait_a_week":
                    self.now = False
                result = self.step(name, *args)
                self.history.append((name, result))
            at += 1

    def wake(self, code=None):
        """One week. It says what was really done, or why it stopped."""
        code = code or transfer
        self.did, self.now = [], bool(self.history)
        try:
            while isinstance(end := self.run(code), Again):
                self.state, self.history, self.runs = end.state, [], self.runs + 1
        except Mismatch as error:
            return f"it stops: {error}"
        except KeyError as error:
            return f"it stops: the state has no {error}"
        self.end = None if end == "asleep" else end
        return self.did


ROUND = ["still_wanted", "score_risk", "read_reply", "remind"]


def names(did):
    return did if isinstance(did, str) else [name for name, *_ in did if name != "summarise"]


new = Job(firm_after=3)
check("a new job, week 1", names(new.wake()), ROUND)
check("week 2", names(new.wake()), ROUND)

for weeks in (1, 2, 3, 4, 6):
    job = Job(letters=0)
    for _ in range(weeks):
        job.wake(transfer_today)
    check(f"a job that's {weeks} weeks old: its next week", names(job.wake()), ROUND)
    check("and the week after", names(job.wake()), ROUND)

job = Job()
for _ in range(2):
    job.wake(transfer_today)
job.wake()
job.wanted, job.reply = False, "yes"
check("the member of an old job cancels, and then the yes comes", names(job.wake()), ["still_wanted"])
check("so the job ends with", job.end, "cancelled")

job = Job(risk=90)
job.wake(transfer_today)
job.reply = "yes"
check("an old job with a high risk", names(job.wake()), ["still_wanted", "score_risk", "read_reply", "ask_a_person", "move_money"])
job = Job(firm_after=3, risk=70)
job.reply = "yes"
check("a risk of exactly 70 doesn't need a person", names(job.wake()), ["still_wanted", "score_risk", "read_reply", "move_money"])


def letters(job, weeks):
    did = [step for _ in range(weeks) for step in job.wake()]
    return [firm for name, *rest in did if name == "remind" for firm in rest]


check("a new job's letters turn firm after three", letters(Job(firm_after=3), 6), [False] * 3 + [True] * 3)
check("after five, if its state says so, in the next run too", letters(Job(firm_after=5), 7), [False] * 5 + [True] * 2)
job = Job()
for _ in range(2):
    job.wake(transfer_today)
check("an old job has sent two, so there's one friendly one left", letters(job, 3), [False, True, True])


def moved(when, weeks, begin=0, code=None):
    """The member says "only half" before (or while it sleeps, after) week `when`. What does move_money get?"""
    job = Job() if begin else Job(firm_after=3)
    for week in range(1, weeks + 1):
        if week == when:
            job.box.append("only half")
        if week == weeks:
            job.reply = "yes"
        did = job.wake(transfer_today if week <= begin else None)
    return did[-1] if isinstance(did, list) else did


check("nothing was asked, so all of it moves", moved(0, 6), ("move_money", False))
check("\"only half\", in the same run", moved(2, 3), ("move_money", True))
check("in the run before", moved(2, 6), ("move_money", True))
check("two runs before", moved(2, 10), ("move_money", True))
check("in the week in which a run closes", moved(5, 5), ("move_money", True))
check("in that week, and the yes comes later", moved(5, 7), ("move_money", True))
check("on today's code, and then the deploy", moved(2, 7, begin=3), ("move_money", True))
