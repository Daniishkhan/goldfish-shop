# Exercise 24.3: The runner (about 20 minutes)
#
# Write the runner from this chapter, from memory if you can. `nodes` is a dict of
# functions. In `edges`, what comes after a node is either a name or a pair: a function,
# and a dict that says where each of its answers leads.
#
# `run` returns the state at the end. These are the rules:
#
# - A node gets the state and returns an update. Join them with `|`. Don't change the
#   dict that you were given.
# - Give an edge's function a copy of the state, `dict(state)`, so that it can't write
#   in it.
# - If its answer isn't in its dict, raise a `LookupError`. (A `KeyError` is one.)
# - Run at most `limit` nodes. A job that reaches `END` with exactly that many is fine.
#   Otherwise raise `TooManySteps(state)`, with the state so far, so that the work isn't
#   lost.

END = "end"


class TooManySteps(Exception):
    def __init__(self, state):
        super().__init__("too many steps")
        self.state = state


def run(nodes, edges, state, start, limit=50):
    name = start
    for _ in range(limit):
        state = state | nodes[name](state)
        edge = edges[name]
        if not isinstance(edge, str):
            choose, ways = edge
            edge = ways[choose(dict(state))]
        if edge == END:
            return state
        name = edge
    raise TooManySteps(state)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def trying(*args, **more):
    """What came back, or what was raised."""
    try:
        return run(*args, **more)
    except Exception as error:
        return error


path = []


def node(name, **update):
    return lambda state: path.append(name) or dict(update)


line = {"a": "b", "b": "c", "c": END}
three = {name: node(name, **{name: 1}) for name in "abc"}
given = {"case": 4107}
check("three nodes in a row", trying(three, line, given, "a"), {"case": 4107, "a": 1, "b": 1, "c": 1})
check("in this order", path, ["a", "b", "c"])
check("the dict that you were given is as it was", given, {"case": 4107})
path.clear()
check("starting in the middle", trying(three, line, {}, "b"), {"b": 1, "c": 1})
check("exactly as many nodes as the limit", trying(three, line, {}, "a", limit=3), {"a": 1, "b": 1, "c": 1})
path.clear()
error = trying(three, line, {}, "a", limit=2)
check("one too many", type(error).__name__, "TooManySteps")
check("it ran only", path, ["a", "b"])
check("and it hands over the work so far", error.state, {"a": 1, "b": 1})

seen = []


def write(state):
    return {"drafts": state.get("drafts", 0) + 1}


def review(state):
    seen.append(state["drafts"])
    return {"approved": state["drafts"] == state["good_one"]}


def choose(state):
    if state["approved"]:
        return "good"
    return "stuck" if state["drafts"] >= 5 else "again"


letters = {"write": write, "review": review, "send": node("send", sent=True), "person": node("person", waiting=True)}
ways = {"write": "review", "review": (choose, {"good": "send", "again": "write", "stuck": "person"}), "send": END, "person": END}
check("approved on the third draft", trying(letters, ways, {"good_one": 3}, "write"), {"good_one": 3, "drafts": 3, "approved": True, "sent": True})
check("the reviewer saw drafts", seen, [1, 2, 3])
check("never approved", trying(letters, ways, {"good_one": 0}, "write"), {"good_one": 0, "drafts": 5, "approved": False, "waiting": True})
straight = ways | {"review": (choose, {"good": END, "again": "write", "stuck": END})}
check("an edge can lead straight to the end", trying(letters, straight, {"good_one": 2}, "write"), {"good_one": 2, "drafts": 2, "approved": True})


def scribble(state):
    state["count"] = state.get("count", 0) + 1
    return "good" if state["count"] >= 2 else "again"


error = trying(letters, ways | {"review": (scribble, {"good": "send", "again": "write"})}, {"good_one": 0}, "write", limit=20)
check("an edge that counts gets nowhere", type(error).__name__, "TooManySteps")
check("and leaves nothing in the state", getattr(error, "state", {}).get("count"), None)
error = trying(letters, ways | {"review": (lambda state: "perfect", {"good": "send"})}, {"good_one": 0}, "write")
check("an answer that isn't in the dict", isinstance(error, LookupError), True)
quiet = {"a": lambda state: {}, "b": lambda state: {"seen": state["old"]}}
check("a node with nothing to report changes nothing", trying(quiet, {"a": "b", "b": END}, {"old": 7}, "a"), {"old": 7, "seen": 7})
