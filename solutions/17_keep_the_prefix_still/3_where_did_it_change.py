# Exercise 17.3: Where did it change? (about 20 minutes)
#
# The chapter's test says that a request has moved. It doesn't say where, and with 60
# tools that's what you need to know.
#
# Write `first_change(old, new)`. A request is a dict of three lists: `tools`, `system`
# and `messages`, and the model reads them in that order. The function compares them from
# the start, block by block.
#
# - If everything in `old` is at the start of `new`, unchanged, it returns `None`. More
#   messages at the end are fine.
# - Otherwise it returns the place in `old` of the first block that isn't the same any
#   more, like `"tools[3]"`, `"system[0]"` or `"messages[12]"`. If a tool was added after
#   the last one, that's a change too, because everything behind it moves. Then the place
#   is `"system[0]"`.
#
# Two blocks are the same if `json.dumps` gives the same text for both. `==` isn't enough:
# to Python, two dicts with their keys in a different order are equal.

import json


def first_change(old, new):
    def blocks(request):
        return [(f"{part}[{i}]", json.dumps(block))
                for part in ("tools", "system", "messages")
                for i, block in enumerate(request[part])]

    before, after = blocks(old), blocks(new)
    for n, (place, text) in enumerate(before):
        if n >= len(after) or after[n][1] != text:
            return place
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def request(tools=("a", "b", "c"), system=("Rules",), messages=("goal", "page 1", "page 2")):
    return {
        "tools": [{"name": t, "input": {"doc": "string", "page": "number"}} for t in tools],
        "system": list(system),
        "messages": [{"role": "user", "content": m} for m in messages],
    }


old = request()
turned = request()
turned["tools"][1] = {"input": {"doc": "string", "page": "number"}, "name": "b"}
deep = request()
deep["tools"][2]["input"] = {"page": "number", "doc": "string"}

for what, new, wanted in (
    ("the same request again", request(), None),
    ("two more messages", request(messages=("goal", "page 1", "page 2", "page 3", "page 4")), None),
    ("the time is in the system prompt", request(system=("It's 09:02. Rules",)), "system[0]"),
    ("the tools are in another order", request(tools=("a", "c", "b")), "tools[1]"),
    ("the tools and the system prompt changed", request(tools=("a", "b", "x"), system=("New",)), "tools[2]"),
    ("a tool is gone", request(tools=("a", "b")), "tools[2]"),
    ("a tool was added at the end of the list", request(tools=("a", "b", "c", "d")), "system[0]"),
    ("another rule was added to the system prompt", request(system=("Rules", "And one more")), "messages[0]"),
    ("the oldest message was dropped", request(messages=("page 1", "page 2", "page 3")), "messages[0]"),
    ("a message in the middle was shortened", request(messages=("goal", "...", "page 2", "page 3")), "messages[1]"),
    ("the last message was taken out", request(messages=("goal", "page 1")), "messages[2]"),
    ("a tool's keys are in another order", turned, "tools[1]"),
    ("and so are the keys inside its input", deep, "tools[2]"),
):
    check(what, first_change(old, new), wanted)
