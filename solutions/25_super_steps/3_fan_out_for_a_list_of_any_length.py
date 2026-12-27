# Exercise 25.3: Fan-out for a list of any length
#
# Write `fan_out_step(state, fan_fn, worker_fn, reducers)`. Call `fan_fn(state)` to get a
# list of `(item)` work payloads (like `Send` targets), run
# `worker_fn(copy.deepcopy(snapshot), item)` on each item against the frozen snapshot of
# `state`, and join all returned updates using `reducers` (defaulting to replace). Return
# the new state.

import copy


def fan_out_step(state: dict, fan_fn, worker_fn, reducers: dict) -> dict:
    snapshot = copy.deepcopy(state)
    items = fan_fn(copy.deepcopy(snapshot))
    updates = [worker_fn(copy.deepcopy(snapshot), item) for item in items]
    next_state = dict(snapshot)
    for upd in updates:
        for k, v in upd.items():
            r = reducers.get(k)
            next_state[k] = r(next_state.get(k), v) if r else v
    return next_state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


append = lambda cur, upd: [*(cur or []), *upd]
add = lambda cur, upd: (cur or 0) + upd

def make_jobs(s):
    return [{"doc": d} for d in s["docs"]]

def summarize(s, item):
    return {"summaries": [f"{item['doc']}:{len(s['summaries'])}"], "count": 1}

initial = {"docs": ["a.pdf", "b.pdf", "c.pdf"], "summaries": [], "count": 0}
out = fan_out_step(initial, make_jobs, summarize, {"summaries": append, "count": add})
check("three summaries produced", out["summaries"], ["a.pdf:0", "b.pdf:0", "c.pdf:0"])
check("count summed across branches", out["count"], 3)
check("original state untouched", initial["summaries"], [])

empty = fan_out_step({"docs": [], "summaries": [], "count": 0}, make_jobs, summarize, {"summaries": append, "count": add})
check("empty fan-out works cleanly", empty["count"], 0)
