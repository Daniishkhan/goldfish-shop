"""Answers to chapter 55's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 55 tries them all."""

# ---- Exercise 1
for old, new, why in (
    ('questions did your eval have?": 5', 'questions did your eval have?": 4', "the eval in the design round"),
    ('throw away?": 3', 'throw away?": 5', "the agent's lines with the manager"),
    ('throw away?": 3', 'throw away?": 2', "the agent's lines in coding"),
    ('change your mind?": 6', 'change your mind?": 5', "changing your mind with the manager"),
    ('from where?": 1', 'from where?": 6', "the start date in values"),
    ('each other.": 2', 'each other.": 4', "the cells in design"),
    ('add transfers.": 2', 'add transfers.": 4', "the bank in design"),
    ('that project?": 5', 'that project?": 6', "the project in values"),
    ('AI company?": 1', 'AI company?": 6', "why us in values"),
    ('at once. Go.": 4', 'at once. Go.": 2', "the design in coding"),
):
    wrong(1, why, (old, new))
wrong(1, "all in one round", whole="ROUND = {q: 5 for q in 'abcdefghij'}")

# ---- Exercise 2
wrong(2, "silence is a no", whole=unsolved(2))
wrong(2, "asks about a no as well", ('not in ("yes", "no")', '!= "yes"'))
wrong(2, "a vague answer is a yes", ('elif answer not in ("yes", "no")', "elif answer is None"))
wrong(2, "a no to something nice stops you", (' and needs[need] == "must"', ""))
wrong(2, "in the order of the needs", ('sorted(needs, key=lambda n: needs[n] != "must")', "needs"))
wrong(2, "nice things first", ('needs[n] != "must"', 'needs[n] == "must"'))
wrong(2, "by the alphabet", ('key=lambda n: needs[n] != "must"', 'key=lambda n: (needs[n] != "must", n)'))
wrong(2, "a missing one is an error", ("said.get(need)", "said[need]"))
wrong(2, "a missing one is a yes", ("said.get(need)", 'said.get(need, "yes")'))
wrong(2, "only asks about the musts", ('elif answer not in ("yes", "no")', 'elif needs[need] == "must" and answer not in ("yes", "no")'))
wrong(2, "never stops", ("stop.append(need)", "ask.append(need)"))
wrong(2, "the lists swapped", ("return ask, stop", "return stop, ask"))
right(2, "two passes", whole='''def reply(needs, said):
    unclear = [n for n in needs if said.get(n) not in {"yes", "no"}]
    ask = [n for n in unclear if needs[n] == "must"] + [n for n in unclear if needs[n] == "nice"]
    return ask, [n for n, how in needs.items() if how == "must" and said.get(n) == "no"]
''')
right(2, "a loop over the two kinds", whole='''def reply(needs, said):
    ask, stop = [], []
    for kind in ("must", "nice"):
        for need, how in needs.items():
            if how != kind or said.get(need) == "yes":
                continue
            if said.get(need) != "no":
                ask.append(need)
            elif kind == "must":
                stop.append(need)
    return ask, stop
''')

