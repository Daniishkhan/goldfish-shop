"""Answers to chapter 56's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 56 tries them all."""

# ---- Exercise 1
for n in (0, 10, 17, 19, 20, 25, 30, 35, 36, 80):
    wrong(1, f"{n} per cent", ("CAREFUL = 18 ", f"CAREFUL = {n} "))
wrong(1, "18 and a half", ("CAREFUL = 18 ", "CAREFUL = 18.5 "))
wrong(1, "a share", ("CAREFUL = 18 ", "CAREFUL = 0.18 "))
wrong(1, "less than none", ("CAREFUL = 18 ", "CAREFUL = -1 "))
right(1, "worked out", ("CAREFUL = 18 ", "CAREFUL = int((8 / (50 * 7 / 60) - 1) / 2 * 100) "))

# ---- Exercise 2
wrong(2, "forgets the steps", ("a_second * steps * seconds", "a_second * seconds"))
wrong(2, "forgets the seconds", ("a_second * steps * seconds", "a_second * steps"))
wrong(2, "always a whole day", ("(hours * 3600)", "86_400"))
wrong(2, "per minute", ("hours * 3600", "hours * 60"))
wrong(2, "rounded", ("a_second * steps * seconds", "round(a_second * steps * seconds)"))
wrong(2, "whole jobs a second", ("jobs / (hours", "jobs // (hours"))
wrong(2, "divides by what arrives", ("left_over / can_do", "left_over / arrive"))
wrong(2, "how many wait, not how long", ("left_over / can_do", "left_over"))
wrong(2, "one minute's worth", (" * 60\n", "\n"))
wrong(2, "below zero", ("max(0, arrive - can_do)", "(arrive - can_do)"))
wrong(2, "without the hour's work", ("left_over / can_do", "arrive * 60 / can_do"))
wrong(2, "always twice as many", ("left_over / can_do", "60 * (arrive > can_do)"))
right(2, "as a ratio", ("    left_over = max(0, arrive - can_do) * 60\n    return left_over / can_do", "    return 60 * max(0, arrive / can_do - 1)"))
right(2, "minute by minute", ("    left_over = max(0, arrive - can_do) * 60\n    return left_over / can_do", "    waiting = 0\n    for _ in range(60):\n        waiting = max(0, waiting + arrive - can_do)\n    return waiting / can_do"))
right(2, "one job's time first", ("    a_second = jobs / (hours * 3600)\n    return a_second * steps * seconds", "    one = steps * seconds\n    return jobs * one / 3600 / hours"))

# ---- Exercise 3
KEY = "(question, warehouse.loaded,\n           frozenset(warehouse.rights(person)))"
wrong(3, "the person", (KEY, "(question, person)"))
wrong(3, "the person and the day", (KEY, "(question, person, warehouse.loaded)"))
wrong(3, "no day", (KEY, "(question, frozenset(warehouse.rights(person)))"))
wrong(3, "no rights", (KEY, "(question, warehouse.loaded)"))
wrong(3, "no question", (KEY, "(warehouse.loaded, frozenset(warehouse.rights(person)))"))
wrong(3, "rights in the order they come", (KEY, "(question, warehouse.loaded, tuple(warehouse.rights(person)))"))
wrong(3, "how many rights", (KEY, "(question, warehouse.loaded, len(warehouse.rights(person)))"))
wrong(3, "a list in the key", (KEY, "(question, warehouse.loaded, warehouse.rights(person))"))
wrong(3, "everything, and the person too", (KEY, "(question, person, warehouse.loaded, frozenset(warehouse.rights(person)))"))
wrong(3, "no cache at all", whole="cache = {}\n\n\ndef ask(person, question, warehouse):\n    return warehouse.run(question, person)\n")
wrong(3, "keeps only the last answer", ("    if key not in cache:\n", "    if key not in cache:\n        cache.clear()\n"))
wrong(3, "a refusal by hand, and the old key", whole="cache = {}\n\n\ndef ask(person, question, warehouse):\n    if question not in warehouse.rights(person):\n        return \"you can't see that\"\n    if question not in cache:\n        cache[question] = warehouse.run(question, person)\n    return cache[question]\n")
right(3, "sorted rights", ("frozenset(warehouse.rights(person))", "tuple(sorted(warehouse.rights(person)))"))
right(3, "one string", (KEY, '"|".join([question, warehouse.loaded, *sorted(warehouse.rights(person))])'))
right(3, "a cache for each day", whole="cache = {}\n\n\ndef ask(person, question, warehouse):\n    today = cache.setdefault(warehouse.loaded, {})\n    key = question, frozenset(warehouse.rights(person))\n    if key not in today:\n        today[key] = warehouse.run(question, person)\n    return today[key]\n")

