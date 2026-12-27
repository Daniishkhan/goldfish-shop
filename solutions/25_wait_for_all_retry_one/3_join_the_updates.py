# Exercise 25.3: Join the updates (about 20 minutes)
#
# Write `merge`. It takes the state, the updates of one super-step in the order of their
# nodes, and a reducer for some of the fields. It returns a new state, and changes neither
# the old state nor the updates.
#
# - If the field has a reducer, join with `reducers[field](old, new)`, one update after
#   another. If the state doesn't have that field yet, the first value goes in as it is.
# - If it has no reducer, the new value replaces the old one. But if two updates in this
#   step write that field, raise a `ValueError` with the field's name in it, even if they
#   wrote the same value.


def merge(state, updates, reducers):
    new, written = dict(state), set()
    for update in updates:
        for field, value in update.items():
            if field in reducers:
                if field in new:
                    value = reducers[field](new[field], value)
            elif field in written:
                raise ValueError(f"two nodes wrote {field!r}")
            new[field] = value
            written.add(field)
    return new


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from copy import deepcopy
from operator import add


def error_of(state, updates, reducers):
    try:
        return merge(state, updates, reducers)
    except ValueError as error:
        return f"ValueError about {'risk' if 'risk' in str(error) else str(error)}"


state = {"found": ["old"], "risk": "unknown", "top": 5}
updates = [{"found": ["Acme"]}, {"found": ["Cobalt"], "risk": "high"}, {"top": 3}]
before = deepcopy((state, updates))
new = merge(state, updates, {"found": add, "top": max})
check("the new state", new, {"found": ["old", "Acme", "Cobalt"], "risk": "high", "top": 5})
check("the old state and the updates", (state, updates), before)
check("a field that isn't there yet", merge({}, [{"n": 2}, {"n": 3}, {"name": "x"}], {"n": add}), {"n": 5, "name": "x"})
check("no updates at all", merge({"risk": "low"}, [], {}), {"risk": "low"})
check("a value that's empty still counts", merge({"risk": "low"}, [{"risk": ""}], {}), {"risk": ""})
check("two write one field", error_of({"risk": "?"}, [{"risk": "high"}, {"risk": "low"}], {}), "ValueError about risk")
check("two write the same value", error_of({"risk": "?"}, [{"risk": "low"}, {}, {"risk": "low"}], {}), "ValueError about risk")
check("two write what was there before", error_of({"risk": "low"}, [{"risk": "low"}, {"risk": "low"}], {}), "ValueError about risk")
check("two write a field that's new", error_of({}, [{"risk": 1}, {"risk": 2}], {"found": add}), "ValueError about risk")
check("the next step may write it again", merge(merge({}, [{"risk": 1}], {}), [{"risk": 2}], {}), {"risk": 2})
