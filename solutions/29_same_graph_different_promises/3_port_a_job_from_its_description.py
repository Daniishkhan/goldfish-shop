# Exercise 29.3: Port a job from its description (about 20 minutes)
#
# A bank decides on loans. This is the job, as a colleague wrote it on the whiteboard:
#
# - `score` and `fraud` both start at once. Each of them adds one note to `notes`.
# - When both are done, `ask` stops, and shows a person the notes. The question is
#   `state["notes"]` itself.
# - The answer goes into `ok`. If it's `True`, `sign` runs next. If it's `False`,
#   `refuse` does. Then the job is over.
#
# Fill in the state's reducer, `ask`, and the wiring. The steps `score`, `fraud`, `sign`
# and `refuse` are ready to use. Then write `deliver`, which hands one message to the
# graph. A message is either `{"start": {...}}` or `{"ok": True}` (or `False`). The queue
# may deliver the start twice, even after the job is over, and the second one mustn't
# change anything.

from operator import add
from typing import Annotated, TypedDict

from langgraph.graph import START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict):
    notes: Annotated[list, add]
    ok: bool


def ask(state):
    return {"ok": interrupt(state["notes"])}


def build(saver, score, fraud, sign, refuse):
    g = StateGraph(State)
    for step in (score, fraud, ask, sign, refuse):
        g.add_node(step.__name__, step)
    g.add_edge(START, "score")
    g.add_edge(START, "fraud")
    g.add_edge(["score", "fraud"], "ask")
    g.add_conditional_edges(
        "ask", lambda s: "sign" if s["ok"] else "refuse")
    return g.compile(checkpointer=saver)


def deliver(graph, job, message):
    config = {"configurable": {"thread_id": job}}
    if "ok" in message:
        answer = Command(resume=message["ok"])
        return graph.invoke(answer, config)
    known = graph.get_state(config).values
    start = None if known else message["start"]
    return graph.invoke(start, config)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from langgraph.checkpoint.memory import InMemorySaver

ran = []


def step(name, **update):
    def run(state):
        ran.append(name)
        return dict(update)

    run.__name__ = name
    return run


STEPS = [
    step("score", notes=["score 710"]),
    step("fraud", notes=["no fraud found"]),
    step("sign"),
    step("refuse"),
]


def tell(graph, job, message):
    """What the job says. A crash is an answer too."""
    try:
        result = deliver(graph, job, message)
    except Exception as error:
        return f"{type(error).__name__}: {str(error)[:90]}"
    if "__interrupt__" not in result:
        return "over", sorted(result["notes"])
    asked = result["__interrupt__"][0].value
    return "asks", sorted(asked) if isinstance(
        asked, list
    ) else asked


BOTH = ["no fraud found", "score 710"]
saver = InMemorySaver()
start = {"start": {"notes": []}}
check(
    "it asks a person, with both notes",
    tell(build(saver, *STEPS), "loan-1", start),
    ("asks", BOTH),
)
check("so far these have run", sorted(ran), ["fraud", "score"])
check(
    "the start comes again: still the same question",
    tell(build(saver, *STEPS), "loan-1", start),
    ("asks", BOTH),
)
check("and nothing ran twice", sorted(ran), ["fraud", "score"])
check(
    "a yes, on another worker",
    tell(build(saver, *STEPS), "loan-1", {"ok": True}),
    ("over", BOTH),
)
check("so it's signed", ran[2:], ["sign"])
check(
    "the start comes a third time, after the end",
    tell(build(saver, *STEPS), "loan-1", start),
    ("over", BOTH),
)
check("and nothing happens", ran[2:], ["sign"])
ran.clear()
tell(build(saver, *STEPS), "loan-2", start)
check(
    "a second loan has questions of its own",
    sorted(ran),
    ["fraud", "score"],
)
check(
    "a no",
    tell(build(saver, *STEPS), "loan-2", {"ok": False}),
    ("over", BOTH),
)
check("so it's refused, and not signed", ran[2:], ["refuse"])
