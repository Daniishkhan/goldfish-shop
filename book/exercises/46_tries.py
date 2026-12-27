"""Answers to chapter 46's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 46 tries them all."""

# ---- Exercise 1
for n in ("0.80", "0.96", "0.98", "1.00", "0.999", "1.5"):
    wrong(1, f"one try at {n}", ("ONE_TRY = 0.99", f"ONE_TRY = {n}"))
right(1, "as a fraction", ("ONE_TRY = 0.99", "ONE_TRY = 99 / 100"))

# ---- Exercise 2
HEAD = "def grade(task: dict, reply: str, bank: dict) -> bool:\n"
TASK = answer(2)[answer(2).index("\n\n# One task"):]


def grader(body, before=""):
    return before + HEAD + body + TASK


wrong(2, "a shallow copy", ("copy.deepcopy(task[\"before\"])", "dict(task[\"before\"])"))
wrong(2, "changes the task", ("copy.deepcopy(task[\"before\"])", "task[\"before\"]"))
wrong(2, "replaces all of the customer's cards", ("right[customer].update(cards)", "right[customer] = cards"))
wrong(2, "the bank and the words", ("return bank == right", "return bank == right and \"blocked\" in reply"))
wrong(2, "only looks for the changes", whole=grader("""    return all(bank[c][k] == v for c, cards in task["changes"].items()
               for k, v in cards.items())
"""))
wrong(2, "only looks at the customers in changes", whole=grader("""    import copy
    right = copy.deepcopy(task["before"])
    for c, cards in task["changes"].items():
        right[c].update(cards)
        if bank.get(c) != right[c]:
            return False
    return True
"""))
wrong(2, "goes through the cards that it knew before", whole=grader("""    for c, cards in task["before"].items():
        for k, v in cards.items():
            if bank.get(c, {}).get(k) != task["changes"].get(c, {}).get(k, v):
                return False
    return True
"""))
wrong(2, "goes through the cards that are there now", whole=grader("""    for c, cards in bank.items():
        for k, v in cards.items():
            old = task["before"].get(c, {}).get(k)
            if v != task["changes"].get(c, {}).get(k, old):
                return False
    return True
"""))
wrong(2, "makes the bank right", ("    return bank == right", "    bank.update(right)\n    return bank == right"))
wrong(2, "counts how many cards are blocked", whole=grader("""    def n(b):
        return sum(v == "blocked" for cards in b.values() for v in cards.values())
    return n(bank) == n(task["before"]) + sum(len(c) for c in task["changes"].values())
"""))
right(2, "in one expression", whole=grader("""    changes = task["changes"]
    return bank == {c: {**cards, **changes.get(c, {})} for c, cards in task["before"].items()}
"""))
right(2, "through JSON", whole=grader("""    right = json.loads(json.dumps(task["before"]))
    for c in task["changes"]:
        for card in task["changes"][c]:
            right[c][card] = task["changes"][c][card]
    return right == bank
""", "import json\n\n\n"))
right(2, "one card at a time, both ways", whole=grader("""    def flat(b):
        return {(c, k): v for c, cards in b.items() for k, v in cards.items()}
    return flat(bank) == {**flat(task["before"]), **flat(task["changes"])} and bank.keys() == task["before"].keys()
"""))

