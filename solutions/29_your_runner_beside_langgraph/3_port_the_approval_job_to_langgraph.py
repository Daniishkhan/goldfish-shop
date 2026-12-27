# Exercise 29.3: Port the approval job to LangGraph
#
# Build `build_approval_app(saver)` using real LangGraph 1.3.6. Define a graph with
# `State` (`order: str`, `amount: int`, `approved: bool | None`, `charges:
# Annotated[list[str], add]`, `status: str`). Wire `START -> "ask" -> "charge" -> END`. In
# `"ask"`, call `interrupt(f"Refund ${state['amount']} for {state['order']}?")` and return
# `{"approved": bool(ans)}`. In `"charge"`, if `state["approved"]` is true, return
# `{"charges": [state["order"]], "status": "refunded"}`; otherwise return `{"status":
# "denied"}` without touching `charges`. Compile with `checkpointer=saver` and return the
# compiled app.

from operator import add
from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class ApprovalState(TypedDict):
    order: str
    amount: int
    approved: bool | None
    charges: Annotated[list[str], add]
    status: str


def build_approval_app(saver):
    def ask(state: ApprovalState):
        ok = interrupt(f"Refund ${state['amount']} for {state['order']}?")
        return {"approved": bool(ok)}

    def charge(state: ApprovalState):
        if state["approved"]:
            return {"charges": [state["order"]], "status": "refunded"}
        return {"status": "denied"}

    g = StateGraph(ApprovalState)
    g.add_node("ask", ask)
    g.add_node("charge", charge)
    g.add_edge(START, "ask")
    g.add_edge("ask", "charge")
    g.add_edge("charge", END)
    return g.compile(checkpointer=saver)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


saver = InMemorySaver()
app = build_approval_app(saver)
check("compiled app returned", app is not None, True)

cfg1 = {"configurable": {"thread_id": "t-approve"}}
paused = app.invoke({"order": "812", "amount": 40, "approved": None, "charges": [], "status": "open"}, cfg1)
check("paused with prompt", paused.get("__interrupt__", [None])[0].value if "__interrupt__" in paused else None, "Refund $40 for 812?")

done1 = app.invoke(Command(resume=True), cfg1)
check("approved status", done1["status"], "refunded")
check("charged exactly once", done1["charges"], ["812"])

cfg2 = {"configurable": {"thread_id": "t-deny"}}
app.invoke({"order": "900", "amount": 90, "approved": None, "charges": [], "status": "open"}, cfg2)
done2 = app.invoke(Command(resume=False), cfg2)
check("denied status", done2["status"], "denied")
check("not charged when denied", done2["charges"], [])
