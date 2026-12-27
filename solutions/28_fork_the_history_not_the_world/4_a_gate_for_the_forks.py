# Exercise 28.4: A gate for the forks (about 20 minutes)
#
# Every tool call of a fork goes through `gate`. Write it, so that a fork can look and not
# touch:
#
# - If the first run made the same call (the same `tool` with the same `args`), return
#   what it got then. `recorded[(tool, args)]` is a list of its answers, oldest first,
#   because it may have asked more than once. Give each answer once, in order, and take it
#   out of the list. When the list is empty, go on as if the call had never been recorded.
# - If `KINDS` says that the tool is a `"read"`, call the real one, `tools[tool](args)`,
#   and return its answer.
# - Anything else isn't sent. Add `(tool, args)` to the list `wanted`, and return
#   `"pretend"`. That goes for a tool that isn't in `KINDS` too.

KINDS = {"stock": "read", "price": "read", "order": "write"}


def gate(tool, args, tools, recorded, wanted):
    if recorded.get((tool, args)):
        return recorded[tool, args].pop(0)
    if KINDS.get(tool) == "read":
        return tools[tool](args)
    wanted.append((tool, args))
    return "pretend"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


outside = []  # every call that reached a real system


def real(name, answer):
    def tool(args):
        outside.append((name, args))
        return answer
    return tool


tools = {"stock": real("stock", 3), "price": real("price", 900), "order": real("order", "accepted"), "text_planner": real("text_planner", "sent")}
recorded = {("stock", "pumps"): [0, 480], ("order", "480 pumps"): ["accepted"], ("price", "bolts"): [None]}
wanted = []


def call(tool, args):
    return gate(tool, args, tools, recorded, wanted)


check("the first time July asked for the stock", call("stock", "pumps"), 0)
check("the second time", call("stock", "pumps"), 480)
check("nothing has reached a real system yet", outside, [])
check("the third time, which July never asked", call("stock", "pumps"), 3)
check("a price that July never asked for", call("price", "pumps"), 900)
check("two reads went through", outside, [("stock", "pumps"), ("price", "pumps")])
check("July was told that this price is missing (None)", call("price", "bolts"), None)
check("July's own order gets July's answer", call("order", "480 pumps"), "accepted")
check("and isn't on the list of what the fork wanted", wanted, [])
check("the fork's order", call("order", "40 pumps"), "pretend")
check("July's order again, a second time", call("order", "480 pumps"), "pretend")
check("a tool that KINDS doesn't know", call("text_planner", "Hello"), "pretend")
check("what the fork wanted", wanted, [("order", "40 pumps"), ("order", "480 pumps"), ("text_planner", "Hello")])
check("and still only two reads went through", outside, [("stock", "pumps"), ("price", "pumps")])
