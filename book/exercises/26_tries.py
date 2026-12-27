"""Answers to chapter 26's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 26 tries them all."""

# ---- Exercise 1
for n in (0.5, 1, 5, 6, 11, 100):
    wrong(1, f"every {n}", ("SAVE_EVERY = 8", f"SAVE_EVERY = {n}"))
for n in (7, 9, 10):
    right(1, f"every {n}", ("SAVE_EVERY = 8", f"SAVE_EVERY = {n}"))

# ---- Exercise 2
LOOP = answer(2)[answer(2).index("    while node"):]
def loop(*lines):
    return (LOOP, "    while node != \"end\":\n" + "".join(f"        {line}\n" for line in lines) + "    return state\n")
WORK, MOVE = "state = {**state, **nodes[node](state)}", "node = AFTER[node]"
wrong(2, "saves the step that's done", loop(WORK, "put(thread, state, node)", MOVE))
wrong(2, "saves the old state after the work", loop("new = {**state, **nodes[node](state)}", "put(thread, state, AFTER[node])", "state = new", MOVE))
wrong(2, "saves the same step before the work", loop("put(thread, state, node)", WORK, MOVE))
wrong(2, "saves twice, before and after", loop("put(thread, state, AFTER[node])", WORK, MOVE, "put(thread, state, node)"))
wrong(2, "never saves", loop(WORK, MOVE))
wrong(2, "saves only at the end", (LOOP, f'    while node != "end":\n        {WORK}\n        {MOVE}\n    put(thread, state, node)\n    return state\n'))
wrong(2, "saves every second step", loop(WORK, MOVE, "if len(state) % 2: put(thread, state, node)"))
wrong(2, "doesn't save the last step", loop(WORK, MOVE, 'if node != "end": put(thread, state, node)'))
wrong(2, "starts from the beginning each time", ('latest(thread) or ({}, "sanctions")', '({}, "sanctions")'), loop(WORK, MOVE, "put(thread, state, node)"))
wrong(2, "saves only the update", loop("update = nodes[node](state)", "state = {**state, **update}", MOVE, "put(thread, update, node)"))
wrong(2, "does the whole list again if something is missing", (LOOP, unsolved(2)[unsolved(2).index("    while node"):].replace("    return state", "    if len(state) < 5:\n        saved.pop(thread)\n        return run(thread)\n    return state")))
right(2, "saves before it moves on", loop(WORK, "put(thread, state, AFTER[node])", MOVE))
right(2, "changes the state in place", loop("state.update(nodes[node](state))", MOVE, "put(thread, state, node)"))
right(2, "saves the start as well", (LOOP, "    put(thread, state, node)\n" + LOOP))

# ---- Exercise 3
HEAD = answer(3)[:answer(3).index("def put")]
LATEST, HISTORY = answer(3).index("def latest"), answer(3).index("def history")
def new_put(body):
    return HEAD + "def put(db, thread, step, state, node):\n" + body + "\n\n" + answer(3)[LATEST:]
