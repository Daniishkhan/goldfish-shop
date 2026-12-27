"""Answers to chapter 51's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 51 tries them all."""

# ---- Exercise 1
for n in (0, 1, 10, 13, 22, 30, 560):
    wrong(1, f"reads {n}", ("READ_FROM_EACH = 16", f"READ_FROM_EACH = {n}"))
for n in (14, 20, 21):
    right(1, f"reads {n}", ("READ_FROM_EACH = 16", f"READ_FROM_EACH = {n}"))

# ---- Exercise 2
HEAD = "def needs_reading(events):\n"
wrong(2, "leaving is still a sign", ("    return False\n", '    return bool(events) and events[-1][0] == "answer"\n'))
wrong(2, "calls are ignored", ('        if what == "calls":\n            return True\n', ""))
wrong(2, "a thank-you cancels a call", whole=HEAD + '    if any(w == "thanks" for w, _ in events):\n        return False\n    asked = [t for w, t in events if w == "asks"]\n    return len(asked) != len(set(asked)) or ("calls", "") in events\n')
wrong(2, "the same topic twice, whatever is in between", whole=HEAD + '    asked = [t for w, t in events if w == "asks"]\n    return len(asked) != len(set(asked)) or ("calls", "") in events\n')
wrong(2, "only looks at the question before", whole=HEAD + '    last = None\n    for w, t in events:\n        if w == "calls":\n            return True\n        if w in ("thanks", "pays"):\n            last = None\n        if w == "asks":\n            if t == last:\n                return True\n            last = t\n    return False\n')
wrong(2, "only thanks settles it", ('("thanks", "pays")', '("thanks",)'))
wrong(2, "only paying settles it", ('("thanks", "pays")', '("pays",)'))
wrong(2, "a sign settles only the last topic", ("            unsettled.clear()", "            unsettled.discard(last)"), ("    unsettled = set()\n", "    unsettled, last = set(), None\n"), ("            unsettled.add(topic)", "            unsettled.add(topic)\n            last = topic"))
wrong(2, "more than one topic", ("if topic in unsettled", "if unsettled"))
wrong(2, "an answer settles it", ('("thanks", "pays")', '("thanks", "pays", "answer")'))
wrong(2, "looks only at the last event for a call", ('        if what == "calls":\n            return True\n', ""), ("    return False\n", '    return bool(events) and events[-1][0] == "calls"\n'))
wrong(2, "stops at the first thank-you", ("            unsettled.clear()", "            return False"))
right(2, "calls first, and then the topics", whole=HEAD + '    if any(w == "calls" for w, _ in events):\n        return True\n    open_ = []\n    for w, t in events:\n        if w == "asks" and t in open_:\n            return True\n        open_ = [] if w in ("thanks", "pays") else open_ + [t] * (w == "asks")\n    return False\n')
right(2, "cuts it up at each sign", whole=HEAD + '    parts = [[]]\n    for w, t in events:\n        if w == "calls":\n            return True\n        if w in ("thanks", "pays"):\n            parts.append([])\n        elif w == "asks":\n            parts[-1].append(t)\n    return any(len(p) > len(set(p)) for p in parts)\n')
right(2, "looks back from each question", whole=HEAD + '    for i, (w, t) in enumerate(events):\n        if w == "calls":\n            return True\n        if w != "asks":\n            continue\n        for before, topic in reversed(events[:i]):\n            if before in ("thanks", "pays"):\n                break\n            if (before, topic) == ("asks", t):\n                return True\n    return False\n')

