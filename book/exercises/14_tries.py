"""Answers to chapter 14's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 14 tries them all."""

# ---- Exercise 1
for n in (0, 1, 2, 4, 5, 10, 100):
    wrong(1, f"{n} tries", ("TRIES = 3", f"TRIES = {n}"))
right(1, "written as a sum", ("TRIES = 3", "TRIES = 1 + 2"))

# ---- Exercise 2
def v(body):
    return "def verdict(results, expected):\n" + body

wrong(2, "an empty report is caught, a short one isn't", whole=v('''    if not results: return "couldn't check"
    return "failed" if any(r.startswith("failed") for r in results.values()) else "passed"
'''))
wrong(2, "counts them", whole=v('''    if any(r.startswith("failed") for r in results.values()): return "failed"
    return "passed" if len(results) >= len(expected) else "couldn't check"
'''))
wrong(2, "counts the passes", whole=v('''    if any(r.startswith("failed") for r in results.values()): return "failed"
    return "passed" if list(results.values()).count("passed") >= len(expected) else "couldn't check"
'''))
wrong(2, "missing before failed", whole=v('''    if any(n not in results for n in expected): return "couldn't check"
    if any(r.startswith("failed") for r in results.values()): return "failed"
    return "passed" if all(results[n] == "passed" for n in expected) else "couldn't check"
'''))
wrong(2, "a skip is a failure", whole=v('''    if any(r != "passed" for r in results.values()): return "failed"
    return "passed" if all(n in results for n in expected) else "couldn't check"
'''))
wrong(2, "a skip is a pass", whole=v('''    if any(r.startswith("failed") for r in results.values()): return "failed"
    return "passed" if all(n in results for n in expected) else "couldn't check"
'''))
wrong(2, "every test has to pass, new ones too", whole=v('''    if any(r.startswith("failed") for r in results.values()): return "failed"
    ok = all(n in results for n in expected) and all(r == "passed" for r in results.values())
    return "passed" if ok else "couldn't check"
'''))
wrong(2, "only looks at the expected ones", whole=v('''    got = [results.get(n) for n in expected]
    if any(r and r.startswith("failed") for r in got): return "failed"
    return "passed" if all(r == "passed" for r in got) else "couldn't check"
'''))
wrong(2, "== failed", ('r.startswith("failed")', 'r == "failed"'))
wrong(2, "any for all", ("if all(results", "if any(results"))
wrong(2, "says failed when it can't tell", ('return "couldn\'t check"', 'return "failed"'))
wrong(2, "crashes on a missing one", ("results.get(name)", "results[name]"))
right(2, "with sets", whole=v('''    good = {n for n, r in results.items() if r == "passed"}
    if [r for r in results.values() if r[:6] == "failed"]: return "failed"
    return "passed" if set(expected) <= good else "couldn't check"
'''))
right(2, "in one line", whole=v('''    return "failed" if any("failed" in r for r in results.values()) else "passed" if not [n for n in expected if results.get(n, "") != "passed"] else "couldn't check"
'''))
right(2, "with a loop", whole=v('''    for r in results.values():
        if r.startswith("failed"): return "failed"
    for n in expected:
        if n not in results or results[n] != "passed": return "couldn't check"
    return "passed"
'''))

