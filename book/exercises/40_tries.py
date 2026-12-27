"""Answers to chapter 40's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 40 tries them all."""

# ---- Exercise 1
for n in (1, 5, 7, 22, 25, 50, 200):
    wrong(1, f"{n} each", ("LETTERS_EACH = 20", f"LETTERS_EACH = {n}"))
for n in (8, 10, 21):
    right(1, f"{n} each", ("LETTERS_EACH = 20", f"LETTERS_EACH = {n}"))

# ---- Exercise 2
wrong(2, "no goal", ("        f\"Goal: {job['goal']}\",\n", ""))
wrong(2, "no file", ("        f\"Read: {job['files'][borrower]}, and no other file\",\n", ""))
wrong(2, "no rules", ('        *(f"Rule: {rule}" for rule in job["rules"]),\n', ""))
wrong(2, "the first rule only", ('for rule in job["rules"])', 'for rule in job["rules"][:1])'))
wrong(2, "the first two rules", ('for rule in job["rules"])', 'for rule in job["rules"][:2])'))
wrong(2, "rules in lower case", ('f"Rule: {rule}"', 'f"Rule: {rule.lower()}"'))
wrong(2, "rules cut short", ('f"Rule: {rule}"', 'f"Rule: {rule[:20]}"'))
wrong(2, "no shape", ("        f\"Give back: {job['shape']}\",\n", ""))
wrong(2, "no budget", ('        f"You may spend {cents} cents.",\n', ""))
wrong(2, "always 40 cents", ("{cents} cents", "40 cents"))
wrong(2, "all the files", ("{job['files'][borrower]}", "{job['files']}"))
wrong(2, "the first file", ("{job['files'][borrower]}", "{list(job['files'].values())[0]}"))
wrong(2, "with the notes", ('        f"You may spend', '        *job["notes"],\n        f"You may spend'))
wrong(2, "the whole job", whole='def write_brief(job, borrower, cents):\n    return f"{job} {borrower} {cents}"\n')
wrong(2, "the job as JSON", whole='import json\n\n\ndef write_brief(job, borrower, cents):\n    return json.dumps({**job, "borrower": borrower, "cents": cents})\n')
wrong(2, "a list and not a text", ('return "\\n".join([', "return list(["))
right(2, "in one long line", ('"\\n".join', '" | ".join'))
right(2, "in another order, without the borrower's name", whole='''def write_brief(job, borrower, cents):
    text = f"Budget: {cents} cents. Answer with {job['shape']}.\\n"
    for n, rule in enumerate(job["rules"], 1):
        text += f"{n}. {rule}\\n"
    return text + job["files"][borrower] + ": " + job["goal"]
''')
right(2, "as JSON, with only what's needed", whole='''import json


def write_brief(job, borrower, cents):
    return json.dumps({"goal": job["goal"], "read": job["files"][borrower], "rules": job["rules"], "shape": job["shape"], "cents": cents}, ensure_ascii=False)
''')

