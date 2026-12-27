"""Answers to chapter 29's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 29 tries them all."""

# ---- Exercise 1
for n in (1, 10, 20, 24, 42, 50, 100, 200, 500):
    wrong(1, f"every {n}", ("WHOLE_EVERY = 30", f"WHOLE_EVERY = {n}"))
for n in (28, 35, 40):
    right(1, f"every {n}", ("WHOLE_EVERY = 30", f"WHOLE_EVERY = {n}"))

# ---- Exercise 2
wrong(2, "no kind", (" AND kind = 'whole'", ""))
wrong(2, "the wrong kind", ("kind = 'whole'", "kind = 'change'"))
wrong(2, "the last whole one goes too", ("AND n < (", "AND n <= ("))
wrong(2, "whole ones of any job", ("WHERE job = :job AND kind = 'whole'", "WHERE kind = 'whole'"))
wrong(2, "deletes for every job", ("DELETE FROM saves WHERE job = :job AND n < (", "DELETE FROM saves WHERE n < ("))
wrong(2, "deletes only the changes", ("DELETE FROM saves WHERE job = :job AND n < (", "DELETE FROM saves WHERE job = :job AND kind = 'change' AND n < ("))
wrong(2, "keeps from the oldest whole one", ("max(n)", "min(n)"))
wrong(2, "keeps the last five", ("AND n < (\n          SELECT max(n) FROM saves\n          WHERE job = :job AND kind = 'whole')", "AND n < (\n          SELECT max(n) - 5 FROM saves WHERE job = :job)"))
wrong(2, "deletes nothing", ("DELETE FROM saves WHERE job = :job AND n < (", "DELETE FROM saves WHERE job = :job AND n < 0 * ("))
LOAD = answer(2)[: answer(2).index("def clean_up")]
wrong(2, "keeps the newest, and forgets the rest", whole=LOAD + '''def clean_up(db, job):
    last = db.execute("SELECT n FROM saves WHERE job = ? ORDER BY n DESC", (job,)).fetchone()[0]
    db.execute("DELETE FROM saves WHERE job = ? AND n != ?", (job, last))
''')
wrong(2, "writes one whole row, and leaves the old ones", whole=LOAD + '''def clean_up(db, job):
    n = db.execute("SELECT max(n) FROM saves WHERE job = ?", (job,)).fetchone()[0]
    db.execute("INSERT INTO saves VALUES (?, ?, 'whole', ?)", (job, n + 1, json.dumps(load(db, job))))
''')
right(2, "in two queries", whole=LOAD + '''def clean_up(db, job):
    first = db.execute("select n from saves where job = ? and kind = 'whole' order by n desc limit 1", (job,)).fetchone()[0]
    db.execute("delete from saves where job = ? and n < ?", (job, first))
''')
right(2, "with EXISTS", whole=LOAD + '''def clean_up(db, job):
    db.execute("""DELETE FROM saves AS old WHERE job = ? AND EXISTS (
        SELECT 1 FROM saves AS new WHERE new.job = old.job AND new.kind = 'whole' AND new.n > old.n)""", (job,))
''')

