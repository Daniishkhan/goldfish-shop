# Exercise 35.2: A query that changes something
#
# This query handler updates `state["status_checks"]` every time someone checks the
# dashboard. After a crash replay, the workflow's `status_checks` no longer matches what
# the live worker had! Remove the mutation so the query is strictly read-only.


def query_status(state: dict) -> dict:
    state["status_checks"] += 1  # <- bug: a query must never mutate state
    return {"step": state["step"], "checks": state["status_checks"]}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


state = {"step": "researching", "status_checks": 0}
snap_before = dict(state)
res1 = query_status(state)
res2 = query_status(state)

check("returns current step", res1["step"], "researching")
check("second query sees identical state", res2, res1)
check("state untouched by queries", state, snap_before)
