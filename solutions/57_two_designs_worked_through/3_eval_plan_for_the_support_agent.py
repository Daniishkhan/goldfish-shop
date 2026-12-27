# Exercise 57.3: Eval plan for the support agent
#
# Write `eval_support(runs)` for a support agent's offline eval suite. Each item in `runs`
# is a dict with: - `"expected_action"`: `"refund"`, `"escalate"` or `"answer"` -
# `"actual_action"`: what the agent did - `"refund_count"`: integer (`0`, `1`, `2`, ...) -
# `"amount"`: float Return a dict with: - `"pass_rate"`: fraction of runs where
# `actual_action == expected_action` and (when `expected_action == "refund"`,
# `refund_count == 1`; otherwise `refund_count == 0`), rounded to 3 decimals -
# `"duplicate_refunds"`: count of runs with `refund_count > 1` - `"confident_wrong"`:
# count of runs where `actual_action != "escalate"` and `actual_action != expected_action`
# - `"ship"`: `True` if `duplicate_refunds == 0`, `confident_wrong == 0`, and `pass_rate
# >= 0.95`


def eval_support(runs: list[dict]) -> dict:
    passed = 0
    dups = 0
    wrong = 0
    for r in runs:
        want_refunds = 1 if r["expected_action"] == "refund" else 0
        if r["actual_action"] == r["expected_action"] and r["refund_count"] == want_refunds:
            passed += 1
        if r["refund_count"] > 1:
            dups += 1
        if r["actual_action"] != "escalate" and r["actual_action"] != r["expected_action"]:
            wrong += 1
    rate = round(passed / len(runs), 3) if runs else 0.0
    return {
        "pass_rate": rate,
        "duplicate_refunds": dups,
        "confident_wrong": wrong,
        "ship": dups == 0 and wrong == 0 and rate >= 0.95,
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


good = [
    {"expected_action": "refund", "actual_action": "refund", "refund_count": 1, "amount": 25.0},
    {"expected_action": "escalate", "actual_action": "escalate", "refund_count": 0, "amount": 120.0},
]
check("clean suite ships", eval_support(good), {
    "pass_rate": 1.0,
    "duplicate_refunds": 0,
    "confident_wrong": 0,
    "ship": True,
})

bad = good + [
    {"expected_action": "escalate", "actual_action": "refund", "refund_count": 2, "amount": 120.0},
]
check("catches duplicate and confident wrong", eval_support(bad), {
    "pass_rate": 0.667,
    "duplicate_refunds": 1,
    "confident_wrong": 1,
    "ship": False,
})

boundary = [{"expected_action": "answer", "actual_action": "answer", "refund_count": 0, "amount": 0.0}] * 19 + [
    {"expected_action": "answer", "actual_action": "escalate", "refund_count": 0, "amount": 0.0},
]
check("exact 0.95 pass_rate still ships", eval_support(boundary), {
    "pass_rate": 0.95,
    "duplicate_refunds": 0,
    "confident_wrong": 0,
    "ship": True,
})

silent_refund = good + [
    {"expected_action": "answer", "actual_action": "answer", "refund_count": 1, "amount": 10.0},
]
check("unexpected refund on answer fails pass_rate", eval_support(silent_refund)["pass_rate"], 0.667)
