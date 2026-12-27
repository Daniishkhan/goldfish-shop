# Exercise 25.4: Fix the pull request (about 30 minutes)
#
# This is the function from "Read this code". It passes its tests, where every check works
# the first time.
#
# `check(name, state)` asks about one supplier. It gives a list of findings, and an empty
# list means that nothing was found, which is an answer like any other. It may write in
# the state that it gets. When it raises a `LookupError`, the supplier isn't in the
# register and never will be. Any other error may pass.
#
# Return an update, and leave `state` as it was:
#
# - `"found"`: a list of `{"name": ..., "answer": ...}`, in the order of
#   `state["names"]`.
# - `"missing"`: the names that have no answer, in that order too.
#
# Give each supplier three tries at most, each within `limit` seconds, with `await
# pause(1)` before the second and `await pause(2)` before the third. One supplier's
# trouble must never cost another one a call.

import asyncio
from copy import deepcopy


async def check_suppliers(state, check, limit, pause):
    async def one(name):
        for attempt in range(3):
            if attempt:
                await pause(attempt)
            try:
                return await asyncio.wait_for(
                    check(name, deepcopy(state)), limit)
            except LookupError:
                return None  # it isn't there, so stop asking
            except Exception:
                pass  # it may work next time
        return None

    names = state["names"]
    answers = await asyncio.gather(*(one(n) for n in names))
    both = list(zip(names, answers))
    return {
        "found": [{"name": n, "answer": a}
                  for n, a in both if a is not None],
        "missing": [n for n, a in both if a is None],
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import Counter


class World:
    """Each supplier has a script: what its first, second and third calls do."""

    def __init__(self, limit=0.25, **script):
        self.script, self.limit = {n: list(s) for n, s in script.items()}, limit
        self.calls, self.pauses, self.read = Counter(), [], {}
        self.state = {"names": list(script), "notes": ["from the last step"]}

    async def check(self, name, state):
        self.calls[name] += 1
        state["notes"].append(name)
        wait, end = self.script[name].pop(0)
        await asyncio.sleep(wait)
        self.read[name] = list(state["notes"])
        if isinstance(end, Exception):
            raise end
        return end

    async def pause(self, seconds):
        self.pauses.append(seconds)
        await asyncio.sleep(0)

    def run(self):
        got = asyncio.run(check_suppliers(self.state, self.check, self.limit, self.pause))
        return got.get("found"), got.get("missing")


def ok(*names):
    return [{"name": n, "answer": [f"{n} is fine"]} for n in names]


def fine(name, wait=0.0):
    return (wait, [f"{name} is fine"])


hang, down = (1.5, ["far too late"]), (0.01, ConnectionError("no answer"))

world = World(Acme=[fine("Acme", 0.05)], Cobalt=[fine("Cobalt")], Delta=[fine("Delta", 0.02)])
check("three that work, in the order of the names", world.run(), (ok("Acme", "Cobalt", "Delta"), []))
check("the state that was handed in", world.state, {"names": ["Acme", "Cobalt", "Delta"], "notes": ["from the last step"]})
check("what Acme's check could read", world.read["Acme"], ["from the last step", "Acme"])

world = World(Acme=[fine("Acme")], Cobalt=[down, fine("Cobalt")], Delta=[fine("Delta", 0.1)])
check("one fails once, while Delta is still busy", world.run(), (ok("Acme", "Cobalt", "Delta"), []))
check("and only that one is asked again", dict(world.calls), {"Acme": 1, "Cobalt": 2, "Delta": 1})
check("after a pause", world.pauses, [1])
check("its second try starts from a clean copy", world.read["Cobalt"], ["from the last step", "Cobalt"])

world = World(limit=0.12, Acme=[hang, down, fine("Acme")], Cobalt=[fine("Cobalt")])
check("one hangs, fails, and then works", world.run(), (ok("Acme", "Cobalt"), []))
check("with two pauses", world.pauses, [1, 2])

world = World(Acme=[fine("Acme")], Cobalt=[down, down, down, fine("Cobalt")], Delta=[fine("Delta")])
check("one fails three times, and the report says so", world.run(), (ok("Acme", "Delta"), ["Cobalt"]))
check("with three tries and two pauses", (world.calls["Cobalt"], world.pauses), (3, [1, 2]))

world = World(Acme=[(0, LookupError("not in the register")), fine("Acme")], Cobalt=[(0, [])])
check("one isn't in the register, and one has no findings", world.run(), ([{"name": "Cobalt", "answer": []}], ["Acme"]))
check("asking again won't help", (world.calls["Acme"], world.pauses), (1, []))

world = World(Delta=[down] * 3, Acme=[down] * 3)
check("none of them answers", world.run(), ([], ["Delta", "Acme"]))
