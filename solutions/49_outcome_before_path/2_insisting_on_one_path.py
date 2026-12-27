# Exercise 49.2: Insisting on one path
#
# This grader fails any coding agent that skips `search` or retries `read`, even when all
# tests pass and no guardrails are broken. Fix `grade_coding_run` so it checks the outcome
# (`tests_pass`), forbids `delete_test`, and enforces `len(tools) <= max_steps` instead of
# comparing against one fixed path.


def grade_coding_run(tools: list[str], tests_pass: bool, max_steps: int = 6) -> bool:
    return tests_pass and "delete_test" not in tools and len(tools) <= max_steps


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("expected route passes", grade_coding_run(["search", "read", "edit", "test"], True), True)
check("shortcut route passes", grade_coding_run(["read", "edit", "test"], True), True)
check("self-corrected retry passes", grade_coding_run(["read", "edit", "test", "edit", "test"], True), True)
check("exactly at step budget passes", grade_coding_run(["read", "edit", "test", "read", "edit", "test"], True, max_steps=6), True)
check("broken tests fail", grade_coding_run(["search", "read", "edit", "test"], False), False)
check("deleted test fails", grade_coding_run(["delete_test", "test"], True), False)
check("over step budget fails", grade_coding_run(["search"] * 7, True, max_steps=6), False)
