# Exercise 38.4: Fix the pull request (about 30 minutes)
#
# These are the workflow and the three activities from "Read this code". A small engine
# runs them, below the line. It writes down what each activity was given and what came
# back. When an activity fails or its worker dies, the engine waits and starts another
# try.
#
# What you can use:
#
# - `world.store.load(claim)` gives the notes so far, as a list. The last one of a
#   finished claim has an `amount`.
# - `world.store.append(claim, note)` adds a note at the end, whatever is there.
# - `world.store.keep(claim, n, note)` saves a note as number `n`, counted from 1. If
#   there's a number `n` already, that one stays. Either way it returns what the store has
#   now.
# - `world.model.step(notes)` does the next step, and returns a note. It raises `Busy`
#   when the provider is down.
# - `world.manager.ask(claim, amount)` returns `"yes"` or `"no"`, days later.
# - `world.bank.send(claim, amount, key)` ignores a key that it has seen.
#
# What has to be true afterwards:
#
# - The bank pays the amount that the manager saw, once, whatever happens to the store
#   in the meantime. When a customer writes again, another program adds a note to the same
#   claim.
# - Two tries at the same time leave one note for each step, and end with the same
#   amount.
# - Only the engine tries again after `Busy`.
# - The history holds what was decided, and not the conversation.
#
# A claim gets one refund. `refund(claim)` has to stay a generator that yields a name and
# a value, and the three names stay as they are. What the values are is up to you.

import uuid


def refund(claim):  # the workflow
    yield "work_out", claim
    said = yield "approve", claim
    if said == "yes":
        yield "pay", claim


def work_out(claim, world):  # 40 steps, or 100
    notes = world.store.load(claim)
    while not notes or "amount" not in notes[-1]:
        for _ in range(3):
            try:
                note = world.model.step(notes)
                break
            except Busy:
                world.clock.sleep(1)
        notes.append(note)
        world.store.append(claim, note)
    return notes


def approve(claim, world):
    last = world.store.load(claim)[-1]
    return world.manager.ask(claim, last["amount"])


def pay(claim, world):
    last = world.store.load(claim)[-1]
    key = str(uuid.uuid4())
    world.bank.send(claim, last["amount"], key)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


class Busy(Exception):
    """The provider is down, or it has had enough of you."""


class Died(BaseException):
    """The worker's process is gone."""


class Clock:
    now = 0

    def sleep(self, seconds):
        self.now += seconds


class Store:
    def __init__(self):
        self.notes = {}

    def load(self, claim):
        return [dict(note) for note in self.notes.get(claim, [])]

    def append(self, claim, note):
        self.notes.setdefault(claim, []).append(dict(note))

    def keep(self, claim, n, note):
        mine = self.notes.setdefault(claim, [])
        if n < 1 or n > len(mine) + 1:
            raise ValueError(f"note {n} can't come after note {len(mine)}")
        if n == len(mine) + 1:
            mine.append(dict(note))
        return dict(mine[n - 1])


class Model:
    """A stand-in. Each note is 2 KB, and the last one has the amount."""

    def __init__(self, clock, steps, down_until):
        self.clock, self.steps, self.down_until = clock, steps, down_until
        self.amount, self.calls, self.before = 1850, 0, {}

    def step(self, notes):
        self.calls += 1
        n = len(notes) + 1
        amount = self.amount
        if n in self.before:
            self.before.pop(n)()
        if self.clock.now < self.down_until:
            raise Busy
        self.clock.sleep(30)
        note = {"step": n, "text": "x" * 2000}
        return {**note, "amount": amount} if n == self.steps else note


class Manager:
    def __init__(self):
        self.answer, self.saw, self.afterwards = "yes", [], lambda: None

    def ask(self, claim, amount):
        self.saw.append((claim, amount))
        self.afterwards()
        return self.answer


class Bank:
    def __init__(self):
        self.keys, self.sent, self.dies = set(), [], ""

    def send(self, claim, amount, key):
        dies, self.dies = self.dies, ""
        if dies == "before":
            raise Died
        if key not in self.keys:
            self.keys.add(key)
            self.sent.append((claim, amount))
        if dies == "after":
            raise Died


class World:
    def __init__(self, steps=4, down_until=0):
        self.clock, self.store, self.manager, self.bank = Clock(), Store(), Manager(), Bank()
        self.model = Model(self.clock, steps, down_until)


