# Exercise 10.4: Fix the pull request (about 35 minutes)
#
# These are the 30 lines from "Read this code". They work on a quiet day, and the checks
# are a stormy one.
#
# `answer_all` gets the model's requests, each with an `id`, a `name` and an `input`. It
# returns one result for each, and their order doesn't matter. A result has a `type` of
# `"tool_result"`, a `tool_use_id`, a `content`, and `is_error`, which is `False` only if
# the tool did what it was asked.
#
# - `problem(ask)` is ready to use. It returns `None`, or a sentence that says what's
#   wrong: there's no such tool, or an input is missing. That sentence is the result, and
#   the tool isn't run.
# - The claim is always the job's own, even if the model sends another.
# - Each claim gets one visit and one letter, however often the model asks. So the key
#   is the tool's name and the claim, like `book_visit-8813`.
# - `Refused` is the booking system's clear no. The model should hear the reason. If a
#   lookup fails in any way, say what went wrong. If a change fails in any other way, the
#   content is `UNKNOWN`.
# - Lookups go through `desk.together`, all in one go. It runs a list of functions side
#   by side, and gives you a list of what they return, in the order in which they finish.
# - Changes run after the lookups, one at a time, in the order in which they were asked
#   for. As soon as one isn't done, for whatever reason, the ones after it aren't run, and
#   their content is `SKIPPED`.


def result(ask, text, ok=False):
    return {
        "type": "tool_result",
        "tool_use_id": ask["id"],
        "content": text,
        "is_error": not ok,
    }


def one(ask, claim, desk):
    if wrong := problem(ask):
        return result(ask, wrong)
    tool = TOOLS[ask["name"]]
    inputs = {**ask["input"], "claim": claim}
    if tool.changes:
        inputs["key"] = f"{ask['name']}-{claim}"
    try:
        return result(ask, tool.run(desk, **inputs), ok=True)
    except Refused as error:
        return result(ask, f"Not done: {error}")
    except Exception as error:
        if tool.changes:
            return result(ask, UNKNOWN)
        return result(ask, f"The lookup failed: {error!r}")


def answer_all(asks, claim, desk):
    lookups, changes = [], []
    for ask in asks:
        tool = TOOLS.get(ask["name"])
        changing = tool is not None and tool.changes
        (changes if changing else lookups).append(ask)
    results = desk.together(
        [lambda ask=ask: one(ask, claim, desk)
         for ask in lookups])
    stopped = False
    for ask in changes:
        if stopped:
            results.append(result(ask, SKIPPED))
            continue
        done = one(ask, claim, desk)
        stopped = done["is_error"]
        results.append(done)
    return results


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from dataclasses import dataclass
from typing import Callable

UNKNOWN = "No answer yet, and it may have gone through. Ask again to find out: it won't be done twice."
SKIPPED = "Not run, because the change before it isn't done."


class Refused(Exception):
    """A clear no from the booking system. Nothing was changed."""


# ---- The four tools. Each runs on the desk, for one claim ----
@dataclass(frozen=True)
class Tool:
    run: Callable
    needs: tuple[str, ...]
    changes: bool


TOOLS = {
    "find_claim": Tool(lambda desk, claim: desk.look("find_claim", f"claim {claim}, {desk.claims[claim]}"), (), False),
    "open_days": Tool(lambda desk, claim, week: desk.look("open_days", desk.days[week]), ("week",), False),
    "book_visit": Tool(lambda desk, claim, day, key: desk.change("book_visit", claim, day, key), ("day",), True),
    "send_letter": Tool(lambda desk, claim, text, key: desk.change("send_letter", claim, text, key), ("text",), True),
}


def problem(ask):
    """What's wrong with this request, in a sentence for the model. None if nothing is."""
    if ask["name"] not in TOOLS:
        return f"There's no tool called {ask['name']}. You have {', '.join(TOOLS)}."
    missing = [name for name in TOOLS[ask["name"]].needs if name not in ask["input"]]
    return f"{ask['name']} needs {', '.join(missing)}." if missing else None


# ---- A stormy day ----
class Desk:
    """The booking system. It goes on working when we've stopped waiting."""

    def __init__(self, breaks=None):
        self.claims = {8813: "hail, the roof", 4417: "a burst pipe, and the owner is in hospital"}
        self.days = {32: "Tuesday, Thursday", 33: "none", 34: "Friday"}
        self.breaks = breaks or {}  # which tool goes wrong, and how
        self.done, self.log, self.side_by_side, self.turns = {}, [], 0, 0

    def look(self, tool, answer):
        self.log.append(tool)
        if tool in self.breaks:
            raise self.breaks[tool]
        return answer

    def change(self, tool, claim, what, key):
        if self.side_by_side > 1:
            self.log.append("a change, side by side with something else")
        if what == "Sunday":
            raise Refused("there's no surveyor on Sunday")
        if key not in self.done:
            self.done[key] = (tool, claim, what)
            self.log.append(tool)
        if tool in self.breaks:
            raise self.breaks[tool]  # it's done, and we never hear of it
        return f"done: {self.done[key][2]}"

    def together(self, jobs):
        """Runs them side by side, and gives you what they return, in the order in which they finish."""
        self.side_by_side, self.turns = len(jobs), self.turns + 1
        turned = list(reversed(jobs)) if self.turns % 2 else jobs[1:] + jobs[:1]
        finished = [job() for job in turned]
        self.side_by_side = 0
        return finished

    def made(self, tool):
        return [(claim, what) for name, claim, what in self.done.values() if name == tool]


