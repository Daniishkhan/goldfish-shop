# Exercise 26.2: Saved before the work was done
#
# This runner saves the checkpoint before running the node. When step 2 (`"charge"`)
# crashes, the checkpointer already claims step 2 is complete and moves on to step 3
# (`"email"`) on recovery, skipping `"charge"` completely. Fix the order in `run_step` so
# the checkpoint is saved only after the step finishes.


def run_with_ckpt(nodes, edges, ckpts, thread_id, start, crash_on=None):
    saved = ckpts.get(thread_id)
    state, cur = (dict(saved["state"]), saved["next"]) if saved else ({}, start)
    while cur != "__end__":
        if cur == crash_on:
            raise RuntimeError(f"crashed in {cur}")
        state = {**state, **nodes[cur](state)}
        nxt = edges[cur]
        ckpts[thread_id] = {"state": dict(state), "next": nxt}
        cur = nxt
    return state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


nodes = {
    "quote": lambda s: {"log": [*s.get("log", []), "quoted"]},
    "charge": lambda s: {"log": [*s["log"], "charged"]},
    "email": lambda s: {"log": [*s["log"], "emailed"]},
}
edges = {"quote": "charge", "charge": "email", "email": "__end__"}
ckpts = {}

try:
    run_with_ckpt(nodes, edges, ckpts, "t1", "quote", crash_on="charge")
except RuntimeError:
    pass

final = run_with_ckpt(nodes, edges, ckpts, "t1", "quote")
print("final log:", final["log"])
check("nothing was skipped", final["log"], ["quoted", "charged", "emailed"])
