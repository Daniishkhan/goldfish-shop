"""Answers to chapter 43's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 43 tries them all."""

# ---- Exercise 1
for p in (0, 50, 90, 93, 99, 100, 200):
    wrong(1, f"p{p}", ("PERCENTILE = 95", f"PERCENTILE = {p}"))
for p in (94, 96, 97.5, 98):
    right(1, f"p{p}", ("PERCENTILE = 95", f"PERCENTILE = {p}"))

# ---- Exercise 2
EXCEPT = '    except Exception as error:\n        row["error"] = type(error).__name__\n        raise\n'
FINALLY = '    finally:\n        row["ended"] = clock.now()\n'
wrong(2, "only moved the line up", ("    try:\n        yield row\n" + EXCEPT + FINALLY, '    yield row\n    row["ended"] = clock.now()\n'))
wrong(2, "finally, but still written at the end", ("    rows.append(row)\n    try:", "    try:"), (FINALLY, FINALLY + "        rows.append(row)\n"))
wrong(2, "swallows the error", ("        raise\n", ""))
wrong(2, "no error noted", (EXCEPT, ""))
wrong(2, "the message, not the type", ("type(error).__name__", "str(error)"))
wrong(2, "repr", ("type(error).__name__", "repr(error)"))
wrong(2, "ended only when it works", ("        yield row\n", '        yield row\n        row["ended"] = clock.now()\n'), (FINALLY, ""))
wrong(2, "ended only when it fails", (FINALLY, ""), ("        raise\n", '        row["ended"] = clock.now()\n        raise\n'))
wrong(2, "written at the start and at the end", (FINALLY, FINALLY + "        rows.append(row)\n"))
wrong(2, "a copy goes into the rows", ("rows.append(row)", "rows.append(dict(row))"))
wrong(2, "raises another error", ("        raise\n", '        raise RuntimeError("the span failed") from error\n'))
wrong(2, "sets the end when it starts", ('"ended": None', '"ended": clock.now()'))
wrong(2, "only ValueError", ("except Exception as", "except ValueError as"))
right(2, "catches BaseException", ("except Exception as", "except BaseException as"))
right(2, "ends it in both places", (FINALLY, '    row["ended"] = clock.now()\n'), ("        raise\n", '        row["ended"] = clock.now()\n        raise\n'))
right(2, "inserts at the end of the list", ("rows.append(row)", "rows.insert(len(rows), row)"))

# ---- Exercise 3
wrong(3, "takes away the sum", ("begins = max(s[\"start\"], busy_until)", 'begins = s["start"]'))
wrong(3, "the whole time", ("left -= max(0, end(s) - begins)", "pass"))
wrong(3, "below zero counts", ("max(0, end(s) - begins)", "end(s) - begins"))
wrong(3, "forgets how far it was", ("busy_until = max(busy_until, end(s))", "busy_until = end(s)"))
wrong(3, "doesn't sort", ('sorted(inside, key=lambda s: s["start"])', "inside"))
wrong(3, "sorts by the end", ('key=lambda s: s["start"]', "key=end"))
wrong(3, "an open span takes no time", ('return now if span["end"] is None', 'return span["start"] if span["end"] is None'))
wrong(3, "crashes on an open span", ('return now if span["end"] is None else span["end"]', 'return span["end"]'))
wrong(3, "everything below it, not only what's directly inside", ('if s["inside"] == span["id"]]', 'if s["id"] != span["id"] and s["inside"]]'))
wrong(3, "only the first level", ("for span in spans:\n", 'for span in [s for s in spans if s["inside"] is None]:\n'))
wrong(3, "by name", ('own[span["id"]] = left', 'own[span["name"]] = left'))
wrong(3, "from the first child to the last", ("        for s in sorted(inside, key=lambda s: s[\"start\"]):\n            begins = max(s[\"start\"], busy_until)\n            left -= max(0, end(s) - begins)\n            busy_until = max(busy_until, end(s))\n", '        if inside:\n            left -= max(map(end, inside)) - min(s["start"] for s in inside)\n'))
wrong(3, "sorts the list that it was given (reversed)", ("    own = {}\n", '    spans.sort(key=lambda s: s["start"], reverse=True)\n    own = {}\n'))
right(3, "second by second", whole='''def own_time(spans, now):
    own = {}
    for span in spans:
        def seconds(s):
            return set(range(s["start"], now if s["end"] is None else s["end"]))
        mine = seconds(span)
        for s in spans:
            if s["inside"] == span["id"]:
                mine -= seconds(s)
        own[span["id"]] = len(mine)
    return own
''')
right(3, "counts what's covered", ("left, busy_until = end(span) - span[\"start\"], 0", "left, busy_until = end(span) - span[\"start\"], span[\"start\"]"))