ROW = "(thread, step, json.dumps(state), node)"
wrong(3, "never commits", whole=new_put(f'    try:\n        db.execute("INSERT INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    except sqlite3.IntegrityError:\n        return False\n    return True\n'))
wrong(3, "no rollback when it's refused", whole=new_put(f'    try:\n        db.execute("INSERT INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    except sqlite3.IntegrityError:\n        return False\n    db.commit()\n    return True\n'))
wrong(3, "OR REPLACE", ("INSERT INTO", "INSERT OR REPLACE INTO"))
wrong(3, "OR IGNORE, and always True", ("INSERT INTO", "INSERT OR IGNORE INTO"))
wrong(3, "looks first, and then writes", whole=new_put(f'    if db.execute("SELECT 1 FROM checkpoints WHERE thread = ? AND step = ?", (thread, step)).fetchone():\n        return False\n    with db:\n        db.execute("INSERT OR REPLACE INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    return True\n'))
wrong(3, "looks first, and lets the error out", whole=new_put(f'    if db.execute("SELECT 1 FROM checkpoints WHERE thread = ? AND step = ?", (thread, step)).fetchone():\n        return False\n    with db:\n        db.execute("INSERT INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    return True\n'))
wrong(3, "saves str(state)", ("json.dumps(state)", "str(state)"))
wrong(3, "latest gives JSON", ("return step, json.loads(state), node", "return step, state, node"))
wrong(3, "latest without a thread", ("        WHERE thread = ? ORDER BY step DESC LIMIT 1\n    \"\"\", (thread,))", "        ORDER BY step DESC LIMIT 1\n    \"\"\")"))
wrong(3, "latest is the first", ("ORDER BY step DESC LIMIT 1", "ORDER BY step LIMIT 1"))
wrong(3, "sorts steps as text", ("ORDER BY step DESC LIMIT 1", "ORDER BY CAST(step AS TEXT) DESC LIMIT 1"))
wrong(3, "latest by rowid of everything", ("WHERE thread = ? ORDER BY step DESC LIMIT 1", "WHERE thread = ? LIMIT 1"))
wrong(3, "no None", ("    if row is None:\n        return None\n", ""))
wrong(3, "history oldest first", ("ORDER BY step DESC\n    \"\"\"", "ORDER BY step\n    \"\"\""))
wrong(3, "history of every thread", whole=answer(3)[:HISTORY] + 'def history(db, thread):\n    return db.execute("SELECT step, node FROM checkpoints ORDER BY step DESC").fetchall()\n')
wrong(3, "history gives the state", ("SELECT step, node FROM", "SELECT step, state FROM"))
wrong(3, "put gives None", ("    return True\n", "    return None\n"))
wrong(3, "accepts only a newer step, by looking", whole=new_put(f'    row = db.execute("SELECT MAX(step) FROM checkpoints WHERE thread = ?", (thread,)).fetchone()\n    if row[0] is not None and row[0] >= step:\n        return False\n    with db:\n        db.execute("INSERT OR REPLACE INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    return True\n'))
right(3, "OR IGNORE and rowcount", whole=new_put(f'    with db:\n        done = db.execute("INSERT OR IGNORE INTO checkpoints VALUES (?, ?, ?, ?)", {ROW})\n    return done.rowcount == 1\n'))
right(3, "ON CONFLICT DO NOTHING, in lower case", whole=new_put(f'    done = db.execute("insert into checkpoints values (?, ?, ?, ?) on conflict do nothing", {ROW}).rowcount\n    db.commit()\n    return done == 1\n'))
right(3, "commit and rollback by hand", whole=new_put(f'    try:\n        db.execute("INSERT INTO checkpoints (thread, step, state, node) VALUES (?, ?, ?, ?)", {ROW})\n    except sqlite3.IntegrityError:\n        db.rollback()\n        return False\n    db.commit()\n    return True\n'))
right(3, "MAX in place of ORDER BY", ("WHERE thread = ? ORDER BY step DESC LIMIT 1\n    \"\"\", (thread,))", "WHERE thread = ? AND step = (SELECT MAX(step) FROM checkpoints WHERE thread = ?)\n    \"\"\", (thread, thread))"))

# ---- Exercise 4
# each fault of the pull request, put back into the answer
SAVE4 = "        step, node = step + 1, NEXT[node]\n        put(db, thread, step, state, node)\n"
wrong(4, "saves before the work", (SAVE4, "        node = NEXT[node]\n"), ('    while node != "end":\n', '    while node != "end":\n        step += 1\n        put(db, thread, step, state, NEXT[node])\n'))
wrong(4, "a new key each time", ('key=f"{thread}/limit"', "key=str(__import__('uuid').uuid4())"))
wrong(4, "decides and files in one step", ('    "limit": "file",\n    "file": "end",\n', '    "limit": "end",\n'), ('        elif node == "file":\n', ""))
wrong(4, "the disk in place of the store", ("server.store[name] = text", "server.disk[name] = text"), ("texts = [server.store[name]", "texts = [server.disk[name]"))
wrong(4, "the disk, and a missing file is empty", ("server.store[name] = text", "server.disk[name] = text"), ("texts = [server.store[name]", 'texts = [server.disk.get(name, "")'))
wrong(4, "the store, and a missing file is empty", ("texts = [server.store[name]", 'texts = [server.store.get(name, "")'))
wrong(4, "whatever is in the store", ("texts = [server.store[name]\n                     for name in state[\"files\"]]", "texts = list(server.store.values())"))
wrong(4, "an unknown step starts again", ("    if node != \"end\" and node not in NEXT:\n        raise LookupError(f\"there's no step called {node}\")\n", '    if node != "end" and node not in NEXT:\n        step, state, node = step, {"files": []}, "fetch_1"\n'))
wrong(4, "an unknown step is finished", ("        raise LookupError(f\"there's no step called {node}\")\n", "        return state\n"))
wrong(4, "a finished run is an unknown step", ('if node != "end" and node not in NEXT', "if node not in NEXT"))
wrong(4, "a login in the state", ("    login = server.login()\n", '    login = state["login"] = server.login()\n'))
wrong(4, "a login that's only made once", ("(0, {\"files\": []}, \"fetch_1\")", '(0, {"files": [], "login": server.login()}, "fetch_1")'), ("    login = server.login()\n", '    login = state["login"]\n'))
wrong(4, "unknown and finished both start again", ("    if node != \"end\" and node not in NEXT:\n        raise LookupError(f\"there's no step called {node}\")\n", '    if node not in NEXT:\n        node, state = "fetch_1", {"files": []}\n'))
# and other ways to be tired
wrong(4, "the same key for everybody", ('key=f"{thread}/limit"', 'key="limit"'))
wrong(4, "the limit is in the key, in one step", ('    "limit": "file",\n    "file": "end",\n', '    "limit": "end",\n'), ('        elif node == "file":\n', ""), ('key=f"{thread}/limit"', 'key=thread + state["limit"]'))
wrong(4, "the step's save is forgotten for file", ("        put(db, thread, step, state, node)\n", '        if node != "end":\n            put(db, thread, step, state, node)\n'))
wrong(4, "saves the step that's done", (SAVE4, "        step += 1\n        put(db, thread, step, state, node)\n        node = NEXT[node]\n"))
wrong(4, "only saves after the search", ("        put(db, thread, step, state, node)\n", '        if not node.startswith("fetch"):\n            put(db, thread, step, state, node)\n'))
wrong(4, "starts again after every crash", ("row or (0,", "None or (0,"))
wrong(4, "an unknown step is a ValueError", ("raise LookupError", "raise ValueError"))
wrong(4, "finds out about the step after saving", ("    if node != \"end\" and node not in NEXT:\n        raise LookupError(f\"there's no step called {node}\")\n", ""), ("step + 1, NEXT[node]", 'step + 1, NEXT.get(node, "end")'))
right(4, "an if for a new thread", ("    step, state, node = row or (0, {\"files\": []}, \"fetch_1\")\n", '    if row is None:\n        step, state, node = 0, {"files": []}, "fetch_1"\n    else:\n        step, state, node = row\n'))
right(4, "the thread is the key", ('key=f"{thread}/limit"', "key=thread"))
right(4, "a login just before each fetch", ("    login = server.login()\n", ""), ("server.fetch(node, login)", "server.fetch(node, server.login())"))
right(4, "NEXT[node] raises the error", ("    if node != \"end\" and node not in NEXT:\n        raise LookupError(f\"there's no step called {node}\")\n", ""))
right(4, "a checkpoint before the first step", ('    while node != "end":\n', '    if row is None:\n        put(db, thread, 0, state, node)\n    while node != "end":\n'))
right(4, "the texts are in the state", ("            server.store[name] = text\n            state[\"files\"].append(name)\n", '            state["files"].append(name)\n            state.setdefault("texts", {})[name] = text\n'), ("server.store[name]\n", 'state["texts"].get(name) or server.store[name]\n'))

