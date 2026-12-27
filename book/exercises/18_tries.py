"""Answers to chapter 18's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 18 tries them all."""

# ---- Exercise 1
for n in (0, 900, 1_800, 2_599, 4_200, 9_000, 20_000):
    wrong(1, f"a limit of {n}", ("LIMIT = 3_000", f"LIMIT = {n}"))
for n in (2_600, 3_500, 4_199):
    right(1, f"a limit of {n}", ("LIMIT = 3_000", f"LIMIT = {n}"))

# ---- Exercise 2
W = 'waiting = [e for e in steps if e.get("result", "") is None]'
R = "rest = [e for e in steps if e not in waiting]"
wrong(2, "an empty result is taken for a question", (W, 'waiting = [e for e in steps if not e.get("result")]'))
wrong(2, "the summary is taken for a question", (W, 'waiting = [e for e in steps if e.get("result") is None]'))
wrong(2, "the summary covers it as well", (R, "rest = steps"))
wrong(2, "after the summary", ('*waiting, summary', 'summary, *waiting'))
wrong(2, "before the pins", ("[*pins, *waiting,", "[*waiting, *pins,"))
wrong(2, "only the first question", ("*waiting, s", "*waiting[:1], s"))
wrong(2, "only the last question", ("*waiting, s", "*waiting[-1:], s"))
wrong(2, "looks in the whole chat", (W, 'waiting = [e for e in chat if e.get("result", "") is None]'))
wrong(2, "keeps five instead", ("keep=3", "keep=5"))
wrong(2, "told in words", ("[*pins, *waiting,", '[*pins, *[{"user": e["call"]} for e in waiting],'))
wrong(2, "never summarises", ("*waiting, summary", "*waiting, *rest"))
right(2, "a loop", whole='''def compact(chat, summarise, keep=3):
    pins, waiting, rest = [], [], []
    for entry in chat[:-keep]:
        if "user" in entry:
            pins.append(entry)
        elif "result" in entry and entry["result"] is None:
            waiting.append(entry)
        else:
            rest.append(entry)
    return pins + waiting + [{"summary": summarise(rest)}] + chat[-keep:]
''')
right(2, "by the call", (W, 'waiting = [e for e in steps if "call" in e and e["result"] is None]'))
right(2, "rest by its own rule", (R, 'rest = [e for e in steps if e.get("result", "") is not None]'))

# ---- Exercise 3
wrong(3, "one off at the limit", ("tokens(text) <= limit", "tokens(text) < limit"))
wrong(3, "writes over the old file", ("while used in files", "while False"))
wrong(3, "stops at -2", ("while used in files:", "if used in files:"))
wrong(3, "names the wrong file", ("saved in {used}", "saved in {name}"))
wrong(3, "saves the note's lines", ("files[used] = text", "files[used] = text[:8000]"))
wrong(3, "doesn't cut the lines", ("{line[:100]}", "{line}"))
wrong(3, "no count of errors", ('f"{len(bad)} ERROR lines. The first of them:", ', ""))
wrong(3, "counts what it shows", ("{len(bad)} ERROR", "{len(bad[:5])} ERROR"))
wrong(3, "shows all of them", ("*bad[:5]", "*bad"))
wrong(3, "shows the last five", ("*bad[:5]", "*bad[-5:]"))
wrong(3, "counts lines from 0", ("enumerate(text.splitlines(), 1)", "enumerate(text.splitlines())"))
wrong(3, "no last line", ("        lines[-1],\n", ""))
wrong(3, "looks for ERROR after cutting", ("if \"ERROR\" in whole", "if \"ERROR\" in line"))
wrong(3, "says only that it's saved", whole='''def tokens(text):
    return len(text) // 4


def shorten(name, text, files, limit=2_000):
    if tokens(text) <= limit:
        return text
    files[name] = text
    return f"[saved in {name}]"
''')
wrong(3, "the first 8,000 letters", whole='''def tokens(text):
    return len(text) // 4


def shorten(name, text, files, limit=2_000):
    return text[:limit * 4]
''')
right(3, "in another order, with commas", whole='''from itertools import count


def tokens(text):
    return len(text) // 4


def shorten(name, text, files, limit=2_000):
    if tokens(text) > limit:
        free = next(c for c in (name if n == 1 else f"{name}-{n}" for n in count(1)) if c not in files)
        files[free] = text
        rows = text.split("\\n")
        errors = [i for i, row in enumerate(rows) if "ERROR" in row]
        show = sorted({0, len(rows) - 1, *errors[:5]})
        body = "\\n".join(f"{i + 1}: {rows[i][:100]}" for i in show)
        return f"{len(rows):,} lines are in {free}, and {len(errors):,} say ERROR.\\n{body}"
    return text
''')

