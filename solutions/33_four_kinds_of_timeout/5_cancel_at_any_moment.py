# Exercise 33.5: Cancel at any moment (about 30 minutes)
#
# Write a report that can be cancelled at every point without leaving a mess. These are
# ready to use, and each has to be awaited:
#
# - `files.lock(company)` and `files.unlock(company)`. Unlocking a file that you haven't
#   locked does no harm.
# - `files.read(company, part)`, for `part` 1 and 2.
# - `registry.order(company)` buys an extract for $12, and returns the receipt. It can't
#   be undone.
#
# `write_report` locks the file, reads part 1, orders the extract, puts the receipt in the
# list `receipts`, reads part 2, and unlocks. Then it returns `"done"`. If it's cancelled:
#
# - the file is unlocked in the end, whatever happened
# - an order that has begun is allowed to finish, and its receipt goes in the list
# - nothing new is begun, apart from unlocking
# - the cancellation gets through, so that whoever cancelled can see that it worked
#
# If a step fails with an error, unlock and let the error through. The checks cancel your
# function at every moment until it unlocks, one after another. An order that you have
# started as a task counts as begun.

import asyncio


async def write_report(company, files, registry, receipts):
    try:
        await files.lock(company)
        await files.read(company, 1)
        order = asyncio.create_task(registry.order(company))
        try:
            receipts.append(await asyncio.shield(order))
        except asyncio.CancelledError:
            receipts.append(await order)
            raise
        await files.read(company, 2)
        return "done"
    finally:
        await files.unlock(company)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class World:
    """The files and the registry. Each thing takes a few turns of the event loop."""

    def __init__(self, fails=None):
        self.locked, self.did, self.done, self.paid, self.fails = False, [], [], 0, fails

    async def step(self, name):
        self.did.append(name)
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        if name == self.fails:
            raise ValueError(name)
        self.done.append(name)

    async def lock(self, company):
        self.locked = True
        await self.step("lock")

    async def unlock(self, company):
        await self.step("unlock")
        self.locked = False

    async def read(self, company, part):
        await self.step(f"read {part}")

    async def order(self, company):
        await self.step("order")
        self.paid += 12
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        return f"receipt for {company}"


async def run(cancel_after=None, fails=None):
    """Runs one report, and cancels it after so many turns of the loop."""
    world, receipts, begun, during = World(fails), [], None, None
    job = asyncio.create_task(write_report("Harbour Foods", world, world, receipts))
    if cancel_after is not None:
        for _ in range(cancel_after):
            await asyncio.sleep(0)
        if not job.done() and "unlock" not in world.did:
            begun, ordering, during = len(world.did), "read 1" in world.done, (world.did or ["the start"])[-1]
            job.cancel()
    await asyncio.wait([job], timeout=5)
    ended = "cancelled" if job.cancelled() else "still going" if not job.done() else repr(job.exception() or job.result())
    for _ in range(9):
        await asyncio.sleep(0)  # an order that was left alone would still be going
    # once part 1 has been read, the order may already be on its way
    after = [] if begun is None else [d for d in world.did[begun:] if d != "unlock" and not (d == "order" and ordering)]
    return world, receipts, ended, during, after


async def every_moment():
    """The first thing that goes wrong, whenever it's cancelled."""
    times, paid_and_cancelled = 0, 0
    for turns in range(60):
        world, receipts, ended, during, after = await run(turns)
        if during is None:
            break
        times += 1
        when = f"cancelled during {during!r}"
        if world.locked:
            return f"{when}: the file is still locked"
        if after:
            return f"{when}: it went on to {after[0]!r}"
        if world.paid > 12:
            return f"{when}: it ordered twice, and paid ${world.paid}"
        if world.paid and receipts != ["receipt for Harbour Foods"]:
            return f"{when}: paid ${world.paid}, and the receipts are {receipts}"
        if "order" in world.did and not world.paid:
            return f"{when}: the order was cut short"
        if ended != "cancelled":
            return f"{when}: it ended with {ended}, and not as cancelled"
        paid_and_cancelled += world.paid > 0
    return "fine" if times > 9 and paid_and_cancelled > 3 else "it was over before it could be cancelled"


world, receipts, ended, *_ = asyncio.run(run())
check("without a cancellation: what it did", world.did, ["lock", "read 1", "order", "read 2", "unlock"])
check("the receipts, and how it ended", (receipts, ended), (["receipt for Harbour Foods"], "'done'"))
check("cancelled at every moment until it unlocks", asyncio.run(every_moment()), "fine")
world, receipts, ended, *_ = asyncio.run(run(fails="read 1"))
check("reading fails", (world.locked, world.paid, ended), (False, 0, "ValueError('read 1')"))
world, receipts, ended, *_ = asyncio.run(run(fails="order"))
check("the order fails", (world.locked, receipts, ended), (False, [], "ValueError('order')"))
