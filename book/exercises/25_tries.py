"""Answers to chapter 25's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 25 tries them all."""

# ---- Exercise 1
for n in (1, 10, 12, 14, 15, 20, 0):
    wrong(1, f"{n} branches", ("BRANCHES = 13", f"BRANCHES = {n}"))
wrong(1, "a smaller chance instead", whole=answer(1).replace("BRANCHES = 13", "BRANCHES = 20").replace("SLOW = 1 / 20", "SLOW = 1 / 40"))
right(1, "worked out", ("BRANCHES = 13  # <- change this number", "import math\nBRANCHES = math.floor(math.log(0.5) / math.log(1 - SLOW))"))

# ---- Exercise 2
COPY = "node(deepcopy(state))"
wrong(2, "a copy of the outside", (COPY, "node(dict(state))"))
wrong(2, "state.copy()", (COPY, "node(state.copy())"))
wrong(2, "one copy for all", ("    return await", "    state = deepcopy(state)\n    return await"), (COPY, "node(state)"))
wrong(2, "copies the list of nodes", (COPY, "node(state)"), ("in nodes))", "in deepcopy(nodes)))"))
wrong(2, "a copy without the notes", (COPY, 'node({**deepcopy(state), "supplier": {**state["supplier"], "notes": []}})'))
wrong(2, "one after another, on one state", whole="import asyncio\n\n\nasync def super_step(nodes, state):\n    return [await node(state) for node in nodes]\n")
wrong(2, "one after another, on one copy", whole="from copy import deepcopy\nimport asyncio\n\n\nasync def super_step(nodes, state):\n    state = deepcopy(state)\n    return [await node(state) for node in nodes]\n")
wrong(2, "in the order that they finish", whole="import asyncio\nfrom copy import deepcopy\n\n\nasync def super_step(nodes, state):\n    out = []\n    async def one(node):\n        out.append(await node(deepcopy(state)))\n    await asyncio.gather(*(one(n) for n in nodes))\n    return out\n")
right(2, "through JSON", (COPY, "node(json.loads(json.dumps(state)))"), ("import asyncio\n", "import asyncio\nimport json\n"))
right(2, "copies made first", ("    return await", "    copies = [deepcopy(state) for _ in nodes]\n    return await"), (COPY + " for node in nodes", "node(c) for node, c in zip(nodes, copies)"))
right(2, "a task group", whole="import asyncio\nfrom copy import deepcopy\n\n\nasync def super_step(nodes, state):\n    async with asyncio.TaskGroup() as group:\n        tasks = [group.create_task(n(deepcopy(state))) for n in nodes]\n    return [t.result() for t in tasks]\n")

# ---- Exercise 3
wrong(3, "changes the old state", ("dict(state), set()", "state, set()"))
wrong(3, "no collision", ("            elif field in written:\n                raise ValueError(f\"two nodes wrote {field!r}\")\n", ""))
wrong(3, "a collision with the old state", ("elif field in written:", "elif field in state and value != state[field] and field in written:"))
wrong(3, "a collision only if they differ", ("elif field in written:", "elif field in written and new[field] != value:"))
wrong(3, "an error without the name", ('f"two nodes wrote {field!r}"', '"two nodes wrote one field"'))
wrong(3, "a KeyError for a new field", ("                if field in new:\n                    value =", "                value ="))
wrong(3, "reducers get old and new swapped", ("(new[field], value)", "(value, new[field])"))
wrong(3, "joins with the old state each time", ("(new[field], value)", "(state[field], value)"))
wrong(3, "only fields with a value", ("            if field in reducers:", "            if not value:\n                continue\n            if field in reducers:"))
wrong(3, "extends in place", ("value = reducers[field](new[field], value)", "new[field] += value if field == 'found' else 0\n                    value = new[field]"))
wrong(3, "never written down", ("            written.add(field)\n", ""))
wrong(3, "a collision for reducers too", ("            if field in reducers:", "            if field in written:\n                raise ValueError(field)\n            if field in reducers:"))
wrong(3, "a set that lives too long", ("def merge(state, updates, reducers):\n    new, written = dict(state), set()", "written = set()\n\n\ndef merge(state, updates, reducers):\n    new = dict(state)"))
wrong(3, "any two updates collide", ("elif field in written:", "elif written:"))
right(3, "counts the writers first", whole='''from collections import Counter


def merge(state, updates, reducers):
    writers = Counter(f for u in updates for f in u)
    for f, n in writers.items():
        if n > 1 and f not in reducers:
            raise ValueError(f + " has two writers")
    new = {**state}
    for u in updates:
        for f, v in u.items():
            new[f] = reducers[f](new[f], v) if f in reducers and f in new else v
    return new
''')
right(3, "field by field", whole='''from functools import reduce


def merge(state, updates, reducers):
    new = dict(state)
    for f in dict.fromkeys(f for u in updates for f in u):
        values = [u[f] for u in updates if f in u]
        if f in reducers:
            new[f] = reduce(reducers[f], ([state[f]] if f in state else []) + values)
        elif len(values) == 1:
            new[f] = values[0]
        else:
            raise ValueError(f)
    return new
''')
right(3, "a deep copy", ("dict(state), set()", "__import__('copy').deepcopy(state), set()"))

