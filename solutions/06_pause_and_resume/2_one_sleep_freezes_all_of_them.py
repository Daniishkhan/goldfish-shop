# Exercise 6.2: One sleep freezes all of them
#
# `fetch` uses blocking `time.sleep`, so job 0 finishes completely before job 1 even
# starts. Replace the blocking sleep with `await asyncio.sleep` so both jobs start before
# either finishes.

import asyncio
import time


async def fetch(name: str, log: list[str]) -> None:
    log.append(f"start {name}")
    await asyncio.sleep(0.01)
    log.append(f"end {name}")


async def run_both() -> list[str]:
    log = []
    await asyncio.gather(fetch("A", log), fetch("B", log))
    return log


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import time as _time

blocked = []
_orig_sleep = _time.sleep
_time.sleep = lambda s: (blocked.append(s), _orig_sleep(s))[1]
try:
    log = asyncio.run(run_both())
finally:
    _time.sleep = _orig_sleep
print("event log:", log)
check("no blocking time.sleep", len(blocked), 0)
check("both start before A ends", log[:2], ["start A", "start B"])
check("all four events recorded", len(log), 4)
