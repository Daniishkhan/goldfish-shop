# Exercise 43.2: The span that never ends
#
# When `tool_fn()` raises an error, `end_span` is skipped because it sits inside the `try`
# block instead of `finally`. The trace stays open forever with `ended=False`. Fix
# `traced` so every span is closed with `ended=True` even when `tool_fn()` raises.


def traced(spans: list[dict], name: str, tool_fn):
    span = {"name": name, "ended": False, "error": False}
    spans.append(span)
    try:
        out = tool_fn()
        return out
    except RuntimeError:
        span["error"] = True
        return "failed"
    finally:
        span["ended"] = True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


spans = []
check("good tool", traced(spans, "ok_tool", lambda: "done"), "done")
check("good span closed", spans[0], {"name": "ok_tool", "ended": True, "error": False})

def boom():
    raise RuntimeError("timeout")

check("failing tool caught", traced(spans, "bad_tool", boom), "failed")
check("failing span still closed", spans[1], {"name": "bad_tool", "ended": True, "error": True})
