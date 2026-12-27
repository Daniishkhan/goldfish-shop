# Exercise 50.3: Failure matrix
#
# Write `error_matrix(traces)`. Each trace in `traces` is a list of `(step, ok, category)`
# tuples in chronological order. For each trace, find the first tuple where `ok` is
# `False` (ignore traces where all steps are `True`), and count occurrences in a nested
# dict `{category: {step: count}}`.


def error_matrix(traces: list[list[tuple[str, bool, str]]]) -> dict[str, dict[str, int]]:
    matrix: dict[str, dict[str, int]] = {}
    for trace in traces:
        for step, ok, category in trace:
            if not ok:
                row = matrix.setdefault(category, {})
                row[step] = row.get(step, 0) + 1
                break
    return matrix


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


sample = [
    [("retrieve", True, "ok"), ("reason", False, "ignored_rule"), ("reply", False, "wrong_answer")],
    [("retrieve", False, "missing_doc"), ("reason", False, "ignored_rule")],
    [("retrieve", True, "ok"), ("reason", True, "ok"), ("tool", False, "bad_args")],
    [("retrieve", True, "ok"), ("reason", False, "ignored_rule")],
    [("retrieve", True, "ok"), ("reason", True, "ok"), ("reply", True, "ok")],
]

got = error_matrix(sample)
check("only first-break categories appear", sorted(got), ["bad_args", "ignored_rule", "missing_doc"])
check("ignored_rule count at reason", got["ignored_rule"], {"reason": 2})
check("missing_doc count at retrieve", got["missing_doc"], {"retrieve": 1})
check("bad_args count at tool", got["bad_args"], {"tool": 1})