# ---- Exercise 3
wrong(3, "goes through the reports", ("for borrower, loan in loans.items():\n        report = reports.get(borrower)", "for borrower, report in reports.items():\n        loan = loans[borrower]"))
wrong(3, "doesn't look at stop", ('if not report or report["stop"] != "finished":', "if not report:"))
wrong(3, "an empty report is unread", ("if not report or", 'if not report or not report["found"] or'))
wrong(3, "unread, and counted all the same", ("            unread.append(borrower)\n            continue", '            unread.append(borrower)\n            report = report or {"found": {}}'))
wrong(3, "names as they are", ("n.strip().lower()", "n"))
wrong(3, "no strip", ("n.strip().lower()", "n.lower()"))
wrong(3, "no lower", ("n.strip().lower()", "n.strip()"))
wrong(3, "a customer that's there twice counts twice", ('= {n.strip().lower() for n in report["found"]}', '= [n.strip().lower() for n in report["found"]]'))
wrong(3, "adds the shares", ("behind.get(name, 0) + loan", 'behind.get(name, 0) + list(report["found"].values())[0]'))
wrong(3, "share times loan", ("behind.get(name, 0) + loan", 'behind.get(name, 0) + loan * list(report["found"].values())[0] / 100'))
wrong(3, "a share of the loans that were read", ("sum(loans.values()) * limit", "sum(loans[b] for b in loans if b not in unread) * limit"))
wrong(3, "a share of what's behind customers", ("sum(loans.values()) * limit", "sum(behind.values()) * limit"))
wrong(3, "at least, and not more than", ("behind[name] > most", "behind[name] >= most"))
wrong(3, "the smallest first", ("key=lambda name: -behind[name]", "key=lambda name: behind[name]"))
wrong(3, "sorted by name", ("too_much.sort(key=lambda name: -behind[name])", "too_much.sort()"))
wrong(3, "not sorted", ("    too_much.sort(key=lambda name: -behind[name])\n", ""))
wrong(3, "always 25", ("* limit / 100", "* 25 / 100"))
wrong(3, "unread is sorted by loan", ('return {"unread": unread', 'return {"unread": sorted(unread, key=loans.get)'))
right(3, "with a Counter", whole='''from collections import Counter


def exposure(loans, reports, limit):
    fine = {b: r for b, r in reports.items() if r["stop"] == "finished"}
    behind = Counter()
    for b, r in fine.items():
        behind.update({n: loans[b] for n in {c.strip().casefold() for c in r["found"]}})
    return {"unread": [b for b in loans if b not in fine], "behind": dict(behind),
            "too_much": [n for n, m in behind.most_common() if 100 * m > limit * sum(loans.values())]}
''')
right(3, "a dict in place of a set", ('= {n.strip().lower() for n in report["found"]}', '= {n.strip().lower(): 1 for n in report["found"]}'))
right(3, "sorted at the end", ('"too_much": too_much', '"too_much": sorted(too_much, key=behind.get, reverse=True)'))

# ---- Exercise 4: each fault of the pull request, put back
wrong(4, "one list for all the helpers", ('    facts, unread = {}, []\n', '    facts, unread = {}, []\n    messages = []\n'), ("model.ask([brief], most=each)", "model.ask(messages.append(brief) or messages, most=each)"))
wrong(4, "only above 20", ('"only_above": 0', '"only_above": 20'))
wrong(4, "only above 10", ('"only_above": 0', '"only_above": 10'))
wrong(4, "only above 1", ('"only_above": 0', '"only_above": 1'))
wrong(4, "no rules", ('            "rules": job["rules"],\n', ""))
wrong(4, "the first rule only", ('"rules": job["rules"]', '"rules": job["rules"][:1]'))
wrong(4, "each may spend it all", ("most=each", 'most=job["cents"]'))
wrong(4, "whoever's first takes what it wants", ('        try:\n', '        each = job["cents"] - model.spent\n        try:\n'))
wrong(4, "a fixed 10 cents", ('job["cents"] // len(files)', "10"))
wrong(4, "rounded up", ('job["cents"] // len(files)', '-(-job["cents"] // len(files))'))
wrong(4, "stop isn't looked at", ('if reply.stop == "finished":', "if True:"))
wrong(4, "looks at the text and not at stop", ('if reply.stop == "finished":', "if reply.text:"))
wrong(4, "cut off is unread, and counted too", ('            unread.append(name)\n    return', '            unread.append(name)\n            facts[name] = reply.customers\n    return'))
wrong(4, "only a connection error", ("except Exception:", "except ConnectionError:"))
wrong(4, "a crash is only printed", ("            unread.append(name)\n            continue", '            print("skipped", name)\n            continue'))
wrong(4, "a crash ends the job", ("            unread.append(name)\n            continue", "            unread.append(name)\n            break"))
wrong(4, "crashes come first", ("            unread.append(name)\n            continue", "            unread.insert(0, name)\n            continue"))
wrong(4, "names no unread", ('"unread": unread', '"unread": []'))
wrong(4, "still a text", ('    return {"behind": exposure(facts, job["loans"]),\n            "unread": unread}', '    return model.ask(["Write a summary.", facts], most=each).text'))
right(4, "a try with an else", ('''            reply = model.ask([brief], most=each)
        except Exception:
            unread.append(name)
            continue
        if reply.stop == "finished":
            facts[name] = reply.customers
        else:
            unread.append(name)
''', '''            reply = model.ask([brief], most=each)
            assert reply.stop == "finished"
        except Exception:
            unread.append(name)
        else:
            facts[name] = reply.customers
'''))
right(4, "unread worked out at the end", ('"unread": unread', '"unread": [name for name in files if name not in facts]'))
right(4, "with an instruction in front of the brief's rules", ('"rules": job["rules"]', '"rules": ["Read all of it.", *job["rules"]]'))

