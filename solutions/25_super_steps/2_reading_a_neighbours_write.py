# Exercise 25.2: Reading a neighbour's write
#
# Two branches (`"left"` and `"right"`) run in the same super-step. Because both receive
# the same mutable `state` dictionary instead of an isolated copy, `"right"` sees the note
# written by `"left"`. Fix `run_superstep` so every branch reads the frozen state from
# before the super-step.

import copy


def run_superstep(state: dict, branches: list, reducers: dict) -> dict:
    snapshot = copy.deepcopy(state)
    updates = []
    for fn in branches:
        updates.append(fn(copy.deepcopy(snapshot)))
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


def left(s):
    s["notes"].append("leaked")
    return {"notes": ["from-left"], "saw_from_left": list(s["notes"])}

def right(s):
    return {"saw_from_right": list(s["notes"])}

append = lambda cur, upd: [*(cur or []), *upd]
start = {"notes": ["init"]}
out = run_superstep(start, [left, right], {"notes": append})
print("right saw:", out["saw_from_right"])
check("start unchanged", start["notes"], ["init"])
check("right saw only initial state", out["saw_from_right"], ["init"])
check("merged notes keep left update", out["notes"], ["init", "from-left"])