# ---- Exercise 3
wrong(3, "one try too many", ("range(1, tries + 1)", "range(1, tries + 2)"))
wrong(3, "one too few", ("range(1, tries + 1)", "range(1, tries)"))
wrong(3, "always three", ("range(1, tries + 1)", "range(1, 4)"))
wrong(3, "counts from 0", ('"tries": n, "result": work', '"tries": n - 1, "result": work'))
wrong(3, "never sends the note", ("        note = message\n", ""))
wrong(3, "piles the notes up", ("note = message", "note = note + message"))
wrong(3, "a broken check costs a try", ('            return {"state": "couldn\'t check", "tries": n,\n                    "result": str(error)}', "            message = str(error)"))
wrong(3, "a broken check passes", ('"couldn\'t check"', '"passed"'))
wrong(3, "swallows every error", ("except CantCheck", "except Exception"))
wrong(3, "falsy work is a no", ("if work is None", "if not work"))
wrong(3, "a falsy message is a pass", ("if message is not None", "if message"))
wrong(3, "gives up with the work", ('"tries": tries, "result": note', '"tries": tries, "result": work'))
wrong(3, "says passed at the end", ('return {"state": "gave up", "tries": tries', 'return {"state": "passed", "tries": tries'))
wrong(3, "a no is just another failure", ('            return {"state": "gave up", "tries": n, "result": why}', "            note = why\n            continue"))
wrong(3, "runs every check and sends all of it", whole='''class CantCheck(Exception): pass
def verify_loop(attempt, checks, tries=3):
    note = ""
    for n in range(1, tries + 1):
        work = attempt(note)
        if work is None: return {"state": "gave up", "tries": n, "result": "the model can't do it"}
        try: said = [m for m in (c(work) for c in checks) if m is not None]
        except CantCheck as e: return {"state": "couldn't check", "tries": n, "result": str(e)}
        if not said: return {"state": "passed", "tries": n, "result": work}
        note = "\\n".join(said)
    return {"state": "gave up", "tries": tries, "result": note}
''')
wrong(3, "runs every check, sends the first", whole='''class CantCheck(Exception): pass
def verify_loop(attempt, checks, tries=3):
    note = ""
    for n in range(1, tries + 1):
        work = attempt(note)
        if work is None: return {"state": "gave up", "tries": n, "result": "the model can't do it"}
        try: said = [m for m in [c(work) for c in checks] if m is not None]
        except CantCheck as e: return {"state": "couldn't check", "tries": n, "result": str(e)}
        if not said: return {"state": "passed", "tries": n, "result": work}
        note = said[0]
    return {"state": "gave up", "tries": tries, "result": note}
''')
right(3, "with next and a generator", whole='''class CantCheck(Exception): pass
def verify_loop(attempt, checks, tries=3):
    note = ""
    for n in range(1, tries + 1):
        work = attempt(note)
        if work is None: return dict(state="gave up", tries=n, result="the model can't do it")
        try: note = next((m for m in (c(work) for c in checks) if m is not None), None)
        except CantCheck as e: return dict(state="couldn't check", tries=n, result=str(e))
        if note is None: return dict(state="passed", tries=n, result=work)
    return dict(state="gave up", tries=tries, result=note)
''')
right(3, "with a while and a helper", whole='''class CantCheck(Exception): pass
def first(work, checks):
    for c in checks:
        m = c(work)
        if m is not None: return m
def verify_loop(attempt, checks, tries=3):
    note, n = "", 0
    while n < tries:
        n += 1
        work = attempt(note)
        if work is None: return {"tries": n, "state": "gave up", "result": "the model can't do it"}
        try: note = first(work, checks)
        except CantCheck as e: return {"tries": n, "state": "couldn't check", "result": f"{e}"}
        if note is None: return {"tries": n, "state": "passed", "result": work}
    return {"tries": n, "state": "gave up", "result": note}
''')
right(3, "recursive", whole='''class CantCheck(Exception): pass
def verify_loop(attempt, checks, tries=3, n=1, note=""):
    if n > tries: return {"state": "gave up", "tries": tries, "result": note}
    work = attempt(note)
    if work is None: return {"state": "gave up", "tries": n, "result": "the model can't do it"}
    try:
        for c in checks:
            if (m := c(work)) is not None: return verify_loop(attempt, checks, tries, n + 1, m)
    except CantCheck as e: return {"state": "couldn't check", "tries": n, "result": str(e)}
    return {"state": "passed", "tries": n, "result": work}
''')

