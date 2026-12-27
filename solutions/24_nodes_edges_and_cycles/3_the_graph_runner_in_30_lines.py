# Exercise 24.3: The graph runner in 30 lines
#
# Write `run_graph(nodes, edges, reducers, state, start, limit=10)`. At each step, if
# `current == END`, return `(state, "finished", steps_run)`. If `steps_run == limit`,
# return `(state, "limit", steps_run)`. Otherwise run `nodes[current](state)`, join the
# update using `reducers` (defaulting to replace), and move to `edges[current]` (calling
# it with the new state if it is callable).

END = "__end__"


def apply(state, update, reducers):
    out = dict(state)
    for k, v in update.items():
        fn = reducers.get(k)
        out[k] = fn(state.get(k), v) if fn else v
    return out


def run_graph(nodes: dict, edges: dict, reducers: dict, state: dict, start: str, limit: int = 10):
    current = start
    for step in range(limit):
        if current == END:
            return state, "finished", step
        update = nodes[current](state)
        state = apply(state, update, reducers)
        nxt = edges[current]
        current = nxt(state) if callable(nxt) else nxt
    return (state, "finished", limit) if current == END else (state, "limit", limit)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


add = lambda a, b: (a or 0) + b

def step_a(s):
    return {"count": 1, "log": [*(s.get("log") or []), "a"]}

def step_b(s):
    return {"count": 1, "log": [*s["log"], "b"]}

nodes = {"a": step_a, "b": step_b}
edges_ok = {"a": "b", "b": lambda s: END if s["count"] >= 4 else "a"}
out, status, steps = run_graph(nodes, edges_ok, {"count": add}, {}, "a", limit=10)
check("finishes cleanly", status, "finished")
check("exact step count", steps, 4)
check("count summed via reducer", out["count"], 4)

edges_loop = {"a": "b", "b": "a"}
out2, status2, steps2 = run_graph(nodes, edges_loop, {"count": add}, {}, "a", limit=3)
check("stops at limit", status2, "limit")
check("ran exact limit steps", steps2, 3)
check("count matches steps", out2["count"], 3)