# ---- Exercise 3
wrong(3, "no reducer", ("notes: Annotated[list, add]", "notes: list"))
right(3, "asks after one of them, and both are in the same round", ('g.add_edge(["score", "fraud"], "ask")', 'g.add_edge("score", "ask")'))
wrong(3, "one after the other, and only one of them", ('    g.add_edge(START, "fraud")\n    g.add_edge(["score", "fraud"], "ask")', '    g.add_edge("score", "ask")'))
wrong(3, "doesn't stop", ('interrupt(state["notes"])', "True"))
wrong(3, "asks without the notes", ('interrupt(state["notes"])', 'interrupt("Sign?")'))
wrong(3, "the edges are swapped", ('"sign" if s["ok"] else "refuse"', '"refuse" if s["ok"] else "sign"'))
wrong(3, "always signs", ('"sign" if s["ok"] else "refuse"', '"sign"'))
wrong(3, "a second start begins again", ('None if known else message["start"]', 'message["start"]'))
wrong(3, "only ever carries on", ('None if known else message["start"]', "None"))
wrong(3, "every loan on one thread", ('{"thread_id": job}', '{"thread_id": "loans"}'))
wrong(3, "any answer is a yes", ('Command(resume=message["ok"])', "Command(resume=True)"))
wrong(3, "a no is taken for no answer", ('if "ok" in message:', 'if message.get("ok"):'))
wrong(3, "starts again if it isn't waiting", ("known = graph.get_state(config).values", "known = graph.get_state(config).next"))
wrong(3, "the answer goes in as input", ("Command(resume=message[\"ok\"])", 'message'))
right(3, "looks for a checkpoint in the saver", ("graph.get_state(config).values", "graph.checkpointer.get_tuple(config)"))
right(3, "looks at when it was made", ("graph.get_state(config).values", "graph.get_state(config).created_at"))
right(3, "two edges into ask, and both finish in one round", ('g.add_edge(["score", "fraud"], "ask")', 'g.add_edge("score", "ask")\n    g.add_edge("fraud", "ask")'))
right(3, "a reducer of its own", ("Annotated[list, add]", "Annotated[list, lambda old, new: old + new]"))

# ---- Exercise 4: each of the faults, put back one at a time
wrong(4, "a new key each time", ("key = f\"pay-{state['dispute']}\"", "key = str(__import__('uuid').uuid4())"))
wrong(4, "the key is the amount, and so is the thread the customer", ('{"thread_id": dispute}', '{"thread_id": message["customer"]}'))
wrong(4, "the start begins again", ("elif graph.get_state(job).values:", "elif False:"))
wrong(4, "async", (', durability="sync"', ""))
wrong(4, "exit", ('durability="sync"', 'durability="exit"'))
wrong(4, "never deleted", ('        archive.put(dispute, result["notes"])\n        saver.delete_thread(dispute)', '        archive.put(dispute, result["notes"])'))
wrong(4, "never archived", ('        archive.put(dispute, result["notes"])\n', ""))
wrong(4, "deletes first", ('        archive.put(dispute, result["notes"])\n        saver.delete_thread(dispute)', '        saver.delete_thread(dispute)\n        archive.put(dispute, result["notes"])'))
wrong(4, "doesn't look in the archive", ("if archive.has(dispute):", "if False:"))
wrong(4, "looks in the archive, and leaves the thread", ("    if archive.has(dispute):\n        saver.delete_thread(dispute)\n", "    if archive.has(dispute):\n"))
wrong(4, "archives while it's waiting", ('if "__interrupt__" not in result:', "if True:"))
wrong(4, "deletes while it's waiting", ('    if "__interrupt__" not in result:\n        archive.put(dispute, result["notes"])\n        saver', '    if "__interrupt__" not in result:\n        archive.put(dispute, result["notes"])\n    saver'))
wrong(4, "any answer is a yes", ('Command(resume=message["ok"])', "Command(resume=True)"))
wrong(4, "a no is taken for a start", ('if "ok" in message:', 'if message.get("ok"):'))
right(4, "the archive's check comes from the state", ('if "__interrupt__" not in result:', "if not graph.get_state(job).next:"))
right(4, "a thread name with a prefix", ('dispute = message["dispute"]\n', 'dispute = message["dispute"]\n    name = "dispute-" + dispute\n'), ("saver.delete_thread(dispute)\n        return", "saver.delete_thread(name)\n        return"), ('{"thread_id": dispute}', '{"thread_id": name}'), ('result["notes"])\n        saver.delete_thread(dispute)', 'result["notes"])\n        saver.delete_thread(name)'))
right(4, "the dispute itself is the key", ("key = f\"pay-{state['dispute']}\"", 'key = state["dispute"]'))

