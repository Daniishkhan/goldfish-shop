# Exercise 43.3: Cost per success by customer
#
# Write `cost_per_success(runs)` where `runs` is a list of dicts `{"customer": str,
# "cost_cents": int, "ok": bool}`. Return a list of `(customer, cents_per_success)` tuples
# sorted alphabetically by `customer`. For each customer, `cents_per_success` is
# `round(total_cost / successes, 1)` when `successes > 0`, or `None` if that customer has
# zero successful runs.


def cost_per_success(runs: list[dict]) -> list[tuple[str, float | None]]:
    totals = {}
    for r in runs:
        c = r["customer"]
        if c not in totals:
            totals[c] = [0, 0]
        totals[c][0] += r["cost_cents"]
        if r["ok"]:
            totals[c][1] += 1
    out = []
    for c in sorted(totals):
        cost, wins = totals[c]
        out.append((c, round(cost / wins, 1) if wins else None))
    return out


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


runs = [
    {"customer": "beta", "cost_cents": 10, "ok": False},
    {"customer": "beta", "cost_cents": 10, "ok": True},
    {"customer": "acme", "cost_cents": 15, "ok": True},
    {"customer": "acme", "cost_cents": 15, "ok": True},
    {"customer": "acme", "cost_cents": 15, "ok": False},
    {"customer": "cedar", "cost_cents": 20, "ok": False},
]
got = cost_per_success(runs)
print(got)
check(
    "sorted cost per success",
    got,
    [("acme", 22.5), ("beta", 20.0), ("cedar", None)],
)
check("empty input", cost_per_success([]), [])
