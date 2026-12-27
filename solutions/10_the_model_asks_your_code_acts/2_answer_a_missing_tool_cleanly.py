# Exercise 10.2: Answer a missing tool cleanly
#
# When the model asks for a tool that isn't in `registry`, `run_tool` crashes with
# `KeyError`. Fill in the missing branch so it returns an error tool result under
# `tool_call.id` instead of raising.


def run_tool(registry: dict, tool_call) -> dict:
    if tool_call.name not in registry:
        return {
            "tool_use_id": tool_call.id,
            "is_error": True,
            "content": f"unknown tool: {tool_call.name}",
        }
    fn = registry[tool_call.name]
    return {
        "tool_use_id": tool_call.id,
        "is_error": False,
        "content": str(fn(**tool_call.input)),
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from fake_model import ToolCall

registry = {"ping": lambda: "pong"}
bad = ToolCall(name="delete_everything", input={}, id="call_9")
res = run_tool(registry, bad)
print("missing tool result:", res)
check("returns a dict instead of crashing", isinstance(res, dict), True)
check("keeps the same tool_use_id", res.get("tool_use_id"), "call_9")
check("marks is_error True", res.get("is_error"), True)
check("mentions the unknown tool name", "delete_everything" in str(res.get("content", "")), True)

good = ToolCall(name="ping", input={}, id="call_10")
check("valid tool still runs", run_tool(registry, good), {"tool_use_id": "call_10", "is_error": False, "content": "pong"})
