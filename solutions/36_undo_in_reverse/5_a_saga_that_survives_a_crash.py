# Exercise 36.5: A saga that survives a crash (about 40 minutes)
#
# Write the class that you'd draw on a whiteboard.
#
# - `Saga(log)` gets a list. It's the only thing that survives a crash, so write down
#   there, with `log.append(...)`, whatever the next `Saga` needs to know. What an entry
#   looks like is up to you.
# - `add(name, do, undo)` adds a step. `do` and `undo` are functions without arguments.
# - `run()` does the steps in order and returns `"done"`. If a `do` raises an
#   `Exception`, no further step is done. The steps that were started are undone, the last
#   one first, and it returns `"undone"`. The step that failed is undone too, because it
#   may have worked.
# - If an `undo` raises an `Exception`, `run()` stops there and returns `"stuck"`.
#   Calling `run()` again carries on from that one. (This `Saga` can't know which steps
#   lean on each other, so it assumes that they all do. That's safe, and slower than going
#   on.)
#
# After a crash, a new `Saga` gets the same log and the same steps, and `run()` carries
# on. A step that finished isn't done again. One that was started and never finished is
# done again, and that's safe, because its supplier knows the key. Once a step has failed
# there's no way forward any more, only back. A step that was never started isn't undone.
#
# A crash is a `BaseException`, so `except Exception` lets it through.


class Saga:
    def __init__(self, log: list):
        self.log = log
        self.steps = []

    def add(self, name, do, undo):
        self.steps.append((name, do, undo))

    def run(self) -> str:
        if not any(what == "failed" for what, _ in self.log):
            if self.forward():
                return "done"
        return self.back()

    def forward(self):
        for name, do, _ in self.steps:
            if ("done", name) in self.log:
                continue
            self.log.append(("started", name))
            try:
                do()
            except Exception:
                self.log.append(("failed", name))
                return False
            self.log.append(("done", name))
        return True

    def back(self):
        for name, _, undo in reversed(self.steps):
            started = ("started", name) in self.log
            if not started or ("undone", name) in self.log:
                continue
            try:
                undo()
            except Exception:
                return "stuck"
            self.log.append(("undone", name))
        return "undone"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Died(BaseException):
    """The process is gone."""


class Log(list):
    """A list that's kept on disk. The worker can die just before or just after it writes."""

    world = None

    def append(self, entry):
        self.world.moment()
        super().append(entry)
        self.world.moment()


class World:
    def __init__(self, steps, bad=None, broken=None, dies_at=None):
        self.steps, self.bad, self.broken = steps, bad, dict(broken or {})
        self.dies_at, self.moments = dies_at, 0
        self.made, self.calls = [], []
        self.log = Log()
        self.log.world = self

    def moment(self):
        self.moments += 1
        if self.moments == self.dies_at:
            raise Died

    def do(self, name):
        self.calls.append(f"do {name}")
        self.moment()
        if name not in self.made:
            self.made.append(name)
        self.moment()
        if name == self.bad:
            raise TimeoutError(name)

    def undo(self, name):
        self.calls.append(f"undo {name}")
        self.moment()
        if self.broken.get(name, 0) > 0:
            self.broken[name] -= 1
            raise ConnectionError(name)
        if name in self.made:
            if self.made[-1] != name:
                self.calls.append(f"{name} was undone before {self.made[-1]}")
            self.made.remove(name)
        self.moment()

    def run(self):
        saga = Saga(self.log)
        for name in self.steps:
            saga.add(name, lambda name=name: self.do(name), lambda name=name: self.undo(name))
        try:
            return saga.run()
        except Died:
            return "died"


ABC = ["flight", "hotel", "car"]
w = World(ABC)
check("a quiet day", (w.run(), w.calls), ("done", ["do flight", "do hotel", "do car"]))
check("run it again, and nothing happens twice", (w.run(), len(w.calls)), ("done", 3))

w = World(ABC, bad="hotel")
check("the hotel fails", w.run(), "undone")
check("so these were called", w.calls, ["do flight", "do hotel", "undo hotel", "undo flight"])
check("run it again, and it stays undone", (w.run(), len(w.calls)), ("undone", 4))

w = World(ABC, bad="car", broken={"hotel": 2})
check("the hotel can't be cancelled", (w.run(), w.made), ("stuck", ["flight", "hotel"]))
check("the car isn't undone twice", (w.run(), w.calls.count("undo car")), ("stuck", 1))
check("the third time it works", (w.run(), w.made), ("undone", []))

saga_1, saga_2 = World(ABC), World(ABC, bad="car")
check("two sagas don't share anything", (saga_1.run(), saga_2.run(), saga_1.made), ("done", "undone", ABC))

w = World(["flight", "hotel"], dies_at=3)
w.run()
w.run()
check("it died during the first step: that one is done again, and the trip is finished", (w.made, w.calls), (["flight", "hotel"], ["do flight", "do flight", "do hotel"]))


def crash_everywhere(**about):
    """Dies once at each possible moment, and is then run again. What went wrong, and when?"""
    wrong, n = [], 0
    while True:
        n += 1
        w = World(ABC, dies_at=n, **about)
        said = w.run()
        if said != "died":
            return wrong, n > 10
        for _ in range(4):
            said = w.run()
            if said not in ("stuck", "died"):
                break
        good = (said, w.made) in ([("undone", [])] if "bad" in about else [("done", ABC)])
        first_undo = next((i for i, call in enumerate(w.calls) if call.startswith("undo")), len(w.calls))
        forward_again = any(call.startswith("do ") for call in w.calls[first_undo:])
        out_of_order = any("before" in call for call in w.calls)
        redone = max(w.calls.count(f"do {name}") for name in ABC) > 2
        if not good or forward_again or out_of_order or redone:
            wrong.append((n, said, w.made, w.calls[-3:]))


check("a crash at any moment of a good trip: what went wrong", crash_everywhere(), ([], True))
check("a crash at any moment, and the car fails", crash_everywhere(bad="car"), ([], True))
check("a crash at any moment, and the hotel fails", crash_everywhere(bad="hotel"), ([], True))
check("a crash at any moment, and a cancel is stuck as well", crash_everywhere(bad="car", broken={"flight": 1}), ([], True))
