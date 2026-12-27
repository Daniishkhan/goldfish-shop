# Exercise 24.1: Send rejected drafts back
#
# Right now `route_review` sends every draft straight to `END`, even when `approved` is
# false. Change one line in `route_review` so rejected drafts go back to `"draft"` instead
# of finishing early.

END = "__end__"


def draft(state):
    attempt = state.get("attempt", 0) + 1
    reply = "v2: refund approved" if attempt >= 2 else "v1: sorry"
    return {"attempt": attempt, "reply": reply}


def review(state):
    return {"approved": "refund approved" in state["reply"]}


def route_review(state):
    return END if state["approved"] else "draft"  # <- change this line so rejected drafts go back to "draft"


def run_graph(nodes, edges, state, start, limit=10):
    current = start
    for _ in range(limit):
        if current == END:
            return state
        state = {**state, **nodes[current](state)}
        nxt = edges[current]
        current = nxt(state) if callable(nxt) else nxt
    raise RuntimeError("hit step limit")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


out = run_graph({"draft": draft, "review": review}, {"draft": "review", "review": route_review}, {}, "draft")
print("final:", out)
check("draft ran twice", out["attempt"], 2)
check("final reply is approved", out["approved"], True)
