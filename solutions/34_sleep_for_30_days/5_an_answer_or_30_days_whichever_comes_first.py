# Exercise 34.5: An answer or 30 days, whichever comes first (about 40 minutes)
#
# Build the engine for a job that waits for a message or a time, and that can be put away
# and run again by any process.
#
# A workflow is a generator function. It yields one of these, and gets the result back:
#
# - `("do", name)`: call `actions[name]()`, once in the whole life of the job. The
#   result is what it returned.
# - `("wait", name, seconds)`: wait for a message with that name, for so many seconds at
#   most. The result is the message's value, or `None` if the time ran out.
#
# `advance(workflow, actions, history, messages, now)` runs the job from the top as far as
# it can get. It returns `("waiting", due)`, where `due` is when the wait ends, or
# `("finished", value)`, where `value` is what the workflow returned.
#
# - `history` is a list, and it's empty at first. Add to it and change it as you like,
#   but only with plain data: numbers, strings, `None`, lists and dicts. Between two calls
#   it's saved as JSON and loaded again, and nothing else is kept.
# - `messages` is a list of `(at, name, value)`, in the order in which they came, with
#   everything up to `now`. A message counts if it came at or before the end of the wait,
#   even if you only see it later, and even if it came before the wait began. If there are
#   several, the first one counts.
# - The length of a wait counts from the `now` at which the job first got there.
# - Once a wait has ended, its result never changes, whatever turns up in `messages`
#   afterwards.


def advance(workflow, actions, history, messages, now):
    steps, result, n = workflow(), None, 0
    while True:
        try:
            step = steps.send(result)
        except StopIteration as end:
            return "finished", end.value
        kind, name = step[:2]
        if n == len(history):  # it's here for the first time
            if kind == "do":
                history.append({"result": actions[name]()})
            else:
                history.append({"due": now + step[2]})
        event = history[n]
        if "result" not in event:  # a wait that's still open
            due = event["due"]
            came = [value for at, called, value in messages
                    if called == name and at <= due]
            if came:
                event["result"] = came[0]
            elif now >= due:
                event["result"] = None
            else:
                return "waiting", due
        result = event["result"]
        n += 1


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json

DAY = 86_400


def chase():
    yield "do", "ask"
    document = yield "wait", "document", 30 * DAY
    if document is None:
        yield "do", "remind"
        document = yield "wait", "document", 14 * DAY
    if document is None:
        yield "do", "close"
        return "closed"
    yield "do", "thank"
    return document


class Job:
    """One job, whose process never lives for longer than one call."""

    def __init__(self, workflow, **answers):
        self.workflow, self.saved, self.messages, self.did = workflow, "[]", [], []
        self.answers = answers

    def do(self, name):
        def action():
            self.did.append(name)
            return self.answers.get(name)
        return action

    def at(self, day, *new):
        self.messages += [(int(when * DAY), name, value) for when, name, value in new]
        history = json.loads(self.saved)
        names = ("ask", "remind", "close", "thank", "price", "pay", "refuse")
        got = advance(self.workflow, {name: self.do(name) for name in names}, history, list(self.messages), int(day * DAY))
        self.saved = json.dumps(history)
        return got


job = Job(chase)
check("on day 0 it asks, and waits until day 30", (job.at(0), job.did), (("waiting", 30 * DAY), ["ask"]))
check("a deploy on day 3 changes nothing", (job.at(3), job.did), (("waiting", 30 * DAY), ["ask"]))
check("the document comes on day 12", (job.at(12, (12, "document", "a photo")), job.did), (("finished", "a photo"), ["ask", "thank"]))
check("run again, it does nothing twice", (job.at(13), job.did), (("finished", "a photo"), ["ask", "thank"]))

job = Job(chase)
job.at(2)
check("it began on day 2, so on day 31 it still waits", job.at(31), ("waiting", 32 * DAY))
check("on day 32 it reminds, and waits for 14 more", (job.at(32), job.did), (("waiting", 46 * DAY), ["ask", "remind"]))
check("a late answer is still an answer to the second wait", (job.at(40, (39, "document", "a scan")), job.did), (("finished", "a scan"), ["ask", "remind", "thank"]))
check("and on a replay the first wait still ended with nothing", (job.at(41), job.did), (("finished", "a scan"), ["ask", "remind", "thank"]))

job = Job(chase)
job.at(0)
check("nothing ran for 33 days, and the document came on day 29", (job.at(33, (29, "document", "a letter")), job.did), (("finished", "a letter"), ["ask", "thank"]))

job = Job(chase)
job.at(0)
check("the same, and it came on day 31, after the end of the first wait", (job.at(33, (31, "document", "a letter")), job.did), (("finished", "a letter"), ["ask", "remind", "thank"]))

job = Job(chase)
job.at(0)
check("a message at the last second counts", (job.at(30, (30, "document", "just")), job.did), (("finished", "just"), ["ask", "thank"]))

job = Job(chase)
job.at(0)
check("other messages don't end the wait", job.at(5, (4, "complaint", "too slow")), ("waiting", 30 * DAY))
check("and the first of two counts", job.at(9, (8, "document", "one"), (8.5, "document", "two")), ("finished", "one"))

job = Job(chase)
for day in (0, 30, 44):
    got = job.at(day)
check("no answer at all", (got, job.did), (("finished", "closed"), ["ask", "remind", "close"]))
check("a document that comes after that changes nothing", (job.at(50, (49, "document", "late")), job.did), (("finished", "closed"), ["ask", "remind", "close"]))


def payment():
    price = yield "do", "price"
    approved = yield "wait", "approved", 3 * DAY
    if approved is False or approved is None:
        yield "do", "refuse"
        return approved
    yield "do", "pay"
    return price


job = Job(payment, price=40)
job.at(0)
check("a no is an answer too, and it isn't the same as silence", (job.at(1, (1, "approved", False)), job.did), (("finished", False), ["price", "refuse"]))
job = Job(payment, price=40)
check("it came before the wait began", (job.at(2, (1, "approved", True)), job.did), (("finished", 40), ["price", "pay"]))
job = Job(payment)
job.at(0)
check("an action may return nothing, and still runs once", (job.at(1), job.did), (("waiting", 3 * DAY), ["price"]))
