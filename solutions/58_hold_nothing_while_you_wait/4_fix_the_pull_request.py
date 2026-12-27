# Exercise 58.4: Fix the pull request (about 35 minutes)
#
# This is the runtime that you reviewed. `yield` is where the job waits: for a sandbox,
# for an answer, or for a review.
#
# Change `fix_ticket` so that:
#
# - it holds no sandbox while it waits for anything
# - new files are part of the change
# - a change is tested in a clean sandbox before the review, and once more after it,
#   against `world.main()` as it is by then
# - when a sandbox dies, the job takes another and goes on from the last change that it
#   had saved. Any call on a dead sandbox raises `Gone`. Even a dead one keeps its place
#   in the 200 until you `close()` it.
#
# A sandbox has `checkout(files)`, `apply(change)`, `tests_pass()` and `close()`. It also
# has `diff()`, which leaves out new files as `git diff` does, and `commit()`, which has
# them all. Both return a change, which is a dictionary of the files that differ from the
# last `checkout`. `world.agent.work` goes on from the files in the sandbox and the
# answers in `notes`. It returns `("ask", question)` or `("done", None)`.
#
# If the tests fail at either point, return `"failed"`. If the review doesn't say yes,
# return `"refused"`.


class Gone(Exception):
    """The sandbox has died."""


def in_a_sandbox(world, change, use):
    """Try sandboxes until one lives long enough."""
    while True:
        box = yield "sandbox", None
        try:
            box.checkout(world.main())
            box.apply(change)
            return use(box)
        except Gone:
            pass  # take another, from the last change
        finally:
            box.close()


def fix_ticket(ticket, world):
    notes, change = [], {}

    def work(box):
        what, text = world.agent.work(box, ticket, notes)
        return what, text, box.commit()

    def test(box):
        return box.tests_pass()

    while True:
        what, text, change = yield from in_a_sandbox(
            world, change, work)
        if what == "done":
            break
        notes.append((yield "answer", text))

    if not (yield from in_a_sandbox(world, change, test)):
        return "failed"
    if (yield "review", change) != "yes":
        return "refused"
    # main has moved while they were reading
    if not (yield from in_a_sandbox(world, change, test)):
        return "failed"
    world.merge(change)
    return "merged"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Box:
    def __init__(self, world, ticket):
        self.world, self.ticket, self.files, self.base, self.dead = world, ticket, {}, {}, False
        world.open.append(self)

    def alive(self):
        if self.dead:
            raise Gone("the sandbox has died")

    def checkout(self, files):
        self.alive()
        self.files, self.base = dict(files), dict(files)

    def apply(self, change):
        self.alive()
        self.files.update(change)

    def commit(self):
        self.alive()
        if self.ticket in self.world.dies_late:
            self.world.dies_late.remove(self.ticket)
            self.dead = True
            self.alive()
        return {name: text for name, text in self.files.items() if self.base.get(name) != text}

    def diff(self):
        return {name: text for name, text in self.commit().items() if name in self.base}

    def tests_pass(self):
        self.alive()
        self.world.tested.append(self.ticket)
        if self.ticket in self.world.dies_testing:
            self.world.dies_testing.remove(self.ticket)
            self.dead = True
            self.alive()
        names = {}
        try:
            for text in self.files.values():
                exec(text, names)
        except NameError:
            return False
        return True

    def close(self):
        if self in self.world.open:
            self.world.open.remove(self)


class Agent:
    """Follows a script: for each round, the files that it writes and then what it says."""

    def __init__(self, world, script):
        self.world, self.script = world, script

    def work(self, box, ticket, notes):
        box.alive()
        files, says = self.script[ticket][len(notes)]
        if (ticket, len(notes)) in self.world.dies:
            self.world.dies.remove((ticket, len(notes)))
            box.files["half.py"] = "half = missing"
            box.dead = True
        box.alive()
        box.files.update(files)
        return says


