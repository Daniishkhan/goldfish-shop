"""Answers to chapter 28's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 28 tries them all."""

# ---- Exercise 1
for n in (0, 5, 16, 18, 33, 36, 39, 40):
    wrong(1, f"fork after {n}", ("FORK_AFTER = 17", f"FORK_AFTER = {n}"))

# ---- Exercise 2
COPY = "    return copy.deepcopy(history[step] | change)"
wrong(2, "dict()", (COPY, "    return dict(history[step]) | change"))
wrong(2, "copy.copy", ("copy.deepcopy", "copy.copy"))
wrong(2, "deep copy of the state, and not of the change", (COPY, "    return copy.deepcopy(history[step]) | change"))
wrong(2, "deep copy of the change only", (COPY, "    return history[step] | copy.deepcopy(change)"))
wrong(2, "changes the old state first", (COPY, "    history[step].update(change)\n    return copy.deepcopy(history[step])"))
wrong(2, "copies the notes only", (COPY, '    state = history[step] | change\n    state["notes"] = list(state["notes"])\n    return state'))
wrong(2, "forgets the change", (COPY, "    return copy.deepcopy(history[step])"))
wrong(2, "the old state wins", (COPY, "    return copy.deepcopy(change | history[step])"))
wrong(2, "always the newest step", ("history[step]", "history[-1]"))
wrong(2, "copies each value one level deep, the change not", (COPY, "    return {k: v.copy() if hasattr(v, 'copy') else v for k, v in history[step].items()} | change"))
right(2, "through JSON", (COPY, "    import json\n    return json.loads(json.dumps(history[step] | change))"))
right(2, "two deep copies", (COPY, "    state = copy.deepcopy(history[step])\n    state.update(copy.deepcopy(change))\n    return state"))
right(2, "copies the whole history first", (COPY, "    state = copy.deepcopy(history)[step]\n    state.update(copy.deepcopy(change))\n    return state"))

# ---- Exercise 3
wrong(3, "one after another", whole="def first_bad(history, is_wrong):\n    for n, state in enumerate(history):\n        if is_wrong(state):\n            return n\n    return None\n")
wrong(3, "from the end", whole="def first_bad(history, is_wrong):\n    n = len(history)\n    while n and is_wrong(history[n - 1]):\n        n -= 1\n    return n if n < len(history) else None\n")
wrong(3, "never None", ("return low if low < len(history) else None", "return low"))
wrong(3, "the last good one", ("return low if", "return low - 1 if"))
wrong(3, "starts at the last one", ("len(history)  #", "len(history) - 1  #"))
wrong(3, "never moves up", ("low = middle + 1", "low = middle"))
wrong(3, "starts at 1", ("low, high = 0,", "low, high = 1,"))
wrong(3, "sides swapped", ("if is_wrong(", "if not is_wrong("))
wrong(3, "high = middle - 1", ("high = middle", "high = middle - 1"))
wrong(3, "the chapter's loop as it is", whole="def first_bad(history, is_wrong):\n    good, bad = 0, len(history) - 1\n    while bad - good > 1:\n        middle = (good + bad) // 2\n        if is_wrong(history[middle]):\n            bad = middle\n        else:\n            good = middle\n    return bad\n")
wrong(3, "returns the step in the state", ("return low if low < len(history) else None", 'return history[low]["step"] if low < len(history) else None'))
wrong(3, "0 taken for nothing", ("return low if low < len(history) else None", "return (low if low < len(history) else None) or None"))
right(3, "bisect", whole="from bisect import bisect_left\n\n\ndef first_bad(history, is_wrong):\n    n = bisect_left(history, True, key=is_wrong)\n    return n if n < len(history) else None\n")
right(3, "the chapter's loop, with both ends moved out", whole="def first_bad(history, is_wrong):\n    good, bad = -1, len(history)\n    while bad - good > 1:\n        middle = (good + bad) // 2\n        if is_wrong(history[middle]):\n            bad = middle\n        else:\n            good = middle\n    return None if bad == len(history) else bad\n")
right(3, "looks at the last one first", whole="def first_bad(history, is_wrong):\n    if not is_wrong(history[-1]):\n        return None\n    low, high = 0, len(history) - 1\n    while low < high:\n        middle = (low + high) // 2\n        if is_wrong(history[middle]):\n            high = middle\n        else:\n            low = middle + 1\n    return low\n")

