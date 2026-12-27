# Exercise 16.3: A server in one function (about 20 minutes)
#
# Write `handle`, the heart of a small MCP server. (A real one also sends each tool's
# `inputSchema`, and answers `server/discover`.) It gets one request as a dictionary and
# returns the reply. Two servers that are given the same request have to give the same
# reply, so don't remember anything between calls.
#
# Every reply has `"jsonrpc": "2.0"`, the request's `id`, and either a `result` or an
# `error`. Every result has `"resultType": "complete"` in it.
#
# - *The version* comes first. If `params["_meta"][VERSION_KEY]` isn't `VERSION`, the
#   error is `{"code": -32022, "message": "Unsupported protocol version"}`, with a `data`
#   that's `{"supported": [VERSION], "requested": …}`.
# - *`tools/list`* gives `tools`, two at a time, in the order of their names. Each one
#   is a dictionary with its `name` and its `description`. If there are more, the result
#   also has a `nextCursor`, which is a string. The client sends that back as
#   `params["cursor"]` to get the next page. On the last page there's no `nextCursor`.
#   Every page has `"ttlMs": 300000` and `"cacheScope": "public"`.
# - *`tools/call`* runs `TOOLS[name]` with `params["arguments"]` as named arguments. The
#   result has `content`, which is `[{"type": "text", "text": …}]`, and `isError`, which
#   is `False`.
# - If the tool raises an error, that's still a result: its text is the error's words,
#   and `isError` is `True`. The model can read it and try something else.
# - If there's no such tool, that's an error: code -32602, and the message `Unknown
#   tool: ` with the name.

VERSION = "2026-07-28"
VERSION_KEY = "io.modelcontextprotocol/protocolVersion"


def track(parcel):
    """Show where a parcel is"""
    return f"{parcel} is in Leeds"


def cancel(order):
    """Cancel an order that hasn't been sent"""
    raise RuntimeError(f"order {order} has been sent already")


def search(query, limit=5):
    """Find an order"""
    return f"{limit} orders for {query}"


TOOLS = {"track": track, "cancel": cancel, "search": search}


def handle(request: dict) -> dict:
    params, reply = request["params"], {
        "jsonrpc": "2.0", "id": request["id"]}
    asked = params["_meta"][VERSION_KEY]
    if asked != VERSION:
        return {**reply, "error": {
            "code": -32022,
            "message": "Unsupported protocol version",
            "data": {"supported": [VERSION],
                     "requested": asked}}}
    result = {"resultType": "complete"}
    if request["method"] == "tools/list":
        names = sorted(TOOLS)
        start = int(params.get("cursor", 0))
        result["tools"] = [
            {"name": n, "description": TOOLS[n].__doc__}
            for n in names[start:start + 2]]
        result |= {"ttlMs": 300000, "cacheScope": "public"}
        if start + 2 < len(names):
            result["nextCursor"] = str(start + 2)
    else:
        name, failed = params["name"], False
        if name not in TOOLS:
            return {**reply, "error": {
                "code": -32602,
                "message": f"Unknown tool: {name}"}}
        try:
            text = TOOLS[name](**params["arguments"])
        except Exception as error:
            text, failed = str(error), True
        result["content"] = [{"type": "text", "text": text}]
        result["isError"] = failed
    return {**reply, "result": result}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def ask(id, method, version=VERSION, **params):
    return handle({"jsonrpc": "2.0", "id": id, "method": method, "params": {"_meta": {VERSION_KEY: version}, **params}})


def listed(reply):
    return [tool["name"] for tool in reply["result"]["tools"]]


first = ask(1, "tools/list")
check("a reply has the request's id", first.get("id"), 1)
check("the first page", listed(first), ["cancel", "search"])
check("a tool is its name and its description", first["result"]["tools"][1], {"name": "search", "description": "Find an order"})
check("there's more, and the cursor is a string", type(first["result"]["nextCursor"]), str)
last = ask("two", "tools/list", cursor=first["result"]["nextCursor"])
check("the last page, in full", last, {
    "jsonrpc": "2.0", "id": "two",
    "result": {"resultType": "complete", "tools": [{"name": "track", "description": "Show where a parcel is"}], "ttlMs": 300000, "cacheScope": "public"},
})
check("the first page has the same two hints", (first["result"]["ttlMs"], first["result"]["cacheScope"], first["result"]["resultType"]), (300000, "public", "complete"))
check("asking for the first page again gives the first page", ask(1, "tools/list"), first)

check("a call", ask(7, "tools/call", name="track", arguments={"parcel": "P9"}), {
    "jsonrpc": "2.0", "id": 7,
    "result": {"resultType": "complete", "content": [{"type": "text", "text": "P9 is in Leeds"}], "isError": False},
})
check("two arguments", ask(8, "tools/call", name="search", arguments={"limit": 2, "query": "tea"})["result"]["content"][0]["text"], "2 orders for tea")
sent = ask(9, "tools/call", name="cancel", arguments={"order": 5512})
check("a tool that fails is a result, with the reason", sent.get("result"), {
    "resultType": "complete", "content": [{"type": "text", "text": "order 5512 has been sent already"}], "isError": True,
})
wrong_words = ask(10, "tools/call", name="track", arguments={"box": "P9"})
check("so is a call with the wrong arguments", wrong_words.get("result", {}).get("isError"), True)
check("a tool that isn't there is an error", ask(11, "tools/call", name="refund", arguments={}), {
    "jsonrpc": "2.0", "id": 11, "error": {"code": -32602, "message": "Unknown tool: refund"},
})
old = {"jsonrpc": "2.0", "id": 12, "error": {"code": -32022, "message": "Unsupported protocol version", "data": {"supported": [VERSION], "requested": "2025-11-25"}}}
check("an old version is refused", ask(12, "tools/list", version="2025-11-25"), old)
check("even if the tool isn't there", ask(12, "tools/call", version="2025-11-25", name="refund", arguments={}), old)

TOOLS["add_note"] = lambda text: "written"
TOOLS["add_note"].__doc__ = "Write a note"
check("with a fourth tool, the first page changes", listed(ask(13, "tools/list")), ["add_note", "cancel"])
second = ask(14, "tools/list", cursor=ask(13, "tools/list")["result"]["nextCursor"])
check("and the second page is the last", (listed(second), "nextCursor" in second["result"]), (["search", "track"], False))