# ---- Exercise 4: each fault put back, and more
wrong(4, "the live state", ("deepcopy(state)", "state"))
wrong(4, "a shallow copy", ("deepcopy(state)", "dict(state)"))
wrong(4, "one copy for all the tries", ("        for attempt in range(3):", "        mine = deepcopy(state)\n        for attempt in range(3):"), ("deepcopy(state)), limit", "mine), limit"))
wrong(4, "no missing", ('"missing": [n for n, a in both if a is None]', '"missing": []'))
wrong(4, "an empty answer is missing", ("if a is not None]", "if a]"), ("if a is None]", "if not a]"))
wrong(4, "tries a hopeless one again", ("            except LookupError:\n                return None  # it isn't there, so stop asking\n", ""))
wrong(4, "gives up on everything at once", ("except LookupError:", "except Exception:"))
wrong(4, "only looks for timeouts", ("except Exception:", "except TimeoutError:"))
wrong(4, "two tries", ("range(3)", "range(2)"))
wrong(4, "four tries", ("range(3)", "range(4)"))
wrong(4, "no limit", ("await asyncio.wait_for(\n                    check(name, deepcopy(state)), limit)", "await check(name, deepcopy(state))"))
wrong(4, "one limit for all three tries", whole=answer(4).replace("    async def one(name):", "    async def tries(name):").replace("    names = state", "    async def one(name):\n        try:\n            return await asyncio.wait_for(tries(name), limit)\n        except TimeoutError:\n            return None\n\n    names = state").replace("await asyncio.wait_for(\n                    check(name, deepcopy(state)), limit)", "await check(name, deepcopy(state))"))
wrong(4, "no pause", ("                await pause(attempt)\n", "                pass\n"))
wrong(4, "a pause after the last try", ("            if attempt:\n                await pause(attempt)\n", ""), ("pass  # it may work next time", "await pause(attempt + 1)"))
wrong(4, "a pause of 1 each time", ("pause(attempt)", "pause(1)"))
wrong(4, "the whole state comes back", ('    return {\n        "found"', '    return {\n        **state,\n        "missing_": 0,\n        "found"'), ('"missing": [', '"gone": ['))
wrong(4, "gather gives up at the first error", whole='''import asyncio
from copy import deepcopy


async def check_suppliers(state, check, limit, pause):
    names, found = state["names"], {}

    async def one(name):
        found[name] = await asyncio.wait_for(check(name, deepcopy(state)), limit)

    for attempt in range(3):
        try:
            await asyncio.gather(*(one(n) for n in names if n not in found))
            break
        except LookupError:
            break
        except Exception:
            if attempt < 2:
                await pause(attempt + 1)
    return {"found": [{"name": n, "answer": found[n]} for n in names if n in found], "missing": [n for n in names if n not in found]}
''')
wrong(4, "the loop is still around the gather", whole='''import asyncio
from copy import deepcopy


async def check_suppliers(state, check, limit, pause):
    names, ends = state["names"], []
    for attempt in range(3):
        if attempt:
            await pause(attempt)
        ends = await asyncio.gather(*(asyncio.wait_for(check(n, deepcopy(state)), limit) for n in names), return_exceptions=True)
        if not any(isinstance(e, Exception) for e in ends):
            break
    both = list(zip(names, ends))
    return {"found": [{"name": n, "answer": a} for n, a in both if not isinstance(a, Exception)], "missing": [n for n, a in both if isinstance(a, Exception)]}
''')
wrong(4, "in the order that they finish", ("    names = state[\"names\"]\n    answers = await asyncio.gather(*(one(n) for n in names))\n    both = list(zip(names, answers))", '''    both = []

    async def keep(n):
        both.append((n, await one(n)))

    await asyncio.gather(*(keep(n) for n in state["names"]))'''))