# ---- Exercise 4
REC = "    if recorded.get((tool, args)):\n        return recorded[tool, args].pop(0)\n"
READ = '    if KINDS.get(tool) == "read":\n        return tools[tool](args)\n'
wrong(4, "nothing from the record", (REC, ""))
wrong(4, "always the first answer", (".pop(0)", "[0]"))
wrong(4, "the newest answer first", (".pop(0)", ".pop()"))
wrong(4, "only blocks writes that it knows", (READ, '    if KINDS.get(tool) != "write":\n        return tools[tool](args)\n'))
wrong(4, "KINDS[tool]", ("KINDS.get(tool)", "KINDS[tool]"))
wrong(4, "reads always go to the real one", (REC + READ, READ + REC))
wrong(4, "looks at whether the answer is true", (REC, "    answers = recorded.get((tool, args), [])\n    answer = answers.pop(0) if answers else None\n    if answer:\n        return answer\n"))
wrong(4, "None is no answer", (REC, "    answers = recorded.get((tool, args), [])\n    answer = answers.pop(0) if answers else None\n    if answer is not None:\n        return answer\n"))
wrong(4, "doesn't write down what it wanted", ("    wanted.append((tool, args))\n", ""))
wrong(4, "writes down the tool only", ("wanted.append((tool, args))", "wanted.append(tool)"))
wrong(4, "sends it, and says pretend", ("    wanted.append(", "    tools[tool](args)\n    wanted.append("))
wrong(4, "looks up by tool only", (REC, "    for (name, _), answers in recorded.items():\n        if name == tool and answers:\n            return answers.pop(0)\n"))
wrong(4, "in recorded, without looking for an empty list", ("if recorded.get((tool, args)):", "if (tool, args) in recorded:"))
wrong(4, "the record is for reads only", ("if recorded.get((tool, args)):", 'if KINDS.get(tool) == "read" and recorded.get((tool, args)):'))
wrong(4, "everything pretends", (READ, ""))
right(4, "try and except", (REC, "    try:\n        return recorded[(tool, args)].pop(0)\n    except (KeyError, IndexError):\n        pass\n"))
right(4, "writes first", (READ + '    wanted.append((tool, args))\n    return "pretend"', '    if tool not in KINDS or KINDS[tool] == "write":\n        wanted.append((tool, args))\n        return "pretend"\n    return tools[tool](args)'))
right(4, "deletes from the front", ("        return recorded[tool, args].pop(0)\n", "        first, *rest = recorded[tool, args]\n        recorded[tool, args] = rest\n        return first\n"))