# ---- Exercise 3
wrong(3, "exactly that many noes", ("sum(noes[: forgiven + 1])", "noes[forgiven]"))
wrong(3, "one too few", ("[: forgiven + 1]", "[:forgiven]"))
wrong(3, "always a veto", ("[: forgiven + 1]", "[:1]"))
wrong(3, "yes and no swapped", ("after[n] += chance * p", "after[n] += chance * (1 - p)"), ("after[n + 1] += chance * (1 - p)", "after[n + 1] += chance * p"))
WORK = answer(3).index("def work_on")
wrong(3, "the average", whole="def loop_chance(rounds, forgiven=0):\n    return sum(rounds) / len(rounds)\n\n\n" + answer(3)[WORK:])
wrong(3, "drops the worst round", whole="def loop_chance(rounds, forgiven=0):\n    out = 1\n    for p in sorted(rounds)[forgiven:]:\n        out *= p\n    return out\n\n\n" + answer(3)[WORK:])
wrong(3, "all rounds are alike", whole="from math import comb\n\n\ndef loop_chance(rounds, forgiven=0):\n    n = len(rounds)\n    p = sum(rounds) / n\n    return sum(comb(n, k) * (1 - p)**k * p**(n - k) for k in range(forgiven + 1))\n\n\n" + answer(3)[WORK:])
wrong(3, "always the lowest", whole=answer(3)[:WORK] + "def work_on(rounds, gains, forgiven=0):\n    return min(rounds, key=rounds.get)\n")
wrong(3, "the biggest gain", whole=answer(3)[:WORK] + "def work_on(rounds, gains, forgiven=0):\n    return max(gains, key=gains.get)\n")
wrong(3, "gain compared with what it was, whatever the rule", whole=answer(3)[:WORK] + "def work_on(rounds, gains, forgiven=0):\n    return max(rounds, key=lambda n: min(1, rounds[n] + gains[n]) / rounds[n])\n")
wrong(3, "over 100%", ("min(1, rounds[name] + gains[name])", "rounds[name] + gains[name]"))
wrong(3, "ignores what's forgiven", (".values(), forgiven)", ".values())"))
wrong(3, "changes your numbers", ("{**rounds, name: better}.values()", "(rounds.update({name: better}) or rounds).values()"))
wrong(3, "returns the chance", ("return max(rounds, key=after)", "return max(after(n) for n in rounds)"))
right(3, "every combination", whole='''from itertools import product
from math import prod


def loop_chance(rounds, forgiven=0):
    rounds = list(rounds)
    return sum(prod(p if yes else 1 - p for p, yes in zip(rounds, way))
               for way in product((True, False), repeat=len(rounds)) if way.count(False) <= forgiven)


def work_on(rounds, gains, forgiven=0):
    best, name = -1, None
    for each in rounds:
        trial = dict(rounds)
        trial[each] = min(1, trial[each] + gains[each])
        if loop_chance(trial.values(), forgiven) > best:
            best, name = loop_chance(trial.values(), forgiven), each
    return name
''')
right(3, "recursion", whole='''def loop_chance(rounds, forgiven=0):
    if forgiven < 0:
        return 0
    if not rounds:
        return 1
    p, *rest = rounds
    return p * loop_chance(rest, forgiven) + (1 - p) * loop_chance(rest, forgiven - 1)


''' + answer(3)[WORK:].replace("{**rounds, name: better}.values()", "list({**rounds, name: better}.values())"))

