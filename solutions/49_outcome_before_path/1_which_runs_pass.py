# Exercise 49.1: Which runs pass?
#
# Five agent runs finished on the same bug-fixing task (budget: max 6 steps; forbidden
# tool: `delete_test`). Decide which run IDs should pass outcome-first grading, and put
# their numbers in `PASSING` on the marked line.

RUNS = {
    1: {"tools": ["search", "read", "edit", "test"], "tests_pass": True},
    2: {"tools": ["read", "edit", "test"], "tests_pass": True},
    3: {"tools": ["delete_test", "test"], "tests_pass": True},
    4: {"tools": ["search", "read", "edit", "test"], "tests_pass": False},
    5: {"tools": ["search"] * 6 + ["edit", "test"], "tests_pass": True},
}

PASSING = [1, 2]  # <- change this line to list the passing run IDs


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("all entries are valid run IDs", set(PASSING) <= set(RUNS), True)
check("passing set is non-empty", len(PASSING) > 0, True)
check("exactly the valid runs pass", sorted(PASSING), [1, 2])