# ---- Exercise 3
wrong(3, "zeros are rolled too", ('if c in "123456789" else c', "if c.isdigit() else c"))
wrong(3, "a zero can turn up", ('rng.choice("123456789")', 'rng.choice("0123456789")'))
wrong(3, "a placeholder with a number", ('    return "".join(\n        rng.choice("123456789") if c in "123456789" else c\n        for c in number)', '    return f"<NUMBER-{rng.randint(1, 10**6)}>"'))
wrong(3, "every digit turns into a 9", ('rng.choice("123456789")', '"9"'))
wrong(3, "its own dice", ('rng.choice("123456789")', '__import__("random").choice("123456789")'))
wrong(3, "shortest first", (", reverse=True", ""))
wrong(3, "in the order they came", ("sorted(numbers, key=len, reverse=True)", "numbers"))
wrong(3, "stand-ins can meet", (" or fake in fakes.values()", ""))
wrong(3, "a stand-in can be a real number", ("fake in numbers or ", ""))
wrong(3, "ř turns into \\u0159", (", ensure_ascii=False", ""))
wrong(3, "only the question", ("text = json.dumps(task, ensure_ascii=False)", 'text = task["question"]'), ("return json.loads(text)", 'return {**task, "question": text}'))
wrong(3, "a new stand-in each time it's met", ("lambda m: fakes[m[0]]", "lambda m: stand_in(m[0], rng)"))
wrong(3, "no numbers breaks it", ("    if fakes:\n        any_of_them", "    if True:\n        any_of_them"))
wrong(3, "changes the task as well", ("    return json.loads(text)", "    new = json.loads(text)\n    task.update(new)\n    return new"))
wrong(3, "not the keys", ("    text = json.dumps(task, ensure_ascii=False)", '    text = json.dumps({**task, "lookup": list(task["lookup"].values())}, ensure_ascii=False)'), ("return json.loads(text)", 'new = json.loads(text)\n    return {**new, "lookup": dict(zip(task["lookup"], new["lookup"]))}'))
right(3, "walks through the task", ("    text = json.dumps(task, ensure_ascii=False)\n    if fakes:\n        any_of_them = \"|\".join(map(re.escape, fakes))\n        text = re.sub(any_of_them, lambda m: fakes[m[0]], text)\n    return json.loads(text)", '''
    def walk(x):
        if isinstance(x, dict):
            return {walk(k): walk(v) for k, v in x.items()}
        if isinstance(x, list):
            return [walk(v) for v in x]
        if isinstance(x, str) and fakes:
            return re.sub("|".join(map(re.escape, fakes)), lambda m: fakes[m[0]], x)
        return x
    return walk(task)'''))
right(3, "a loop for the digits", ('    return "".join(\n        rng.choice("123456789") if c in "123456789" else c\n        for c in number)', '    out = ""\n    for c in number:\n        out += str(rng.randint(1, 9)) if c.isdigit() and c != "0" else c\n    return out'))
right(3, "marks first, and then stand-ins", ('        any_of_them = "|".join(map(re.escape, fakes))\n        text = re.sub(any_of_them, lambda m: fakes[m[0]], text)', '        for i, number in enumerate(fakes):\n            text = text.replace(number, f"@{chr(97 + i)}@")\n        for i, number in enumerate(fakes):\n            text = text.replace(f"@{chr(97 + i)}@", fakes[number])'))

# ---- Exercise 4: each of the pull request's faults, put back one at a time
wrong(4, "the ticket has the customer's own words", ('tracker.open("Wrong answer", task["question"])', 'tracker.open("Wrong answer", trace["question"])'))
wrong(4, "the assistant's answer is the right one", ('"must_say": right', '"must_say": trace["answer"]'))
wrong(4, "a placeholder for the account", ("        task = scrub(task, trace[\"private\"], rng)", '        import json\n        text = json.dumps(task)\n        for p in trace["private"]:\n            text = text.replace(p, "<PRIVATE>")\n        task = json.loads(text)'))
wrong(4, "today's bill", ('"lookup": trace["lookup"]', '"lookup": {trace["account"]: billing.read(trace["account"])}'))
wrong(4, "the first 40", ("sample(flagged, 10, rng)", "flagged[:40]"))
wrong(4, "asks the new version", ("all(passes(old, task) for _ in range(8))", "not passes(new, task)"))
wrong(4, "tries the old one once", ("range(8)", "range(1)"))
wrong(4, "tries it five times", ("range(8)", "range(5)"))
wrong(4, "has to fail every time", ("all(passes(old, task) for _ in range(8))", "any([passes(old, task) for _ in range(8)])"))
wrong(4, "only the question is scrubbed", ('        task = scrub(task, trace["private"], rng)', '        task["question"] = scrub({"q": task["question"]}, trace["private"], rng)["q"]'))
wrong(4, "only the account is scrubbed", ('trace["private"], rng)', '[trace["account"]], rng)'))
wrong(4, "no scrubbing", ('        task = scrub(task, trace["private"], rng)\n', ""))
wrong(4, "the ones that never failed get in as well", ("            never_failed.append(task)\n            continue", "            never_failed.append(task)"))
wrong(4, "forgets the ones that never failed", ("            never_failed.append(task)\n", ""))
wrong(4, "hands back the traces, unscrubbed", ("never_failed.append(task)", 'never_failed.append({**trace, "must_say": right})'))
wrong(4, "right answers become tests", ("        if right is None:\n            continue\n", '        right = right or "It\'s"\n'))
wrong(4, "a ticket for each trace", ("        if all(passes", '        tracker.open("Wrong answer", task["question"])\n        if all(passes'))
wrong(4, "20 from each group", ("sample(flagged, 10, rng)", "sample(flagged, 20, rng)"))
wrong(4, "the whole trace goes in", ('            "must_say": right,\n', '            "must_say": right,\n            "answer": trace["answer"],\n'))
wrong(4, "the same dice every week", ("sample(flagged, 10, rng)", '__import__("random") and sample(flagged, 10, __import__("random").Random(0))'))
right(4, "a loop that stops at the first failure", ("        if all(passes(old, task) for _ in range(8)):\n            never_failed.append(task)\n            continue\n        suite.append(task)\n        tracker.open(\"Wrong answer\", task[\"question\"])", '        for _ in range(8):\n            if not passes(old, task):\n                suite.append(task)\n                tracker.open("Wrong answer", task["question"])\n                break\n        else:\n            never_failed.append(task)'))
right(4, "counts the failures", ("if all(passes(old, task) for _ in range(8)):", "if sum(not passes(old, task) for _ in range(8)) == 0:"))
right(4, "scrubs in one go", ('        task = scrub(task, trace["private"], rng)\n', ""), ("        task = {\n", "        task = scrub({\n"), ('            "must_say": right,\n        }', '            "must_say": right,\n        }, trace["private"], rng)'))