# ---- Exercise 4: each fault of the pull request, put back into the right answer
wrong(4, "takes every file", ('        if "job.py" in change:\n            files["job.py"] = change["job.py"]\n', "        files.update(change)\n"))
wrong(4, "drops the test files, takes the rest", ('        if "job.py" in change:\n            files["job.py"] = change["job.py"]\n', '        files.update({k: v for k, v in change.items() if "test" not in k})\n'))
wrong(4, "crashes if job.py isn't there", ('        if "job.py" in change:\n            files["job.py"]', '        if True:\n            files["job.py"]'))
wrong(4, "publishes first", ('        try:\n            results = runner.run(files)', '        live.publish(job["name"], files)\n        try:\n            results = runner.run(files)'), ('            live.publish(job["name"], files)\n            return "moved"', '            return "moved"'))
wrong(4, "publishes before it compares", ('                wrong = runner.compare', '                live.publish(job["name"], files)\n                wrong = runner.compare'), ('            live.publish(job["name"], files)\n            return "moved"', '            return "moved"'))
wrong(4, "a runner that's down passes", ('        except RunnerDown:\n            return "couldn\'t check"', '        except RunnerDown:\n            said, wrong = "passed", []'))
wrong(4, "a runner that's down costs a try", ('        except RunnerDown:\n            return "couldn\'t check"', '        except RunnerDown:\n            continue'))
wrong(4, "missing tests pass", ('        if said == "couldn\'t check":\n            return said\n', '        if said == "couldn\'t check":\n            said, wrong = "passed", []\n'))
wrong(4, "missing tests go to a person", ('        if said == "couldn\'t check":\n            return said\n', '        if said == "couldn\'t check":\n            people.ask(job["name"], said)\n            return said\n'))
wrong(4, "sends last month back", ('                people.ask(job["name"], wrong[0])\n                return "for a person"', '                note = wrong[0]\n                continue'))
wrong(4, "sends last month back, without the row", ('                people.ask(job["name"], wrong[0])\n                return "for a person"', '                note = "some amounts differ"\n                continue'))
wrong(4, "ends with moved", ('    people.ask(job["name"], note)\n    return "for a person"\n', '    return "moved"\n'))
wrong(4, "ends without asking", ('    people.ask(job["name"], note)\n', ''))
wrong(4, "ten tries", ("MAX_TRIES = 3", "MAX_TRIES = 10"))
wrong(4, "two tries", ("MAX_TRIES = 3", "MAX_TRIES = 2"))
wrong(4, "a no counts as a failed try", ('            people.ask(job["name"], "the model can\'t do it")\n            return "for a person"', '            continue'))
wrong(4, "a no crashes", ("        if change is None:\n            people.ask(job[\"name\"], \"the model can't do it\")\n            return \"for a person\"\n", ""))
wrong(4, "asks on every failure", ('        note = next(', '        people.ask(job["name"], "failed")\n        note = next('))
wrong(4, "sends every failure", ('        note = next(f"{name}: {result}"\n                    for name, result in results.items()\n                    if result != "passed")', '        note = "\\n".join(f"{name}: {result}" for name, result in results.items() if result != "passed")'))
wrong(4, "never compares", ('                wrong = runner.compare(files, job["last_month"])', '                wrong = []'))
wrong(4, "the comparison isn't in the try", ('            if said == "passed":\n                wrong = runner.compare(files, job["last_month"])\n        except RunnerDown:\n            return "couldn\'t check"\n', '        except RunnerDown:\n            return "couldn\'t check"\n        if said == "passed":\n            wrong = runner.compare(files, job["last_month"])\n'))
wrong(4, "changes the job's own files", ('files = dict(job["files"])', 'files = job["files"]'), ('files["job.py"] = change["job.py"]\n', 'files.update(change)\n'))
right(4, "with get", ('        files = dict(job["files"])\n        if "job.py" in change:\n            files["job.py"] = change["job.py"]\n', '        code = change.get("job.py", job["files"]["job.py"])\n        files = {**job["files"], "job.py": code}\n'))
right(4, "all differences in the reason", ("wrong[0]", '"; ".join(wrong)'))
right(4, "in two functions", whole='''MAX_TRIES = 3

def give_up(job, people, why):
    people.ask(job["name"], why)
    return "for a person"

def move(job, model, runner, live, people):
    note = ""
    try:
        for _ in range(MAX_TRIES):
            change = model.rewrite(job["files"], note)
            if change is None: return give_up(job, people, "it can't")
            files = job["files"] | {k: v for k, v in change.items() if k == "job.py"}
            results = runner.run(files)
            bad = [f"{n}: {r}" for n, r in results.items() if r.startswith("failed")]
            if bad:
                note = bad[0]
                continue
            if verdict(results, job["tests"]) != "passed": return "couldn't check"
            if runner.compare(files, job["last_month"]): return give_up(job, people, "it differs from last month")
            live.publish(job["name"], files)
            return "moved"
    except RunnerDown: return "couldn't check"
    return give_up(job, people, note)
''')

