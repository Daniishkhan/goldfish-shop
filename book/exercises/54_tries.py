"""Answers to chapter 54's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 54 tries them all."""

# ---- Exercise 1
for sure in (0.4, 0.5, 0.6, 0.7, 0.8, 0.91, 0.95, 0.96, 0.99, 1.01, 90):
    wrong(1, f"{sure}", ("SURE_ENOUGH = 0.9 ", f"SURE_ENOUGH = {sure} "))
for sure in (0.81, 0.85, 0.89):
    right(1, f"{sure}", ("SURE_ENOUGH = 0.9 ", f"SURE_ENOUGH = {sure} "))

# ---- Exercise 2
TIDY = "import random\n\n\ndef tidy(text):\n    return ' '.join(text.lower().split())\n\n\ndef split(tickets):\n"
CLEAN = """    seen = {tidy(t["text"]) for t in test}
    return [t for t in tickets if t["customer"] not in chosen and tidy(t["text"]) not in seen], test
"""
wrong(2, "customers at random, from those in the list", whole=TIDY + """    ids = sorted({t["customer"] for t in tickets})
    chosen = set(random.Random(1).sample(ids, len(ids) // 10))
    test = [t for t in tickets if t["customer"] in chosen]
""" + CLEAN)
wrong(2, "the first tenth of the customers", whole=TIDY + """    ids = sorted({t["customer"] for t in tickets})
    chosen = set(ids[:len(ids) // 10])
    test = [t for t in tickets if t["customer"] in chosen]
""" + CLEAN)
wrong(2, "the newest customers", whole=TIDY + """    chosen = {t["customer"] for t in tickets if t["customer"] >= 4900}
    test = [t for t in tickets if t["customer"] in chosen]
""" + CLEAN)
wrong(2, "same texts are left alone", ('                if t["customer"] % 10 != 0\n                and tidy(t["text"]) not in seen]', '                if t["customer"] % 10 != 0]'))
wrong(2, "capitals make a difference", ("text.lower().split()", "text.split()"))
wrong(2, "spaces make a difference", ('" ".join(text.lower().split())', "text.lower()"))
wrong(2, "taken out of the test instead", whole=TIDY + """    training = [t for t in tickets if t["customer"] % 10 != 0]
    seen = {tidy(t["text"]) for t in training}
    return training, [t for t in tickets if t["customer"] % 10 == 0 and tidy(t["text"]) not in seen]
""")
wrong(2, "half of them", ("% 10 == 0", "% 2 == 0"), ("% 10 != 0", "% 2 != 0"))
wrong(2, "one in a hundred", ("% 10 == 0", "% 100 == 0"), ("% 10 != 0", "% 100 != 0"))
wrong(2, "the wrong way round", ("return training, test", "return test, training"))
wrong(2, "every text only once", whole=TIDY + """    chosen = {t["customer"] for t in tickets if t["customer"] % 10 == 0}
    test = [t for t in tickets if t["customer"] in chosen]
    seen, training = {tidy(t["text"]) for t in test}, []
    for t in tickets:
        if t["customer"] not in chosen and tidy(t["text"]) not in seen:
            seen.add(tidy(t["text"]))
            training.append(t)
    return training, test
""".replace("% 10 == 0", "% 10 == 1"))
wrong(2, "shuffled by customer, and then cut", whole=TIDY + """    tickets = sorted(tickets, key=lambda t: t["customer"])
    cut = len(tickets) // 10
    test = tickets[:cut]
    chosen = {t["customer"] for t in test}
""" + CLEAN)
wrong(2, "it tidies the tickets themselves", ("    test = [t for", '    for t in tickets:\n        t["text"] = tidy(t["text"])\n    test = [t for'))
right(2, "another ending", ("% 10 == 0", "% 10 == 3"), ("% 10 != 0", "% 10 != 3"))
right(2, "a hash", whole="import zlib\n" + TIDY + """    chosen = {t["customer"] for t in tickets if zlib.crc32(str(t["customer"]).encode()) % 10 == 0}
    test = [t for t in tickets if t["customer"] in chosen]
""" + CLEAN)
right(2, "a random number for each customer", whole=TIDY + """    chosen = {t["customer"] for t in tickets if random.Random(t["customer"]).random() < 0.12}
    test = [t for t in tickets if t["customer"] in chosen]
""" + CLEAN)

