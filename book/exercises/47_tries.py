"""Answers to chapter 47's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 47 tries them all."""

# ---- Exercise 1
for many in (0, 50, 100, 197, 200, 300, 390, 451, 500, 684, 1070, 1445, 2000):
    wrong(1, f"{many} tasks", ("TASKS = 420", f"TASKS = {many}"))
for many in (400, 405, 450):
    right(1, f"{many} tasks", ("TASKS = 420", f"TASKS = {many}"))
wrong(1, "it lowers the bar instead", whole=unsolved(1).replace("1.96 - GAIN", "0.10 - GAIN").replace("TASKS = 100", "TASKS = 99999"))

# ---- Exercise 2
SCORE = "from math import sqrt\nfrom statistics import mean, pstdev, stdev\n\n\ndef score(results):\n"


def scoring(body):
    return SCORE + "\n".join("    " + line for line in body.strip().split("\n")) + "\n"


SHARES = "shares = [mean(t) for t in results.values()]\n"
POOL = "tries = [ok for task in results.values() for ok in task]\n"
wrong(2, "unsolved", whole=unsolved(2))
wrong(2, "the right n, with the spread of the tries", whole=scoring(POOL + "return mean(tries), 1.96 * stdev(tries) / sqrt(len(results))"))
wrong(2, "the spread of the tasks, and the number of tries", whole=scoring(SHARES + POOL + "return mean(shares), 1.96 * stdev(shares) / sqrt(len(tries))"))
wrong(2, "the margin is right, and the score still counts tries", whole=scoring(SHARES + POOL + "return mean(tries), 1.96 * stdev(shares) / sqrt(len(shares))"))
wrong(2, "only the first try", whole=scoring("firsts = [t[0] for t in results.values()]\nreturn mean(firsts), 1.96 * stdev(firsts) / sqrt(len(firsts))"))
wrong(2, "a majority vote", whole=scoring("votes = [mean(t) > 0.5 for t in results.values()]\nreturn mean(votes), 1.96 * stdev(votes) / sqrt(len(votes))"))
wrong(2, "every try has to be right", whole=scoring("alls = [all(t) for t in results.values()]\nreturn mean(alls), 1.96 * stdev(alls) / sqrt(len(alls))"))
wrong(2, "the formula for yes and no", whole=scoring(SHARES + "p = mean(shares)\nreturn p, 1.96 * sqrt(p * (1 - p) / len(shares))"))
wrong(2, "divided by n and not by its root", whole=scoring(SHARES + "return mean(shares), 1.96 * stdev(shares) / len(shares)"))
wrong(2, "no 1.96", whole=scoring(SHARES + "return mean(shares), stdev(shares) / sqrt(len(shares))"))
wrong(2, "in points", whole=scoring(SHARES + "return 100 * mean(shares), 196 * stdev(shares) / sqrt(len(shares))"))
wrong(2, "ten tries, always", whole=scoring(POOL + "return mean(tries), 1.96 * stdev(tries) / sqrt(len(tries) / 10)"))
right(2, "statistics' other standard deviation", whole=scoring(SHARES + "return mean(shares), 1.96 * pstdev(shares) / sqrt(len(shares))"))
right(2, "by hand", whole=scoring("s = [sum(t) / len(t) for t in results.values()]\nn = len(s)\nm = sum(s) / n\nreturn m, 1.96 * (sum((x - m) ** 2 for x in s) / (n - 1) / n) ** 0.5"))
right(2, "with sums", whole=scoring("n, total, squares = 0, 0, 0\nfor t in results.values():\n    x = sum(t) / len(t)\n    n, total, squares = n + 1, total + x, squares + x * x\nm = total / n\nreturn m, 1.96 * sqrt((squares / n - m * m) / (n - 1))"))

