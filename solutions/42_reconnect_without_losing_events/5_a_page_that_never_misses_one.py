# Exercise 42.5: A page that never misses one (about 30 minutes)
#
# Now the other end. Write the part of the page that decides what to do with each message,
# over a network that drops, repeats and goes quiet.
#
# `receive(n, kind, data, now)` gets one message. It returns `True` if all's well. It
# returns `False` if the page should close the connection and open a new one, which asks
# for everything after `self.seen`.
#
# - `"step"`: add `data` to `self.lines`.
# - `"question"`: put `data` in `self.question`. `"answered"`: set that to `None` again.
# - An event that the page has already seen changes nothing, and all's well.
# - If a number is missing in between, something got lost. Change nothing and return
#   `False`.
# - `"state"`: `data` is a dict with `lines` and `question`. It takes the place of
#   everything on the page, and the page goes on from that `n`, whatever it had seen
#   before.
# - `"ping"`: it has no number. Its `data` is the number of the run's newest event. If
#   the page hasn't seen that one, return `False`.
#
# `opened(now)` is called whenever a new connection opens. `dead(now)` returns `True` if
# the page has heard nothing at all for more than 45 seconds: no message, and no new
# connection.


class Page:
    def __init__(self):
        self.seen = 0
        self.lines = []
        self.question = None
        self.heard = 0

    def opened(self, now):
        self.heard = now

    def dead(self, now):
        return now - self.heard > 45

    def receive(self, n, kind, data, now):
        self.heard = now
        if kind == "ping":
            return data <= self.seen
        if kind == "state":
            self.seen = n
            self.lines = list(data["lines"])
            self.question = data["question"]
            return True
        if n <= self.seen:
            return True
        if n > self.seen + 1:
            return False
        self.seen = n
        if kind == "step":
            self.lines.append(data)
        elif kind == "question":
            self.question = data
        elif kind == "answered":
            self.question = None
        return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import random


def on(page):
    return page.seen, page.lines, page.question


page = Page()
page.opened(100)
check("the first event", page.receive(1, "step", "report 1", 101), True)
check("a question", page.receive(2, "question", "Order it?", 102), True)
check("the page shows", on(page), (2, ["report 1"], "Order it?"))
check("event 1 again", (page.receive(1, "step", "report 1", 103), on(page)), (True, (2, ["report 1"], "Order it?")))
check("the answer", (page.receive(3, "answered", "yes", 104), on(page)), (True, (3, ["report 1"], None)))
check("the old question again: it isn't asked twice", (page.receive(2, "question", "Order it?", 105), on(page)), (True, (3, ["report 1"], None)))
check("5 comes, and 4 never did", (page.receive(5, "step", "report 5", 106), on(page)), (False, (3, ["report 1"], None)))
check("then 4 comes", (page.receive(4, "step", "report 4", 107), on(page)), (True, (4, ["report 1", "report 4"], None)))
check("a kind that's new to it still counts", (page.receive(5, "cost", 12, 108), on(page)), (True, (5, ["report 1", "report 4"], None)))

check("a ping, and nothing is missing", page.receive(None, "ping", 5, 120), True)
check("a ping that says there are 6", (page.receive(None, "ping", 6, 121), on(page)), (False, (5, ["report 1", "report 4"], None)))
check("45 seconds of silence", page.dead(166), False)
check("46 seconds", page.dead(167), True)
page.opened(170)
check("a new connection", (page.dead(171), page.dead(215), page.dead(216)), (False, False, True))
page.receive(5, "cost", 12, 220)
check("an event that it had already seen is a sign of life too", page.dead(260), False)

state = {"lines": ["report 1", "report 2", "report 3"], "question": "Order it?"}
check("a state, from far ahead", (page.receive(90, "state", state, 270), on(page)), (True, (90, state["lines"], "Order it?")))
page.receive(91, "step", "report 4", 271)
check("the page's lines are its own copy", len(state["lines"]), 3)
state = {"lines": ["report 1"], "question": None}
check("a state from further back, after a restored backup", (page.receive(12, "state", state, 272), on(page)), (True, (12, ["report 1"], None)))
check("and it goes on from there", (page.receive(13, "step", "report 2", 273), page.lines), (True, ["report 1", "report 2"]))

events = []
for i in range(1, 201):
    events.append((i, *(("question", f"question {i}") if i % 50 == 20 else ("answered", "yes") if i % 50 == 30 else ("step", f"report {i}"))))
want = [data for _, kind, data in events if kind == "step"]

for seed in range(20):
    dice, page, now, opens = random.Random(seed), Page(), 0, 0
    while page.seen < 200 and opens < 2000:
        opens += 1
        page.opened(now)
        for n, kind, data in events[max(0, page.seen - dice.choice([0, 0, 3])):]:
            now += 1
            luck = dice.random()
            if luck < 0.03:
                break                      # the connection drops
            if luck < 0.06:
                continue                   # this one gets lost
            if not page.receive(n, kind, data, now):
                break
            if luck > 0.95 and not page.receive(n, kind, data, now):
                break                      # this one comes twice
        else:
            page.receive(None, "ping", 200, now)
    if (page.seen, page.lines, page.question) != (200, want, None):
        break
check("20 bad networks, 200 events each: the last number", page.seen, 200)
check("every line once, in order", page.lines == want, True)
check("and no question left open", page.question, None)
