"""Answers to chapter 17's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 17 tries them all."""

# ---- Exercise 1
for n in (0, 1, 2, 4, 5, 6, -1, -2):
    wrong(1, f"after {n}", ("MARK_AFTER = 3", f"MARK_AFTER = {n}"))

# ---- Exercise 2
SORTED, DUMPS = '    ordered = sorted(tools, key=lambda tool: tool["name"])\n', 'json.dumps(ordered, sort_keys=True)'
wrong(2, "only the tools", (", sort_keys=True", ""))
wrong(2, "only the keys", (SORTED, "    ordered = tools\n"))
wrong(2, "sorts the caller's list", (SORTED, '    tools.sort(key=lambda tool: tool["name"])\n    ordered = tools\n'))
wrong(2, "a set of names", (SORTED, '    ordered = [t for name in {t["name"] for t in tools} for t in tools if t["name"] == name][::-1]\n'))
wrong(2, "sorted by description length", ('tool["name"])', 'len(tool["description"]))'))
wrong(2, "only the outer keys", (DUMPS, 'json.dumps([dict(sorted(t.items())) for t in ordered])'))
wrong(2, "names only", (DUMPS, 'json.dumps([t["name"] for t in ordered])'))
wrong(2, "backwards", ('tool["name"])', 'tool["name"], reverse=True)'))
wrong(2, "the rules first", (DUMPS + ' + "\\n" + rules', 'rules + "\\n" + ' + DUMPS))
wrong(2, "loses the rules", (' + "\\n" + rules', ''))
wrong(2, "a list of tuples", (DUMPS, 'json.dumps(sorted(str(t) for t in ordered))'))
right(2, "sorts the text of each", (SORTED, '    ordered = sorted(tools, key=lambda t: (t["name"], len(t)))\n'))
right(2, "indented", ("sort_keys=True", "sort_keys=True, indent=2"))
right(2, "a dict by name", (SORTED, '    by_name = {t["name"]: t for t in tools}\n    ordered = [by_name[n] for n in sorted(by_name)]\n'))

# ---- Exercise 3
SAME = "if n >= len(after) or after[n][1] != text:"
wrong(3, "never looks", (SAME, "if False:"))
wrong(3, "by place", ("before, after = blocks(old), blocks(new)", "before, after = blocks(old), dict(blocks(new))"), (SAME, "if after.get(place) != text:"))
wrong(3, "== on the blocks", ("json.dumps(block))", "block)"))
wrong(3, "sorts the keys", ("json.dumps(block)", "json.dumps(block, sort_keys=True)"))
wrong(3, "zip stops early", whole='''import json


def first_change(old, new):
    def blocks(request):
        return [(f"{part}[{i}]", json.dumps(block)) for part in ("tools", "system", "messages") for i, block in enumerate(request[part])]

    for (place, text), (_, other) in zip(blocks(old), blocks(new)):
        if text != other:
            return place
    return None
''')
wrong(3, "crashes on a shorter list", (SAME, "if after[n][1] != text:"))
wrong(3, "system first", ('("tools", "system", "messages")', '("system", "tools", "messages")'))
wrong(3, "no system", ('("tools", "system", "messages")', '("tools", "messages")'))
wrong(3, "the last change", ("            return place\n    return None", "            found = place\n    return locals().get('found')"))
wrong(3, "the place in the new one", ("            return place\n", "            return after[n][0] if n < len(after) else None\n"))
wrong(3, "extra messages count", ("    return None", "    return None if len(before) == len(after) else 'messages'"))
wrong(3, "counts from 1", ("enumerate(request[part])", "enumerate(request[part], 1)"))
right(3, "part by part", whole='''import json


def first_change(old, new):
    for part in ("tools", "system", "messages"):
        a, b = [[json.dumps(x) for x in r[part]] for r in (old, new)]
        for i, text in enumerate(a):
            if i >= len(b) or b[i] != text:
                return f"{part}[{i}]"
        if part != "messages" and len(b) > len(a):
            return {"tools": "system[0]", "system": "messages[0]"}[part]
    return None
''')
right(3, "zip_longest", whole='''import json
from itertools import zip_longest


def flat(request):
    for part in ("tools", "system", "messages"):
        for i, block in enumerate(request[part]):
            yield f"{part}[{i}]", json.dumps(block)


def first_change(old, new):
    for a, b in zip_longest(flat(old), flat(new)):
        if a is None:
            return None
        if b is None or a[1] != b[1]:
            return a[0]
''')