# ---- Exercise 5
wrong(5, "keeps the rehearsal", ("keep=lambda effect: False", "keep=lambda effect: True"))
wrong(5, "keeps whatever it did", ("keep=lambda e: e == approved)", "keep=lambda e: True)"))
wrong(5, "never keeps it", ("keep=lambda e: e == approved)", "keep=lambda e: False)"))
wrong(5, "only compares the rowcount", ("keep=lambda e: e == approved) == approved", "keep=lambda e: e['changed'] == approved['changed'])['changed'] == approved['changed']"))
wrong(5, "leaves the transaction open after an error", ('        if db.in_transaction:\n            db.execute("ROLLBACK")\n        raise', "        raise"))
wrong(5, "swallows the error", ('            db.execute("ROLLBACK")\n        raise', '            db.execute("ROLLBACK")\n        return {}'))
wrong(5, "every table, changed or not", ("if size != before.get(name, 0):", "if True:"))
wrong(5, "no tables", ("if size != before.get(name, 0):", "if False:"))
wrong(5, "the wrong way round", ("effect[name] = size - before.get(name, 0)", "effect[name] = before.get(name, 0) - size"))
TABLES = answer(5)[: answer(5).index("def sizes")]
wrong(5, "rehearses, then applies without looking", whole=answer(5)[: answer(5).index("def apply")] + '''def apply(db, sql, approved):
    db.execute(sql)
    return True
''')
wrong(5, "commits, then finds out", ('        db.execute("COMMIT" if keep(effect) else "ROLLBACK")', '        db.execute("COMMIT")\n        keep(effect)'))
wrong(5, "only the rowcount", whole=TABLES + '''def rehearse(db, sql):
    db.execute("BEGIN")
    try: return {"changed": db.execute(sql).rowcount}
    finally: db.execute("ROLLBACK")

def apply(db, sql, approved):
    if rehearse(db, sql) != approved: return False
    db.execute(sql)
    return True
''')
right(5, "a savepoint", whole=TABLES + '''def look(db, sql):
    n = {t: db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in tables(db)}
    out = {"changed": db.execute(sql).rowcount}
    for t in n:
        d = db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] - n[t]
        if d: out[t] = d
    return out

def rehearse(db, sql):
    db.execute("SAVEPOINT s")
    try: return look(db, sql)
    finally:
        db.execute("ROLLBACK TO s")
        db.execute("RELEASE s")

def apply(db, sql, approved):
    db.execute("SAVEPOINT s")
    ok = False
    try:
        ok = look(db, sql) == approved
        return ok
    finally:
        if not ok: db.execute("ROLLBACK TO s")
        db.execute("RELEASE s")
''')
right(5, "two copies of the same code", whole=TABLES + '''def effect(db, sql):
    before = [db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in tables(db)]
    done = {"changed": db.execute(sql).rowcount}
    after = [db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in tables(db)]
    return done | {t: b - a for t, a, b in zip(tables(db), before, after) if a != b}

def rehearse(db, sql):
    db.execute("BEGIN")
    try:
        return effect(db, sql)
    finally:
        db.rollback()

def apply(db, sql, approved):
    db.execute("BEGIN IMMEDIATE")
    try:
        if effect(db, sql) == approved:
            db.commit()
            return True
        return False
    finally:
        db.rollback()
''')
