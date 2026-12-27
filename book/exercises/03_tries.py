"""Answers to chapter 3's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 3 tries them all."""

# ---- Exercise 1
for n in ("0.80", "0.42", "0.40", "0.27", "0.20", "0.0", "1.0"):
    wrong(1, f"a floor of {n}", ("FLOOR = 0.33", f"FLOOR = {n}"))
for n in ("0.28", "0.30", "0.39"):
    right(1, f"a floor of {n}", ("FLOOR = 0.33", f"FLOOR = {n}"))

# ---- Exercise 2
CUT = "return unit(vector[:KEEP])"
wrong(2, "no unit at all", (CUT, "return vector[:KEEP]"))
wrong(2, "unit, cut", (CUT, "return unit(vector)[:KEEP]"))
wrong(2, "doesn't cut", (CUT, "return unit(vector)"))
wrong(2, "keeps 6", ("KEEP = 3", "KEEP = 6"))
wrong(2, "divides by the sum", (CUT, "short = vector[:KEEP]\n    return [x / sum(short) for x in short]"))
wrong(2, "divides by the biggest", (CUT, "short = vector[:KEEP]\n    return [x / max(short) for x in short]"))
wrong(2, "forgets the root", (CUT, "short = vector[:KEEP]\n    return [x / dot(short, short) for x in short]"))
wrong(2, "zeros in place of the rest", (CUT, "return unit(vector[:KEEP] + [0, 0, 0])"))
wrong(2, "the last three", (CUT, "return unit(vector[-KEEP:])"))
wrong(2, "changes the list", (CUT, "del vector[KEEP:]\n    return unit(vector)"))
wrong(2, "the length of the whole", (CUT, "n = math.sqrt(dot(vector, vector))\n    return [x / n for x in vector[:KEEP]]"))
right(2, "unit twice", (CUT, "return unit(unit(vector)[:KEEP])"))
right(2, "math.hypot", (CUT, "short = vector[:KEEP]\n    return [x / math.hypot(*short) for x in short]"))
right(2, "unpacked", (CUT, "a, b, c, *_ = vector\n    return unit([a, b, c])"))

# ---- Exercise 3
wrong(3, "a dot product", ("return math.sumprod(a, b) / lengths if lengths else 0.0", "return float(math.sumprod(a, b))"))
wrong(3, "no zero check", (" / lengths if lengths else 0.0", " / lengths"))
wrong(3, "no root", ("math.sqrt(math.sumprod(a, a) * math.sumprod(b, b))", "math.sumprod(a, a) * math.sumprod(b, b)"))
wrong(3, "only one length", ("math.sumprod(a, a) * math.sumprod(b, b)", "math.sumprod(b, b)"))
wrong(3, "the size of the opposite", ("return math.sumprod(a, b) / lengths", "return abs(math.sumprod(a, b)) / lengths"))
wrong(3, "worst first", ("(-pair[0], pair[1])", "(pair[0], pair[1])"))
wrong(3, "titles backwards", ("good.sort(key=lambda pair: (-pair[0], pair[1]))", "good.sort(reverse=True)"))
wrong(3, "ties as they come", ("(-pair[0], pair[1])", "-pair[0]"))
wrong(3, "above the floor", ("s >= floor", "s > floor"))
wrong(3, "no floor", (" if s >= floor]", "]"))
wrong(3, "no k", ("good[:k]", "good"))
wrong(3, "not rounded", ("round(s, 2)", "s"))
wrong(3, "rounded too early", ("scored = [(cosine(question, numbers), title)", "scored = [(round(cosine(question, numbers), 2), title)"))
wrong(3, "pairs the other way round", ("(title, round(s, 2))", "(round(s, 2), title)"))
wrong(3, "takes pages out", ("    scored = [", '    pages.pop("An empty page", None)\n    scored = ['))
right(3, "with loops", whole='''import math


def cosine(a, b):
    total = aa = bb = 0
    for x, y in zip(a, b):
        total, aa, bb = total + x * y, aa + x * x, bb + y * y
    if aa == 0 or bb == 0:
        return 0.0
    return total / (aa**0.5 * bb**0.5)


def nearest(question, pages, k, floor):
    out = []
    for title in sorted(pages, key=lambda t: (-cosine(question, pages[t]), t)):
        score = cosine(question, pages[title])
        if score >= floor - 1e-12 and len(out) < k:
            out.append((title, round(score, 2)))
    return out
''')
right(3, "two sorts", ("good.sort(key=lambda pair: (-pair[0], pair[1]))", "good.sort(key=lambda p: p[1])\n    good.sort(key=lambda p: p[0], reverse=True)"))
right(3, "math.dist and hypot", ("math.sqrt(math.sumprod(a, a) * math.sumprod(b, b))", "math.hypot(*a) * math.hypot(*b)"))

