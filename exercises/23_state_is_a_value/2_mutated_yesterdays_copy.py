# Exercise 23.2: Mutated yesterday's copy
#
# A step reads `state["notes"]`, calls `.append()` directly on it, and returns it. That
# quietly mutates the snapshot saved before the step ran. Fix the step so `before` stays
# untouched while `after` gets the new note.


def add_note(state: dict, note: str) -> dict:
    notes = state["notes"]
    notes.append(note)
    return {"notes": notes}


def apply_append(state: dict, update: dict) -> dict:
    next_state = dict(state)
    next_state["notes"] = [*state["notes"], *update["notes"]]
    return next_state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


before = {"notes": ["9 days late"]}
snapshot = list(before["notes"])
update = add_note(before, "policy: 30d")
after = apply_append(before, update)

check("yesterday's snapshot was not mutated", before["notes"], snapshot)
check("new state has both notes", after["notes"], ["9 days late", "policy: 30d"])
