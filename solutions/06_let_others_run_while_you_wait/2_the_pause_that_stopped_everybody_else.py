# Exercise 6.2: The pause that stopped everybody else (about 10 minutes)
#
# A call to the model fails now and then with `Overloaded`. This code pauses and tries
# again, three tries in all, and then lets the error out. That part is right, and so are
# the pauses.
#
# But while one question pauses, all the other questions in the program stand still.
# Change that, and keep everything else as it is.
#
# (On your own machine, a thread would do it too. In the browser Python has no second
# thread, so find the way without one.)

import asyncio
import time


class Overloaded(Exception):
    pass


async def pause(seconds):
    await asyncio.sleep(seconds)


async def ask(model, question):
    for wait in (0.1, 0.2, None):
        try:
            return await model.ask(question)
        except Overloaded:
            if wait is None:
                raise
            await pause(wait)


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


class Model:
    def __init__(self, failures):
        self.failures, self.asked = failures, []

    async def ask(self, question):
        self.asked.append(time.perf_counter())
        await asyncio.sleep(0.01)
        if len(self.asked) <= self.failures:
            raise Overloaded("too many requests")
        return f"an answer to {question!r}"


async def beside(job):
    """Runs the job, and counts how often another one got its turn before it was over."""
    turns = 0
    job = asyncio.ensure_future(job)
    while not job.done():
        await asyncio.sleep(0.01)
        turns += 1
    return job, turns


class NotYet(Exception):
    """Carries a wrong result out of asyncio before it's shown."""


def say(what, got, wanted):
    if got != wanted:
        raise NotYet(what, got, wanted)
    check(what, got, wanted)


async def main():
    model = Model(failures=0)
    say("nothing fails: the answer", await ask(model, "notice?"), "an answer to 'notice?'")

    model = Model(failures=2)
    job, turns = await beside(ask(model, "notice?"))
    say("it fails twice: the answer", job.exception() or job.result(), "an answer to 'notice?'")
    first, second, third = model.asked
    say("it paused for about 0.1 seconds after the first failure", second - first >= 0.1, True)
    say("and for about 0.2 after the second", third - second >= 0.2, True)
    say("while it paused, another job had its turn (8 times or more)", turns >= 8, True)

    model = Model(failures=9)
    job, _ = await beside(ask(model, "notice?"))
    say("it keeps failing: what comes out", type(job.exception()), Overloaded)
    say("after this many tries", len(model.asked), 3)


try:
    asyncio.run(main())
except NotYet as wrong:
    check(*wrong.args)
