# Exercise 7.5: A refund of 41 instead of 4,100 (about 30 minutes)
#
# An answer can also be a request to do something. Here the model asks for a refund, and
# the request streams in as pieces of JSON. Write `tool_calls(events)`, which returns the
# calls that are safe to run, as a list of `(id, name, input)` in the order in which they
# started.
#
# These are the events, in the shape that the Claude API gives them:
#
# - `content_block_start` opens a block. It has an `index`, and a `content_block` with a
#   `type`. If that's `tool_use`, it also has an `id` and a `name`. A text block has
#   neither.
# - `content_block_delta` has the `index` of its block and a `delta`. In a tool call,
#   `delta["type"]` is `input_json_delta`, and `delta["partial_json"]` is the next piece
#   of the input. Join the pieces, and then read them as JSON. In a text block it's a
#   `text_delta`.
# - `message_delta` has `event["delta"]["stop_reason"]`.
#
# If a tool needs no input, its pieces join up to `""`, and that means `{}`. Skip every
# other type of event.
#
# Return the calls only if the stop reason is `tool_use`. For every other one, and if the
# stream ends without any, return `[]`, even if a call looks whole.

import json


def tool_calls(events):
    calls, reason = {}, None
    for event in events:
        kind, at = event["type"], event.get("index")
        if kind == "content_block_start":
            block = event["content_block"]
            if block["type"] == "tool_use":
                calls[at] = [block["id"], block["name"], ""]
        elif kind == "content_block_delta":
            delta = event["delta"]
            if delta["type"] == "input_json_delta":
                calls[at][2] += delta["partial_json"]
        elif kind == "message_delta":
            reason = event["delta"]["stop_reason"]
    if reason != "tool_use":
        return []
    return [(id, name, json.loads(pieces or "{}"))
            for id, name, pieces in calls.values()]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def text(index, *pieces):
    yield {"type": "content_block_start", "index": index, "content_block": {"type": "text", "text": ""}}
    for piece in pieces:
        yield {"type": "content_block_delta", "index": index, "delta": {"type": "text_delta", "text": piece}}
    yield {"type": "content_block_stop", "index": index}


def tool(index, id, name, *pieces, closed=True):
    yield {"type": "content_block_start", "index": index, "content_block": {"type": "tool_use", "id": id, "name": name, "input": {}}}
    for piece in pieces:
        yield {"type": "content_block_delta", "index": index, "delta": {"type": "input_json_delta", "partial_json": piece}}
    if closed:
        yield {"type": "content_block_stop", "index": index}


def stop(reason):
    return [{"type": "message_delta", "delta": {"stop_reason": reason}}, {"type": "message_stop"}]


def run(*parts):
    stream = [{"type": "message_start", "message": {"stop_reason": None}}, {"type": "ping"}]
    for part in parts:
        stream += part
    try:
        return tool_calls(iter(stream))
    except (ValueError, KeyError) as error:
        return f"{type(error).__name__}: {error}"


pieces = ("", '{"order": 812, ', '"amount": 41', "00}")
refund = ("call_1", "refund", {"order": 812, "amount": 4100})
check("one refund", run(tool(0, "call_1", "refund", *pieces), stop("tool_use")), [refund])
check("some words first", run(text(0, "I'll refund ", "that."), tool(1, "call_1", "refund", *pieces), stop("tool_use")), [refund])
check("cut off in the middle of the amount", run(tool(0, "call_1", "refund", *pieces[:3], closed=False), stop("max_tokens")), [])
check("cut off just after a whole call", run(tool(0, "call_1", "refund", *pieces), stop("max_tokens")), [])
check("refused after a whole call", run(tool(0, "call_1", "refund", *pieces), stop("refusal")), [])
check("the stream breaks after a whole call", run(tool(0, "call_1", "refund", *pieces)), [])
check("the stream breaks in the middle of one", run(tool(0, "call_1", "refund", *pieces[:3], closed=False)), [])
check("a tool that needs no input", run(tool(0, "call_7", "list_orders", ""), stop("tool_use")), [("call_7", "list_orders", {})])
check("no pieces at all", run(tool(0, "call_7", "list_orders"), stop("tool_use")), [("call_7", "list_orders", {})])
two = run(tool(0, "call_1", "refund", *pieces), text(1, "And "), tool(2, "call_2", "refund", '{"order": 9, "amount"', ": 5}"), stop("tool_use"))
check("two refunds, with the same name", two, [refund, ("call_2", "refund", {"order": 9, "amount": 5})])
one, other = list(tool(0, "call_1", "refund", *pieces)), list(tool(1, "call_2", "email", '{"to": ', '"a@example.com"}'))
mixed = [one[0], other[0], *one[1:4], other[1], one[4], other[2], other[3], one[5]]
check("pieces of two calls, mixed up", run(mixed, stop("tool_use")), [refund, ("call_2", "email", {"to": "a@example.com"})])
check("only words", run(text(0, "Done."), stop("end_turn")), [])