# ---- Exercise 3
wrong(3, "at least twice", ("> 2 * overall", ">= 2 * overall"))
wrong(3, "more than the average", ("> 2 * overall", "> overall"))
wrong(3, "a fixed limit", ("> 2 * overall", "> 0.5"))
wrong(3, "all of the refused ones", ("\n               if share[queue] > 2 * overall]", "]"))
wrong(3, "None is kept when both say so", ("if known and queue ==", 'if t["big"] =='))
wrong(3, "each strange answer by itself", ('t["big"] if known else "no answer"', 'str(t["big"])'))
wrong(3, "only None is no answer", ('t["big"] in QUEUES', 't["big"] is not None'))
wrong(3, "a queue with nothing refused is missing", ("        refused.setdefault(queue, 0)\n", ""), ("refused[queue] += 1", "refused[queue] = refused.get(queue, 0) + 1"), ("for q in asked}", "for q in refused}"))
wrong(3, "grouped by where it was closed", ("asked[queue] = asked.get(queue, 0) + 1", 'queue = t["closed"]\n        asked[queue] = asked.get(queue, 0) + 1'), ('if known and queue == t["closed"]', 'if known and queue == t["big"]'))
wrong(3, "the share that was kept", ("refused[q] / asked[q] for", "1 - refused[q] / asked[q] for"))
wrong(3, "not rounded", ("round(share[q], 2)", "share[q]"))
wrong(3, "a share of everything that was refused", ("refused[q] / asked[q] for", "refused[q] / max(1, len(thrown_out)) for"))
wrong(3, "to_read has only the texts", ("to_read = [t for", 'to_read = [t["text"] for'))
wrong(3, "it breaks on an empty list", ("max(1, len(tickets))", "len(tickets)"))
wrong(3, "the average of the shares", ("len(thrown_out) / max(1, len(tickets))", "sum(share.values()) / max(1, len(share))"))
right(3, "with Counter", whole='''from collections import Counter

QUEUES = ["delivery", "payments", "returns", "account", "product", "fraud"]


def sift(tickets):
    def name(t):
        return t["big"] if t["big"] in QUEUES else "no answer"

    def ok(t):
        return name(t) == t["closed"]
    asked = Counter(map(name, tickets))
    bad = [t for t in tickets if not ok(t)]
    refused = Counter(map(name, bad))
    many = [q for q in asked if refused[q] * len(tickets) > 2 * len(bad) * asked[q]]
    return [(t["text"], t["big"]) for t in tickets if ok(t)], {q: round(refused[q] / asked[q], 2) for q in asked}, [t for t in bad if name(t) in many]
''')
right(3, "a set of queues", ('t["big"] in QUEUES', 't["big"] in set(QUEUES)'))
right(3, "an early way out for an empty list", ("    asked, refused, kept = {}, {}, []", "    if not tickets:\n        return [], {}, []\n    asked, refused, kept = {}, {}, []"))

