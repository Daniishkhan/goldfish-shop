# Exercise 55.3: Map your evidence
#
# Write `gap_report(asks, evidence)` which takes a list of skills from a job posting and a
# dictionary mapping skills you can prove to short descriptions. Return `(ready, missing)`
# where `ready` is a list of `(skill, proof)` tuples for skills in `asks` that have
# non-empty proof in `evidence` (preserving order), and `missing` is a list of skills from
# `asks` with no proof yet.


def gap_report(asks: list[str], evidence: dict[str, str]) -> tuple[list[tuple[str, str]], list[str]]:
    ready = []
    missing = []
    for skill in asks:
        proof = evidence.get(skill, "").strip()
        if proof:
            ready.append((skill, proof))
        else:
            missing.append(skill)
    return ready, missing


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


asks = ["evals", "rag", "access control", "typescript"]
ev = {
    "evals": "50-task suite with paired bootstrap",
    "rag": "BM25 + vector RRF with MRR",
    "access control": "  ",
}
ready, missing = gap_report(asks, ev)
check("ready items", ready, [("evals", "50-task suite with paired bootstrap"), ("rag", "BM25 + vector RRF with MRR")])
check("missing items", missing, ["access control", "typescript"])
