# Exercise 7.2: Act on every stop reason
#
# Fill in `next_action(stop_reason)` so the harness does the right thing for each case:
# `"return"` for `"end_turn"`, `"retry_higher_limit"` for `"max_tokens"`, `"run_tools"`
# for `"tool_use"`, `"fallback"` for `"refusal"`, and `"continue"` for `"pause_turn"`.


def next_action(stop_reason: str) -> str:
    actions = {
        "end_turn": "return",
        "max_tokens": "retry_higher_limit",
        "tool_use": "run_tools",
        "refusal": "fallback",
        "pause_turn": "continue",
    }
    return actions.get(stop_reason, "error")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


for reason, wanted in [
    ("end_turn", "return"),
    ("max_tokens", "retry_higher_limit"),
    ("tool_use", "run_tools"),
    ("refusal", "fallback"),
    ("pause_turn", "continue"),
    ("mystery", "error"),
]:
    check(reason, next_action(reason), wanted)