# ---- Exercise 4: each fault of the pull request, put back
wrong(4, "looks up any model's hash", ("WHERE passage = ? AND model = ?\"\"\",\n            (id, model)", "WHERE passage = ?\"\"\",\n            (id,)"))
wrong(4, "zeros for a failure", ("            missing += 1  # tomorrow night will try again\n            continue\n", "            vector = [0.0] * KEEP\n"))
wrong(4, "zeros for a failure, and counts it", ("            missing += 1  # tomorrow night will try again\n            continue\n", "            missing += 1\n            vector = [0.0] * KEEP\n"))
wrong(4, "cuts, and doesn't rescale the passages", ("vector = unit(embed(text, model)[:KEEP])", "vector = embed(text, model)[:KEEP]"))
wrong(4, "cuts, and doesn't rescale the question", ("q = unit(embed(question, model)[:KEEP])", "q = embed(question, model)[:KEEP]"))
wrong(4, "rescales and then cuts", ("unit(embed(text, model)[:KEEP])", "unit(embed(text, model))[:KEEP]"))
wrong(4, "searches every model's vectors", ("           WHERE model = ?\"\"\", (model,))", "           \"\"\")"))
wrong(4, "the old floor", ("if score >= floor]", "if score >= 0.80]"))
wrong(4, "no floor", ("\n            if score >= floor]", "]"))
wrong(4, "searches with the new model", ("model, floor = live(db)", "model, floor = 'embed-4', live(db)[1]"))
wrong(4, "one failure stops it all", ("            missing += 1  # tomorrow night will try again\n            continue\n", "            return missing + 1\n"))
wrong(4, "embeds everything every night", ("        if done == (digest(text),):\n            continue\n", ""))
wrong(4, "only what isn't there at all", ("if done == (digest(text),):", "if done:"))
wrong(4, "throws the old vectors out first", ("    missing = 0\n", "    missing = 0\n    db.execute('DELETE FROM vectors WHERE model != ?', (model,))\n"))
wrong(4, "deletes before it embeds", ("        try:\n            vector", "        db.execute('DELETE FROM vectors WHERE passage = ? AND model = ?', (id, model))\n        try:\n            vector"))
wrong(4, "forgets deleted passages", ("SELECT id, vector FROM passages\n           JOIN vectors ON passage = id", "SELECT passage, vector FROM vectors"))
wrong(4, "returns nothing", ("    return missing\n", ""))
wrong(4, "a failure isn't counted", ("            missing += 1  # tomorrow night will try again\n", ""))
wrong(4, "k doesn't count", ("scored[:k]", "scored"))
wrong(4, "switches by itself when it's done", ("    return missing\n", "    if not missing:\n        db.execute('UPDATE live SET model = ?', (model,))\n    return missing\n"))
right(4, "keeps whole vectors in the table, and cuts when it searches", ("vector = unit(embed(text, model)[:KEEP])", "vector = embed(text, model)"), ("json.loads(v))", "unit(json.loads(v)[:KEEP]))"))
right(4, "an upsert, and hashes read in one go", ('''        done = db.execute(
            """SELECT hash FROM vectors
               WHERE passage = ? AND model = ?""",
            (id, model)).fetchone()
        if done == (digest(text),):''', '''        done = dict(db.execute("SELECT passage, hash FROM vectors WHERE model = ?", (model,)))
        if done.get(id) == digest(text):'''), ("""INSERT OR REPLACE INTO vectors
               VALUES (?, ?, ?, ?)""", """INSERT INTO vectors VALUES (?, ?, ?, ?) ON CONFLICT DO UPDATE SET hash = excluded.hash, vector = excluded.vector"""))
