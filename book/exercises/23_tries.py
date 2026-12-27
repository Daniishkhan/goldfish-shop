"""Answers to chapter 23's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 23 tries them all."""

# ---- Exercise 1
for rule in ("replace", "append", "fullest"):
    wrong(1, rule, ("JOIN = by_key", f"JOIN = {rule}"))
wrong(1, "the first one wins, and only one", ("JOIN = by_key", "JOIN = lambda old, new: old or new"))
right(1, "the first one stays", ("JOIN = by_key", "JOIN = lambda old, new: {**new, **old}"))
right(1, "the | operator", ("JOIN = by_key", "JOIN = lambda old, new: old | new"))

# ---- Exercise 2
BODY2 = '''    pages = {**state["findings"].get(source, {}), page: text}
    new["findings"] = {**state["findings"], source: pages}
'''
wrong(2, "copies one level more", (BODY2, '    new["findings"] = dict(state["findings"])\n    new["findings"].setdefault(source, {})[page] = text\n'))
wrong(2, "loses the source's other pages", (BODY2, '    new["findings"] = {**state["findings"], source: {page: text}}\n'))
wrong(2, "loses the other sources", (BODY2, '    new["findings"] = {source: {**state["findings"].get(source, {}), page: text}}\n'))
wrong(2, "a page that's there stays", (BODY2, '    new["findings"] = {**state["findings"], source: {page: text, **state["findings"].get(source, {})}}\n'))
wrong(2, "copies too late", (BODY2, '    state["findings"].setdefault(source, {})[page] = text\n    new["findings"] = {k: dict(v) for k, v in state["findings"].items()}\n'))
wrong(2, "returns the old one", ("    return new\n", "    return state\n"))
right(2, "copies everything", ("    new = dict(state)\n" + BODY2, '    import copy\n    new = copy.deepcopy(state)\n    new["findings"].setdefault(source, {})[page] = text\n'))
right(2, "a comprehension", (BODY2, '    new["findings"] = {k: dict(v) for k, v in state["findings"].items()}\n    new["findings"].setdefault(source, {})[page] = text\n'))
right(2, "one expression", (BODY2, '    f = state["findings"]\n    new["findings"] = f | {source: f.get(source, {}) | {page: text}}\n'))

# ---- Exercise 3
HEAD = "def apply(state, update, reducers):\n"
wrong(3, "changes the state", ("    new = dict(state)\n", "    new = state\n"))
wrong(3, "asks whether the old value is true", ("if field in state and field in reducers", "if state.get(field) and field in reducers"))
wrong(3, "asks whether the old value is None", ("if field in state and field in reducers", "if state.get(field) is not None and field in reducers"))
wrong(3, "new before old", ("(state[field], value)", "(value, state[field])"))
wrong(3, "lets a spelling mistake in", ("            raise KeyError(field)", "            new[field] = value"))
wrong(3, "drops a spelling mistake", ("            raise KeyError(field)", "            pass"))
wrong(3, "another error", ("raise KeyError(field)", "raise ValueError(field)"))
wrong(3, "the first value is refused", ("elif field in state or field in reducers", "elif field in state"))
wrong(3, "skips empty values", ("    for field, value in update.items():\n", "    for field, value in update.items():\n        if value is None:\n            continue\n"))
wrong(3, "no update, no copy", (HEAD, HEAD + "    if not update:\n        return state\n"))
wrong(3, "only replaces", whole=HEAD + "    return {**state, **update}\n")
wrong(3, "goes through the state's fields", whole=HEAD + "    keep = lambda old, new: new\n    return {f: reducers.get(f, keep)(v, update[f]) if f in update else v for f, v in state.items()}\n")
wrong(3, "takes fields out of the update", ("    for field, value in update.items():\n", "    while update:\n        field, value = update.popitem()\n"))
right(3, "checks the names first", whole=HEAD + '''    for field in update:
        if field not in state and field not in reducers:
            raise KeyError(field)
    joined = {f: reducers[f](state[f], v) if f in reducers and f in state else v for f, v in update.items()}
    return state | joined
''')
right(3, "with try", whole=HEAD + '''    import copy
    new = copy.copy(state)
    for f in update:
        rule = reducers.get(f, lambda old, new: new)
        if f not in new and f in reducers:
            new[f] = update[f]
        else:
            new[f] = rule(new[f], update[f])
    return new
''')

