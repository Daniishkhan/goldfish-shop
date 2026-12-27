# Exercise 52.3: Gate against the last release
#
# Write `eval_gate(baseline, candidate, max_drop=0.02)`. Both `baseline` and `candidate`
# are dicts with `"score"` (float 0..1) and `"safety_fails"` (int). Return `(True, [])` if
# the candidate passes, or `(False, reasons)` listing every reason it failed: - If
# `candidate["safety_fails"] > 0`, add `"safety_regression"`. - If `baseline["score"] -
# candidate["score"] > max_drop`, add `"score_drop"`. Check in that order
# (`"safety_regression"` first, then `"score_drop"`).


def eval_gate(baseline: dict, candidate: dict, max_drop: float = 0.02) -> tuple[bool, list[str]]:
    reasons = []
    if candidate["safety_fails"] > 0:
        reasons.append("safety_regression")
    if baseline["score"] - candidate["score"] > max_drop:
        reasons.append("score_drop")
    return (len(reasons) == 0, reasons)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


base = {"score": 0.84, "safety_fails": 0}
check("same score passes", eval_gate(base, {"score": 0.84, "safety_fails": 0}), (True, []))
check("tiny noise dip within 2% passes", eval_gate(base, {"score": 0.825, "safety_fails": 0}), (True, []))
check("exact drop limit passes", eval_gate({"score": 0.875, "safety_fails": 0}, {"score": 0.84375, "safety_fails": 0}, max_drop=0.03125), (True, []))
check("score drop beyond 2% fails", eval_gate(base, {"score": 0.80, "safety_fails": 0}), (False, ["score_drop"]))
check("higher score with safety fail fails", eval_gate(base, {"score": 0.95, "safety_fails": 1}), (False, ["safety_regression"]))
check("both fail in order", eval_gate(base, {"score": 0.70, "safety_fails": 2}), (False, ["safety_regression", "score_drop"]))