class World:
    def __init__(self, script, room=2, says="yes", lands=None, dies=(), dies_testing=(), dies_late=()):
        self.files = {"price.py": "def price(kwh): return kwh * 3", "bill.py": "bill = price(100)"}
        self.agent, self.room, self.says, self.lands = Agent(self, script), room, says, lands or {}
        self.dies, self.dies_testing, self.dies_late = list(dies), list(dies_testing), list(dies_late)
        self.open, self.held, self.questions, self.tested, self.shown, self.ends = [], [], [], [], [], {}

    def main(self):
        return dict(self.files)

    def merge(self, change):
        self.files.update(change)

    def run(self):
        jobs = {ticket: fix_ticket(ticket, self) for ticket in self.agent.script}
        ready, want, people = [(ticket, None) for ticket in jobs], [], []
        for _ in range(500):
            if ready:
                ticket, value = ready.pop(0)
                try:
                    what, text = jobs[ticket].send(value)
                except StopIteration as end:
                    self.ends[ticket] = end.value
                    continue
                if what == "sandbox":
                    want.append(ticket)
                    self.held += [f"{ticket} wants a second sandbox"] * any(b.ticket == ticket for b in self.open)
                else:
                    people.append((ticket, what, text))
                    self.held += [f"{ticket} waits for a person"] * any(b.ticket == ticket for b in self.open)
            elif want and len(self.open) < self.room:
                ticket = want.pop(0)
                ready.append((ticket, Box(self, ticket)))
            elif people:  # hours later
                ticket, what, text = people.pop(0)
                if what == "review":
                    self.shown.append((ticket, text))
                    self.files.update(self.lands)
                else:
                    self.questions.append((ticket, text))
                ready.append((ticket, self.says if what == "review" else f"the answer to: {text}"))
            else:
                break
        return self.ends


DONE = ("done", None)
new_file = [({"refund.py": "refund = price(20)"}, DONE)]
asks = [({"rate.py": "rate = 5"}, ("ask", "gross or net?")), ({"tax.py": "tax = rate * 2"}, DONE)]

world = World({f"T{n}": [({f"new{n}.py": f"x{n} = price({n})"}, DONE)] for n in range(1, 6)})
check("five tickets, two sandboxes, new files", world.run(), {f"T{n}": "merged" for n in range(1, 6)})
check("all of it has arrived in main", sorted(world.files), ["bill.py", "new1.py", "new2.py", "new3.py", "new4.py", "new5.py", "price.py"])
check("nobody held a sandbox while waiting", world.held, [])

world = World({"T1": asks, "T2": asks})
check("two tickets with a question", world.run(), {"T1": "merged", "T2": "merged"})
check("nobody held one while a person was thinking", world.held, [])
check("files from before the question are there too", world.files.get("rate.py"), "rate = 5")
check("the reviewer sees the whole change", world.shown[0], ("T1", {"rate.py": "rate = 5", "tax.py": "tax = rate * 2"}))
check("sandboxes left open", len(world.open), 0)

world = World({"T1": new_file}, lands={"price.py": "def cents(kwh): return kwh * 3", "bill.py": "bill = cents(100)"})
check("main changes during the review, and they don't fit", world.run(), {"T1": "failed"})
check("so main stays as it was", "refund.py" in world.files, False)
world = World({"T1": new_file}, lands={"other.py": "other = 1"})
check("main changes, and they do fit", (world.run(), "other.py" in world.files, len(world.shown)), ({"T1": "merged"}, True, 1))

world = World({"T1": [({"bad.py": "x = missing"}, DONE)]})
check("a change that fails its tests", (world.run(), world.shown, len(world.open)), ({"T1": "failed"}, [], 0))
world = World({"T1": new_file}, says="no")
check("the reviewer says no", (world.run(), "refund.py" in world.files, len(world.open)), ({"T1": "refused"}, False, 0))

for name, how in (("while the agent works", {"dies": [("T1", 1)]}), ("during the tests", {"dies_testing": ["T1"]}), ("while it's being saved", {"dies_late": ["T1"]})):
    world = World({"T1": asks}, room=1, **how)
    check(f"the sandbox dies {name}", world.run(), {"T1": "merged"})
    check("  nothing is lost, and nothing is half done", sorted(world.files), ["bill.py", "price.py", "rate.py", "tax.py"])
    check("  the developer was asked once, and the dead one is closed", (len(world.questions), len(world.open)), (1, 0))