# ---- Exercise 5
SECOND = "found = world.server().run()"
wrong(5, "the same server carries on", ("            world.server().run(dies_in=step)\n", "            server = world.server()\n            server.run(dies_in=step)\n"), (SECOND, "found = server.run()"))
wrong(5, "one world for every step", ("    for step in range(1, steps + 1):\n        world = job()\n", "    world = job()\n    for step in range(1, steps + 1):\n"))
wrong(5, "a new world to carry on in", (SECOND, "world = job()\n            found = world.server().run()"))
wrong(5, "only looks at what it returned", ("if (found, world.sent) != wanted:", "if found != wanted[0]:"))
wrong(5, "only looks at what was sent", ("if (found, world.sent) != wanted:", "if world.sent != wanted[1]:"))
wrong(5, "from step 0", ("range(1, steps + 1)", "range(steps + 1)"))
wrong(5, "misses the last step", ("range(1, steps + 1)", "range(1, steps)"))
wrong(5, "always five steps", ("range(1, steps + 1)", "range(1, 6)"))
wrong(5, "says nothing when it didn't stop", ("            wrong[step] = \"didn't stop\"\n            continue\n", ""))
wrong(5, "an error is only a difference", ('wrong[step] = "failed"', 'wrong[step] = "different"'))
wrong(5, "leaves out the ones that failed", ('            wrong[step] = "failed"\n', ""))
wrong(5, "a line for the good steps too", ('            wrong[step] = "different"\n    return', '            wrong[step] = "different"\n        else:\n            wrong[step] = "fine"\n    return'))
wrong(5, "counts what was sent, and not what it says", ("if (found, world.sent) != wanted:", "if len(world.sent) != len(wanted[1]):"))
wrong(5, "compares with the run that was cut off", ("    wanted = (world.server().run(), world.sent)\n", "    wanted = ({}, [])\n"))
right(5, "two comparisons", ("if (found, world.sent) != wanted:", "if found != wanted[0] or world.sent != wanted[1]:"))
right(5, "else in place of continue", ("            world.server().run(dies_in=step)\n            wrong[step] = \"didn't stop\"\n            continue\n        except Died:\n            pass\n", "            world.server().run(dies_in=step)\n        except Died:\n            pass\n        else:\n            wrong[step] = \"didn't stop\"\n            continue\n"))
right(5, "a helper for the end", whole='''class Died(BaseException):
    pass


def crash_test(job, steps):
    def end(world):
        return world.server().run(), list(world.sent)

    def one(step):
        world = job()
        try:
            world.server().run(dies_in=step)
            return "didn't stop"
        except Died:
            pass
        try:
            return "" if end(world) == whole else "different"
        except Exception:
            return "failed"

    whole = end(job())
    return {step: said for step in range(1, steps + 1) if (said := one(step))}
''')
