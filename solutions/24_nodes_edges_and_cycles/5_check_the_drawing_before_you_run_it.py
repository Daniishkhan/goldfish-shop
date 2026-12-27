# Exercise 24.5: Check the drawing before you run it (about 25 minutes)
#
# LangGraph finds an edge to a node that doesn't exist, if you list the ways out. It
# doesn't tell you about a node that nothing leads to, or a loop with no way out. Write a
# check that finds all three.
#
# `problems(nodes, edges, start)` returns a sorted list of pairs, and an empty one if all
# is well. `edges` has the shape of exercise 24.3: a name, or a function and a dict of
# ways out. Don't call the functions. Look at the dicts.
#
# - `("unknown", name)`: an edge leads to `name`, or the graph starts there, and there's
#   no such node
# - `("no edge", name)`: it's a node, and nothing says what comes after it
# - `("unreached", name)`: it's a node, and you can't get there from `start`
# - `("never ends", name)`: you can get to this node from `start`, and from there you
#   can't get to `END`
#
# A node with no edge can't get to the end either. For that one, report only `"no edge"`.
# But a node that leads only to it is `"never ends"`.

END = "end"


def ways_out(edge):
    if isinstance(edge, str):
        return {edge}
    return set(edge[1].values())


def reach(first, leads):
    """Everything that you can get to from here, with here."""
    seen, todo = set(), [first]
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += leads.get(name, ())
    return seen


def problems(nodes, edges, start):
    leads = {name: ways_out(e) for name, e in edges.items()}
    names = {start}.union(*leads.values())
    known = set(nodes) | {END}
    found = {("unknown", n) for n in names - known}
    found |= {("no edge", n) for n in nodes if n not in edges}
    here = reach(start, leads)
    found |= {("unreached", n) for n in set(nodes) - here}
    for n in here & set(nodes) & set(edges):
        if END not in reach(n, leads):
            found.add(("never ends", n))
    return sorted(found)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def do(state):
    raise AssertionError("don't call the functions")


def graph(*names, **edges):
    ways = {name: edge if isinstance(edge, str) else (do, edge) for name, edge in edges.items()}
    return {name: do for name in names}, ways


LETTER = {"write": "review", "review": {"good": "send", "again": "write", "stuck": "person"}, "send": END, "person": END}
FOUR = ("write", "review", "send", "person")
check("the chapter's graph", problems(*graph(*FOUR, **LETTER), "write"), [])
check("one node", problems(*graph("a", a=END), "a"), [])
check("a typo in a way out", problems(*graph(*FOUR, **LETTER | {"review": {"good": "send", "again": "write", "stuck": "persn"}}), "write"), [("unknown", "persn"), ("unreached", "person")])
check("a typo in a plain edge", problems(*graph("a", "b", a="c", b=END), "a"), [("never ends", "a"), ("unknown", "c"), ("unreached", "b")])
check("a typo in the start", problems(*graph("a", a=END), "aa"), [("unknown", "aa"), ("unreached", "a")])
check("a node that nothing leads to", problems(*graph(*FOUR, "polish", **LETTER, polish="send"), "write"), [("unreached", "polish")])
check("two that only lead to each other", problems(*graph("a", "b", "c", a=END, b="c", c="b"), "a"), [("unreached", "b"), ("unreached", "c")])
check("a loop with no way out", problems(*graph("write", "review", write="review", review="write"), "write"), [("never ends", "review"), ("never ends", "write")])
check("a node that leads to itself, and out", problems(*graph("a", a={"again": "a", "good": END}), "a"), [])
check("a trap behind a good graph", problems(*graph("a", "b", "c", "d", a={"x": "b", "y": "c"}, b=END, c="d", d="c"), "a"), [("never ends", "c"), ("never ends", "d")])
check("a node with no edge", problems(*graph("a", "b", "c", a="b", b="c"), "a"), [("never ends", "a"), ("never ends", "b"), ("no edge", "c")])
check("a node with no edge that nothing leads to", problems(*graph("a", "b", a=END), "a"), [("no edge", "b"), ("unreached", "b")])
check("a long way round", problems(*graph(*"abcdef", a="b", b="c", c="d", d="e", e="f", f={"back": "a", "out": END}), "a"), [])
long = {f"n{i}": f"n{i + 1}" for i in range(3000)} | {"n3000": END}
check("a graph with 3,001 nodes in a row, from near the end", problems(*graph(*long, **long), "n2990")[:1], [("unreached", "n0")])
