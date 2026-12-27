# Exercise 23.5: A test for any reducer (about 30 minutes)
#
# Write the test that would have found the hole. `faults(join, start, updates)` tries a
# rule and returns a list with what's wrong with it, in this order:
#
# - `"changes"`, if a call to `join(old, new)` changes `old` or `new`
# - `"order"`, if there's an order of `updates` that ends in another result than the
#   order they're given in
# - `"twice"`, if one of the updates, joined once more at the very end, changes the
#   result
#
# Joining `updates` means starting with `start` and joining them one by one. A rule that
# passes everything gives an empty list. A rule that changes what it's given can spoil
# your next try, so give each try values of its own. `start` and `updates` have to be the
# same when you're done.


def faults(join, start, updates):
    from copy import deepcopy
    from itertools import permutations
    changed = False

    def total(some):
        nonlocal changed
        value = deepcopy(start)
        for update in deepcopy(list(some)):
            before = deepcopy((value, update))
            result = join(value, update)
            if (value, update) != before:
                changed = True
            value = deepcopy(result)
        return value

    right = total(updates)
    order = any(total(o) != right
                for o in permutations(updates))
    twice = any(total([*updates, u]) != right
                for u in updates)
    found = {"changes": changed,
             "order": order, "twice": twice}
    return [name for name, wrong in found.items() if wrong]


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


def grow(old, new):
    old += new
    return old


def by_key(old, new):
    return {**old, **new}


def keep_first(old, new):
    return {**new, **old}


def into_old(old, new):
    old.update(new)
    return old


def into_new(old, new):
    for key in old:
        new.setdefault(key, old[key])
    return new


def deep(old, new):
    old["seen"].update(new["seen"])
    return old


three = [{"news": 14}, {"court": 0}, {"owners": 7}]
check("adding numbers", faults(add, 0, [1, 1, 1]), ["twice"])
check("the highest number", faults(max, 0, [41, 14, 44]), [])
check("replace", faults(lambda old, new: new, None, [41, 14, 44]), ["order", "twice"])
check("adding lists", faults(add, [], [["a"], ["b"], ["c"]]), ["order", "twice"])
check("adding lists that read the same backwards", faults(add, [], [["a"], ["b"], ["a"]]), ["order", "twice"])
check("+= on a list", faults(grow, [], [["a"], ["b"]]), ["changes", "order", "twice"])
check("by key", faults(by_key, {}, three), [])
check("by key, and two writers use the same one", faults(by_key, {}, [{"debt": 41}, {"debt": 14}]), ["order", "twice"])
check("two writers use the same key, between others", faults(by_key, {}, [{"news": 1}, {"debt": 41}, {"debt": 14}, {"court": 0}]), ["order", "twice"])
check("the first one stays", faults(keep_first, {}, [{"debt": 41}, {"debt": 14}]), ["order"])
check("update() on the old value", faults(into_old, {}, three), ["changes"])
check("a rule that changes the new value", faults(into_new, {"a": 1}, three), ["changes"])
start, updates = {"seen": {"a": 1}}, [{"seen": {"b": 2}}, {"seen": {"c": 3}}]
check("a change one level down", faults(deep, start, updates), ["changes"])
check("start is as it was", start, {"seen": {"a": 1}})
check("and so are the updates", updates, [{"seen": {"b": 2}}, {"seen": {"c": 3}}])
check("a single update, by replacing", faults(lambda old, new: new, None, [41]), [])
