# Exercise 24.2: The unreachable node
#
# A graph has three nodes: `"draft"`, `"review"` and `"escalate"`. When a draft fails
# twice, `route_review` is supposed to send it to `"escalate"`, which marks the ticket for
# a person. A typo in `edges` or `route_review` leaves `"escalate"` unreachable. Fix the
# bug so every node is reachable and failed drafts escalate.

END = "__end__"


def draft(state):
    return {"attempt": state.get("attempt", 0) + 1, "ok": False}


def review(state):
    return {"needs_human": not state["ok"] and state["attempt"] >= 2}


def escalate(state):
    return {"status": "escalated"}


def route_review(state):
    if state["needs_human"]:
        return "escalate"
    return "draft"


nodes = {"draft": draft, "review": review, "escalate": escalate}
edges = {"draft": "review", "review": route_review, "escalate": END}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def run(limit=10):
    state, cur, visited = {}, "draft", []
    for _ in range(limit):
        if cur == END:
            return state, visited
        visited.append(cur)
        state = {**state, **nodes[cur](state)}
        nxt = edges[cur]
        cur = nxt(state) if callable(nxt) else nxt
    raise RuntimeError("limit")


final, visited = run()
print("visited:", visited)
check("escalate node ran", "escalate" in visited, True)
check("ticket escalated", final.get("status"), "escalated")
