# Exercise 46.5: Your own eval runner (about 30 minutes)
#
# Write the runner that you'd start a real project with. It runs all the tries at once,
# but never more than `at_once` at the same moment.
#
# `await run_all(tasks, agent, make_bank, tries, at_once, seconds)` returns a dict: for
# each task's `id`, a list with one result for each try, in order. A result is `"pass"`,
# `"fail"` or `"error"`.
#
# - `agent(message, bank)` is a coroutine, so you have to `await` it. It changes the
#   bank that you give it.
# - Each try starts from a bank of its own, from `make_bank()`. `task["right"]` is the
#   whole bank as it should be afterwards.
# - A try that takes longer than `seconds` is a `"fail"`. The clock starts when the try
#   does, and not while it's waiting for its turn.
# - `OurFault` is an `"error"`. This runner doesn't repeat those, it only reports them.
# - Any other exception is a `"fail"`. No try may bring down the others.
#
# Then write `report(results)`, which returns a dict with
#
# - `score`: the share of `"pass"` among the tries that ended in `"pass"` or `"fail"`,
#   or `None` if there were none
# - `every_time`: how many tasks have only `"pass"`
# - `errors`: how many tries ended in `"error"`
# - `by_try`: for each position, how many tasks passed on that try. The first number is
#   for all the first tries. If the numbers climb or fall, the tries are probably not
#   separate.

import asyncio


class OurFault(Exception):
    """The provider was busy, or the test bank was down."""


async def run_all(tasks, agent, make_bank,
                  tries, at_once, seconds):
    turn = asyncio.Semaphore(at_once)

    async def one_try(task):
        async with turn:
            bank = make_bank()
            try:
                await asyncio.wait_for(
                    agent(task["message"], bank), seconds)
            except OurFault:
                return "error"
            except Exception:
                return "fail"
            return "pass" if bank == task["right"] else "fail"

    todo = [one_try(t) for t in tasks for n in range(tries)]
    done = await asyncio.gather(*todo)
    return {
        task["id"]: list(done[i * tries:(i + 1) * tries])
        for i, task in enumerate(tasks)
    }


def report(results: dict[str, list[str]]) -> dict:
    rows = list(results.values())
    all_of_them = [result for row in rows for result in row]
    passed = all_of_them.count("pass")
    ran = passed + all_of_them.count("fail")
    return {
        "score": passed / ran if ran else None,
        "every_time": sum(set(row) == {"pass"} for row in rows),
        "errors": all_of_them.count("error"),
        "by_try": [n.count("pass") for n in zip(*rows)],
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


A, B = "active", "blocked"
TASKS = [{"id": name, "message": name, "right": {"credit": right}} for name, right in
         (("stolen", B), ("found", A), ("slow", B), ("busy", B), ("bug", B), ("slips", B))]
seen = {"now": 0, "most": 0, "dirty": 0, "started": {}}


async def agent(message, bank):
    n = seen["started"][message] = seen["started"].get(message, 0) + 1
    seen["now"] += 1
    seen["most"] = max(seen["most"], seen["now"])
    seen["dirty"] += bank != {"credit": A}
    try:
        await asyncio.sleep(0.02 if n % 2 else 0.01)  # they don't finish in the order that they started
        if message == "slow":
            bank["credit"] = B
            await asyncio.sleep(30)
        if message == "busy" and n == 2:
            raise OurFault("the provider is busy")
        if message == "bug":
            raise KeyError("credit")
        if message != "found" and not (message == "slips" and n > 1):
            bank["credit"] = B
    finally:
        seen["now"] -= 1


def go(tasks, tries, at_once, seconds=0.3):
    seen.update(now=0, most=0, dirty=0, started={})
    return asyncio.run(run_all(tasks, agent, lambda: {"credit": A}, tries, at_once, seconds))


got = go(TASKS, tries=3, at_once=4)
check("a stolen card", got.get("stolen"), ["pass"] * 3)
check("a card that should be left alone", got.get("found"), ["pass"] * 3)
check("a try that takes too long", got.get("slow"), ["fail"] * 3)
check("the provider is busy on the second try", got.get("busy"), ["pass", "error", "pass"])
check("a bug in the agent", got.get("bug"), ["fail"] * 3)
check("it works once, and then only says so", got.get("slips"), ["pass", "fail", "fail"])
check("the tasks are in order", list(got), [t["id"] for t in TASKS])
check("tries that ran at the same moment, at most", seen["most"], 4)
check("every try began with a clean bank", seen["dirty"], 0)
check("no try ran twice", set(seen["started"].values()), {3})

many = go(TASKS[:1], tries=20, at_once=1, seconds=0.2)
check("one at a time, so the last one waits longer than the limit", many, {"stolen": ["pass"] * 20})
check("and only one ran at a time", seen["most"], 1)
go(TASKS[:2], tries=5, at_once=10)
check("ten tries, with room for ten", seen["most"], 10)

check("the report", report(got), {"score": 9 / 17, "every_time": 2, "errors": 1, "by_try": [4, 2, 3]})
leaky = {"a": ["pass", "pass", "pass"], "b": ["fail", "pass", "pass"], "c": ["fail", "fail", "pass"]}
check("tries that share a bank give themselves away", report(leaky), {"score": 6 / 9, "every_time": 1, "errors": 0, "by_try": [1, 2, 3]})
check("nothing ran", report({"a": ["error", "error"]}), {"score": None, "every_time": 0, "errors": 2, "by_try": [0, 0]})
check("a task with an error wasn't right every time", report({"a": ["pass", "error"]}), {"score": 1.0, "every_time": 0, "errors": 1, "by_try": [1, 0]})