# ---- Exercise 4. First, each of its faults put back
wrong(4, "fault: day and night", ('day * limits["busiest"] / 60', "day / (24 * 60)"))
wrong(4, "fault: the checks are left out", ('        times = step["times"]\n', '        if step["check"]:\n            continue\n        times = step["times"]\n'))
wrong(4, "fault: each box once", ('times = step["times"]', "times = 1"))
wrong(4, "fault: once, for the tokens", ('tokens += times * step', 'tokens += step'))
wrong(4, "fault: once, for the queries", ('querying += times * step', 'querying += step'))
wrong(4, "fault: once, for the money", ('dollars += times * (', 'dollars += ('))
wrong(4, "fault: the warehouse is never compared", ("for name in report\n", 'for name in ("wait", "tokens", "year")\n'))
wrong(4, "fault: the wait is never compared", ("for name in report\n", 'for name in ("queries", "tokens", "year")\n'))
wrong(4, "fault: full to the brim", ('"queries": 0.8, "tokens": 0.8', '"queries": 1, "tokens": 1'))
wrong(4, "room for everything", ('{"wait": 1, "queries": 0.8, "tokens": 0.8, "year": 1}', '{"wait": 0.8, "queries": 0.8, "tokens": 0.8, "year": 0.8}'))
wrong(4, "only the tokens have room", ('"queries": 0.8', '"queries": 1'))
wrong(4, "the wait counted by times", ('wait += step["wait"]', 'wait += times * step["wait"]'))
wrong(4, "a whole day in the busiest hour", ('day * limits["busiest"] / 60', "day / 60"))
wrong(4, "always a quarter", ('limits["busiest"]', "0.25"))
wrong(4, "the year from the busiest hour", ("dollars * day * WORKDAYS", "dollars * a_minute * 60 * 8 * WORKDAYS"))
wrong(4, "at the limit is trouble", ("report[name] > limits", "report[name] >= limits"))
wrong(4, "yes or no", ("return trouble, report", "return not trouble, report"))
right(4, "one by one, as a share of the limit", ("    trouble = [name for name in report\n               if report[name] > limits[name] * room[name]]\n", '    trouble = []\n    if wait > limits["wait"]:\n        trouble.append("wait")\n    if queries / limits["queries"] > 0.8:\n        trouble.append("queries")\n    if tokens * a_minute / limits["tokens"] > 0.8:\n        trouble.append("tokens")\n    if year > limits["year"]:\n        trouble.append("year")\n'))
right(4, "sums in one go", ('    wait = tokens = dollars = querying = 0\n', '    wait = tokens = dollars = querying = 0\n    steps = list(steps)\n'))
right(4, "a tuple of names", ("return trouble, report", "return tuple(trouble), report"))

# ---- Exercise 5
A = answer(5)
wrong(5, "ignores the musts", ('    if any(f["must"] and f["name"] not in names for f in fixes):\n        return False\n', ""))
wrong(5, "ignores what a fix needs", ('return all(f["needs"] is None or f["needs"] in names\n               for f in chosen)', "return True"))
wrong(5, "looks for what it needs in the whole list", ('f["needs"] in names\n', 'f["needs"] in [g["name"] for g in fixes]\n'))
wrong(5, "never asks whether it fits", ("if not fits(design):", "if False:"))
wrong(5, "asks whether each fix fits by itself", ("if not fits(design):", 'if not all(fits(list(steps) + f["adds"]) for f in chosen):'))
wrong(5, "the most fixes", ('catches = sum(fix["catches"] for fix in chosen)', "catches = len(chosen)"))
wrong(5, "ignores the price", ("(catches, -cost(design))", "catches"))
wrong(5, "the dearer one", ("-cost(design)", "cost(design)"))
wrong(5, "the last one wins a tie", ("score = (catches, -cost(design))", "score = catches"), ("score > best_score", "score >= best_score"))
wrong(5, "nothing instead of None", ("best, best_score = None, None", "best, best_score = [], (-1, 0)"), ("if best is None or score", "if score"))
wrong(5, "None if no fix fits", ("    return best\n", "    return best or None\n"))
wrong(5, "changes the design it was given", ("design = list(steps)", "design = steps"))
greedy = '''def afford(steps, fixes, fits, cost):
    design, names = list(steps), []
    order = sorted(fixes, key=lambda f: (not f["must"], %s))
    for fix in order:
        if fix["needs"] and fix["needs"] not in names and not fix["must"]:
            continue
        if fits(design + fix["adds"]):
            design += fix["adds"]
            names.append(fix["name"])
        elif fix["must"]:
            return None
    if not fits(design):
        return None
    return [f["name"] for f in fixes if f["name"] in names]
'''
wrong(5, "greedy: the biggest catch first", whole=greedy % '-f["catches"]')
wrong(5, "greedy: the most for the money first", whole=greedy % '-f["catches"] / (cost(f["adds"]) + 1)')
wrong(5, "greedy: as they're listed", whole=greedy % "0")
right(5, "with combinations", whole='''from itertools import combinations


def afford(steps, fixes, fits, cost):
    options = []
    for n in range(len(fixes) + 1):
        for chosen in combinations(fixes, n):
            names = [f["name"] for f in chosen]
            if any(f["must"] and f not in chosen for f in fixes):
                continue
            if any(f["needs"] and f["needs"] not in names for f in chosen):
                continue
            design = steps + [s for f in chosen for s in f["adds"]]
            if fits(design):
                options.append((-sum(f["catches"] for f in chosen), cost(design), names))
    return min(options, key=lambda o: o[:2])[2] if options else None
''')
right(5, "with bits", ("product((False, True), repeat=len(fixes))", "[[n >> i & 1 for i in range(len(fixes))] for n in range(2 ** len(fixes))]"))
right(5, "recursive", whole='''def afford(steps, fixes, fits, cost):
    def go(i, chosen):
        if i == len(fixes):
            names = {f["name"] for f in chosen}
            if all(f["needs"] in names or not f["needs"] for f in chosen):
                design = sum((f["adds"] for f in chosen), list(steps))
                if fits(design):
                    yield -sum(f["catches"] for f in chosen), cost(design), [f["name"] for f in chosen]
            return
        yield from go(i + 1, chosen + [fixes[i]])
        if not fixes[i]["must"]:
            yield from go(i + 1, chosen)
    best = min(go(0, []), default=None)
    return best and best[2]
''')
