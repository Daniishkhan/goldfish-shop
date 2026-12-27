# Exercise 54.2: Leaking the test set
#
# This trainer keeps every verified teacher example, including questions that are already
# in `eval_questions`. Fix `build_training_set` so any question whose normalised text
# appears in `eval_questions` is excluded.


def build_training_set(teacher_rows: list[dict], eval_questions: list[str]) -> list[dict]:
    seen_eval = {q.strip().lower() for q in eval_questions}
    kept = []
    for row in teacher_rows:
        if row["passed"] and row["question"].strip().lower() not in seen_eval:
            kept.append(row)
    return kept


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


rows = [
    {"question": "Refund my order", "answer": "refunds", "passed": True},
    {"question": "  refund my order ", "answer": "refunds", "passed": True},
    {"question": "Invoice is wrong", "answer": "billing", "passed": True},
    {"question": "Bad row", "answer": "invalid", "passed": False},
]
eval_qs = ["Refund my order"]

train = build_training_set(rows, eval_qs)
check("only non-eval passing rows kept", [r["question"] for r in train], ["Invoice is wrong"])