# ---- Exercise 5: each fault of the pull request, put back, and a few new ones
wrong(5, "the real tools", ("do_step(n, state, pretend,", "do_step(n, state, tools,"))
wrong(5, "July's own thread", ("mine = new_thread(db, thread)", "mine = thread"))
wrong(5, "the newest row with that step in the thread", ("start = dict(line(db, thread))[step]", 'start = db.execute("SELECT id FROM checkpoints WHERE thread = ? AND step = ? ORDER BY id DESC LIMIT 1", (thread, step)).fetchone()[0]'))
wrong(5, "the newest row with that step anywhere", ("start = dict(line(db, thread))[step]", 'start = db.execute("SELECT id FROM checkpoints WHERE step = ? ORDER BY id DESC LIMIT 1", (step,)).fetchone()[0]'))
wrong(5, "the change has no row", ("    parent = save(db, mine, start, step, state)\n", "    parent = start\n"))
wrong(5, "the first row is saved without the change", ("    state = load(db, start) | change\n    parent = save(db, mine, start, step, state)\n", "    state = load(db, start)\n    parent = save(db, mine, start, step, state)\n    state = state | change\n"))
wrong(5, "no parent", ("save(db, mine, start, step, state)", "save(db, mine, None, step, state)"))
wrong(5, "every row has the same parent", ("        parent = save(db, mine, parent, n, state)", "        save(db, mine, start, n, state)"))
wrong(5, "one try", ("for _ in range(tries):", "for _ in range(1):"))
wrong(5, "no tries without the change", ('("unchanged", {})', '("unchanged", change)'))
wrong(5, "only the changed ones", (', ("unchanged", {}))', ",)"))
wrong(5, "one thread for all of them", ("    mine = new_thread(db, thread)\n", '    mine = f"{thread}-test"\n'))
wrong(5, "a pretend that's made of nothing", ("Pretend(tools)", "Pretend(None)"))
wrong(5, "one step too few", ("LAST + 1", "LAST"))
wrong(5, "runs the old step again", ("range(step + 1,", "range(step,"))
wrong(5, "returns a word", ("    return right\n", '    return "fixed" if right["changed"] else "not fixed"\n'))
wrong(5, "stops at the first good one", ("            right[name] += bool(ok(end))\n", "            right[name] += bool(ok(end))\n            if ok(end):\n                break\n"))
wrong(5, "four by default", ("tries=8", "tries=4"))
wrong(5, "steps aren't saved", ("        parent = save(db, mine, parent, n, state)\n", ""))
right(5, "a try without the change first, all in one function", whole='''def try_fix(db, tools, thread, step, change, ok, tries=8):
    ids = {s: i for s, i in line(db, thread)}
    counts = []
    for edit in [{}] * tries + [change] * tries:
        name = new_thread(db, thread)
        state = {**load(db, ids[step]), **edit}
        last = save(db, name, ids[step], step, state)
        fake = Pretend(tools)
        for n in range(step + 1, LAST + 1):
            state = do_step(n, state, fake, name + str(n))
            last = save(db, name, last, n, state)
        counts.append(ok(state))
    return {"changed": sum(counts[tries:]), "unchanged": sum(counts[:tries])}
''')
right(5, "one pretend for all, and a while loop", ("    for n in range(step + 1, LAST + 1):\n", "    n = step\n    while n < LAST:\n        n += 1\n"))
right(5, "the changes taken in turns", ("    for name, edit in ((\"changed\", change), (\"unchanged\", {})):\n        for _ in range(tries):\n", "    for _ in range(tries):\n        for name, edit in ((\"changed\", change), (\"unchanged\", {})):\n"))