# ---- Exercise 5
wrong(5, "adds up what was read", ('wrong += p["size"] * share', 'wrong += p["wrong"]'), ('noticed += p["size"] * share', 'noticed += p["wrong"]'))
wrong(5, "averages the piles", ('"share": round(wrong / total, 3)', '"share": round(sum(p["wrong"] / p["read"] for p in piles.values()) / len(piles), 3)'))
wrong(5, "rounds each pile", ('wrong += p["size"] * share', 'wrong += round(p["size"] * share)'))
wrong(5, "a share of the flagged ones only", ("total = sum(p[\"size\"] for p in piles.values())", 'total = sum(p["size"] for p in piles.values() if p["flagged"])'))
wrong(5, "an unread pile counts as fine", ("    if unread:\n", "    piles = {k: p for k, p in piles.items() if p[\"read\"]}\n    if False:\n"), ('"unread": [],', '"unread": unread,'))
wrong(5, "an empty pile is unread", ('    piles = {k: p for k, p in piles.items() if p["size"]}\n', ""))
wrong(5, "nothing wrong, so all of it noticed", ("if wrong else None", "if wrong else 1.0"))
wrong(5, "the weight isn't squared", ("weight**2", "weight"))
wrong(5, "margin from one big sample", ('round(1.96 * spread**0.5, 3)', 'round(1.96 * ((wrong / total) * (1 - wrong / total) / sum(p["read"] for p in piles.values())) ** 0.5, 3)'))
wrong(5, "no 1.96", ("1.96 * ", ""))
wrong(5, "noticed is a share of all", ("noticed / wrong", "noticed / total"))
wrong(5, "leaves the keys out when it doesn't know", ('return {"unread": unread, "wrong": None, "share": None,\n                "noticed": None, "margin": None}', 'return {"unread": unread}'))
right(5, "with comprehensions", whole='''from math import sqrt


def week(piles):
    real = {k: v for k, v in piles.items() if v["size"] > 0}
    unread = [k for k in real if real[k]["read"] == 0]
    out = dict(unread=unread, wrong=None, share=None, noticed=None, margin=None)
    if not unread:
        n = sum(v["size"] for v in real.values())
        bad = {k: v["size"] * v["wrong"] / v["read"] for k, v in real.items()}
        all_bad = sum(bad.values())
        parts = [(v["size"] / n) ** 2 * (v["wrong"] / v["read"]) * (1 - v["wrong"] / v["read"]) / v["read"] for v in real.values()]
        out.update(wrong=round(all_bad), share=round(all_bad / n, 3), margin=round(1.96 * sqrt(sum(parts)), 3))
        if all_bad > 0:
            out["noticed"] = round(sum(b for k, b in bad.items() if real[k]["flagged"]) / all_bad, 3)
    return out
''')
right(5, "with 1.96 inside the root", ("1.96 * spread**0.5", "(1.96**2 * spread) ** 0.5"))
right(5, "skips empty piles in the loop", ('if p["size"]}', 'if p["size"] > 0}'))
