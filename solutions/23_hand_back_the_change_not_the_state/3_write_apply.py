# Exercise 23.3: Write apply (about 20 minutes)
#
# The function that this chapter is built on. `reducers` has a rule for some of the
# fields, and each rule is called as `rule(old, new)`.
#
# `apply(state, update, reducers)` returns a new state:
#
# - A field with a rule gets what the rule makes of the old value and the new one.
# - A field without a rule gets the new value in place of the old one.
# - If there's a rule for a field, and the state doesn't have that field yet, the new
#   value goes in as it is.
# - A field that's in neither the state nor `reducers` is a spelling mistake. Raise a
#   `KeyError` with its name.
#
# Neither the state nor the update may change, and what you return is always a new dict.


def apply(state, update, reducers):
    new = dict(state)
    for field, value in update.items():
        if field in state and field in reducers:
            new[field] = reducers[field](state[field], value)
        elif field in state or field in reducers:
            new[field] = value
        else:
            raise KeyError(field)
    return new


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def add(old, new):
    return old + new


def by_key(old, new):
    return {**old, **new}


def first(old, new):
    return old


def raises(*values):
    try:
        apply(*values)
    except KeyError as error:
        return f"KeyError {error}"
    return "no error"


rules = {"findings": by_key, "calls": add, "notes": add, "opened": first}
state = {"company": 4471, "status": "reading", "findings": {"news": 1}, "calls": 0, "notes": ["a"], "opened": None}
kept = {**state, "findings": {"news": 1}, "notes": ["a"]}
new = apply(state, {"findings": {"court": 2}, "calls": 3, "notes": ["b"], "status": "done"}, rules)
check("each field by its own rule", new, {"company": 4471, "status": "done", "findings": {"news": 1, "court": 2}, "calls": 3, "notes": ["a", "b"], "opened": None})
check("the old state is as it was", state, kept)
check("the old value goes first", apply({"notes": ["a"]}, {"notes": ["b"]}, rules)["notes"], ["a", "b"])
check("a rule also counts when the old value is None", apply(state, {"opened": "noon"}, rules)["opened"], None)
check("or 0", apply({"calls": 0}, {"calls": 0}, {"calls": lambda old, new: old + new + 1})["calls"], 1)
check("a field without a rule can become None", apply(state, {"status": None}, rules)["status"], None)
check("the first value of a field that has a rule", apply({}, {"calls": 3}, rules), {"calls": 3})
check("a field that doesn't exist", raises(state, {"finding": {"court": 2}}, rules), "KeyError 'finding'")
update = {"calls": 1, "finding": 2}
raises(state, update, rules)
check("and after that the old state is still as it was", state, kept)
check("and so is the update", update, {"calls": 1, "finding": 2})
empty = apply(state, {}, rules)
check("nothing new: it's equal", empty, state)
check("but it's another dict", empty is state, False)
