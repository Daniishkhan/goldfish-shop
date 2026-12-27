# Exercise 6.4: Fix the pull request (about 30 minutes)
#
# This is the code that you reviewed. Fix what has to be fixed before Monday. `contracts`
# is a dict of names and texts.
#
# - `summarise_all` returns a dict with every contract's name, in any order. Beside it
#   is its own summary, or the exception that stopped it.
# - `Overloaded` and a call that takes longer than `PATIENCE` are worth another try,
#   after each of the waits in `WAITS`. So that's four tries at most, and then the last
#   error is the result (`Overloaded` or `TimeoutError`). Any other error is the result at
#   once.
# - While one contract waits to be tried again, everything else goes on.
# - A contract only goes ahead if there's room for its `PRICE` in the budget, and it
#   keeps that share even if it fails. The others get `NoMoney`.
# - When the customer leaves, `summarise_all` is cancelled. It has to stop then, and
#   call the model no more.
#
# There are still at most `LIMIT` calls at once. The checks set shorter waits than these.

import asyncio
import time

LIMIT = 20         # calls at once
WAITS = (1, 2, 4)  # seconds, after a failed try
PATIENCE = 60      # seconds, for one try
PRICE = 4          # cents, at most, for one contract


class Overloaded(Exception):
    """The provider is busy. Try again in a while."""


class NoMoney(Exception):
    """There's no room in the budget for this one."""


async def ask(model, contract):
    for wait in (*WAITS, None):
        try:
            async with asyncio.timeout(PATIENCE):
                return await model.ask(contract)
        except (Overloaded, TimeoutError):
            if wait is None:
                raise
            await asyncio.sleep(wait)


async def summarise_all(model, contracts, budget):
    """Each contract's name, with its summary or error."""
    slots = asyncio.Semaphore(LIMIT)
    spent = 0

    async def one(contract):
        nonlocal spent
        if spent + PRICE > budget:
            raise NoMoney
        spent += PRICE
        async with slots:
            return await ask(model, contract)

    answers = await asyncio.gather(
        *(one(c) for c in contracts.values()),
        return_exceptions=True)
    return dict(zip(contracts, answers))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def really_sleep(seconds):
    """What time.sleep does on your machine. In a browser, Python's own one lets the others run."""
    end = time.perf_counter() + seconds
    while time.perf_counter() < end:
        pass


time.sleep = really_sleep
WAITS, PATIENCE = (0.05, 0.1, 0.15), 0.4


class Model:
    """What it does with a contract is in the contract's text: how long it takes, and what goes wrong."""

    def __init__(self):
        self.tries, self.open, self.most_open = {}, 0, 0

    async def ask(self, contract):
        name, seconds, *trouble = contract.split()
        self.tries.setdefault(name, []).append(time.perf_counter())
        self.open += 1
        self.most_open = max(self.most_open, self.open)
        try:
            await asyncio.sleep(float(seconds))
        finally:
            self.open -= 1
        if trouble and trouble[0] == "too-long":
            raise ValueError("the contract is too long for the model")
        if trouble and trouble[0] == "busy" and len(self.tries[name]) <= int(trouble[1]):
            raise Overloaded
        return f"a summary of {name}"


def shown(result):
    return {name: a if isinstance(a, str) else type(a).__name__ for name, a in sorted(result.items())}


def bundle(*texts):
    return {text.split()[0]: text for text in texts}


async def run(contracts, budget=10_000):
    model = Model()
    return model, shown(await summarise_all(model, contracts, budget))


class NotYet(Exception):
    """Carries a wrong result out of asyncio before it's shown."""


def say(what, got, wanted):
    if got != wanted:
        raise NotYet(what, got, wanted)
    check(what, got, wanted)


async def main():
    model, got = await run(bundle("A 0.06", "B 0.01", "C 0.03"))
    say("three contracts, and the first is the slowest", got, {n: f"a summary of {n}" for n in "ABC"})

    model, got = await run(bundle("A 0.01 too-long", "B 0.01", "C 0.03"))
    say("the first one is too long for the model", got, {"A": "ValueError", "B": "a summary of B", "C": "a summary of C"})
    say("it was tried this many times", len(model.tries["A"]), 1)

    model, got = await run(bundle("A 0.01 busy 3", "B 0.01"))
    say("the provider is busy three times", got, {"A": "a summary of A", "B": "a summary of B"})
    times = model.tries["A"]
    say("it was tried this many times", len(times), 4)
    pauses = [later - earlier for earlier, later in zip(times, times[1:])]
    say("it waited 0.05, 0.1 and 0.15 seconds in between", [p >= w for p, w in zip(pauses, WAITS)], [True] * 3)

    model, got = await run(bundle("A 0.01 busy 99", "B 0.01"))
    say("the provider stays busy", got, {"A": "Overloaded", "B": "a summary of B"})
    say("it was tried this many times", len(model.tries["A"]), 4)

    turns, job = 0, asyncio.ensure_future(run(bundle("A 0.01 busy 3", "B 0.01")))
    while not job.done():
        await asyncio.sleep(0.01)
        turns += 1
    say("while a contract waits, another job gets its turn (12 times or more)", turns >= 12, True)

    start = time.perf_counter()
    try:
        async with asyncio.timeout(8):
            model, got = await run(bundle("A 60", "B 0.01"))
    except TimeoutError:
        got = "it was still waiting after 8 seconds"
    say("a call that hangs", got, {"A": "TimeoutError", "B": "a summary of B"})
    say("it was tried this many times", len(model.tries["A"]), 4)

    many = bundle(*(f"{n:02} 0.02" for n in range(50)))
    model, got = await run(many)
    say("50 contracts: summaries", sum(str(a).startswith("a summary") for a in got.values()), 50)
    say("calls at once", model.most_open, 20)

    for budget, calls in ((43, 10), (102, 25)):
        model, got = await run(many, budget)
        say(f"50 contracts and {budget} cents: calls", sum(map(len, model.tries.values())), calls)
        say("contracts with no money left, out of 50", (sum(a == "NoMoney" for a in got.values()), len(got)), (50 - calls, 50))

    model = Model()
    job = asyncio.ensure_future(summarise_all(model, bundle(*(f"{n:02} 0.1" for n in range(30))), 10_000))
    await asyncio.sleep(0.03)
    job.cancel()
    await asyncio.wait([job], timeout=2)
    say("the customer leaves: summarise_all has stopped", job.done() and job.cancelled(), True)
    before = sum(map(len, model.tries.values()))
    await asyncio.sleep(0.2)
    say("and it called the model no more", (before, sum(map(len, model.tries.values()))), (20, 20))


try:
    asyncio.run(main())
except NotYet as wrong:
    check(*wrong.args)
