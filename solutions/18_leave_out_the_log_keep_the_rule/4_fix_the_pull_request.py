# Exercise 18.4: Fix the pull request (about 30 minutes)
#
# This is `context.py` from "Read this code". It builds the request for the next step, and
# the checks below are a long and unlucky job.
#
# A chat has a `goal`, `pins`, a `summary` and a `history`. In the history, `{"user": …}`
# is what a person typed, and `{"call": …, "result": …}` is a step. A result of `None`
# means that the answer hasn't come yet.
#
# Some of the chapter's functions are ready below the line. `save(files, entry)` puts a
# result into a file and returns a note about it. `problems(summary, old)` returns a list
# of what's wrong with a summary, and it's empty if all is well.
#
# - A result that's cleared is saved first, and its note takes its place. Only results
#   are cleared, and never one that's still waiting.
# - When old steps are summarised, what people typed goes to the end of `pins`, word for
#   word. What's still waiting stays in the history.
# - The last summary goes to the writer too, as `{"summary": …}` in front of the old
#   steps.
# - If the call fails, or the summary has problems, the chat stays whole and goes out as
#   it is. There's room for that, and the next step tries again.
# - If a good summary still leaves the chat over `TRIGGER`, raise `TooBig`. (The chapter
#   stops at half of it. Here it's the whole, so that there's one number to think about.)
# - The request is the goal, the pins, the summary and then the history.

TRIGGER = 150_000  # tokens. The window is 200,000
KEEP = 3


def next_request(chat, model, files):
    writer = model  # the same big model writes the summary
    for entry in chat["history"][:-KEEP]:
        if len(entry.get("result") or "") > 2_000:
            entry["result"] = save(files, entry)
    if size(chat) > TRIGGER:
        old = chat["history"][:-KEEP]
        typed = [e for e in old if "user" in e]
        steps = [e for e in old if "user" not in e]
        waiting = [e for e in steps if e["result"] is None]
        done = [e for e in steps if e["result"] is not None]
        if chat["summary"]:
            done.insert(0, {"summary": chat["summary"]})
        try:
            summary = writer.summarise(done)
            good = not problems(summary, done)
        except Exception:
            good = False
        if good:
            chat["pins"] += typed
            chat["summary"] = summary
            chat["history"] = waiting + chat["history"][-KEEP:]
            if size(chat) > TRIGGER:
                raise TooBig(f"{size(chat):,} tokens")
    return [chat["goal"], *chat["pins"], chat["summary"],
            *chat["history"]]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import re

# ---- The chapter's functions ----


class TooBig(Exception):
    """What can't be cut doesn't fit. Stop, and tell a person."""


def tokens(entry):
    """A rough count: about four letters to a token."""
    if isinstance(entry, str):
        return len(entry) // 4
    return sum(len(value or "") for value in entry.values()) // 4


def size(chat):
    """The whole request, with 8,000 for instructions and tools."""
    parts = [chat["goal"], chat["summary"], *chat["pins"], *chat["history"]]
    return 8_000 + sum(tokens(part) for part in parts)


def save(files, entry):
    """Keeps the whole result in a file. Gives a short note about it."""
    name = f"results/{len(files) + 1}.txt"
    files[name] = entry["result"]
    return f"[cleared: {len(entry['result'])} letters, saved in {name}]"


def problems(summary, old):
    """What's wrong with this summary? An empty list means nothing."""
    if len(summary.strip()) < 40:
        return ["there's hardly anything in it"]
    seen = " ".join(str(value) for e in old for value in e.values())
    names = re.findall(r"\b[a-z]+_\w+", summary)
    return [f"made up: {name}" for name in names if name not in seen]


# ---- A long and unlucky job ----
class Model:
    def __init__(self, *answers):
        self.answers, self.given = list(answers), []

    def summarise(self, old):
        self.given.append(copy.deepcopy(old))
        answer = self.answers.pop(0) if self.answers else GOOD
        if isinstance(answer, Exception):
            raise answer
        return answer


GOOD = "Reports are moving one at a time. Go on with the next one on the list."
GOAL = "Move 300 reports."


def step(n, letters=400, result=""):
    return {"call": f"load('fx_{n}')", "result": (result or f"rows of fx_{n} ") + "." * letters}


def a_chat(*history, summary="", pins=()):
    return {"goal": GOAL, "pins": list(pins), "summary": summary, "history": list(history)}