# ---- Exercise 3
wrong(3, "unsolved", whole=unsolved(3))
wrong(3, "it doesn't look for missing tasks", ('    if old.keys() != new.keys():\n        raise ValueError("these aren\'t the same tasks")\n', ""))
wrong(3, "it only counts them", ("old.keys() != new.keys()", "len(old) != len(new)"))
wrong(3, "it only looks one way", ("old.keys() != new.keys()", "any(t not in new for t in old)"))
wrong(3, "it only looks the other way", ("old.keys() != new.keys()", "any(t not in old for t in new)"))
wrong(3, "it leaves the missing ones out", ('        raise ValueError("these aren\'t the same tasks")', "        old = {t: ok for t, ok in old.items() if t in new}\n        new = {t: ok for t, ok in new.items() if t in old}"))
wrong(3, "it pairs them by their place", ("sorted(t for t in old if new[t] and not old[t])", "sorted(a for a, x, y in zip(old, old.values(), new.values()) if y and not x)"))
wrong(3, "one side only", ("2 * ways", "ways"))
wrong(3, "more unevenly, and not as unevenly", ("range(most, tosses + 1)", "range(most + 1, tosses + 1)"))
wrong(3, "exactly this split", ("range(most, tosses + 1)", "range(most, most + 1)"))
wrong(3, "always counts from the fixed ones", ("most = max(len(fixed), len(broke))", "most = len(fixed)"))
wrong(3, "it can be more than 1", ("min(1.0, 2 * ways / 2**tosses)", "2 * ways / 2**tosses"))
wrong(3, "every task is a coin", ("tosses = len(fixed) + len(broke)", "tosses = len(old)"))
wrong(3, "fixed and broken the wrong way round", ("return fixed, broke", "return broke, fixed"))
wrong(3, "not sorted", ("fixed = sorted(t for t in old if new[t] and not old[t])", "fixed = [t for t in new if new[t] and not old[t]]"))
wrong(3, "the square root instead of the coins", ("chance = min(1.0, 2 * ways / 2**tosses)", "chance = __import__('math').erfc(abs(len(fixed) - len(broke)) / (2 * max(tosses, 1)) ** 0.5)"))
right(3, "from the smaller side", ("range(most, tosses + 1)", "range(tosses - most + 1)"))
right(3, "sets", ("old.keys() != new.keys()", "set(old) ^ set(new)"))
right(3, "one loop", whole='''from math import comb


def compare(old, new):
    if set(old) != set(new):
        raise ValueError("missing: " + ", ".join(set(old) ^ set(new)))
    fixed, broke = [], []
    for task in sorted(old):
        if old[task] != new[task]:
            (fixed if new[task] else broke).append(task)
    n, few = len(fixed) + len(broke), min(len(fixed), len(broke))
    chance = 2 * sum(comb(n, k) * 0.5**n for k in range(few + 1))
    return fixed, broke, round(min(chance, 1.0), 3)
''')

# ---- Exercise 4: each of its faults, put back into the answer, and some new ones
wrong(4, "unsolved", whole=unsolved(4))
wrong(4, "it chooses on all of the tasks", ("score(c, choose, run)", "score(c, tasks, run)"))
wrong(4, "it chooses on the half that it tests on", ("score(c, choose, run)", "score(c, test, run)"))
wrong(4, "it tests on all of the tasks", ("for task in test:", "for task in tasks:"))
wrong(4, "it tests on the half that it chose on", ("for task in test:", "for task in choose:"))
wrong(4, "the halves are the wrong way round", ("choose, test = tasks[:half], tasks[half:]", "test, choose = tasks[:half], tasks[half:]"))
wrong(4, "every second task", ("choose, test = tasks[:half], tasks[half:]", "choose, test = tasks[::2], tasks[1::2]"))
wrong(4, "it takes the first wording", ("max(candidates,\n              key=lambda c: score(c, choose, run))", "candidates[0]"))
wrong(4, "it leaves out the tries that ran out of time", ("a = [run(old, task) is True for _ in range(TRIES)]\n        b = [run(new, task) is True for _ in range(TRIES)]", "a = [g for g in (run(old, task) for _ in range(TRIES)) if g is not None] or [0]\n        b = [g for g in (run(new, task) for _ in range(TRIES)) if g is not None] or [0]"))
wrong(4, "running out of time counts as right", ("run(new, task) is True", "run(new, task) is not False"))
wrong(4, "it leaves out tasks where a try ran out of time", ("        gains.append(mean(b) - mean(a))", "        if all(run(p, task) is not None for p in (old, new) for _ in range(TRIES)):\n            gains.append(mean(b) - mean(a))"))
wrong(4, "it counts tries", ("        gains.append(mean(b) - mean(a))", "        gains += [y - x for x, y in zip(a, b)]"))
wrong(4, "it counts each gain ten times", ("        gains.append(mean(b) - mean(a))", "        gains += [mean(b) - mean(a)] * TRIES"))
wrong(4, "it looks after every 20 tasks", ("        gains.append(mean(b) - mean(a))", "        gains.append(mean(b) - mean(a))\n        if len(gains) % 20 == 0 and abs(mean(gains)) > margin(gains):\n            break"))
wrong(4, "one try each", ("gains.append(mean(b) - mean(a))", "gains.append(b[0] - a[0])"))
wrong(4, "it makes one try", ("TRIES = 10", "TRIES = 1"))
wrong(4, "it still says no difference", ('"can\'t tell"', '"no difference"'))
wrong(4, "no margin", ("gain, off = mean(gains), margin(gains)", "gain, off = mean(gains), 0"))
wrong(4, "it takes 1.96 margins", ("margin(gains)", "1.96 * margin(gains)"))
wrong(4, "it can't say worse", ('"worse"', '"can\'t tell"'))
wrong(4, "old minus new", ("mean(b) - mean(a)", "mean(a) - mean(b)"))
wrong(4, "it looks at the middle, and not at the end of the range", ("gain - off > 0", "gain > 0"))
right(4, "turn by turn", ("        a = [run(old, task) is True for _ in range(TRIES)]\n        b = [run(new, task) is True for _ in range(TRIES)]\n        gains.append(mean(b) - mean(a))", "        gain = 0\n        for _ in range(TRIES):\n            gain -= bool(run(old, task))\n            gain += bool(run(new, task))\n        gains.append(gain / TRIES)"))
right(4, "abs, and then the sign", ('    if gain - off > 0:\n        return new, "better"\n    if gain + off < 0:\n        return new, "worse"\n    return new, "can\'t tell"', '    if abs(gain) <= off:\n        return new, "can\'t tell"\n    return new, "better" if gain > 0 else "worse"'))
right(4, "it reuses score", ("        a = [run(old, task) is True for _ in range(TRIES)]\n        b = [run(new, task) is True for _ in range(TRIES)]\n        gains.append(mean(b) - mean(a))", "        a, b = (score(p, [task] * TRIES, run) for p in (old, new))\n        gains.append(b - a)"))
right(4, "the test half first tries one prompt, then the other", ("    gains = []\n    for task in test:\n        a = [run(old, task) is True for _ in range(TRIES)]\n        b = [run(new, task) is True for _ in range(TRIES)]\n        gains.append(mean(b) - mean(a))", "    def shares(prompt):\n        return [score(prompt, [t] * TRIES, run) for t in test]\n    gains = [n - o for o, n in zip(shares(old), shares(new))]"))

