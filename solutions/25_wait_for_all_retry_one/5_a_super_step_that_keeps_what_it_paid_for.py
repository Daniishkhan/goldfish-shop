# Exercise 25.5: A super-step that keeps what it paid for (about 45 minutes)
#
# Build the step that you can start again. `sends` is a list of `(key, node, given)`, as
# long as this job needs. Each key is used only once.
#
# `super_step(state, sends, done, limit)` does this:
#
# - It calls `await node(given)` for each send whose key isn't in `done` yet. Each node
#   gets a copy of its own `given`, and at most `limit` of them run at a time.
# - As soon as a node finishes, its update goes into `done[key]`. In real life that's a
#   table, and the process may die a moment later.
# - If a node raises, the others still get to finish. Then the first error is raised, in
#   the order of `sends`.
# - If they all worked, it returns `merge(state, updates)`, with the updates in the
#   order of `sends`, the ones from last time included.
#
# `merge` is below the line, and it gives you a new state.

import asyncio
from copy import deepcopy


async def super_step(state, sends, done, limit):
    slots = asyncio.Semaphore(limit)

    async def one(key, node, given):
        if key in done:
            return
        async with slots:
            done[key] = await node(deepcopy(given))

    ends = await asyncio.gather(
        *(one(*send) for send in sends),
        return_exceptions=True)
    for error in ends:
        if error is not None:
            raise error
    return merge(state, [done[key] for key, *_ in sends])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import Counter


def merge(state, updates):
    """`found` has a reducer that adds to the list. Any other field is replaced."""
    new = dict(state)
    for update in updates:
        for field, value in update.items():
            new[field] = new[field] + value if field == "found" else value
    return new


class Checks:
    def __init__(self, waits, fails=()):
        self.waits, self.fails, self.done = waits, dict(fails), {}
        self.runs, self.now, self.most, self.saw = Counter(), 0, 0, {}

    async def node(self, given):
        name = given["name"]
        self.runs[name] += 1
        self.now += 1
        self.most = max(self.most, self.now)
        given["seen"].append(name)
        await asyncio.sleep(self.waits[name])
        self.now -= 1
        self.saw[name] = (sorted(self.done), list(given["seen"]))
        if self.fails.get(name, 0) > 0:
            self.fails[name] -= 1
            raise ConnectionError(f"{name} gave no answer")
        return {"found": [name]}

    def run(self, state, limit=10):
        shared = {"seen": []}  # every send points at the same list
        sends = [(f"check-{n}", self.node, {"name": n, **shared}) for n in self.waits]
        try:
            return asyncio.run(super_step(state, sends, self.done, limit))
        except ConnectionError as error:
            return str(error)


start = {"found": ["from before"], "round": 1}
checks = Checks({"Acme": 0.06, "Cobalt": 0.0, "Delta": 0.03})
check("three that work, in the order of sends", checks.run(start), {"found": ["from before", "Acme", "Cobalt", "Delta"], "round": 1})
check("the state that was handed in", start, {"found": ["from before"], "round": 1})
check("each has its own copy", checks.saw["Acme"][1], ["Acme"])
check("Cobalt was saved while Acme was still running", checks.saw["Acme"][0], ["check-Cobalt", "check-Delta"])
check("they ran side by side", checks.most, 3)

checks = Checks({"Acme": 0.0, "Cobalt": 0.02, "Delta": 0.08, "Ember": 0.01}, {"Cobalt": 2, "Ember": 1})
check("two fail, and Cobalt comes first in sends", checks.run(start), "Cobalt gave no answer")
check("and the others were kept, Delta too", sorted(checks.done), ["check-Acme", "check-Delta"])
check("start again, and Cobalt fails once more", checks.run(start), "Cobalt gave no answer")
check("the third time they're all in", checks.run(start), {"found": ["from before", "Acme", "Cobalt", "Delta", "Ember"], "round": 1})
check("how often each one ran", dict(checks.runs), {"Acme": 1, "Cobalt": 3, "Delta": 1, "Ember": 2})

checks = Checks({f"S{i}": 0.01 for i in range(7)})
check("seven, with room for three", checks.run({"found": []}, limit=3), {"found": [f"S{i}" for i in range(7)]})
check("the most that ran at once", checks.most, 3)
check("nothing to send", asyncio.run(super_step({"found": []}, [], {}, 3)), {"found": []})