# ---- Exercise 5
wrong(5, "nothing", ("broken.add(", "str("))
wrong(5, "yes: doesn't count the payments, and no: neither", ('worker.send("a", ok=True) == done\n                and world.paid == ["a"])\n\n    def no', 'True)\n\n    def no'))
wrong(5, "no: only looks for a payment", ('worker.send("a", ok=False) == refused\n                and world.paid == []', 'worker.send("a", ok=False) and world.paid == []'))
wrong(5, "the start comes once", ('        worker.send("a", start=[1, 2])\n        worker.send("a", start=[1, 2])\n', '        worker.send("a", start=[1, 2])\n'))
wrong(5, "yes twice: a new job for the second", ('        worker.send("a", ok=True)\n        worker.send("a", ok=True)\n        return world.paid == ["a"]', '        worker.send("a", ok=True)\n        return world.paid == ["a"]'))
wrong(5, "jobs apart: one after the other", ('        worker.send("b", start=[1, 2])\n        return (worker.send("a", ok=True) == done\n', '        first = worker.send("a", ok=True) == done\n        worker.send("b", start=[1, 2])\n        return (first\n'))
wrong(5, "crash: the same worker goes on", ("        except Died:\n            worker = start()\n", "        except Died:\n            pass\n"))
wrong(5, "crash: doesn't count the payments", ('        return (worker.send("a", ok=True) == done\n                and world.paid == ["a"])\n\n    broken', '        return worker.send("a", ok=True) == done\n\n    broken'))
wrong(5, "crash: nothing dies", ('        world.die_in = "mail"\n', ""))
wrong(5, "crash: a new disk", ("lambda: new_runner(world, disk)", "lambda: new_runner(world, {})"))
wrong(5, "an error stops the tests", ("except Exception:\n            kept = False", "except ZeroDivisionError:\n            kept = False"))
wrong(5, "an error counts as kept", ("except Exception:\n            kept = False", "except Exception:\n            kept = True"))
wrong(5, "one world for all of them", ("    for test in (yes, no,", "    world, disk = new_world(), {}\n    for test in (yes, no,"), ("        world, disk = new_world(), {}\n        try:", "        try:"))
wrong(5, "names with underscores", ('.replace("_", " ")', ""))
wrong(5, "stops at the first", ('            broken.add(test.__name__.replace("_", " "))', '            broken.add(test.__name__.replace("_", " "))\n            break'))
right(5, "with a dictionary of names", whole='''def broken_promises(new_runner, new_world):
    all_notes = ["read 1", "read 2", "paid", "mailed"]
    without = [n for n in all_notes if n != "paid"]

    def play(*messages, die_at=None):
        world, disk, said = new_world(), {}, []
        worker = new_runner(world, disk)
        for i, (job, what) in enumerate(messages):
            if i == die_at:
                world.die_in = "mail"
                try:
                    worker.send(job, **what)
                except Died:
                    pass
                worker = new_runner(world, disk)
                said.append(None)
            else:
                said.append(worker.send(job, **what))
        return said, world.paid

    s, y, n = {"start": [1, 2]}, {"ok": True}, {"ok": False}

    def test(name):
        if name == "yes":
            return play(("j", s), ("j", y)) == (["waiting", all_notes], ["j"])
        if name == "no":
            return play(("j", s), ("j", n)) == (["waiting", without], [])
        if name == "start twice":
            return play(("j", s), ("j", s), ("j", y))[0][-1] == all_notes
        if name == "yes twice":
            return play(("j", s), ("j", y), ("j", y))[1] == ["j"]
        if name == "jobs apart":
            return play(("j", s), ("k", s), ("j", y), ("k", n))[0][2:] == [all_notes, without]
        said, paid = play(("j", s), ("j", y), ("j", y), die_at=1)
        return said[-1] == all_notes and paid == ["j"]

    broken = set()
    for name in ("yes", "no", "start twice", "yes twice", "jobs apart", "crash"):
        try:
            if not test(name):
                broken.add(name)
        except Exception:
            broken.add(name)
    return broken
''')
