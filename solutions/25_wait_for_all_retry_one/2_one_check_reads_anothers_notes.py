# Exercise 25.2: One check reads another's notes (about 10 minutes)
#
# Two checks run side by side on one supplier. When the accounts come back first, the
# court check finds a note about them and searches ten years instead of one. So the same
# supplier gets a different report on a fast day and on a slow one.
#
# Change `super_step` so that no node can see or change what another one is doing, however
# deep in the state it looks. The state that was handed in has to stay as it was, too.

import asyncio
from copy import deepcopy


async def super_step(nodes, state):
    """Runs them side by side. Gives their updates, in order."""
    return await asyncio.gather(
        *(node(deepcopy(state)) for node in nodes))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def accounts(wait):
    async def node(state):
        await asyncio.sleep(wait)
        state["supplier"]["notes"].append("late accounts")
        state["risk"] = "high"
        return {"risk": "high"}
    return node


def courts(wait):
    async def node(state):
        await asyncio.sleep(wait)
        worried = state["supplier"]["notes"] or state["risk"] == "high"
        return {"years": 10 if worried else 1}
    return node


def fresh():
    return {"supplier": {"name": "Cobalt", "notes": []}, "risk": "unknown"}


state = fresh()
fast = asyncio.run(super_step([accounts(0), courts(0.03)], state))
check("the accounts come back first", fast, [{"risk": "high"}, {"years": 1}])
check("the state that was handed in", state, fresh())
slow = asyncio.run(super_step([courts(0), accounts(0.03)], fresh()))
check("the courts come back first", slow, [{"years": 1}, {"risk": "high"}])
state = fresh()
state["supplier"]["notes"].append("a lawsuit in 2024")
old = asyncio.run(super_step([courts(0.03), accounts(0)], state))
check("a note from an earlier step is still seen", old, [{"years": 10}, {"risk": "high"}])