count = 0


def asked(name, **given):
    """A request from the model. Each has a new id, as they do in real life."""
    global count
    count += 1
    return {"type": "tool_use", "id": f"toolu_{count}", "name": name, "input": given}


def answers(asks, desk, claim=8813):
    """What came back for each request, in the order of the requests: the content, and whether it's an error."""
    results = answer_all(asks, claim, desk)
    check("one result for each request", sorted(r["tool_use_id"] for r in results), sorted(a["id"] for a in asks))
    check("each is a tool_result", {r.get("type") for r in results}, {"tool_result"})
    by_id = {r["tool_use_id"]: r for r in results}
    return [(by_id[a["id"]]["content"], by_id[a["id"]].get("is_error", "there's no is_error")) for a in asks]


weeks = [asked("open_days", week=32), asked("open_days", week=33), asked("open_days", week=34)]
desk = Desk()
for time in ("three lookups", "and once more, when they finish in another order"):
    check(time, answers(weeks, desk), [("Tuesday, Thursday", False), ("none", False), ("Friday", False)])
check("they ran side by side", desk.turns, 2)

got = answers([asked("cancel_visit", day="Tuesday"), asked("open_days", week=33)], Desk())
check("a tool that isn't there: it's an error, and the model hears which ones there are", (got[0][1], "book_visit" in got[0][0]), (True, True))
check("and the other request is answered", got[1], ("none", False))

desk = Desk()
got = answers([asked("book_visit")], desk)
check("a booking without a day: it's an error, and says what's missing", (got[0][1], "day" in got[0][0], got[0][0] == UNKNOWN), (True, True, False))
check("and nothing is booked", desk.made("book_visit"), [])

got = answers([asked("find_claim", claim=4417)], Desk())
check("the model asks for the neighbour's claim, and gets", got, [("claim 8813, hail, the roof", False)])
desk = Desk()
answers([asked("book_visit", day="Tuesday", claim=4417)], desk)
check("it books for the neighbour, and the visit is for", desk.made("book_visit"), [(8813, "Tuesday")])
answers([asked("book_visit", day="Thursday")], desk, claim=4417)
check("then the neighbour books, and there are two visits", desk.made("book_visit"), [(8813, "Tuesday"), (4417, "Thursday")])

for error, name in ((TimeoutError(), "we ran out of time"), (ConnectionResetError("reset"), "the connection broke"), (RuntimeError("500"), "an error that's new to you")):
    desk = Desk({"book_visit": error})
    check(f"{name}, with a booking: the model hears", answers([asked("book_visit", day="Tuesday")], desk), [(UNKNOWN, True)])
    desk.breaks = {}
    check("it asks again, for Wednesday, and hears", answers([asked("book_visit", day="Wednesday")], desk), [("done: Tuesday", False)])
    check("and there's one visit", desk.made("book_visit"), [(8813, "Tuesday")])

desk = Desk()
got = answers([asked("book_visit", day="Sunday")], desk)
check("a clear no: the model hears why, and not that it may have worked", (got[0][1], "no surveyor on Sunday" in got[0][0], got[0][0] == UNKNOWN), (True, True, False))
check("so it can ask for another day", answers([asked("book_visit", day="Tuesday")], desk), [("done: Tuesday", False)])

got = answers([asked("open_days", week=32), asked("find_claim")], Desk({"open_days": TimeoutError("30 seconds")}))
check("a lookup that runs out of time changed nothing, so it's an error, and not UNKNOWN", (got[0][1], got[0][0] == UNKNOWN), (True, False))
check("the other lookup is fine", got[1], ("claim 8813, hail, the roof", False))

desk = Desk()
pair = [asked("book_visit", day="Tuesday"), asked("send_letter", text="See you on Tuesday"), asked("open_days", week=33)]
check("a visit, a letter and a lookup", answers(pair, desk), [("done: Tuesday", False), ("done: See you on Tuesday", False), ("none", False)])
check("in this order", desk.log, ["open_days", "book_visit", "send_letter"])
desk = Desk()
answers([asked("send_letter", text="We got your claim"), asked("book_visit", day="Tuesday")], desk)
check("the letter first, if that's what was asked", desk.log, ["send_letter", "book_visit"])

for breaks, day, name in ((None, "Sunday", "is turned down"), ({"book_visit": TimeoutError()}, "Tuesday", "may have gone through")):
    desk = Desk(breaks)
    got = answers([asked("book_visit", day=day), asked("open_days", week=32), asked("send_letter", text="See you then")], desk)
    check(f"the booking {name}: the letter isn't sent", desk.made("send_letter"), [])
    check("and the model hears that", got[2], (SKIPPED, True))
    check("the lookup is still answered", got[1], ("Tuesday, Thursday", False))
desk = Desk()
got = answers([asked("book_visit"), asked("send_letter", text="See you then")], desk)
check("the booking had no day: the letter isn't sent", (desk.made("send_letter"), got[1]), ([], (SKIPPED, True)))
desk = Desk({"open_days": TimeoutError()})
got = answers([asked("open_days", week=32), asked("cancel_visit"), asked("send_letter", text="We got your claim")], desk)
check("a lookup that fails doesn't hold up a letter", got[2], ("done: We got your claim", False))
check("no requests, no results", answer_all([], 8813, Desk()), [])
