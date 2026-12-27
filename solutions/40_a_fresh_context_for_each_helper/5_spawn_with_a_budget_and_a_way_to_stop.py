# Exercise 40.5: Spawn, with a budget and a way to stop (about 40 minutes)
#
# Write the two functions that an agent would start its helpers with.
#
# `spawn(brief, purse, cents, run)` runs one helper. `run(brief, own)` is an async
# function that you're given. It does the helper's work, pays from `own`, and may start
# helpers of its own from there.
#
# - If there's less than `cents` in `purse`, don't start it. Return `{"status":
#   "refused", "found": None}`.
# - Otherwise take `cents` out of `purse`, and give the helper a new `Purse` with that
#   much in it.
# - If `run` returns something, return `{"status": "done", "found": that}`. If it raises
#   an error, return `{"status": "failed", "found": None}`, so that one bad helper doesn't
#   stop the others.
# - However it ends, put what's left in its purse back into `purse`. That goes for being
#   cancelled too.
# - Cancelling isn't a failure. Let it through, and don't turn it into a report.
#
# `spawn_all(briefs, purse, cents, run)` starts a helper for each brief, all at the same
# time, and returns the reports in the order of the briefs. If it's cancelled, all of its
# helpers are.

import asyncio


class Purse:
    def __init__(self, cents: int):
        self.left = cents

    def pay(self, cents: int):
        if cents > self.left:
            raise RuntimeError("out of money")
        self.left -= cents


async def spawn(brief, purse, cents, run) -> dict:
    if purse.left < cents:
        return {"status": "refused", "found": None}
    purse.pay(cents)
    own = Purse(cents)
    try:
        found = await run(brief, own)
        return {"status": "done", "found": found}
    except Exception:  # being cancelled isn't one of these
        return {"status": "failed", "found": None}
    finally:
        purse.left += own.left


async def spawn_all(briefs, purse, cents, run) -> list:
    async with asyncio.TaskGroup() as group:
        tasks = [
            group.create_task(spawn(brief, purse, cents, run))
            for brief in briefs]
    return [task.result() for task in tasks]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


log = []


async def look(brief, own):
    """A helper that makes a few calls, at 3 cents each. The brief says how many, and how it ends."""
    calls, end = brief
    for _ in range(calls):
        own.pay(3)
        log.append(brief)
        await asyncio.sleep(0.01)
    if end == "crash":
        raise ValueError("the file won't open")
    return end


async def nested(brief, own):
    """A helper that starts helpers of its own."""
    own.pay(3)
    return await spawn_all(brief, own, 10, look)


async def one():
    purse = Purse(100)
    return await spawn((4, "Halden, 14%"), purse, 30, look), purse.left


async def nothing():
    purse = Purse(100)
    return await spawn((1, None), purse, 30, look), purse.left


async def crash():
    purse = Purse(100)
    return await spawn((2, "crash"), purse, 30, look), purse.left


async def greedy():
    purse = Purse(100)
    return await spawn((50, "never gets here"), purse, 30, look), purse.left


async def poor(left):
    log.clear()
    purse = Purse(left)
    return (await spawn((1, "ok"), purse, 30, look))["status"], purse.left, len(log)


async def several():
    log.clear()
    purse = Purse(100)
    reports = await spawn_all([(3, "slow"), (2, "crash"), (1, "quick")], purse, 30, look)
    return reports, purse.left, log[:3]


async def too_many():
    purse = Purse(70)
    reports = await spawn_all([(2, "a"), (2, "b"), (2, "c")], purse, 30, look)
    return [r["status"] for r in reports], purse.left


async def tree():
    purse = Purse(60)
    reports = await spawn_all([[(1, "x"), (2, "y"), (1, "z")], [(9, "w")]], purse, 25, nested)
    return [[r["status"] for r in report["found"]] for report in reports], purse.left


async def cancelled(briefs, run, cents):
    log.clear()
    purse, ending = Purse(100), "it returned a report"
    job = asyncio.create_task(spawn_all(briefs, purse, cents, run))
    await asyncio.sleep(0.025)
    job.cancel()
    try:
        await job
    except asyncio.CancelledError:
        ending = "cancelled"
    calls, left = len(log), purse.left
    await asyncio.sleep(0.1)
    return ending, len(log) - calls, left == 100 - 3 * calls - (3 * len(briefs) if run is nested else 0)


async def alone():
    log.clear()
    purse = Purse(100)
    job = asyncio.create_task(spawn((20, "late"), purse, 90, look))
    await asyncio.sleep(0.025)
    job.cancel()
    try:
        return await job
    except asyncio.CancelledError:
        return "cancelled", purse.left == 100 - 3 * len(log)


got = asyncio.run(one())
check("one helper, and the change comes back", got, ({"status": "done", "found": "Halden, 14%"}, 88))
got = asyncio.run(nothing())
check("a helper that found nothing is still done", got, ({"status": "done", "found": None}, 97))
got = asyncio.run(crash())
check("a helper that crashes", got, ({"status": "failed", "found": None}, 94))
got = asyncio.run(greedy())
check("a helper that wants more than its share", got, ({"status": "failed", "found": None}, 70))
got = asyncio.run(poor(29))
check("29 cents for a helper of 30: not started", got, ("refused", 29, 0))
got = asyncio.run(poor(30))
check("30 cents for a helper of 30: started", got, ("done", 27, 1))
reports, left, first = asyncio.run(several())
check("several, in the order of the briefs", [r["status"] for r in reports], ["done", "failed", "done"])
check("with what each one found", [r["found"] for r in reports], ["slow", None, "quick"])
check("and the change from all of them", left, 82)
check("they ran at the same time", sorted(first), [(1, "quick"), (2, "crash"), (3, "slow")])
got = asyncio.run(too_many())
check("money for two helpers, and three briefs", got, (["done", "done", "refused"], 58))
got = asyncio.run(tree())
check("helpers of helpers pay from their parent's purse", got, ([["done", "done", "refused"], ["failed"]], 36))
got = asyncio.run(alone())
check("one helper is cancelled, and its change comes back", got, ("cancelled", True))
got = asyncio.run(cancelled([(20, "a"), (20, "b")], look, 50))
check("cancelled: how it ends, calls made afterwards, and the change is back", got, ("cancelled", 0, True))
got = asyncio.run(cancelled([[(20, "a")], [(20, "b")]], nested, 40))
check("the same with helpers of helpers", got, ("cancelled", 0, True))
