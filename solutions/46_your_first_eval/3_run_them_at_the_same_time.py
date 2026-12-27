# Exercise 46.3: Run them at the same time
#
# Write `async def run_eval(tasks, run_trial, tries=3)`. Each task is a dict with `"id"`.
# Call `await run_trial(task)` `tries` times per task concurrently using `asyncio.gather`,
# and return a list of rows `(task_id, pass_at_k, pass_pow_k)` in the original task order,
# where `pass_at_k` is `any(outcomes)` and `pass_pow_k` is `all(outcomes)`. Also print one
# table line per task.

import asyncio


async def run_eval(tasks: list[dict], run_trial, tries: int = 3) -> list[tuple[str, bool, bool]]:
    async def score_one(task):
        outcomes = await asyncio.gather(*(run_trial(task) for _ in range(tries)))
        at_k = any(outcomes)
        pow_k = all(outcomes)
        print(f"{task['id']:12} pass@{tries}={at_k!s:5} pass^{tries}={pow_k!s:5}")
        return (task["id"], at_k, pow_k)

    return list(await asyncio.gather(*(score_one(t) for t in tasks)))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


scripts = {
    "t-always": [True, True, True],
    "t-flaky": [True, False, True],
    "t-broken": [False, False, False],
}
seen = {}


async def fake_trial(task):
    await asyncio.sleep(0.01)
    idx = seen.get(task["id"], 0)
    seen[task["id"]] = idx + 1
    return scripts[task["id"]][idx]


rows = asyncio.run(run_eval([{"id": "t-always"}, {"id": "t-flaky"}, {"id": "t-broken"}], fake_trial, tries=3))
check(
    "task scores",
    rows,
    [
        ("t-always", True, True),
        ("t-flaky", True, False),
        ("t-broken", False, False),
    ],
)
