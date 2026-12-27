"""Answers to chapter 60's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 60 tries them all."""

# ---- Exercise 1
for n in (0, 40, 80, 120, 201, 400, 1000):
    wrong(1, f"{n} questions", ("QUESTIONS = 160", f"QUESTIONS = {n}"))
for n in (150, 175, 200):
    right(1, f"{n} questions", ("QUESTIONS = 160", f"QUESTIONS = {n}"))

# ---- Exercise 2
A2 = answer(2)
wrong(2, "the key still has the name", ("prompt['text']}", "prompt['name']}"))
wrong(2, "the key has both, so a copy costs a call", ("{prompt['text']}", "{prompt['name']} {prompt['text']}"))
wrong(2, "the run is gone", (" | {run} | ", " | "))
wrong(2, "the question is gone", (" | {question}\"\n", "\"\n"))
wrong(2, "no question in the message", ("no saved answer: {question}", "no saved answer"))
wrong(2, "a ValueError", ("LookupError", "ValueError"))
wrong(2, "never asks without a model, even if it's there", ("    if key not in saved:\n        if model is None:\n            raise LookupError(f\"no saved answer: {question}\")\n", "    if model is None:\n        raise LookupError(f\"no saved answer: {question}\")\n    if key not in saved:\n"))
wrong(2, "saves None and goes on", ("            raise LookupError(f\"no saved answer: {question}\")\n", "            saved[key] = None\n            raise LookupError(f\"no saved answer: {question}\")\n"))
wrong(2, "takes an empty answer for a gap", ("if key not in saved:", "if not saved.get(key):"))
wrong(2, "a tuple can't go into JSON", ("f\"{prompt['text']} | {run} | {question}\"", "(prompt['text'], run, question)"))
wrong(2, "doesn't save it", ("saved[key] = model(prompt[\"text\"], question)", "return model(prompt[\"text\"], question)"))
right(2, "a KeyError is a LookupError", ("LookupError", "KeyError"))
right(2, "try and except", whole='''import json


def ask(model, saved, prompt, run, question):
    key = json.dumps([prompt["text"], run, question])
    try:
        return saved[key]
    except KeyError:
        if model is None:
            raise LookupError("missing: " + question) from None
    saved[key] = answer = model(prompt["text"], question)
    return answer
''')
right(2, "a nested recording", whole='''def ask(model, saved, prompt, run, question):
    key = "\\n".join([question, str(run), prompt["text"]])
    if key in saved:
        return saved[key]
    if model is None:
        raise LookupError(question)
    return saved.setdefault(key, model(prompt["text"], question))
''')