# ---- Exercise 4
CLEAR = 'if len(entry.get("result") or "") > 2_000:'
wrong(4, "cleared with no copy", ("entry[\"result\"] = save(files, entry)", 'entry["result"] = "[cleared to save tokens]"'))
wrong(4, "clears a question that's open", (CLEAR, 'if tokens(entry) > 500 and "result" in entry:'), ("save(files, entry)", 'save(files, {"result": entry["result"] or ""})'))
wrong(4, "clears what a person typed", (CLEAR + '\n            entry["result"] = save(files, entry)', 'if tokens(entry) > 500 and (entry.get("result") or "user" in entry):\n            key = "user" if "user" in entry else "result"\n            entry[key] = save(files, {"result": entry[key]})'))
wrong(4, "clears the last three too", ('for entry in chat["history"][:-KEEP]:', 'for entry in chat["history"]:'))
wrong(4, "nothing pinned", ('chat["pins"] += typed', "pass"))
wrong(4, "pins replaced", ('chat["pins"] += typed', 'chat["pins"] = typed'))
wrong(4, "pins in front", ('chat["pins"] += typed', 'chat["pins"] = typed[::-1] + chat["pins"]'))
wrong(4, "typed text pinned and summarised", ('done = [e for e in steps if e["result"] is not None]', 'done = [e for e in old if e.get("result", "") is not None]'))
wrong(4, "questions are summarised", ("waiting + chat", "chat"))
wrong(4, "questions kept and summarised", ('done = [e for e in steps if e["result"] is not None]', "done = list(steps)"))
wrong(4, "the last summary is forgotten", ('if chat["summary"]:', "if False:"))
wrong(4, "the last summary goes in last", ("done.insert(0, ", "done.append("))
wrong(4, "summaries pile up", ('chat["summary"] = summary', 'chat["summary"] += summary'))
wrong(4, "any summary will do", ("good = not problems(summary, done)", "good = True"))
wrong(4, "only checks that it isn't empty", ("good = not problems(summary, done)", "good = bool(summary.strip())"))
wrong(4, "a failed call stops the job", ("except Exception:", "except KeyboardInterrupt:"))
wrong(4, "pins before it knows", ("        try:\n", '        chat["pins"] += typed\n        try:\n'), ('            chat["pins"] += typed\n', ""))
wrong(4, "cuts before it knows", ("        try:\n", '        chat["history"] = waiting + chat["history"][-KEEP:]\n        try:\n'))
wrong(4, "sends it, however big", ("if size(chat) > TRIGGER:\n                raise", "if False:\n                raise"))
wrong(4, "the pins aren't sent", ('*chat["pins"], ', ""))
wrong(4, "the summary comes before the pins", ('*chat["pins"], chat["summary"],', 'chat["summary"], *chat["pins"],'))
wrong(4, "summarises at every step", ("    if size(chat) > TRIGGER:\n        old", "    if True:\n        old"))
right(4, "works on a new history", ('chat["history"] = waiting + chat["history"][-KEEP:]', 'recent = chat["history"][-KEEP:]\n            chat["history"] = [*waiting, *recent]'))
right(4, "leaves early", ("        if good:\n", '        if not good:\n            return [chat["goal"], *chat["pins"], chat["summary"], *chat["history"]]\n        if good:\n'))
right(4, "no blank summary in the request", ('chat["summary"],\n            *chat["history"]]', '*filter(None, [chat["summary"]]),\n            *chat["history"]]'))

# ---- Exercise 5
wrong(5, "no copy", ("copy.deepcopy(chat)", "chat"))
wrong(5, "a flat copy", ("copy.deepcopy(chat)", "list(chat)"))
wrong(5, "an error stops it", ("except Exception:", "except KeyboardInterrupt:"))
wrong(5, "an error counts as kept", ("except Exception:\n                    continue", "except Exception:\n                    kept[place, door] += 1\n                    continue"))
wrong(5, "the end is before the last", ('"end": len(chat)}', '"end": len(chat) - 1}'))
wrong(5, "the middle is always 5", ("len(chat) // 2", "5"))
wrong(5, "both doors are a person", ('if door == "file":', "if False:"))
wrong(5, "looks only at what people typed", ('for text in entry.values()', 'for text in [entry.get("user", "")]'))
wrong(5, "looks in the printed list", ("any(\n                    rule in str(text) for entry in after\n                    for text in entry.values())", "rule in str(after)"))
wrong(5, "any word will do", ("rule in str(text)", '"legal hold" in str(text)'))
wrong(5, "looks at its own copy", ("for entry in after", "for entry in mine"))
wrong(5, "yes or no, not a count", ("kept[place, door] += any(", "kept[place, door] = any("))
wrong(5, "the usual 30", whole=answer(5)[: answer(5).index("def chats_needed")] + "def chats_needed(loss):\n    return 30\n")
wrong(5, "three over the loss", whole=answer(5)[: answer(5).index("def chats_needed")] + "def chats_needed(loss):\n    return round(3 / loss)\n")
wrong(5, "one too few", ("    return n\n", "    return max(1, n - 1)\n"))
right(5, "with logarithms", whole=answer(5)[: answer(5).index("def chats_needed")] + "def chats_needed(loss):\n    if loss >= 1:\n        return 1\n    return math.ceil(math.log(0.05) / math.log(1 - loss))\n")
right(5, "builds the chat by slicing", ('mine.insert(at, dict(planted))', 'mine = mine[:at] + [dict(planted)] + mine[at:]'))
right(5, "joins the text", ("any(\n                    rule in str(text) for entry in after\n                    for text in entry.values())", 'rule in "\\n".join(str(t) for e in after for t in e.values())'))