wrong(4, "the state is changed as well", ("    names = state", '    state["found"] = []\n    names = state'))
right(4, "a round for the ones that are left", whole='''import asyncio
from copy import deepcopy


async def check_suppliers(state, check, limit, pause):
    left, found = list(state["names"]), {}
    for attempt in range(3):
        if attempt and left:
            await pause(attempt)
        ends = await asyncio.gather(*(asyncio.wait_for(check(n, deepcopy(state)), limit) for n in left), return_exceptions=True)
        found |= {n: e for n, e in zip(left, ends) if not isinstance(e, Exception)}
        left = [n for n, e in zip(left, ends) if isinstance(e, Exception) and not isinstance(e, LookupError)]
    names = state["names"]
    return {"found": [{"name": n, "answer": found[n]} for n in names if n in found], "missing": [n for n in names if n not in found]}
''')
right(4, "asyncio.timeout", ("return await asyncio.wait_for(\n                    check(name, deepcopy(state)), limit)", "async with asyncio.timeout(limit):\n                    return await check(name, deepcopy(state))"))
right(4, "a task group", ("    answers = await asyncio.gather(*(one(n) for n in names))\n", "    async with asyncio.TaskGroup() as group:\n        tasks = [group.create_task(one(n)) for n in names]\n    answers = [t.result() for t in tasks]\n"))

# ---- Exercise 5
wrong(5, "no return_exceptions", (",\n        return_exceptions=True)", ")"))
wrong(5, "saves at the end", ("            done[key] = await node(deepcopy(given))", "            return key, await node(deepcopy(given))"), ("    for error in ends:\n        if error is not None:\n            raise error\n", "    for end in ends:\n        if isinstance(end, tuple):\n            done[end[0]] = end[1]\n    for end in ends:\n        if isinstance(end, Exception):\n            raise end\n"))
wrong(5, "runs them all again", ("        if key in done:\n            return\n", ""))
wrong(5, "no copy", ("deepcopy(given)", "given"))
wrong(5, "a shallow copy", ("deepcopy(given)", "dict(given)"))
wrong(5, "no limit", ("asyncio.Semaphore(limit)", "asyncio.Semaphore(1000)"))
wrong(5, "a limit of three", ("asyncio.Semaphore(limit)", "asyncio.Semaphore(2)"))
wrong(5, "a semaphore for each", ("async with slots:", "async with asyncio.Semaphore(limit):"))
wrong(5, "merges in the order that they finish", ("[done[key] for key, *_ in sends]", "list(done.values())"))
wrong(5, "merges what it has, and hides the error", ("    for error in ends:\n        if error is not None:\n            raise error\n", ""), ("[done[key] for key, *_ in sends]", "[done[k] for k, *_ in sends if k in done]"))
wrong(5, "raises the last error", ("for error in ends:", "for error in reversed(ends):"))
wrong(5, "only the new ones are merged", ("    ends = await", "    old = set(done)\n    ends = await"), ("for key, *_ in sends]", "for key, *_ in sends if key not in old]"))
wrong(5, "empties done after an error", ("            raise error", "            done.clear()\n            raise error"))
wrong(5, "one after another", whole='''from copy import deepcopy
import asyncio


async def super_step(state, sends, done, limit):
    first = None
    for key, node, given in sends:
        if key not in done:
            try:
                done[key] = await node(deepcopy(given))
            except Exception as error:
                first = first or error
    if first:
        raise first
    return merge(state, [done[key] for key, *_ in sends])
''')
wrong(5, "changes the state", ("return merge(state, [done[key] for key, *_ in sends])", 'new = merge(state, [done[key] for key, *_ in sends])\n    state.update(new)\n    return new'))
wrong(5, "a task group, which stops the others", ("    ends = await asyncio.gather(\n        *(one(*send) for send in sends),\n        return_exceptions=True)\n    for error in ends:\n        if error is not None:\n            raise error\n", "    try:\n        async with asyncio.TaskGroup() as group:\n            for send in sends:\n                group.create_task(one(*send))\n    except* ConnectionError as group:\n        error = group.exceptions[0]\n    else:\n        error = None\n    if error:\n        raise error\n"))
right(5, "asyncio.wait", ("    ends = await asyncio.gather(\n        *(one(*send) for send in sends),\n        return_exceptions=True)\n    for error in ends:\n        if error is not None:\n            raise error\n", "    tasks = [asyncio.create_task(one(*send)) for send in sends]\n    if tasks:\n        await asyncio.wait(tasks)\n    for task in tasks:\n        task.result()\n"))
right(5, "filters first", ("        if key in done:\n            return\n", ""), ("for send in sends),", "for send in sends if send[0] not in done),"))
right(5, "catches errors itself", whole='''import asyncio
import copy


async def super_step(state, sends, done, limit):
    errors, slots = {}, asyncio.Semaphore(limit)

    async def one(key, node, given):
        async with slots:
            try:
                done[key] = await node(copy.deepcopy(given))
            except Exception as error:
                errors[key] = error

    await asyncio.gather(*[one(k, n, g) for k, n, g in sends if k not in done])
    updates = []
    for key, _, _ in sends:
        if key in errors:
            raise errors[key]
        updates.append(done[key])
    return merge(state, updates)
''')