RULE, LATER = {"user": "Leave the audit tables alone until Friday."}, {"user": "And skip fx_9, it's being replaced."}
ASKED = {"call": "ask_person('May I rename RATE_DT?')", "result": None}
WORDY = {"call": "x" * 480_000, "result": "ok"}  # a very long query, so the chat is over the trigger


def there(request, entry):
    return sum(part == entry for part in request)


chat, model, files = a_chat(RULE, step(1), step(2), step(3), step(4)), Model(), {}
before = copy.deepcopy(chat)
request = next_request(chat, model, files)
check("a short chat goes out whole", [p for p in request if p], [GOAL, *before["history"]])
check("and nothing is summarised or saved", (model.given, files), ([], {}))

log = step(1, 60_000)
chat, model, files = a_chat(copy.deepcopy(log), *[step(n) for n in range(2, 6)]), Model(), {}
request = next_request(chat, model, files)
check("a big old result is in a file, whole", list(files.values()) == [log["result"]], True)
check("and the request says which", list(files)[0] in str(request), True)
next_request(chat, model, files)
check("one file, also after the next step", len(files), 1)

chat, files = a_chat(step(1), step(2), step(3, 60_000), step(4), step(5)), {}
next_request(chat, Model(), files)
check("the last three steps aren't cleared", len(files), 0)

paste = {"user": "The error was: " + "e" * 4_000}
asked = {"call": "ask_person('May I run this? " + "q" * 4_000 + "')", "result": None}
chat, files = a_chat(dict(paste), dict(asked), step(1), step(2), step(3)), {}
request = next_request(chat, Model(), files)
check("a long message from a person isn't touched", there(request, paste), 1)
check("a long question that's still open isn't answered by us", there(request, asked), 1)

FILL = [{"call": "y" * 200_000, "result": "ok"} for _ in range(3)]
chat, model = a_chat(RULE, step(1), copy.deepcopy(ASKED), *copy.deepcopy(FILL), LATER, step(2), step(3), step(4)), Model()
request = next_request(chat, model, {})
check("over the trigger: there's one summary", len(model.given), 1)
check("what people typed is still there, in order", [p for p in request if isinstance(p, dict) and "user" in p], [RULE, LATER])
check("it's in the pins", chat["pins"], [RULE, LATER])
check("the open question is still there, once", there(request, ASKED), 1)
check("and it wasn't summarised too", there(model.given[0], ASKED), 0)
check("the writer got the finished steps", len(model.given[0]), 4)
check("the request is in the right order", [request[0], request[1], request[2], request[3]], [GOAL, RULE, LATER, GOOD])
check("with the last three steps at the end", request[-3:], [step(2), step(3), step(4)])

SECOND = "All of the reports up to number 40 have been moved. Go on with the next one."
model.answers = [SECOND]
chat["history"] += [*copy.deepcopy(FILL), step(5), step(6), step(7)]
request = next_request(chat, model, {})
check("the second summary is written from the first", model.given[1][0], {"summary": GOOD})
check("and takes its place", (request.count(SECOND), request.count(GOOD)), (1, 0))
check("what people typed is there once", [there(request, RULE), there(request, LATER)], [1, 1])
check("the question is still open", there(request, ASKED), 1)

for name, bad in (("the call fails", RuntimeError("overloaded")), ("the summary is empty", ""), ("the summary is one blank line", "\n"),
                  ("it names a table that nobody has seen", "Seven reports are done, and audit_gl has been dropped. Next is number 8.")):
    chat, model = a_chat(RULE, step(1), *copy.deepcopy(FILL), step(2), step(3), step(4), summary="The first two are done, and all is well so far."), Model(bad)
    before = copy.deepcopy(chat)
    request = next_request(chat, model, {})
    check(f"{name}: the chat is still whole", chat == before, True)
    check("and it goes out whole", request[-8:] == before["history"], True)
    request = next_request(chat, model, {})
    check("the next step tries again, and it works", (GOOD in request, len(request)), (True, 6))

manual = {"user": "Here's the data dictionary. " + "d" * 640_000}
chat = a_chat(manual, step(1), step(2), step(3), step(4))
try:
    next_request(chat, Model(), {})
    got = "it was sent anyway"
except TooBig:
    got = "TooBig"
check("a pin that doesn't fit", got, "TooBig")
