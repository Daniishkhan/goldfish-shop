# Exercise 6.5: Your own event loop (about 45 minutes)
#
# Build the scheduler from the start of the chapter, with the parts that it left out. Each
# job is a generator, and it sleeps by yielding a number of seconds.
#
# `run(jobs, limit, clock)` returns a list with one result for each job, in the order of
# `jobs`:
#
# - A job's result is what it returns, or the exception that it raised. One that fails
#   doesn't stop the others.
# - At most `limit` jobs are open, which means started and not finished. The others
#   start in the order of the list, each as soon as there's room.
# - `clock.now` is the time. Move it forward to when the next job wakes up, and never
#   back. Don't really sleep.
# - `yield` gives the job the time at which it carries on.
# - A job may push `clock.now` forward itself. That's what blocking looks like, and it
#   makes the others late.
# - If two are due at the same time, the one that's earlier in `jobs` goes first.
#
# A generator's `return` value is in the `StopIteration` that it ends with: `except
# StopIteration as end`, and then `end.value`.

import heapq


def run(jobs, limit, clock):
    results = [None] * len(jobs)
    line = list(enumerate(jobs))[::-1]  # next one at the end
    asleep, started = [], set()
    while line or asleep:
        while line and len(asleep) < limit:
            n, job = line.pop()
            heapq.heappush(asleep, (clock.now, n, job))
        due, n, job = heapq.heappop(asleep)
        clock.now = max(clock.now, due)
        woke = clock.now if n in started else None
        try:
            seconds = job.send(woke)
        except StopIteration as end:
            results[n] = end.value
        except Exception as error:
            results[n] = error
        else:
            started.add(n)
            due = clock.now + seconds
            heapq.heappush(asleep, (due, n, job))
    return results


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Clock:
    def __init__(self, now=0):
        self.now = now


def call(name, *waits, log=None, fails=False):
    """Sleeps as often as you like, and returns its name and the times at which it carried on."""
    times = []
    for wait in waits:
        times.append((yield wait))
    if log is not None:
        log.append(name)
    if fails:
        raise ConnectionError(name)
    return name, times


clock = Clock()
check("no jobs at all", run([], 3, clock), [])
check("one job that sleeps for 2 seconds and then for 3", run([call("A", 2, 3)], 1, clock), [("A", [2, 5])])
check("the clock says", clock.now, 5)

clock, log = Clock(100), []
got = run([call("A", 9, log=log), call("B", 2, log=log), call("C", 4, log=log)], 3, clock)
check("three at once, from second 100: the results are in the order of the list", got, [("A", [109]), ("B", [102]), ("C", [104])])
check("and they finished in this order", log, ["B", "C", "A"])

clock = Clock()
got = run([call("A", 2), call("B", 5), call("C", 2), call("D", 1)], 2, clock)
check("four jobs, two at a time", got, [("A", [2]), ("B", [5]), ("C", [4]), ("D", [5])])
clock = Clock()
run([call(n, 2) for n in range(100)], 10, clock)
check("100 calls of 2 seconds, ten at a time: seconds", clock.now, 20)

clock = Clock()
got = run([call("A", 1, fails=True), call("B", 3), call("C", 1)], 2, clock)
check("the first one fails: what came back", [type(got[0]).__name__, *got[1:]], ["ConnectionError", ("B", [3]), ("C", [2])])


def at_once():
    return "no need to wait"
    yield


check("a job that never waits, and one that returns nothing", run([at_once(), (x for x in (1, 2)), at_once()], 1, Clock()), ["no need to wait", None, "no need to wait"])

clock = Clock()


def blocks():
    yield 1
    clock.now += 10  # time.sleep(10)
    woke = yield 1
    return woke


got = run([blocks(), call("B", 2, 1), call("C", 20)], 3, clock)
check("one blocks for ten seconds, and the others are late", got, [12, ("B", [11, 12]), ("C", [20])])

log = []
run([call("A", 2, 1, log=log), call("B", 1, 2, log=log), call("C", 3, log=log)], 3, Clock())
check("all three are due at second 3: they finish in this order", log, ["A", "B", "C"])

open_now = most = 0


def counted():
    global open_now, most
    open_now += 1
    most = max(most, open_now)
    yield 1
    yield 2
    open_now -= 1


run([counted() for _ in range(9)], 4, Clock())
check("nine jobs with a limit of 4: the most that were open", most, 4)