# ---- Exercise 5
BODY = answer(5)[answer(5).index("    if purse.left < cents"):answer(5).index("async def spawn_all")]
ALL = answer(5)[answer(5).index("    async with asyncio.TaskGroup"):]
wrong(5, "no refusal", ('    if purse.left < cents:\n        return {"status": "refused", "found": None}\n    purse.pay(cents)', "    purse.left -= cents"))
wrong(5, "refused at exactly enough", ("purse.left < cents", "purse.left <= cents"))
wrong(5, "shares the parent's purse", ("own = Purse(cents)", "own = purse"))
wrong(5, "nothing's taken from the parent", ("    purse.pay(cents)\n", ""))
wrong(5, "the change isn't given back", ("purse.left += own.left", "pass"))
wrong(5, "all of it is given back", ("purse.left += own.left", "purse.left += cents"))
wrong(5, "change only when it works", ("        found = await run(brief, own)\n", "        found = await run(brief, own)\n        purse.left += own.left\n"), ("    finally:\n        purse.left += own.left\n", ""))
wrong(5, "change when it works or fails, and not when cancelled", ("        found = await run(brief, own)\n", "        found = await run(brief, own)\n        purse.left += own.left\n"), ('    except Exception:  # being cancelled isn\'t one of these\n', "    except Exception:\n        purse.left += own.left\n"), ("    finally:\n        purse.left += own.left\n", ""))
wrong(5, "cancelled counts as failed", ("except Exception:", "except BaseException:"))
wrong(5, "a bare except", ("except Exception:", "except:"))
wrong(5, "a crash goes through", ('    except Exception:  # being cancelled isn\'t one of these\n        return {"status": "failed", "found": None}\n', ""))
wrong(5, "nothing found is a failure", ('return {"status": "done", "found": found}', 'return {"status": "done" if found else "failed", "found": found}'))
wrong(5, "one after another", (ALL, "    return [await spawn(brief, purse, cents, run) for brief in briefs]\n"))
wrong(5, "in the order that they finish", (ALL, """    tasks = [asyncio.create_task(spawn(b, purse, cents, run)) for b in briefs]
    try:
        return [await done for done in asyncio.as_completed(tasks)]
    finally:
        for task in tasks:
            task.cancel()
"""))
wrong(5, "loose tasks", (ALL, """    tasks = [asyncio.create_task(spawn(b, purse, cents, run)) for b in briefs]
    await asyncio.wait(tasks)
    return [task.result() for task in tasks]
"""))
wrong(5, "loose tasks, awaited in a row", (ALL, """    tasks = [asyncio.create_task(spawn(b, purse, cents, run)) for b in briefs]
    return [await task for task in tasks]
"""))
wrong(5, "a gather that's shielded", (ALL, "    return await asyncio.shield(asyncio.gather(*(spawn(b, purse, cents, run) for b in briefs)))\n"))
right(5, "gather", (ALL, "    return list(await asyncio.gather(*(spawn(b, purse, cents, run) for b in briefs)))\n"))
right(5, "a try around everything", (BODY, """    try:
        purse.pay(cents)
    except RuntimeError:
        return {"status": "refused", "found": None}
    own, report = Purse(cents), {"status": "failed", "found": None}
    try:
        report = {"status": "done", "found": await run(brief, own)}
    except asyncio.CancelledError:
        raise
    except Exception:
        pass
    finally:
        purse.left += own.left
    return report


"""))
right(5, "cancels its tasks by hand", (ALL, """    tasks = [asyncio.create_task(spawn(b, purse, cents, run)) for b in briefs]
    try:
        await asyncio.wait(tasks)
    finally:
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
    return [task.result() for task in tasks]
"""))
