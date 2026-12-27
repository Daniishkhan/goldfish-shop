# Exercise 40.3: Spawn with a shared budget and cancel
#
# Write `spawn(brief, budget, run_fn)`. `budget` is a dict `{"steps_left": int,
# "cancelled": bool, "children": list}`. If `budget["cancelled"]` is `True` or
# `budget["steps_left"] <= 0`, `spawn` must NOT call `run_fn` and must return
# `("cancelled", "")` (when cancelled) or `("budget_exhausted", "")` (when out of steps,
# checked after cancellation). Otherwise, decrement `budget["steps_left"]` by 1, record
# `brief` inside `budget["children"]`, and call `run_fn(brief, budget)`. If
# `budget["cancelled"]` becomes `True` during `run_fn`, return `("cancelled", "")`;
# otherwise return `("ok", result)`. Also write `cancel_tree(budget)` which sets
# `budget["cancelled"] = True`.


def cancel_tree(budget: dict) -> None:
    budget["cancelled"] = True


def spawn(brief: str, budget: dict, run_fn) -> tuple[str, str]:
    if budget["cancelled"]:
        return ("cancelled", "")
    if budget["steps_left"] <= 0:
        return ("budget_exhausted", "")
    budget["steps_left"] -= 1
    budget["children"].append(brief)
    result = run_fn(brief, budget)
    if budget["cancelled"]:
        return ("cancelled", "")
    return ("ok", result)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


b1 = {"steps_left": 2, "cancelled": False, "children": []}
check("first child ok", spawn("read A", b1, lambda br, _: f"done:{br}"), ("ok", "done:read A"))
check("second child ok", spawn("read B", b1, lambda br, _: f"done:{br}"), ("ok", "done:read B"))
check("third hits budget", spawn("read C", b1, lambda br, _: "never"), ("budget_exhausted", ""))
check("only two children ran", len(b1["children"]), 2)

b2 = {"steps_left": 5, "cancelled": False, "children": []}
def cancels_midway(br, b):
    cancel_tree(b)
    return "partial"

check("cancel during run", spawn("read X", b2, cancels_midway), ("cancelled", ""))
check("cancel blocks next spawn", spawn("read Y", b2, lambda br, _: "never"), ("cancelled", ""))
check("second child never started", b2["children"], ["read X"])
