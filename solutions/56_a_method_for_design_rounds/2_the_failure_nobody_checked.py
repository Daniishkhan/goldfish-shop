# Exercise 56.2: The failure nobody checked
#
# This design review checklist checks whether a proposed agent design handles crashes,
# duplicates, runaway loops and prompt injection. Fix `missing_protections` so it catches
# every missing failure guard instead of returning early on the first one.

REQUIRED = ("step_budget", "idempotency_key", "crash_recovery", "permission_gate")


def missing_protections(design: dict[str, bool]) -> list[str]:
    gaps = []
    for key in REQUIRED:
        if not design.get(key):
            gaps.append(key)
    return gaps


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


partial = {"step_budget": True, "idempotency_key": False, "crash_recovery": True, "permission_gate": False}
check("finds all gaps", missing_protections(partial), ["idempotency_key", "permission_gate"])
complete = {k: True for k in REQUIRED}
check("clean when all present", missing_protections(complete), [])