# ---- Exercise 5
wrong(5, "unsolved", whole=unsolved(5))
wrong(5, "it draws tasks, and ignores the families", ("families.setdefault(family[task], [])", "families.setdefault(task, [])"))
wrong(5, "every family counts the same", ("return total / sum(size for _, size in piles)", "return sum(g / s for g, s in piles) / len(piles)"))
wrong(5, "it divides by all the tasks, whatever it drew", ("return total / sum(size for _, size in piles)", "return total / len(old)"))
wrong(5, "it doesn't put them back", ("dice.choices(piles, k=len(piles))", "dice.sample(piles, len(piles))"))
wrong(5, "it draws as many families as there are tasks", ("k=len(piles))", "k=len(old))"))
wrong(5, "it draws ten families", ("k=len(piles))", "k=10)"))
wrong(5, "the middle 90%", ("draws // 40", "draws // 20"))
wrong(5, "the lowest and the highest draw", ("cut = draws // 40", "cut = 0"))
wrong(5, "low and high the wrong way round", ("means[cut], means[-cut - 1]", "means[-cut - 1], means[cut]"))
wrong(5, "it forgets to sort", ("means = sorted(\n        average(dice.choices(piles, k=len(piles)))\n        for _ in range(draws))", "means = [average(dice.choices(piles, k=len(piles)))\n             for _ in range(draws)]"))
wrong(5, "new seed each time", ("random.Random(seed)", "random.Random()"))
wrong(5, "old minus new", ("share(new[task]) - share(old[task])", "share(old[task]) - share(new[task])"))
wrong(5, "it counts right tries, and not shares", ("share(new[task]) - share(old[task])", "(sum(new[task]) - sum(old[task])) / 10"))
wrong(5, "it pairs them by their place", ("for task in old:\n        gain = share(new[task]) - share(old[task])", "for task, other in zip(old, new):\n        gain = share(new[other]) - share(old[task])"))
wrong(5, "it draws old and new apart", whole='''import random


def compare(old, new, family, draws=2_000, seed=47):
    a = [sum(t) / len(t) for t in old.values()]
    b = [sum(t) / len(t) for t in new.values()]
    dice, n = random.Random(seed), len(a)
    means = sorted(sum(dice.choices(b, k=n)) / n - sum(dice.choices(a, k=n)) / n for _ in range(draws))
    return sum(b) / n - sum(a) / n, means[draws // 40], means[-draws // 40 - 1]
''')
wrong(5, "it draws tries inside each task", whole='''import random


def compare(old, new, family, draws=500, seed=47):
    dice, n = random.Random(seed), len(old)
    def gain(pick):
        return sum(sum(pick(new[t])) / len(new[t]) - sum(pick(old[t])) / len(old[t]) for t in old) / n
    means = sorted(gain(lambda t: dice.choices(t, k=len(t))) for _ in range(draws))
    return gain(list), means[draws // 40], means[-draws // 40 - 1]
''')
right(5, "with randrange, and flat lists", whole='''import random
from collections import defaultdict
from statistics import mean


def compare(old, new, family, draws=2_000, seed=47):
    piles = defaultdict(list)
    for task, name in family.items():
        piles[name].append(mean(new[task]) - mean(old[task]))
    piles, dice, results = list(piles.values()), random.Random(seed), []
    for _ in range(draws):
        flat = []
        for _ in piles:
            flat += piles[dice.randrange(len(piles))]
        results.append(sum(flat) / len(flat))
    results.sort()
    every = [g for pile in piles for g in pile]
    return sum(every) / len(every), results[int(0.025 * draws)], results[int(0.975 * draws)]
''')
right(5, "quantiles", ("    cut = draws // 40\n    return average(piles), means[cut], means[-cut - 1]", "    from statistics import quantiles\n    ends = quantiles(means, n=40)\n    return average(piles), ends[0], ends[-1]"))
right(5, "another seed", ("random.Random(seed)", "random.Random(seed + 1)"))
