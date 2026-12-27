# Exercise 23.3: Apply updates with reducers
#
# Write `apply(state, update, reducers)`. Return a new dictionary based on `state`. For
# each `(field, value)` in `update`, look up `reducers.get(field)`. If a reducer is
# present, call `reducer(state.get(field), value)`; otherwise replace the field with
# `value`. Never mutate `state`.


def apply(state: dict, update: dict, reducers: dict) -> dict:
    next_state = dict(state)
    for field, value in update.items():
        reducer = reducers.get(field)
        if reducer is None:
            next_state[field] = value
        else:
            next_state[field] = reducer(state.get(field), value)
    return next_state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


add = lambda cur, upd: (cur or 0) + upd
append = lambda cur, upd: [*(cur or []), *upd]
merge = lambda cur, upd: {**(cur or {}), **upd}

reducers = {"cost": add, "notes": append, "facts": merge}
initial = {"status": "open", "cost": 10, "notes": ["late"], "facts": {"id": 812}}
snapshot = {"status": "open", "cost": 10, "notes": ["late"], "facts": {"id": 812}}

s1 = apply(initial, {"notes": ["vip"], "cost": 5, "status": "review"}, reducers)
check("original state unchanged", initial, snapshot)
check("status replaced", s1.get("status"), "review")
check("cost summed", s1.get("cost"), 15)
check("notes appended", s1.get("notes"), ["late", "vip"])
check("facts preserved", s1.get("facts"), {"id": 812})

s2 = apply(s1, {"facts": {"eligible": True}, "notes": ["approved"]}, reducers)
check("facts merged by key", s2.get("facts"), {"id": 812, "eligible": True})
check("notes appended again", s2.get("notes"), ["late", "vip", "approved"])