def engine(world, claim):
    """Runs one refund to its end. Gives its history, and how many tries it took."""
    job, result, history, tries = refund(claim), None, [], 0
    while True:
        try:
            name, value = job.send(result)
        except StopIteration:
            return history, tries
        wait = 1
        while True:
            tries += 1
            if tries > 60:
                raise SystemExit("not yet  the engine gave up after 60 tries")
            try:
                result = {"work_out": work_out, "approve": approve, "pay": pay}[name](value, world)
                break
            except (Busy, Died):
                world.clock.sleep(wait)
                wait = min(wait * 2, 100)
        history.append((name, value, result))
        result = json.loads(json.dumps(result))


def die():
    raise Died


world = World()
history, _ = engine(world, 118)
check("a quiet day: the bank sent", world.bank.sent, [(118, 1850)])
check("the manager saw", world.manager.saw, [(118, 1850)])
check("the store has one note for each step", [note["step"] for note in world.store.load(118)], [1, 2, 3, 4])
engine(world, 119)
check("a second claim is paid as well", world.bank.sent, [(118, 1850), (119, 1850)])

world = World()
world.manager.answer = "no"
engine(world, 118)
check("the manager says no: the bank sent", world.bank.sent, [])

world = World(steps=40)
history, _ = engine(world, 118)
check("40 steps, 80 KB of notes: is the history under 2 KB?", len(json.dumps(history)) < 2000, True)

world = World()
world.model.before[3] = die
engine(world, 118)
check("a crash at step 3: model calls, with the one that was lost", world.model.calls, 5)
check("and the bank sent", world.bank.sent, [(118, 1850)])

for when in ("before", "after"):
    world = World()
    world.bank.dies = when
    engine(world, 118)
    check(f"a crash just {when} the money goes out: the bank sent", world.bank.sent, [(118, 1850)])

world = World(down_until=600)
_, tries = engine(world, 118)
check("ten minutes of Busy: one call for each try, and one for each other step", world.model.calls, tries - 2 + 3)
check("and the notes are", [note["step"] for note in world.store.load(118)], [1, 2, 3, 4])

world = World()
world.model.before[3] = lambda: setattr(world.model, "down_until", world.clock.now + 600)
engine(world, 118)
check("Busy from step 3 on: the notes are", [note["step"] for note in world.store.load(118)], [1, 2, 3, 4])


def another_try(n, amount, steps=4):
    """While our try waits for step n, the engine starts another. It reads the claim differently, and finishes first."""
    world = World(steps=steps)
    ends = []

    def meanwhile():
        world.model.amount = amount
        ends.append(work_out(value_for("work_out", 118), world))

    world.model.before[n] = meanwhile
    return world, ends


def value_for(name, claim):
    asked, value = refund(claim).send(None)
    check("the first activity is still", asked, name)
    return value


for n in (2, 4):
    world, ends = another_try(n, 1850)
    world.model.amount = 8140
    mine = work_out(value_for("work_out", 118), world)
    check(f"two tries at once, from step {n}: the notes are", [note["step"] for note in world.store.load(118)], [1, 2, 3, 4])
    check("the first amount that was saved stays", world.store.load(118)[-1]["amount"], 1850)
    check("and both tries say the same", mine, ends[0])

world = World()
world.manager.afterwards = lambda: world.store.append(118, {"step": 5, "text": "the customer wrote again", "amount": 8140})
engine(world, 118)
check("the customer writes again after the approval: the manager saw", world.manager.saw, [(118, 1850)])
check("and the bank sent", world.bank.sent, [(118, 1850)])

world = World()
engine(world, 118)
world.store.append(118, {"step": 5, "text": "the customer wrote again", "amount": 8140})
history, _ = engine(world, 119)
check("claims don't mix", world.bank.sent, [(118, 1850), (119, 1850)])


def twice():
    if not world.bank.sent and not twice.done:
        twice.done = True
        raise Died


world, twice.done = World(), False
world.manager.afterwards = twice
engine(world, 118)
check("a crash after the manager's answer: they're asked again, about", world.manager.saw, [(118, 1850), (118, 1850)])
check("and the bank sent", world.bank.sent, [(118, 1850)])