# ---- Exercise 4
INSERT = answer(4)[answer(4).index("    run = db.execute("):answer(4).index("    answer = problem = None")]
UPDATE = answer(4)[answer(4).index("    db.execute(\n"):answer(4).index("    return answer\n")]
wrong(4, "an ID for each try", ("(job[\"id\"], clock.now(), job[\"papers\"]", "(__import__('uuid').uuid4().hex, clock.now(), job[\"papers\"]"))
wrong(4, "writes the row after the run", (INSERT, "    started = clock.now()\n"), (UPDATE, '    db.execute("INSERT INTO runs (trace, started, ended, cents, error) VALUES (?, ?, ?, ?, ?)", (job["id"], started, clock.now(), agent.spent, problem))\n'))
wrong(4, "no cost after an error", ("        problem = repr(error)\n", "        problem = repr(error)\n        agent.spent = 0\n"))
wrong(4, "returns before it's filled in", ("        problem = repr(error)\n", "        return None\n"))
wrong(4, "no error noted", ("problem = repr(error)", "problem = None"))
wrong(4, "an error's message can be empty, so 'ok'", ("answer = problem = None", "answer, problem = None, 'ok'"))
wrong(4, "lets the error out", ("        problem = repr(error)\n", "        problem = repr(error)\n        raise\n"))
wrong(4, "updates by trace, so old rows change", ("WHERE id = ?", "WHERE trace = (SELECT trace FROM runs WHERE id = ?)"))
wrong(4, "the end is the start", ("(clock.now(), agent.spent, problem, run)", "(0, agent.spent, problem, run)"))
wrong(4, "counts runs as jobs", ('"jobs": len(first)', '"jobs": db.execute("SELECT COUNT(*) FROM runs").fetchone()[0]'))
wrong(4, "the clerks work for nothing", ("    cents += clerk * CLERK\n", ""))
wrong(4, "the clerk's jobs aren't finished", ("/ done if done", '/ ways.count("accepted") if ways.count("accepted")'))
wrong(4, "divided by all jobs", ("/ done if done", "/ len(first) if first"))
wrong(4, "nothing finished is 0", ("if done else None", "if done else 0"))
wrong(4, "nothing finished crashes", (" if done else None", ""))
wrong(4, "no jobs crashes", ("percentile(waits, 95) if waits else None", "percentile(waits, 95)"))
wrong(4, "leaves out the open jobs", ("for job in first]", "for job in first if job in at]"))
wrong(4, "time from the last run", ("min(started, first.get(job, started))", "started"))
wrong(4, "the average", ("percentile(waits, 95) if", "sum(waits) / len(waits) if"))
wrong(4, "the median", ("percentile(waits, 95) if", "percentile(waits, 50) if"))
wrong(4, "only runs without an error cost money", ('"SELECT trace, started, cents FROM runs"', '"SELECT trace, started, CASE WHEN error IS NULL THEN cents END FROM runs"'))
wrong(4, "an open run has no cents", ("cents += spent or 0", "cents += spent"))
wrong(4, "open is always 0", ('"open": len(first) - done', '"open": 0'))
wrong(4, "the seconds of the runs", ("waits = [at.get(job, now) - first[job] for job in first]", 'waits = [r[0] for r in db.execute("SELECT ended - started FROM runs WHERE ended IS NOT NULL")]'))
right(4, "with finally", ("    except Exception as error:\n        problem = repr(error)\n", "    except Exception as error:\n        problem = repr(error)\n    finally:\n        pass\n"))
right(4, "keeps no papers", ("(trace, started, papers)\n           VALUES (?, ?, ?)", "(trace, started)\n           VALUES (?, ?)"), ("clock.now(), job[\"papers\"])", "clock.now(),)"))
right(4, "lastrowid", (" RETURNING id\"\"\"", '"""'), (").fetchone()[0]\n    answer", ").lastrowid\n    answer"))
right(4, "in SQL", (answer(4)[answer(4).index("    first, cents = {}, 0"):], '''    got = db.execute("""
        SELECT COUNT(*), TOTAL(how = 'accepted'), TOTAL(how = 'clerk'), TOTAL(how IS NULL)
        FROM (SELECT DISTINCT trace FROM runs) LEFT JOIN outcomes ON job = trace""").fetchone()
    jobs, accepted, clerk, still = map(int, got)
    waits = [r[0] for r in db.execute("SELECT COALESCE((SELECT at FROM outcomes WHERE job = trace), ?) - MIN(started) FROM runs GROUP BY trace", (now,))]
    money = db.execute("SELECT TOTAL(cents) FROM runs").fetchone()[0] + clerk * CLERK
    done = accepted + clerk
    return {"jobs": jobs, "accepted": accepted, "clerk": clerk, "open": still,
            "p95": percentile(waits, 95) if waits else None, "cents": money / done if done else None}
'''))

