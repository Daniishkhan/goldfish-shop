# Exercise 18.3: Compact within a token budget
#
# Write `compact(goal, steps, budget)`. Each item in `steps` is `(step_text,
# token_count)`. You MUST always keep `goal` (costing `goal_tokens = max(1, len(goal) //
# 4)`) and the last 3 steps in `steps` intact. With whatever tokens remain inside
# `budget`, pack as many earlier steps as fit—walking backwards from the most recent
# earlier step—stopping before adding a step would exceed `budget`. Return a list of
# strings: `[goal]` followed by the kept earlier steps (in their original chronological
# order) followed by the last 3 steps.


def compact(goal: str, steps: list[tuple[str, int]], budget: int) -> list[str]:
    goal_tokens = max(1, len(goal) // 4)
    tail = steps[-3:]
    older = steps[:-3]
    used = goal_tokens + sum(tok for _, tok in tail)
    kept_older = []
    for text, tok in reversed(older):
        if used + tok <= budget:
            kept_older.insert(0, text)
            used += tok
        else:
            break
    return [goal] + kept_older + [text for text, _ in tail]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


goal = "Migrate billing service cleanly"  # 31 chars -> 7 tokens
steps = [
    ("step 1: old scan", 50),
    ("step 2: schema check", 30),
    ("step 3: fixed tax", 20),
    ("step 4: edited routes", 25),
    ("step 5: ran tests", 25),
    ("step 6: checked diff", 20),
]
# goal (7) + last 3 (70) = 77. Budget 110 leaves 33 tokens: step 3 (20) fits, step 2 (30) doesn't.
check("fits goal, step 3, and last 3", compact(goal, steps, 110), [
    goal,
    "step 3: fixed tax",
    "step 4: edited routes",
    "step 5: ran tests",
    "step 6: checked diff",
])
# Tight budget still keeps goal and last 3
check("tight budget preserves tail", compact(goal, steps, 80), [
    goal,
    "step 4: edited routes",
    "step 5: ran tests",
    "step 6: checked diff",
])