# ---- Exercise 4
UPDATE = '''    return {"findings": {source: answer["findings"]},
            "debt": {source: answer["debt"]},
            "cents": {answer["id"]: answer["cents"]}}
'''
READY = 'return all(s in state["findings"] for s in SOURCES)'
JOINED = "new[field] = {**state[field], **value}"
wrong(4, "a failure counts as nothing found", ('return {"failed": {source: str(error)}}', 'return {"findings": {source: []}, "failed": {source: str(error)}}'))
wrong(4, "a failure leaves no trace", ('return {"failed": {source: str(error)}}', "return {}"))
wrong(4, "ready when they've answered or failed", (READY, 'return all(s in state["findings"] or s in state["failed"] for s in SOURCES)'))
wrong(4, "never ready after a failure", (READY, 'return not state["failed"] and all(s in state["findings"] for s in SOURCES)'))
wrong(4, "ready when each found something", (READY, 'return all(state["findings"].get(s) for s in SOURCES)'))
wrong(4, "ready at five calls", (READY, 'return len(state["cents"]) >= len(SOURCES)'))
wrong(4, "ready at four", (READY, 'return len(state["findings"]) >= 4'))
wrong(4, "changes the state it was given", (UPDATE, '    state["findings"][source] = answer["findings"]\n' + UPDATE))
wrong(4, "hands back the whole of findings", ('{source: answer["findings"]}', '{**state["findings"], source: answer["findings"]}'), (JOINED, 'new[field] = value if field == "findings" else {**state[field], **value}'))
wrong(4, "the last one wins", (JOINED, "new[field] = value"))
wrong(4, "joins in place", (JOINED, "new[field].update(value)"))
wrong(4, "0 is no debt", ('if state["debt"].get(source) is not None:', 'if state["debt"].get(source):'))
wrong(4, "the last debt that came in", ('    for source in SOURCES:\n        if state["debt"].get(source) is not None:', '    for source in reversed(list(state["debt"])):\n        if state["debt"].get(source) is not None:'))
wrong(4, "the highest debt", ('    for source in SOURCES:\n        if state["debt"].get(source) is not None:\n            return state["debt"][source]\n    return None', '    return max((d for d in state["debt"].values() if d is not None), default=None)'))
wrong(4, "the cost by source", ('{answer["id"]: answer["cents"]}', '{source: answer["cents"]}'))
wrong(4, "ready is always true", (READY, "return True"))
wrong(4, "ready is always false", (READY, "return False"))
right(4, "ready with sets", (READY, 'return not set(SOURCES) - set(state["findings"])'))
right(4, "ready by length, since the keys can't repeat", (READY, 'return len(state["findings"]) == len(SOURCES)'))
right(4, "joins with |", (JOINED, "new[field] = state[field] | value"))
right(4, "the debt with next", ('    for source in SOURCES:\n        if state["debt"].get(source) is not None:\n            return state["debt"][source]\n    return None', '    said = [state["debt"].get(s) for s in SOURCES]\n    return next((d for d in said if d is not None), None)'))
# Each fault from the pull request, put back into the answer
wrong(4, "back: if answer['debt']", ('"debt": {source: answer["debt"]}', '"debt": {source: answer["debt"] or None}'))
wrong(4, "back: a counter", ('"debt": {}, "cents": {}, "failed": {}}', '"debt": {}, "cents": {}, "failed": {}, "finished": 0}'), (UPDATE, UPDATE.replace("}}\n", '}, "finished": 1}\n')), (JOINED, 'new[field] = state[field] + value if field == "finished" else {**state[field], **value}'), (READY, 'return state["finished"] >= len(SOURCES)'))

# ---- Exercise 5
wrong(5, "only backwards", ("any(total(o) != right\n                for o in permutations(updates))", "total(updates[::-1]) != right"))
wrong(5, "repeats only the last", ("for u in updates)\n    found", "for u in updates[-1:])\n    found"))
wrong(5, "repeats only the first", ("for u in updates)\n    found", "for u in updates[:1])\n    found"))
wrong(5, "repeats straight away", ("total([*updates, u]) != right\n                for u in updates", "total([x for y in updates for x in ([y, y] if y is u else [y])]) != right for u in updates"))
wrong(5, "looks only at the old value", ("before = deepcopy((value, update))", "before = deepcopy(value)"), ("if (value, update) != before", "if value != before"))
wrong(5, "looks only at the new value", ("before = deepcopy((value, update))", "before = deepcopy(update)"), ("if (value, update) != before", "if update != before"))
wrong(5, "copies one level", ("before = deepcopy((value, update))", "from copy import copy\n            before = (copy(value), copy(update))"))
wrong(5, "same object, so it changed", ("if (value, update) != before", "if result is value or result is update"))
wrong(5, "never looks for changes", ("                changed = True", "                pass"))
wrong(5, "changes the caller's values", ("value = deepcopy(start)", "value = start"), ("deepcopy(list(some))", "list(some)"), ("value = deepcopy(result)", "value = result"))
wrong(5, "another order of the list", ('{"changes": changed,\n             "order": order, "twice": twice}', '{"order": order, "twice": twice, "changes": changed}'))
wrong(5, "sorted before it compares", ("return value\n", "return sorted(value) if isinstance(value, list) else value\n"))
right(5, "written another way", whole='''import copy
import itertools


def faults(join, start, updates):
    found = set()

    def run(items):
        value = copy.deepcopy(start)
        for item in items:
            a, b = copy.deepcopy(value), copy.deepcopy(item)
            result = copy.deepcopy(join(a, b))
            if a != value or b != item:
                found.add("changes")
            value = result
        return value

    want = run(updates)
    for order in itertools.permutations(updates):
        if run(order) != want:
            found.add("order")
    for item in updates:
        if run(list(updates) + [item]) != want:
            found.add("twice")
    return sorted(found)
''')