# ---- Exercise 5
wrong(5, "by job number alone", ('last[who, outcome["job"]] = how', 'last[outcome["job"]] = how'), ("last.get((who, job))", "last.get(job)"))
wrong(5, "the first outcome counts", ('last[who, outcome["job"]] = how', 'last.setdefault((who, outcome["job"]), how)'))
wrong(5, "accepted once is enough", ('        last[who, outcome["job"]] = how\n', '        if how != "wrong":\n            last[who, outcome["job"]] = how\n'))
wrong(5, "clerks aren't paid", ("+ clerk_cents", "+ 0"))
wrong(5, "a clerk's job hasn't worked", ('e in ("accepted", "clerk")', 'e == "accepted"'))
wrong(5, "no outcome counts as worked", ('e in ("accepted", "clerk")', 'e != "wrong"'))
wrong(5, "counts runs as jobs", ('"jobs": len(theirs)', '"jobs": sum(r["customer"] == who for r in runs)'))
wrong(5, "divided by the jobs", ("money[who] / worked, 1) if worked", "money[who] / len(theirs), 1) if worked"))
wrong(5, "None is 0", ("if worked else None", "if worked else 0"))
wrong(5, "None comes last", ("return (not nothing,", "return (nothing,"))
wrong(5, "cheapest first", ('-(row["cents"] or 0)', '(row["cents"] or 0)'))
wrong(5, "no order among equals", (', row["customer"])', ")"))
wrong(5, "None by truthiness", ('nothing = row["cents"] is None', 'nothing = not row["cents"]'))
wrong(5, "not rounded", ("round(money[who] / worked, 1)", "money[who] / worked"))
wrong(5, "a whole number of cents", ("round(money[who] / worked, 1)", "round(money[who] / worked)"))
wrong(5, "only the runs of jobs that worked", ("        money[who] = money.get(who, 0) + run[\"cents\"]\n", "        money[who] = money.get(who, 0) + (run[\"cents\"] if any(o[\"job\"] == run[\"job\"] and o[\"customer\"] == who for o in outcomes) else 0)\n"))
wrong(5, "a clerk is paid once for each job", ('        if how == "clerk":\n', '        if how == "clerk" and outcomes.index(outcome) == next(i for i, o in enumerate(outcomes) if o is outcome):\n'), ("    for outcome in outcomes:\n", "    seen = set()\n    for outcome in outcomes:\n        pair = (outcome[\"customer\"], outcome[\"job\"], outcome[\"how\"])\n        if pair in seen and outcome[\"how\"] == \"clerk\":\n            last[pair[:2]] = \"clerk\"\n            continue\n        seen.add(pair)\n"))
wrong(5, "a clerk is only paid if it's the last word", ('        if how == "clerk":\n            money[who] = money.get(who, 0) + clerk_cents\n', ""), ("    report = []\n", '    for (who, _), how in last.items():\n        if how == "clerk":\n            money[who] += clerk_cents\n    report = []\n'))
right(5, "one customer at a time", whole='''def by_customer(runs, outcomes, clerk_cents):
    rows = []
    for who in {r["customer"] for r in runs}:
        mine = [r for r in runs if r["customer"] == who]
        ends = [o for o in outcomes if o["customer"] == who]
        last = {o["job"]: o["how"] for o in ends}
        jobs = {r["job"] for r in mine}
        worked = len([j for j in jobs if last.get(j, "wrong") != "wrong"])
        money = sum(r["cents"] for r in mine) + clerk_cents * sum(o["how"] == "clerk" for o in ends)
        rows.append(dict(customer=who, jobs=len(jobs), worked=worked, cents=round(money / worked, 1) if worked else None))
    rows.sort(key=lambda r: r["customer"])
    rows.sort(key=lambda r: float("inf") if r["cents"] is None else r["cents"], reverse=True)
    return rows
''')
right(5, "infinity for nothing", ("        nothing = row[\"cents\"] is None\n        dearest = -(row[\"cents\"] or 0)\n        return (not nothing, dearest, row[\"customer\"])", "        c = row[\"cents\"]\n        return (float(\"-inf\") if c is None else -c, row[\"customer\"])"))
right(5, "a dict of dicts", ("jobs.setdefault(who, set()).add(run[\"job\"])", "jobs[who] = jobs.get(who, set()) | {run[\"job\"]}"))
