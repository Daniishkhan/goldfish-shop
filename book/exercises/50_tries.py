"""Answers to chapter 50's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 50 tries them all."""

# ---- Exercise 1
for many in (0, 10, 30, 50, 90, 98, 109, 150, 300):
    wrong(1, f"reads {many}", ("READ = 100", f"READ = {many}"))
for many in (99, 105, 108):
    right(1, f"reads {many}", ("READ = 100", f"READ = {many}"))


# ---- Exercise 2
def four(a, b, c, d):
    return [(f'    "{name}": {old},', f'    "{name}": {new},') for name, old, new in zip("ABCD", (0, 2, 3, 1), (a, b, c, d))]


for what, steps in {
    "the last step": (4, 3, 4, 4), "the first thing that looks odd": (0, 2, 1, 1), "blames the date sum in A": (3, 2, 3, 1), "blames the search in B": (0, 1, 3, 1),
    "blames the second search in C": (0, 2, 2, 1), "blames the step limit in D": (0, 2, 3, 4), "blames the repeat in D": (0, 2, 3, 3), "None for the grader": (None, 2, 3, 1),
    "the answer in B": (0, 3, 3, 1), "all the grader": (0, 0, 0, 0),
}.items():
    wrong(2, what, *[(old, new) for old, new in four(*steps) if old != new])

# ---- Exercise 3
TABLE = 'def table(notes):\n'
wrong(3, "counts every mistake", whole=TABLE + '''    counts = {}
    for note in notes:
        steps = counts.setdefault(note["type"], {})
        steps[note["step"]] = steps.get(note["step"], 0) + 1
    return counts
''')
wrong(3, "doesn't look at put_right", ('        if note["put_right"]:\n            continue\n', ""))
wrong(3, "the first note that it sees", (' or step < first[run]["step"]', ""))
wrong(3, "the last mistake", ('step < first', 'step > first'))
wrong(3, "the last note that it sees", ('        if run not in first or step < first[run]["step"]:\n            first[run] = note', "        first[run] = note"))
wrong(3, "skips the whole run if the first was put right", whole=TABLE + '''    first, counts = {}, {}
    for note in sorted(notes, key=lambda n: n["step"]):
        first.setdefault(note["run"], note)
    for note in first.values():
        if not note["put_right"]:
            steps = counts.setdefault(note["type"], {})
            steps[note["step"]] = steps.get(note["step"], 0) + 1
    return counts
''')
wrong(3, "keeps the ones that were put right", ('if note["put_right"]', 'if not note["put_right"]'))
wrong(3, "sorts the steps as text", whole=TABLE + '''    first, counts = {}, {}
    for note in sorted(notes, key=lambda n: str(n["step"])):
        if not note["put_right"]:
            first.setdefault(note["run"], note)
    for note in first.values():
        steps = counts.setdefault(note["type"], {})
        steps[note["step"]] = steps.get(note["step"], 0) + 1
    return counts
''')
wrong(3, "one for each type, whatever the step", ('steps.get(note["step"], 0) + 1', "1"))
wrong(3, "by step, and then by type", ('counts.setdefault(note["type"], {})', 'counts.setdefault(note["step"], {})'))
right(3, "sorts them first", whole='from collections import Counter\n\n\n' + TABLE + '''    first, counts = {}, {}
    for note in sorted(notes, key=lambda n: n["step"]):
        if not note["put_right"]:
            first.setdefault(note["run"], note)
    for note in first.values():
        counts.setdefault(note["type"], Counter())[note["step"]] += 1
    return counts
''')
right(3, "groups by run, and takes the lowest", whole='from collections import Counter, defaultdict\n\n\n' + TABLE + '''    runs, counts = defaultdict(list), defaultdict(Counter)
    for note in notes:
        if not note["put_right"]:
            runs[note["run"]].append((note["step"], note["type"]))
    for step, type in map(min, runs.values()):
        counts[type][step] += 1
    return dict(counts)
''')
right(3, "with a set of the steps for each run", whole=TABLE + '''    left = [n for n in notes if n["put_right"] is False]
    counts = {}
    for run in {n["run"] for n in left}:
        first = min((n for n in left if n["run"] == run), key=lambda n: n["step"])
        counts.setdefault(first["type"], {}).setdefault(first["step"], 0)
        counts[first["type"]][first["step"]] += 1
    return counts
''')