# ---- Exercise 3: each of the pull request's faults, put back
wrong(3, "as it was submitted", whole=unsolved(3))
wrong(3, "no prompt in the key", ("{prompt} | {run} | {question}", "{run} | {question}"))
wrong(3, "no run in the key", ("{prompt} | {run} | {question}", "{prompt} | {question}"))
wrong(3, "no question in the key", ("{prompt} | {run} | {question}", "{prompt} | {run}"))
wrong(3, "saves the whole reply", ('saved[key] = reply["page"]', "saved[key] = reply"), ("saved[key] == page", 'saved[key]["page"] == page'))
wrong(3, "takes only the request out", ('saved[key] = reply["page"]', 'saved[key] = {k: v for k, v in reply.items() if k != "request"}'), ("saved[key] == page", 'saved[key]["page"] == page'))
wrong(3, "a dict with only the page", ('saved[key] = reply["page"]', 'saved[key] = {"page": reply["page"]}'), ("saved[key] == page", 'saved[key]["page"] == page'))
wrong(3, "an error is saved as a wrong answer", ("                continue", "                saved[key] = 0"))
wrong(3, "an error stops everything", ("except Exception", "except KeyError"))
wrong(3, "chooses by the best run", ("return sum(count(", "return max(count("))
wrong(3, "one run", ("range(5)", "range(1)"))
wrong(3, "three runs", ("range(5)", "range(3)"))
wrong(3, "chooses on all 40", ("run, work)", "run, cases)"))
wrong(3, "reports on all 40", ('"kept", kept)', '"kept", cases)'))
wrong(3, "reports on the 25", ('"kept", kept)', '0, work)'))
wrong(3, "of 40", ("{len(kept)}", "{len(cases)}"))
wrong(3, "keeps the first 15 back", ("work, kept = cases[:25], cases[25:]", "work, kept = cases[15:], cases[:15]"))
wrong(3, "keeps 10 back", ("cases[:25], cases[25:]", "cases[:30], cases[30:]"))
wrong(3, "a percentage", ("{right} of {len(kept)} right", "{right / len(kept):.0%} right"))
wrong(3, "doesn't say how many prompts", (', after {len(prompts)} prompts"', '"'))
wrong(3, "the later one of two that are level", ("max(prompts,", "max(reversed(prompts),"))
wrong(3, "tries all of them on the 15 and takes the best", ('right = count(model, saved, best, "kept", kept)', 'right = max(count(model, saved, p, "kept", kept) for p in prompts)'))
wrong(3, "asks the 15 five times", ('right = count(model, saved, best, "kept", kept)', 'right = max(count(model, saved, best, f"kept{i}", kept) for i in range(5))'))
wrong(3, "never writes the recording", ('    repo.write("recording.json", json.dumps(saved))\n', ""))
wrong(3, "never pushes", ("    repo.push()\n", ""))
wrong(3, "pushes twice", ("    repo.push()\n", "    repo.push()\n    repo.push()\n"))
wrong(3, "pushes before the README", ('    repo.write("README.md",', '    repo.push()\n    repo.write("README.md",'), ("    repo.push()\n    return best", "    return best"))
wrong(3, "returns nothing", ("    return best", "    return None"))
wrong(3, "writes the recording before the 15", ('    right = count(model, saved, best, "kept", kept)\n    repo.write("recording.json", json.dumps(saved))\n', '    repo.write("recording.json", json.dumps(saved))\n    right = count(model, saved, best, "kept", kept)\n'))
right(3, "loops, and run 5 for the 15", whole='''import json


def ask(model, saved, prompt, run, question):
    key = json.dumps([prompt, run, question])
    if key not in saved:
        try:
            saved[key] = model.answer(prompt, question)["page"]
        except Exception:
            return None
    return saved[key]


def report(model, prompts, cases, saved, repo):
    totals = {}
    for prompt in prompts:
        totals[prompt] = 0
        for run in range(5):
            for question, page in cases[:-15]:
                if ask(model, saved, prompt, run, question) == page:
                    totals[prompt] += 1
    best = prompts[0]
    for prompt in prompts:
        if totals[prompt] > totals[best]:
            best = prompt
    right = 0
    for question, page in cases[-15:]:
        right += ask(model, saved, best, 5, question) == page
    repo.write("README.md", f"{right} of 15 right on questions kept back, after {len(prompts)} prompts")
    repo.write("recording.json", json.dumps(saved, indent=1))
    repo.push()
    return best
''')
right(3, "the 15 are run 0", ('"kept", kept)', "0, kept)"))
right(3, "sorted by the total", ("max(prompts, key=total)", "sorted(prompts, key=lambda p: -total(p))[0]"))

# ---- Exercise 4
KEY4 = '''        key = (" ".join(sorted(words(question))),
               frozenset(user["groups"]), self.pages.version)
'''
assert KEY4 in answer(4)
wrong(4, "as it was", whole=unsolved(4))
wrong(4, "only the groups", (', self.pages.version)', ')'))
wrong(4, "only the version", ('               frozenset(user["groups"]), self', '               self'))
wrong(4, "by name, so colleagues don't share", ('frozenset(user["groups"])', 'user["name"]'))
wrong(4, "in the order they're listed", ('frozenset(user["groups"])', 'tuple(user["groups"])'))
wrong(4, "only the first group", ('frozenset(user["groups"])', 'user["groups"][0]'))
wrong(4, "how many groups", ('frozenset(user["groups"]), self', 'len(user["groups"]), self'))
wrong(4, "no cache", ("        if found:\n            return found\n", ""))
wrong(4, "the question as it was typed", ('" ".join(sorted(words(question)))', "question"))
wrong(4, "checks the pages of what it found, and still shares it", whole=unsolved(4).replace("        if found:\n", "        seen = self.pages.visible_to(user[\"groups\"])\n        if found and all(n in seen for n in found[\"pages\"]):\n"))
wrong(4, "counts the pages", ("self.pages.version)", "len(self.pages.rows))"))
wrong(4, "a set can't be a key", ("frozenset(", "set("))
right(4, "a sorted tuple", ('frozenset(user["groups"])', 'tuple(sorted(user["groups"]))'))
right(4, "what they may see is the key", whole=unsolved(4).replace('        key = " ".join(sorted(words(question)))\n', '        seen = self.pages.visible_to(user["groups"])\n        key = (frozenset(words(question)), frozenset(seen.items()))\n'))
right(4, "a new cache for each version", (KEY4, '''        if getattr(self, "at", None) != self.pages.version:
            self.cache, self.at = Cache(), self.pages.version
        key = (frozenset(words(question)), frozenset(user["groups"]))
'''))

