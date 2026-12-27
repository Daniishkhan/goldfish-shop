# Exercise 11.3: Route with a budget
#
# Write `route_batch(jobs, budget_cents)`. Each job is `{"id": ..., "hard": bool}`. Use
# `"thinking"` (costs 12 cents) for hard jobs while `remaining >= 12`, and `"fast"` (costs
# 1 cent) for easy jobs or when `remaining < 12` (if `remaining < 1`, skip nothing—assume
# budget always covers at least `"fast"`). Return `(assignments, spent, saved)` where
# `assignments` is a list of `(job["id"], tier)`, `spent` is total cents spent, and
# `saved` is `(len(jobs) * 12) - spent`.


def route_batch(jobs: list[dict], budget_cents: int) -> tuple[list[tuple[str, str]], int, int]:
    remaining = budget_cents
    assignments = []
    spent = 0
    for job in jobs:
        if job["hard"] and remaining >= 12:
            tier, cost = "thinking", 12
        else:
            tier, cost = "fast", 1
        assignments.append((job["id"], tier))
        remaining -= cost
        spent += cost
    saved = len(jobs) * 12 - spent
    return (assignments, spent, saved)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


jobs = [
    {"id": "j1", "hard": False},
    {"id": "j2", "hard": True},
    {"id": "j3", "hard": True},
    {"id": "j4", "hard": False},
]
assigned, spent, saved = route_batch(jobs, budget_cents=20)
print("assigned:", assigned, "spent:", spent, "saved:", saved)
check("assignments respect difficulty and remaining budget", assigned, [
    ("j1", "fast"),
    ("j2", "thinking"),
    ("j3", "fast"),
    ("j4", "fast"),
])
check("total spent", spent, 15)
check("saved vs all thinking", saved, 33)