# ---- Exercise 4: each fault of the pull request, put back by itself
wrong(4, "the time in the system prompt", ('model.ask(**job["front"], ', 'model.ask(tools=job["front"]["tools"], system=f"It is {clock.now()}. " + rules, '))
wrong(4, "only the date in the system prompt", ('model.ask(**job["front"], ', 'model.ask(tools=job["front"]["tools"], system=f"Today is {today}. " + job["front"]["system"], '))
wrong(4, "the date in the front, once", ('"system": rules}', '"system": f"Today is {clock.now():%d %B %Y}. " + rules}'), ('        add_rule(job, f"Today is {today}.")\n', ''))
wrong(4, "the front is built each time", ('    if job["front"] is None:\n', '    if True:\n'))
wrong(4, "the tools as they come", ("sorted(tools)", "tools"))
wrong(4, "a set of names", ("sorted(tools)", "set(tools)"))
wrong(4, "keeps the last 30", ('messages=job["messages"])', 'messages=job["messages"][-30:])'))
wrong(4, "keeps the goal and the last 30", ('messages=job["messages"])', 'messages=job["messages"][:1] + job["messages"][1:][-30:])'))
wrong(4, "the withdrawn tool leaves the list", ('model.ask(**job["front"], ', 'model.ask(tools=[t for t in job["front"]["tools"] if t["name"] not in job["withdrawn"]], system=job["front"]["system"], '))
wrong(4, "doesn't refuse", ('if name in job["withdrawn"]:', 'if False:'))
wrong(4, "refuses with a crash", ('        result = {"error": f"{name} has been withdrawn"}\n', '        raise PermissionError(name)\n'))
wrong(4, "refuses and says nothing", ('        result = {"error": f"{name} has been withdrawn"}\n', '        return\n'))
wrong(4, "withdraws without telling", ('    add_rule(job, f"{name} has been withdrawn. Don\'t use it.")\n', ''))
wrong(4, "the date at every step", ('if job["told"] != today:', 'if True:'))
wrong(4, "the date only once", ('if job["told"] != today:', 'if job["told"] is None:'))
wrong(4, "the date is never said", ('        add_rule(job, f"Today is {today}.")\n', ''))
wrong(4, "the date goes in and out again", ('        add_rule(job, f"Today is {today}.")\n        job["told"] = today\n    reply = model.ask(**job["front"], messages=job["messages"])', '        job["told"] = today\n    reply = model.ask(**job["front"], messages=job["messages"] + [{"role": "system", "content": f"Today is {today}."}])'))
wrong(4, "only the day of the month", ('if job["told"] != today:', 'if job["told"] != clock.now().day:'), ('job["told"] = today', 'job["told"] = clock.now().day'))
wrong(4, "the rule goes first", ('job["messages"].append({"role": "system", "content": text})', 'job["messages"].insert(1, {"role": "system", "content": text})'))
wrong(4, "the rule as a user", ('"role": "system", "content": text', '"role": "user", "content": text'))
wrong(4, "a set that can't be saved", ('"withdrawn": []', '"withdrawn": set()'), ('.append(name)', '.add(name)'))
wrong(4, "a front outside the job", ('job["front"] is None', '"tools" not in FRONT'), ('        job["front"] = {"tools": offered, "system": rules}', '        FRONT.update(tools=offered, system=rules)'), ('**job["front"]', '**FRONT'), ("import json\n", "import json\nFRONT = {}\n"))
right(4, "sorts the schemas", ('[tools[name].schema for name in sorted(tools)]', 'sorted((t.schema for t in tools.values()), key=lambda s: s["name"])'))
right(4, "the front as text", ('job["front"] = {"tools": offered, "system": rules}', 'job["front"] = json.dumps({"tools": offered, "system": rules})'), ('**job["front"]', '**json.loads(job["front"])'))
right(4, "looks for the last note", ('    if job["told"] != today:\n        add_rule(job, f"Today is {today}.")\n        job["told"] = today\n', '    said = [m["content"] for m in job["messages"] if m["role"] == "system" and str(m["content"]).startswith("Today is")]\n    if not said or today not in said[-1]:\n        add_rule(job, f"Today is {today}.")\n'))