# ---- Exercise 5
wrong(5, "nothing", whole=unsolved(5))
wrong(5, "commas aren't handled", ("str(number).replace(',', '')", "str(number).split(',')[0]"))
wrong(5, "drops the percent sign", ("return {plain(n) + sign for n, sign in found}", "return {plain(n) for n, sign in found}"))
wrong(5, "names count as numbers", (r'r"(?<![\w.,])(\d[\d,]*(?:\.\d+)?)(%?)(?![^\W_])"', r'r"()(\d[\d,]*(?:\.\d+)?)(%?)"'), ("for n, sign in found", "for _, n, sign in found"))
wrong(5, "only looks before the digits", (r"(%?)(?![^\W_])", "(%?)"))
wrong(5, "only looks after them", (r"(?<![\w.,])", ""))
wrong(5, "percentages are cut off, not rounded", ("round(100 * right / total)", "int(100 * right / total)"))
wrong(5, "no percentages from pairs", ('plain(right), plain(total),\n                        plain(share) + "%"}', 'plain(right), plain(total)}'))
wrong(5, "only the first number of a pair", ("{plain(right), plain(total),", "{plain(right),"))
wrong(5, "one known number is enough", ("bool(said - known(source))", "bool(said) and not said & known(source)"))
wrong(5, "a missing source is a crash or an empty list", ('        return ["no source"]', "        return []"))
wrong(5, "MINE with capitals doesn't count", ("strip(\".,;:()\").lower()", 'strip(".,;:()")'))
wrong(5, "a comma after the word", ('w.strip(".,;:()").lower()', "w.lower()"))
wrong(5, "looks inside words", ("bool(words & MINE)", "any(m in text.lower() for m in MINE)"))
wrong(5, "only the first word", ("for w in text.split()}", "for w in text.split()[:1]}"))
wrong(5, "helped is good enough", (' and source["role"] != "built"', ' and source["role"] not in ("built", "helped")'))
wrong(5, "stops at the first doubt", ("return [name for name, true in tests if true]", "return [name for name, true in tests if true][:1]"))
wrong(5, "leaves out claims without doubts", whole=answer(5).replace("""            for c in claims]""", """            for c in claims if doubt(c["text"], sources.get(c["source"]))]"""))
wrong(5, "public the wrong way round", ('not source["public"]', 'source["public"]'))
wrong(5, "in another order", whole=answer(5).replace('        ("not public", not source["public"]),\n', "").replace("    ]\n    return [name", '        ("not public", not source["public"]),\n    ]\n    return [name'))
right(5, "word by word, without a clever pattern", whole='''MINE = {"built", "designed", "led", "owned", "wrote"}


def doubts(claims, sources):
    result = []
    for claim in claims:
        source = sources.get(claim["source"])
        if not source:
            result.append(["no source"])
            continue
        known = set()
        for n in source["numbers"]:
            n = str(n)
            known.add((float(n.strip("%")), n.endswith("%")))
        for a, b in source["counts"]:
            known |= {(a, False), (b, False), (round(100 * a / b), True)}
        said, mine = set(), False
        for word in text_words(claim["text"]):
            mine = mine or word.lower() in MINE
            percent = word.endswith("%")
            try:
                said.add((float(word.strip("$%").replace(",", "")), percent))
            except ValueError:
                pass
        found = []
        if not source["public"]:
            found.append("not public")
        if not said:
            found.append("nothing to check")
        if not said <= known:
            found.append("number")
        if mine and source["role"] != "built":
            found.append("your part")
        result.append(found)
    return result


def text_words(text):
    return [w.strip(".,;:()") for w in text.split()]
''')
right(5, "other percentages, by format", ("share = round(100 * right / total)", 'share = f"{right / total:.0%}"[:-1]'))