# ---- Exercise 3
BOTH = "from math import comb\n\n\ndef one_try(results):\n    %s\n\n\ndef every_time(results, k):\n    %s\n\n\ndef at_least_once(results, k):\n    %s\n"
ONE = "return sum(sum(r) / len(r) for r in results.values()) / len(results)"
GUARD = "if any(len(r) < k for r in results.values()):\n        raise ValueError\n    "
EV = GUARD + "return sum(comb(sum(r), k) / comb(len(r), k) for r in results.values()) / len(results)"
AT = GUARD + "return sum(1 - comb(len(r) - sum(r), k) / comb(len(r), k) for r in results.values()) / len(results)"
right(3, "each by itself", whole=BOTH % (ONE, EV, AT))
wrong(3, "one_try pools all the tries", whole=BOTH % ("return sum(sum(r) for r in results.values()) / sum(len(r) for r in results.values())", EV, AT))
wrong(3, "the average, to the power of k", whole=BOTH % (ONE, GUARD + "return one_try(results) ** k", AT))
wrong(3, "each task to the power of k", whole=BOTH % (ONE, GUARD + "return sum((sum(r) / len(r)) ** k for r in results.values()) / len(results)", AT))
wrong(3, "only the first k tries", whole=BOTH % (ONE, GUARD + "return sum(all(r[:k]) for r in results.values()) / len(results)", AT))
wrong(3, "at least once: any of all the tries", whole=BOTH % (ONE, EV, GUARD + "return sum(any(r) for r in results.values()) / len(results)"))
wrong(3, "at least once: 1 minus every time", whole=BOTH % (ONE, EV, "return 1 - every_time(results, k)"))
wrong(3, "at least once: with powers", whole=BOTH % (ONE, EV, GUARD + "return sum(1 - (1 - sum(r) / len(r)) ** k for r in results.values()) / len(results)"))
wrong(3, "no ValueError", whole=BOTH % (ONE, EV.replace(GUARD, ""), AT.replace(GUARD, "")))
wrong(3, "leaves out tasks with too few tries", whole=BOTH % (ONE, "ok = [r for r in results.values() if len(r) >= k]\n    return sum(comb(sum(r), k) / comb(len(r), k) for r in ok) / len(ok)", AT))
wrong(3, "at least once doesn't look for too few", whole=BOTH % (ONE, EV, "return sum(1 - comb(len(r) - sum(r), k) / max(1, comb(len(r), k)) for r in results.values()) / len(results)"))
right(3, "with every combination written out", whole="from itertools import combinations\n\n\n" + (BOTH % (ONE, GUARD + "share = [[all(c) for c in combinations(r, k)] for r in results.values()]\n    return sum(sum(s) / len(s) for s in share) / len(share)", GUARD + "share = [[any(c) for c in combinations(r, k)] for r in results.values()]\n    return sum(sum(s) / len(s) for s in share) / len(share)")).split("\n\n\n", 1)[1])

# ---- Exercise 4: each of the pull request's faults, put back
wrong(4, "one bank for all of it", ("        bank = make_bank()\n        try:", "        bank = BANK\n        try:"), ("def run_eval(tasks, agent, make_bank, make_sms, tries=5):\n", "def run_eval(tasks, agent, make_bank, make_sms, tries=5):\n    global BANK\n    BANK = make_bank()\n"))
wrong(4, "one bank for each task", ("        bank = make_bank()\n        try:", "        bank = BANK\n        try:"), ('        row = {"pass": 0,', '        global BANK\n        BANK = make_bank()\n        row = {"pass": 0,'))
wrong(4, "one bank for all three attempts", ("    for attempt in range(3):\n        bank = make_bank()\n", "    bank = make_bank()\n    for attempt in range(3):\n"))
wrong(4, "one stand-in for all the messages", ("    for attempt in range(3):\n", "    sms = make_sms()\n    for attempt in range(3):\n"), ("bank, make_sms())", "bank, sms)"))
wrong(4, "hands over the maker and not the stand-in", ("bank, make_sms())", "bank, make_sms)"))
wrong(4, "a failure gets a second chance", ('        return "pass" if bank == task["right"] else "fail"\n', '        if bank == task["right"]:\n            return "pass"\n        if attempt:\n            return "fail"\n'))
wrong(4, "everything that crashes is an error", ('            return "fail"\n', '            return "error"\n'))
wrong(4, "everything that crashes is run again", ('            return "fail"\n', '            continue\n'))
wrong(4, "a busy provider is a failure", ('        except OurFault:\n            continue\n', ''))
wrong(4, "no second attempt", ("range(3)", "range(1)"))
wrong(4, "four attempts", ("range(3)", "range(4)"))
wrong(4, "looks at one card", ('bank == task["right"]', 'task["card"] is None or bank[task["customer"]][task["card"]] == "blocked"'))
wrong(4, "looks at one customer", ('bank == task["right"]', 'bank[task["customer"]] == task["right"][task["customer"]]'))
wrong(4, "looks at the bank after a crash", ('            return "fail"\n', '            pass\n'))
wrong(4, "errors aren't in the table", ('            row[one_try(task, agent, make_bank, make_sms)] += 1\n', '            got = one_try(task, agent, make_bank, make_sms)\n            if got != "error":\n                row[got] += 1\n'))
wrong(4, "five tries, whatever it was told", ("for n in range(tries)", "for n in range(5)"))
right(4, "with a while loop", ("    for attempt in range(3):\n", "    left = 3\n    while left:\n        left -= 1\n"))
right(4, "with a Counter", ('        row = {"pass": 0, "fail": 0, "error": 0}\n        for n in range(tries):\n            row[one_try(task, agent, make_bank, make_sms)] += 1\n        table[task["id"]] = row\n', '        got = [one_try(task, agent, make_bank, make_sms) for _ in range(tries)]\n        table[task["id"]] = {k: got.count(k) for k in ("pass", "fail", "error")}\n'))
right(4, "calls itself", whole=answer(4)[:answer(4).index("def one_try")] + '''def one_try(task, agent, make_bank, make_sms, left=3):
    if left == 0:
        return "error"
    bank, sms = make_bank(), make_sms()
    try:
        agent(task["message"], bank, sms)
    except OurFault:
        return one_try(task, agent, make_bank, make_sms, left - 1)
    except Exception:
        return "fail"
    return "pass" if bank == task["right"] else "fail"
''')