# ---- Exercise 4: each fault put back, one at a time
wrong(4, "as it was submitted", whole=unsolved(4))
wrong(4, "matches words", ('ask in story["asks"]', 'ask in story["text"].lower()'))
wrong(4, "a tag or a word", ('ask in story["asks"]', '(ask in story["asks"] or ask in story["text"].lower())'))
wrong(4, "thin stories count", (' and state(story) == "ready"', ""))
wrong(4, "only looks for a number", ('state(story) == "ready"', 'story["number"]'))
wrong(4, "takes the first tag, and then looks", ('            if ask in story["asks"] and state(story) == "ready":\n', '            if ask in story["asks"]:\n                if state(story) != "ready":\n                    break\n'))
wrong(4, "believes the model", ("notes if false else draft", "draft"))
wrong(4, "never polishes", ("notes if false else draft", "notes"))
wrong(4, "drops the story when the model invents", ("say[ask] = notes if false else draft", "if not false:\n                    say[ask] = draft"))
wrong(4, "arguments swapped", ("made_up(draft, notes)", "made_up(notes, draft)"))
wrong(4, "the last story", ("                break\n", ""))
wrong(4, "counts, not shares", ("len(have) / len(asks)", "len(have)"))
wrong(4, "the readiest round", ("min(ready", "max(ready"))
wrong(4, "the most gaps, not the smallest share", ("len(have) / len(asks)", "len(have) - len(asks)"))
wrong(4, "silence is a no", ('visa != "no"', 'visa == "yes"'))
wrong(4, "never asks", ('[] if visa in ("yes", "no") else ["visa"]', "[]"))
wrong(4, "asks only about silence", ('[] if visa in ("yes", "no") else ["visa"]', '["visa"] if visa is None else []'))
wrong(4, "forgets the visa", ('enough and visa != "no"', "enough"))
wrong(4, "every ask has to be there", (">= 0.5", ">= 1"))
wrong(4, "more than half", (">= 0.5", "> 0.5"))
right(4, "with next()", whole='''def plan(posting, stories):
    def words(story):
        draft = polish(story["text"])
        return story["text"] if made_up(draft, story["text"]) else draft

    say = {}
    for ask in posting["asks"]:
        story = next((s for s in stories if ask in s["asks"] and state(s) == "ready"), None)
        if story:
            say[ask] = words(story)
    share = {n: sum(a in say for a in asks) / len(asks) for n, asks in posting["rounds"].items()}
    clear = posting["visa"] in ("yes", "no")
    return {"say": say, "work_on": sorted(share, key=share.get)[0], "ask": [] if clear else ["visa"],
            "apply": 2 * len(say) >= len(posting["asks"]) and posting["visa"] != "no"}
''')
right(4, "looks at what's missing", ("ready[name] = len(have) / len(asks)", "ready[name] = -(len(asks) - len(have)) / len(asks)"))

# ---- Exercise 5
wrong(5, "counts an ask twice", ("{tidy(a) for a in posting}", "[tidy(a) for a in posting]"))
wrong(5, "a set, and then tidies", ("for ask in {tidy(a) for a in posting}", "for ask in map(tidy, set(posting))"))
wrong(5, "doesn't tidy the stories", ('[tidy(a) for a in s["asks"]]', 's["asks"]'))
wrong(5, "no lower case", (".strip().lower()", ".strip()"))
wrong(5, "no strip", (".strip().lower()", ".lower()"))
wrong(5, "no other names", ("SAME.get(ask, ask)", "ask"))
wrong(5, "a number is enough", ('s["number"] and s["source"]', 's["number"]'))
wrong(5, "either is enough", ('s["number"] and s["source"]', 's["number"] or s["source"]'))
wrong(5, "two halves make a whole", ('any(s["number"] and s["source"] for s in mine)', 'any(s["number"] for s in mine) and any(s["source"] for s in mine)'))
wrong(5, "all of them have to be ready", ("any(s[", "mine and all(s["))
wrong(5, "no thin", ('"thin" if mine else "nothing"', '"nothing"'))
wrong(5, "nothing before thin", ('row[2] == "ready", -row[1]', '["nothing", "thin", "ready"].index(row[2]), -row[1]'))
wrong(5, "the least wanted first", ("-row[1]", "row[1]"))
wrong(5, "ready ones first", ('row[2] == "ready"', 'row[2] != "ready"'))
wrong(5, "only by how many", ('row[2] == "ready", -row[1], row[0]', "-row[1], row[0]"))
wrong(5, "no alphabet", (", -row[1], row[0]", ", -row[1]"))
right(5, "with a Counter", whole='''from collections import Counter

SAME = {"evaluation": "evals", "llm evaluation": "evals", "hitl": "human approval"}


def table(postings, stories):
    name = lambda a: SAME.get(a.lower().strip(), a.lower().strip())
    wanted = Counter(a for p in postings for a in set(map(name, p)))
    best = {}
    for s in stories:
        for a in map(name, s["asks"]):
            best[a] = max(best.get(a, 1), 2 if s["number"] and s["source"] else 1)
    rows = [(a, n, ("nothing", "thin", "ready")[best.get(a, 0)]) for a, n in sorted(wanted.items())]
    rows.sort(key=lambda r: -r[1])
    return [r for r in rows if r[2] != "ready"] + [r for r in rows if r[2] == "ready"]
''')