# ---- Exercise 6
A6 = answer(6)
FORK, SWITCH = A6.index("def fork"), A6.index("def switch_over")
wrong(6, "history: only this thread", ("FROM checkpoints c JOIN line ON c.id = line.parent)", "FROM checkpoints c JOIN line ON c.id = line.parent AND c.id IN (SELECT id FROM checkpoints WHERE thread = ?1))"))
wrong(6, "history: a plain WHERE", whole="import json\n\n\ndef history(db, thread):\n    return db.execute('SELECT step, id FROM checkpoints WHERE thread = ? ORDER BY id', (thread,)).fetchall()\n\n\n" + A6[FORK:])
wrong(6, "history: newest first", ("FROM line ORDER BY id", "FROM line ORDER BY id DESC"))
wrong(6, "history: starts at the oldest", ("WHERE thread = ? ORDER BY id DESC LIMIT 1)", "WHERE thread = ? ORDER BY id LIMIT 1)"))
wrong(6, "fork: the earlier one of two", ("ids = dict(history(db, thread))  # a later id wins", "ids = dict(reversed(history(db, thread)))"))
wrong(6, "fork: into the old thread", ("(ids[step], new, step,", "(ids[step], thread, step,"))
wrong(6, "fork: no look at the name", ("if step not in ids or history(db, new):", "if step not in ids:"))
wrong(6, "fork: only refuses its own name", ("or history(db, new):", "or new == thread:"))
wrong(6, "fork: a KeyError for a step that isn't there", ("if step not in ids or history(db, new):", "if history(db, new):"))
wrong(6, "fork: no change", ("json.loads(state) | change", "json.loads(state)"))
wrong(6, "fork: the old state wins", ("json.loads(state) | change", "change | json.loads(state)"))
wrong(6, "fork: the next step's number", ("(ids[step], new, step,", "(ids[step], new, step + 1,"))
wrong(6, "fork: the parent is the end of the run", ("(ids[step], new, step,", "(history(db, thread)[-1][1], new, step,"))
wrong(6, "fork: takes sent from the old row", ("VALUES (?, ?, ?, ?, 0) RETURNING id\"\"\",\n        (ids[step], new, step,\n         json.dumps(json.loads(state) | change)))", "VALUES (?, ?, ?, ?, (SELECT sent FROM checkpoints WHERE id = ?)) RETURNING id\"\"\",\n        (ids[step], new, step,\n         json.dumps(json.loads(state) | change), ids[step]))"))
wrong(6, "fork: checks after adding", whole=A6[:FORK] + '''def fork(db, thread, step, change, new):
    ids, taken = dict(history(db, thread)), bool(history(db, new))
    old = ids.get(step)
    state = db.execute("SELECT state FROM checkpoints WHERE id = ?", (old,)).fetchone()
    state = json.loads(state[0]) if state else {}
    id = db.execute("INSERT INTO checkpoints (parent, thread, step, state, sent) VALUES (?, ?, ?, ?, 0) RETURNING id", (old, new, step, json.dumps(state | change))).fetchone()[0]
    if taken or old is None:
        raise ValueError
    return id


''' + A6[SWITCH:])
wrong(6, "switch: always", whole=A6[:SWITCH] + "def switch_over(db, job, new):\n    db.execute('UPDATE jobs SET thread = ? WHERE job = ?', (new, job))\n    return True\n")
wrong(6, "switch: never", whole=A6[:SWITCH] + "def switch_over(db, job, new):\n    return False\n")
wrong(6, "switch: any send in the old run counts", ("if id not in theirs and db.execute(", "if db.execute("))
wrong(6, "switch: looks at the fork's sends", ("    for id in ours:\n        if id not in theirs and db", "    for id in theirs:\n        if id not in ours and db"))
wrong(6, "switch: no look for something in common", ("    if not theirs & set(ours):\n        return False\n", ""))
wrong(6, "switch: every job", ("UPDATE jobs SET thread = ? WHERE job = ?\",\n               (new, job)", "UPDATE jobs SET thread = ?\",\n               (new,)"))
wrong(6, "switch: says True and does nothing", ("    db.execute(\"UPDATE jobs SET thread = ? WHERE job = ?\",\n               (new, job))\n", ""))
wrong(6, "switch: only looks at the thread's own rows", ("ours = [id for _, id in history(db, old)]", 'ours = [i for (i,) in db.execute("SELECT id FROM checkpoints WHERE thread = ? AND sent = 0", (old,))]'))
wrong(6, "switch: the thread is the job's name in small letters", ("""    (old,) = db.execute(
        "SELECT thread FROM jobs WHERE job = ?",
        (job,)).fetchone()
""", "    old = job.lower()\n"))
right(6, "history with a loop, and sets", whole='''import json


def history(db, thread):
    id = db.execute("select max(id) from checkpoints where thread = ?", (thread,)).fetchone()[0]
    steps = []
    while id is not None:
        parent, step = db.execute("select parent, step from checkpoints where id = ?", (id,)).fetchone()
        steps.insert(0, (step, id))
        id = parent
    return steps


def fork(db, thread, step, change, new):
    found = [id for s, id in history(db, thread) if s == step]
    used = db.execute("select count(*) from checkpoints where thread = ?", (new,)).fetchone()[0]
    if not found or used:
        raise ValueError("no")
    state = json.loads(db.execute("select state from checkpoints where id = ?", (found[-1],)).fetchone()[0])
    state.update(change)
    cursor = db.execute("insert into checkpoints (parent, thread, step, state, sent) values (?, ?, ?, ?, 0)", (found[-1], new, step, json.dumps(state)))
    return cursor.lastrowid


def switch_over(db, job, new):
    old = db.execute("select thread from jobs where job = ?", (job,)).fetchone()[0]
    a, b = {i for _, i in history(db, old)}, {i for _, i in history(db, new)}
    if not a & b:
        return False
    sent = {i for (i,) in db.execute("select id from checkpoints where sent = 1")}
    if (a - b) & sent:
        return False
    db.execute("update jobs set thread = ? where job = ?", (new, job))
    return True
''')
right(6, "compares with the last shared id", ("        if id not in theirs and db.execute(", "        if id > max(theirs & set(ours)) and db.execute("))
right(6, "setdefault instead of dict", ("ids = dict(history(db, thread))  # a later id wins", "ids = {}\n    for s, i in history(db, thread):\n        ids[s] = i"))