# ---- Exercise 4: each of the pull request's faults, put back one at a time
wrong(4, "an error becomes payments", ("            failed += 1\n            continue", '            failed += 1\n            queue = "payments"'))
wrong(4, "what they disagree about is thrown out", ('            queue = people.sort(t["text"])\n            read += 1', "            read += 1\n            continue"))
wrong(4, "the records win", ('queue = people.sort(t["text"])\n', 'queue = t["closed"]\n'))
wrong(4, "the big model wins", ('            queue = people.sort(t["text"])\n', ""))
wrong(4, "it trains on the test as well", ("            continue  # this customer is for the test", "            pass"))
wrong(4, "the test is what the records say", ('right = people.sort(t["text"])', 'right = t["closed"]'))
wrong(4, "the test is what the big model says", ('right = people.sort(t["text"])', 'right = big.sort(t["text"])'))
wrong(4, "the average decides", ("max(report.values(), default=0) <= 0.05", "sum(report.values()) / len(report) <= 0.05"))
wrong(4, "less than 5%", ("<= 0.05", "< 0.05"))
wrong(4, "no level is good enough, so the last one", ("(*LEVELS, 1.01)", "LEVELS"))
wrong(4, "surer than the level", ("sure >= level", "sure > level"))
wrong(4, "the highest level that's good enough", ("(*LEVELS, 1.01)", "(0.99, 0.95, 0.9, 0.8, 0.5, 1.01)"))
wrong(4, "a share of what the student kept", ("            total[right] = total.get(right, 0) + 1\n            if sure >= level and queue != right:", "            if sure < level:\n                continue\n            total[right] = total.get(right, 0) + 1\n            if queue != right:"))
wrong(4, "counted by the queue that it went to", ("wrong[right] = wrong.get(right, 0) + 1", "wrong[queue] = wrong.get(queue, 0) + 1"))
wrong(4, "failed ones aren't counted", ("            failed += 1\n", ""))
wrong(4, "it always uses 0.99", ("(*LEVELS, 1.01)", "(0.99, 1.01)"))
wrong(4, "people read everything", ('        if queue != t["closed"]:\n            queue = people.sort(t["text"])\n            read += 1', '        right = people.sort(t["text"])\n        read += queue != t["closed"]\n        queue = right'))
right(4, "split first", ('    for t in tickets:\n        if t["customer"] % 10 == 0:\n            continue  # this customer is for the test\n', '    for t in [t for t in tickets if t["customer"] % 10]:\n'))
right(4, "next, with a default", ("    for level in (*LEVELS, 1.01):\n        report = missed(level)\n        if max(report.values(), default=0) <= 0.05:\n            break\n", "    level = next((v for v in LEVELS if max(missed(v).values()) <= 0.05), 1.01)\n    report = missed(level)\n"))
right(4, "the test first", ("    student = train(examples)\n\n    marked = []\n    for t in tickets:", "    marked = []\n    student = train(examples)\n    for t in reversed(tickets):"))

# ---- Exercise 5
wrong(5, "it never stops early", ("            if len(good) == keep:\n                break\n", ""))
wrong(5, "it stops too late", ("            if len(good) == keep:\n                break\n", ""), ("for answer in good]", "for answer in good[:keep]]"))
wrong(5, "one try", ("range(tries)", "range(1)"))
wrong(5, "always four", ("range(tries)", "range(4)"))
wrong(5, "always two to keep", ("== keep", "== 2"))
wrong(5, "twins count", ("answer in good or ", ""))
wrong(5, "an error ends it", ("            except Exception:\n                continue", "            except Exception:\n                break"))
wrong(5, "an error isn't caught", ("except Exception", "except ValueError"))
wrong(5, "only one kind of error", ("except Exception", "except ConnectionError"))
wrong(5, "an empty answer isn't an answer", ("if answer in good", "if not answer or answer in good"))
wrong(5, "nothing is checked", (" or not passes(question, answer)", ""))
wrong(5, "a question with one example is unsolved", ("if not good:", "if len(good) < keep:"))
wrong(5, "unsolved is left empty", ("            unsolved.append(question)", "            pass"))
wrong(5, "the last good answer only", ("for answer in good]", "for answer in good[-1:]]"))
wrong(5, "tries are only counted when they pass", ("        for _ in range(tries):\n", "        for _ in range(tries * 2):\n"))
right(5, "a while loop", whole='''def gather(questions, ask, passes, tries=4, keep=2):
    examples, unsolved = [], []
    for q in questions:
        good, left = [], tries
        while left and len(good) < keep:
            left -= 1
            try:
                a = ask(q)
            except Exception:
                continue
            if passes(q, a) and a not in good:
                good.append(a)
        examples.extend((q, a) for a in good)
        if good == []:
            unsolved.append(q)
    return examples, unsolved
''')
right(5, "unsolved is worked out at the end", ("        if not good:\n            unsolved.append(question)\n", ""), ("    return examples, unsolved", "    solved = [q for q, _ in examples]\n    return examples, [q for q in questions if q not in solved]"))
right(5, "tuples", ("[(question, answer) for answer in good]", "[tuple([question, a]) for a in good]"))