# ---- Exercise 4: each fault put back, one at a time
SAMPLE = "rng.sample(failed, min(100, len(failed)))"
wrong(4, "the first hundred again", (SAMPLE, "failed[:100]"))
wrong(4, "the last hundred", (SAMPLE, "failed[-100:]"))
wrong(4, "with repeats", (SAMPLE, "rng.choices(failed, k=100)"))
wrong(4, "choices, but no more than there are", (SAMPLE, "rng.choices(failed, k=min(100, len(failed)))"))
wrong(4, "crashes when there are fewer than 100", (SAMPLE, "rng.sample(failed, 100)"))
wrong(4, "reads all of them", (SAMPLE, "failed"))
wrong(4, "a different draw each time", ("random.Random(week)", "random.Random()"))
wrong(4, "the same draw every week", ("random.Random(week)", "random.Random(50)"))
wrong(4, "from all the runs", ("rng.sample(failed, min(100, len(failed)))", "rng.sample(runs, min(100, len(runs)))"))
wrong(4, "only the last two steps", ("steps=steps,", "steps=steps[-2:],"))
wrong(4, "only the last two, for the check too", ('steps = run["steps"]', 'steps = run["steps"][-2:]'))
wrong(4, "only the first three steps", ("steps=steps,", "steps=steps[:3],"))
wrong(4, "no other kind", ('kinds=[*KINDS, "something else"])', "kinds=KINDS)"))
wrong(4, "'something else' is counted", ("if kind in KINDS and real", 'if kind in [*KINDS, "something else"] and real'))
wrong(4, "any kind is counted", ("if kind in KINDS and real", "if real"))
wrong(4, "the quote isn't looked at", ("if kind in KINDS and real", "if kind in KINDS"))
wrong(4, "an empty quote is fine", ("and quote and quote in", "and quote in"))
wrong(4, "the quote may be in any step", ("quote in steps[step - 1]", 'quote in " ".join(steps)'))
wrong(4, "step 0 is the last one", ("1 <= step <= len(steps)", "step <= len(steps)"))
wrong(4, "steps from 0", ("1 <= step <= len(steps)", "0 <= step < len(steps)"), ("steps[step - 1]", "steps[step]"))
wrong(4, "it may be past the end", ("1 <= step <= len(steps)", "1 <= step"))
wrong(4, "the usual one, for what it can't place", ('for_people.append(run["id"])', 'counts["search missed it"] += 1'))
wrong(4, "still a promise", ('"at_most"', '"gain"'))
wrong(4, "both, to be safe", ('        "at_most"', '        "gain": {},\n        "at_most"'))
wrong(4, "the whole run goes to people", ('for_people.append(run["id"])', "for_people.append(run)"))
wrong(4, "counts from all the failures", ("/ len(to_read)", "/ len(failed)"))
right(4, "shuffles, and takes the first hundred", (f"to_read = {SAMPLE}", "rng.shuffle(failed)\n    to_read = failed[:100]"))
right(4, "a slice for the step", ("quote in steps[step - 1]", "any(quote in s for s in steps[step - 1:step])"))
right(4, "says no early", ("        if kind in KINDS and real:\n            counts[kind] += 1\n        else:\n            for_people.append(run[\"id\"])", "        if not real or kind not in KINDS:\n            for_people.append(run[\"id\"])\n            continue\n        counts.update([kind])"))

# ---- Exercise 5
RESCUED = "def rescued(runs, fixed):\n    return sum(set(stops) <= set(fixed) for stops in runs)\n\n\n"
wrong(5, "one of them is enough", ("stops <= fixed", "bool(stops & fixed)"))
wrong(5, "only runs with exactly those", ("stops <= fixed", "stops == fixed"))
wrong(5, "the wrong way round", ("stops <= fixed", "stops >= fixed"))
wrong(5, "ignores the budget", ("cost <= budget and ", ""))
wrong(5, "a day under the budget", ("cost <= budget", "cost < budget"))
wrong(5, "doesn't mind the days", ("-cost)", "0)"))
wrong(5, "prefers more days", ("-cost)", "cost)"))
wrong(5, "never fixes everything", ("range(len(days) + 1)", "range(len(days))"))
wrong(5, "pairs at most", ("range(len(days) + 1)", "range(3)"))
wrong(5, "the best single fix, again and again", whole=RESCUED + '''def plan(runs, days, budget):
    chosen = set()
    while True:
        can = [k for k in days if k not in chosen and days[k] <= budget]
        can = [k for k in can if rescued(runs, chosen | {k}) > rescued(runs, chosen)]
        if not can:
            return chosen
        best = max(can, key=lambda k: (rescued(runs, chosen | {k}), -days[k]))
        chosen.add(best)
        budget -= days[best]
''')
wrong(5, "the biggest type first", whole=RESCUED + '''def plan(runs, days, budget):
    chosen = set()
    for kind in sorted(days, key=lambda k: -sum(k in stops for stops in runs)):
        if days[kind] <= budget:
            chosen.add(kind)
            budget -= days[kind]
    return chosen
''')
wrong(5, "the most runs for each day first", whole=RESCUED + '''def plan(runs, days, budget):
    chosen = set()
    for kind in sorted(days, key=lambda k: -sum(k in stops for stops in runs) / days[k]):
        if days[kind] <= budget:
            chosen.add(kind)
            budget -= days[kind]
    return chosen
''')
right(5, "counts in binary", whole=RESCUED + '''def plan(runs, days, budget):
    kinds, plans = list(days), []
    for n in range(2 ** len(kinds)):
        some = {k for i, k in enumerate(kinds) if n >> i & 1}
        cost = sum(days[k] for k in some)
        if cost <= budget:
            plans.append((-rescued(runs, some), cost, sorted(some)))
    return set(min(plans)[2])
''')
right(5, "tries it with and without each type", whole=RESCUED + '''def plan(runs, days, budget):
    def best(kinds, left, chosen):
        if not kinds:
            return rescued(runs, chosen), left, chosen
        first, *rest = kinds
        without = best(rest, left, chosen)
        if days[first] > left:
            return without
        return max(without, best(rest, left - days[first], chosen | {first}), key=lambda p: p[:2])
    return best(list(days), budget, set())[2]
''')
right(5, "max, with a key", ("    best, best_score = set(), (0, 0)\n", "    every = [set(c) for n in range(len(days) + 1) for c in combinations(days, n)]\n    cost = lambda some: sum(days[k] for k in some)\n    return max((s for s in every if cost(s) <= budget), key=lambda s: (rescued(runs, s), -cost(s)))\n    best, best_score = set(), (0, 0)\n"))