right(4, "deletes orphans too", ("    missing = 0\n", "    missing = 0\n    db.execute('DELETE FROM vectors WHERE model = ? AND passage NOT IN (SELECT id FROM passages)', (model,))\n"))

# ---- Exercise 5
wrong(5, "page 0 is no page", ("if page is not None and page in", "if page and page in"))
wrong(5, "page 0 is no page, in quiet", ("if page is None and not", "if not page and not"))
wrong(5, "ignores k", ("results[q][:k]", "results[q]"))
wrong(5, "only the first", ("page in results[q][:k]", "[page] == results[q][:1]"))
wrong(5, "k too many", ("results[q][:k]", "results[q][:k + 1]"))
wrong(5, "fixed and broke the wrong way round", ("fixed, broke = after - before, before - after", "broke, fixed = after - before, before - after"))
wrong(5, "not sorted, a set", ('sorted(fixed)', 'fixed'))
wrong(5, "only luck counts, not which way", ("len(fixed) > len(broke)\n        and by_luck", "by_luck"))
wrong(5, "luck is ignored", ("\n        and by_luck(len(fixed), len(broke)) < 0.05", ""))
wrong(5, "luck of the totals", ("by_luck(len(fixed), len(broke))", "by_luck(len(after), len(before))"))
wrong(5, "a stricter limit", ("< 0.05", "< 0.01"))
wrong(5, "twice as many is enough", ("by_luck(len(fixed), len(broke)) < 0.05", "len(fixed) >= 2 * len(broke)"))
wrong(5, "never_break is ignored", ("        and not broke & set(never_break)\n", ""))
wrong(5, "never_break has to be found", ("not broke & set(never_break)", "set(never_break) <= after"))
wrong(5, "noise is ignored", ("\n        and quiet(new) >= quiet(old)", ""))
wrong(5, "has to be quieter", ("quiet(new) >= quiet(old)", "quiet(new) > quiet(old)"))
wrong(5, "a missing question is not found", whole=answer(5)[: answer(5).index("    for results in")] + "    old = {q: old.get(q, []) for q in questions}\n    new = {q: new.get(q, []) for q in questions}\n" + answer(5)[answer(5).index("    def found"):])
wrong(5, "a KeyError", whole=answer(5)[: answer(5).index("    for results in")] + answer(5)[answer(5).index("    def found"):])
wrong(5, "only looks for what the old one missed", ("for results in (old, new):", "for results in (old,):"))
wrong(5, "an error without a name", ('f"never asked: {question}"', '"a question was never asked"'))
wrong(5, "counts questions without a page as found", ("if page is not None and page in results[q][:k]", "if page in results[q][:k] or (page is None and not results[q])"))
right(5, "with a loop", whole='''def compare(questions, old, new, never_break, k):
    r = {"found_old": 0, "found_new": 0, "fixed": [], "broke": [], "quiet_old": 0, "quiet_new": 0}
    for q in sorted(questions):
        if q not in old or q not in new:
            raise ValueError(q)
        page = questions[q]
        if page is None:
            r["quiet_old"] += old[q] == []
            r["quiet_new"] += new[q] == []
            continue
        a, b = page in old[q][:k], page in new[q][:k]
        r["found_old"] += a
        r["found_new"] += b
        if a != b:
            r["broke" if a else "fixed"].append(q)
    r["switch"] = (r["found_new"] > r["found_old"] and by_luck(len(r["fixed"]), len(r["broke"])) < 0.05 and r["quiet_new"] >= r["quiet_old"]
                   and not any(q in never_break for q in r["broke"]))
    return r
''')
right(5, "counts found instead of fixed", ("len(fixed) > len(broke)", "len(after) > len(before)"))
right(5, "set.isdisjoint", ("not broke & set(never_break)", "broke.isdisjoint(never_break)"))