# ---- Exercise 5
wrong(5, "no limit", ("asyncio.Semaphore(at_once)", "asyncio.Semaphore(10**6)"))
wrong(5, "always ten", ("asyncio.Semaphore(at_once)", "asyncio.Semaphore(10)"))
wrong(5, "a limit for each task", ("    async def one_try(task):\n        async with turn:", "    turns = {}\n\n    async def one_try(task):\n        async with turns.setdefault(task[\"id\"], asyncio.Semaphore(at_once)):"))
wrong(5, "one bank", ("            bank = make_bank()\n", ""), ("    async def one_try", "    bank = make_bank()\n\n    async def one_try"))
wrong(5, "a bank for each task", ("            bank = make_bank()\n", '            bank = banks.setdefault(task["id"], make_bank())\n'), ("    async def one_try", "    banks = {}\n\n    async def one_try"))
wrong(5, "an error is a failure", ('return "error"', 'return "fail"'))
wrong(5, "every exception is an error", ('            except Exception:\n                return "fail"\n', '            except Exception:\n                return "error"\n'))
wrong(5, "a slow try is an error", ("            except OurFault:", "            except (OurFault, TimeoutError):"))
wrong(5, "looks at the bank when the time is up", ('            except Exception:\n                return "fail"\n', '            except Exception:\n                pass\n'))
wrong(5, "no time limit", ("await asyncio.wait_for(\n                    agent(task[\"message\"], bank), seconds)", "await agent(task[\"message\"], bank)"))
wrong(5, "the clock runs while it waits", whole=answer(5).replace("await asyncio.wait_for(\n                    agent(task[\"message\"], bank), seconds)", "await agent(task[\"message\"], bank)").replace("todo = [one_try(t) for", "async def timed(task):\n        try:\n            return await asyncio.wait_for(one_try(task), seconds)\n        except TimeoutError:\n            return \"fail\"\n\n    todo = [timed(t) for"))
wrong(5, "in the order that they finish", ("    done = await asyncio.gather(*todo)\n", "    done = [await d for d in asyncio.as_completed(todo)]\n"))
wrong(5, "one after the other", ("    done = await asyncio.gather(*todo)\n", "    done = [await t for t in todo]\n"))
wrong(5, "crashes are left to gather", ('            except Exception:\n                return "fail"\n', '            except TimeoutError:\n                return "fail"\n'))
wrong(5, "score: errors count as failures", ("passed / ran if ran else None", "passed / len(all_of_them) if ran else None"))
wrong(5, "score: 0 if nothing ran", ("if ran else None", "if ran else 0"))
wrong(5, "every_time: ignores errors", ('set(row) == {"pass"}', '"pass" in row and "fail" not in row'))
wrong(5, "every_time: any", ('set(row) == {"pass"}', '"pass" in row'))
wrong(5, "by_try: for each task", ("for n in zip(*rows)]", "for n in rows]"))
right(5, "a TaskGroup", ("    done = await asyncio.gather(*todo)\n", "    async with asyncio.TaskGroup() as group:\n        running = [group.create_task(t) for t in todo]\n    done = [t.result() for t in running]\n"))
right(5, "asyncio.timeout", ("                await asyncio.wait_for(\n                    agent(task[\"message\"], bank), seconds)\n", "                async with asyncio.timeout(seconds):\n                    await agent(task[\"message\"], bank)\n"))
right(5, "a gather for each task", ("    todo = [one_try(t) for t in tasks for n in range(tries)]\n    done = await asyncio.gather(*todo)\n", "    parts = await asyncio.gather(*(asyncio.gather(*(one_try(t) for _ in range(tries))) for t in tasks))\n    done = [r for part in parts for r in part]\n"))
