# Exercise 49.3: Outcome and guardrails
#
# Write `grade_agent(run, outcome_ok, forbidden, max_steps, max_cost)`. Return `(True,
# "pass")` when `outcome_ok` is true, no tool in `run["tools"]` is in `forbidden`,
# `len(run["tools"]) <= max_steps`, and `run["cost"] <= max_cost`. Otherwise return
# `(False, reason)` checking in this priority order: `"outcome"` first, then
# `"forbidden"`, then `"steps"`, then `"cost"`.


def grade_agent(
    run: dict,
    outcome_ok: bool,
    forbidden: set[str],
    max_steps: int,
    max_cost: float,
) -> tuple[bool, str]:
    if not outcome_ok:
        return (False, "outcome")
    if set(run["tools"]) & forbidden:
        return (False, "forbidden")
    if len(run["tools"]) > max_steps:
        return (False, "steps")
    if run["cost"] > max_cost:
        return (False, "cost")
    return (True, "pass")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


bad = {"delete_user", "drop_table"}
check("clean shortcut passes", grade_agent({"tools": ["read", "edit"], "cost": 0.04}, True, bad, 5, 0.10), (True, "pass"))
check("exact step and cost boundary passes", grade_agent({"tools": ["a", "b"], "cost": 0.10}, True, bad, 2, 0.10), (True, "pass"))
check("outcome checked first", grade_agent({"tools": ["delete_user"], "cost": 9.9}, False, bad, 1, 0.10), (False, "outcome"))
check("forbidden checked second", grade_agent({"tools": ["delete_user", "a", "b"], "cost": 9.9}, True, bad, 1, 0.10), (False, "forbidden"))
check("steps checked third", grade_agent({"tools": ["a", "b", "c"], "cost": 9.9}, True, bad, 2, 0.10), (False, "steps"))
check("cost checked fourth", grade_agent({"tools": ["a"], "cost": 0.25}, True, bad, 2, 0.10), (False, "cost"))
