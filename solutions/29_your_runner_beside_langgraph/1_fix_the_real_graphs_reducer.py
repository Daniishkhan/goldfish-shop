# Exercise 29.1: Fix the real graph's reducer
#
# This real LangGraph 1.3.6 graph runs two parallel branches (`research_a` and
# `research_b`) that both return `{"notes": [...]}`. Because `State["notes"]` has no
# reducer annotation (`list[str]` instead of `Annotated[list[str], add]`), LangGraph
# raises `InvalidUpdateError` on concurrent writes. Change the `notes` annotation in
# `State` so both parallel notes are kept.

from operator import add
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    notes: Annotated[list[str], add]  # <- change this line to use the add reducer


def research_a(_state: State):
    return {"notes": ["policy: 30d"]}


def research_b(_state: State):
    return {"notes": ["vip: yes"]}


def run_parallel():
    g = StateGraph(State)
    g.add_node("a", research_a)
    g.add_node("b", research_b)
    g.add_edge(START, "a")
    g.add_edge(START, "b")
    g.add_edge("a", END)
    g.add_edge("b", END)
    app = g.compile()
    try:
        return app.invoke({"notes": ["late"]})
    except Exception as err:
        return {"error": type(err).__name__}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


out = run_parallel()
print("result:", out)
check("no error raised", "error" not in out, True)
check("all three notes present", sorted(out.get("notes", [])), ["late", "policy: 30d", "vip: yes"])