# ---- Exercise 5
wrong(5, "the first request is waste", ("if old is None or row", "old = old or {'tokens': row['tokens'], 'at': row['at']}\n        if row"))
wrong(5, "the row before, whatever job", ('before.get(row["job"])', 'before.get("last")'), ('before[row["job"]] = row', 'before["last"] = row'))
wrong(5, "expired comes first", ('if not row["same_start"]:\n            cause = "changed"\n        elif row["at"] - old["at"] >= lasts:\n            cause = "expired"', 'if row["at"] - old["at"] >= lasts:\n            cause = "expired"\n        elif not row["same_start"]:\n            cause = "changed"'))
wrong(5, "more than, not at least", ('>= lasts', '> lasts'))
wrong(5, "five minutes, always", ('>= lasts', '>= 5'), ('read"] >= old["tokens"]', 'read"] >= old["tokens"] and False'))
wrong(5, "all that wasn't read", ('(old["tokens"] - row["read"])', '(row["tokens"] - row["read"])'))
wrong(5, "at the full price", ('* 2.30 /', '* 2.50 /'))
wrong(5, "only when nothing was read", ('row["read"] >= old["tokens"]', 'row["read"] > 0'))
wrong(5, "counts the misses", ('+ extra\n        by_job', '+ 1\n        by_job'))
wrong(5, "the job with the most misses", ('by_job.get(row["job"], 0) + extra', 'by_job.get(row["job"], 0) + 1'))
wrong(5, "the dearest job", ('        old = before', '        by_job[row["job"]] = by_job.get(row["job"], 0) + row["tokens"]\n        old = before'), ('        by_job[row["job"]] = by_job.get(row["job"], 0) + extra\n', ''))
wrong(5, "the mean of the rates", ('round(read / sent, 3) if sent', 'round(sum(r["read"] / r["tokens"] for r in rows) / len(rows), 3) if sent'))
wrong(5, "divides by nothing", (' if sent else None', ''))
wrong(5, "rounds each one", ('/ 1e6\n        wasted', '/ 1e6\n        extra = round(extra, 2)\n        wasted'))
wrong(5, "every cause is listed", ("before, wasted, by_job = {}, {}, {}", 'before, wasted, by_job = {}, {"changed": 0, "expired": 0, "unknown": 0}, {}'))
wrong(5, "no unknown", ('cause = "unknown"', 'continue'))
wrong(5, "the last row is never moved on", ('before[row["job"]] = row', 'before.setdefault(row["job"], row)'))
right(5, "job by job", whole='''from collections import defaultdict


def report(rows, lasts):
    jobs = defaultdict(list)
    for row in rows:
        jobs[row["job"]].append(row)
    wasted, per_job = defaultdict(float), defaultdict(float)
    for job, mine in jobs.items():
        for old, row in zip(mine, mine[1:]):
            lost = max(0, old["tokens"] - row["read"]) * 2.3e-6
            if lost:
                late = row["at"] - old["at"] >= lasts
                cause = "expired" if late and row["same_start"] else "unknown" if row["same_start"] else "changed"
                wasted[cause] += lost
                per_job[job] += lost
    sent, read = sum(r["tokens"] for r in rows), sum(r["read"] for r in rows)
    return {"hit_rate": round(read / sent, 3) if rows else None, "dollars": round(read * 2e-7 + (sent - read) * 2.5e-6, 2),
            "wasted": {k: round(v, 2) for k, v in wasted.items()}, "worst": max(per_job, key=per_job.get, default=None)}
''')
