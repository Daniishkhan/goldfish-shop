"""Answers to chapter 10's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 10 tries them all."""

# ---- Exercise 1
for n in (30, 44, 47, 60, 61, 119, 120, 0):
    wrong(1, f"a limit of {n}", ("LIMIT = 55", f"LIMIT = {n}"))
for n in (48, 50, 59):
    right(1, f"a limit of {n}", ("LIMIT = 55", f"LIMIT = {n}"))
wrong(1, "one try", ("LIMIT = 55", "LIMIT = 30"), ("TRIES = 2", "TRIES = 1"))

# ---- Exercise 2
KNOWN = "(Refused, ConnectionRefusedError)"
LOOKUP = '    if not changes:\n        return "not done"\n'
wrong(2, "forgets about lookups", (LOOKUP, ""))
wrong(2, "all connection errors", (KNOWN, "(Refused, ConnectionError)"))
wrong(2, "only Refused", (KNOWN, "Refused"))
wrong(2, "Refused and time", (KNOWN, "(Refused, TimeoutError)"))
wrong(2, "refused, and reset too", (KNOWN, "(Refused, ConnectionRefusedError, ConnectionResetError)"))
wrong(2, "never sure", (KNOWN, "()"))
wrong(2, "always unsure about lookups that time out", (LOOKUP, '    if isinstance(error, TimeoutError):\n        return "don\'t know"\n' + LOOKUP))
wrong(2, "OSError, the grandparent", (KNOWN, "(Refused, OSError)"))
wrong(2, "names the unsure ones, and lets new ones through", whole='''class Refused(Exception):
    pass


def what_to_say(error, changes):
    if changes and isinstance(error, (TimeoutError, ConnectionResetError)):
        return "don't know"
    return "not done"
''')
wrong(2, "names more of them", whole='''class Refused(Exception):
    pass


def what_to_say(error, changes):
    if isinstance(error, ConnectionRefusedError):
        return "not done"
    if changes and isinstance(error, (TimeoutError, ConnectionError, RuntimeError)):
        return "don't know"
    return "not done"
''')
right(2, "one line", (LOOKUP, ""), (f"isinstance(error, {KNOWN})", f"not changes or isinstance(error, {KNOWN})"))
right(2, "a match", whole='''class Refused(Exception):
    pass


def what_to_say(error, changes):
    match error:
        case Refused() | ConnectionRefusedError():
            return "not done"
        case _ if changes:
            return "don't know"
    return "not done"
''')
right(2, "by its type", (f"isinstance(error, {KNOWN})", f"type(error) in {KNOWN}"))

# ---- Exercise 3
wrong(3, "shows the claim", ("        if name in OURS:\n            continue\n", ""))
wrong(3, "everything is required", ("        if p.default is p.empty:\n            required.append(name)", "        required.append(name)"))
wrong(3, "a falsy default counts as none", ("if p.default is p.empty", "if p.default is p.empty or not p.default"))
wrong(3, "the raw docstring", ("inspect.getdoc(function)", "function.__doc__"))
wrong(3, "the first line of the docstring", ("inspect.getdoc(function)", 'inspect.getdoc(function).split("\\n")[0]'))
wrong(3, "a choice without its type", ('{"type": "string",\n                                "enum": choices}', '{"enum": choices}'))
wrong(3, "a choice as a tuple", ("list(get_args(p.annotation))", "get_args(p.annotation)"))
wrong(3, "a choice is only a string", ('{"type": "string",\n                                "enum": choices}', '{"type": "string"}'))
wrong(3, "isinstance, so True is a number", ('KINDS.get(type(value)) != wanted["type"]', 'not isinstance(value, {v: k for k, v in KINDS.items()}[wanted["type"]])'))
wrong(3, "truth in place of presence", ("if name not in given:", "if not given.get(name):"))
wrong(3, "extra inputs pass", ("            return f\"there's no input called {name}\"", "            continue"))
wrong(3, "types aren't checked", ('KINDS.get(type(value)) != wanted["type"]', "False"))
wrong(3, "choices aren't checked", ('value not in wanted.get("enum", [value])', "False"))
wrong(3, "nothing is missing", ("if name not in given:", "if False:"))
wrong(3, "doesn't say which", ('f"{name} is missing"', '"an input is missing"'))
wrong(3, "returns True and False", ('f"{name} is missing"', "False"), ("    return None\n", "    return True\n"))
wrong(3, "says which, without a sentence", ("    return None\n", '    return ""\n'))
wrong(3, "a claim from the model is let through", ("        if wanted is None:", "        if name in OURS:\n            continue\n        if wanted is None:"))
wrong(3, "knows one function", ('"name": function.__name__', '"name": "book_visit"'), ("inspect.signature(function)", "inspect.signature(book_visit)"))
right(3, "looks at the hints with get_type_hints", ("        if get_origin(p.annotation) is Literal:", "        from typing import get_type_hints\n        hint = get_type_hints(function)[name]\n        if get_origin(hint) is Literal:"))
right(3, "extra inputs first", whole='''import inspect
from typing import Literal, get_args, get_origin

OURS = {"claim"}
KINDS = {int: "integer", str: "string", bool: "boolean"}


def shape(hint):
    if get_origin(hint) is Literal:
        return dict(enum=[*get_args(hint)], type="string")
    return dict(type=KINDS[hint])


def describe(f):
    ps = {n: p for n, p in inspect.signature(f).parameters.items() if n not in OURS}
    return dict(name=f.__name__, description=inspect.getdoc(f), input_schema=dict(
        type="object", properties={n: shape(p.annotation) for n, p in ps.items()},
        required=[n for n, p in ps.items() if p.default is inspect.Parameter.empty]))


def problem(f, given):
    schema = describe(f)["input_schema"]
    extra = given.keys() - schema["properties"].keys()
    if extra:
        return "I don't know " + ", ".join(extra)
    missing = [n for n in schema["required"] if n not in given]
    if missing:
        return "please send " + " and ".join(missing)
    for n, v in given.items():
        want = schema["properties"][n]
        if type(v) not in KINDS or KINDS[type(v)] != want["type"] or "enum" in want and v not in want["enum"]:
            return f"{n}: {v!r} doesn't fit {want}"
''')
right(3, "the checks in another order", ('''    for name in schema["required"]:
        if name not in given:
            return f"{name} is missing"
''', ""), ("    return None\n", '''    for name in schema["required"]:
        if name not in given:
            return f"Please send {name}."
    return None
'''))

# ---- Exercise 4. First each of the pull request's six faults, put back into the right answer
wrong(4, "fault 1: the model's claim wins", ('{**ask["input"], "claim": claim}', '{"claim": claim, **ask["input"]}'))
wrong(4, "fault 2: the key is the request's id", ("f\"{ask['name']}-{claim}\"", 'ask["id"]'))
wrong(4, "fault 3: failed, for everything", ("        if tool.changes:\n            return result(ask, UNKNOWN)\n        return result(ask, f\"The lookup", "        return result(ask, f\"The lookup"))
wrong(4, "fault 3b: only a time limit is unknown", ("        if tool.changes:\n            return result(ask, UNKNOWN)", "        if tool.changes and isinstance(error, TimeoutError):\n            return result(ask, UNKNOWN)"))
wrong(4, "fault 4: unknown tools are dropped", ("        tool = TOOLS.get(ask[\"name\"])\n", "        if ask[\"name\"] not in TOOLS:\n            continue\n        tool = TOOLS.get(ask[\"name\"])\n"))
LOOP = answer(4)[answer(4).index("    stopped = False\n"):]
wrong(4, "fault 5: the changes go together as well", ("(changes if changing else lookups)", "(lookups)"))
wrong(4, "fault 5b: the changes together, after the lookups", (LOOP, "    return results + desk.together([lambda ask=ask: one(ask, claim, desk) for ask in changes])\n"))
wrong(4, "fault 6: paired by position", ('''    results = desk.together(
        [lambda ask=ask: one(ask, claim, desk)
         for ask in lookups])
''', '''    texts = desk.together(
        [lambda ask=ask: one(ask, claim, desk)
         for ask in lookups])
    results = [{**r, "tool_use_id": a["id"]} for a, r in zip(lookups, texts)]
'''))
wrong(4, "later: no is_error", ('        "is_error": not ok,\n', ""), ('done["is_error"]', "False"))
wrong(4, "is_error the wrong way round", ('"is_error": not ok', '"is_error": ok'), ('stopped = done["is_error"]', 'stopped = not done["is_error"]'))
wrong(4, "the key is the claim", ("f\"{ask['name']}-{claim}\"", 'str(claim)'))
wrong(4, "the key is the tool", ("f\"{ask['name']}-{claim}\"", "ask['name']"))
wrong(4, "the key has the inputs in it", ("f\"{ask['name']}-{claim}\"", "f\"{ask['name']}-{claim}-{ask['input']}\""))
wrong(4, "doesn't stop after a change that isn't done", ('stopped = done["is_error"]', "stopped = False"))
wrong(4, "stops only after a no", ('stopped = done["is_error"]', 'stopped = done["content"].startswith("Not done")'))
wrong(4, "stops only when it's unsure", ('stopped = done["is_error"]', 'stopped = done["content"] == UNKNOWN'))
wrong(4, "stops, and says nothing about the rest", ("            results.append(result(ask, SKIPPED))\n            continue", "            break"))
wrong(4, "a skipped change is ok", ("result(ask, SKIPPED)", "result(ask, SKIPPED, ok=True)"))
wrong(4, "a clear no is unknown", ("    except Refused as error:\n        return result(ask, f\"Not done: {error}\")\n", ""))
wrong(4, "a no without its reason", ('f"Not done: {error}"', '"Not done"'))
wrong(4, "every error is unknown, lookups too", ("        if tool.changes:\n            return result(ask, UNKNOWN)", "        if True:\n            return result(ask, UNKNOWN)"))
wrong(4, "no check for what's missing", ("    if wrong := problem(ask):\n        return result(ask, wrong)\n    tool", "    if ask[\"name\"] not in TOOLS:\n        return result(ask, problem(ask))\n    tool"))
wrong(4, "bad requests are answered before the changes, and don't stop them", ("    for ask in asks:\n", "    early = [result(ask, problem(ask)) for ask in asks if problem(ask)]\n    asks = [ask for ask in asks if not problem(ask)]\n    for ask in asks:\n"), ("    return results\n", "    return results + early\n"))
wrong(4, "the changes first", ("    results = desk.together(\n        [lambda ask=ask: one(ask, claim, desk)\n         for ask in lookups])\n", "    results = []\n"), ("    return results\n", "    results += desk.together(\n        [lambda ask=ask: one(ask, claim, desk)\n         for ask in lookups])\n    return results\n"))
wrong(4, "a failed lookup stops the changes", ("    stopped = False\n", "    stopped = any(r[\"is_error\"] for r in results)\n"))
wrong(4, "always one after another", ("    results = desk.together(\n        [lambda ask=ask: one(ask, claim, desk)\n         for ask in lookups])\n", "    results = [one(ask, claim, desk) for ask in lookups]\n"))
wrong(4, "together, but one at a time", ("    results = desk.together(\n        [lambda ask=ask: one(ask, claim, desk)\n         for ask in lookups])\n", "    results = [r for ask in lookups for r in desk.together([lambda ask=ask: one(ask, claim, desk)])]\n"))
wrong(4, "the lambda that forgets which one", ("lambda ask=ask:", "lambda:"))
wrong(4, "changes sorted by name", ("    for ask in changes:\n", "    for ask in sorted(changes, key=lambda a: a[\"name\"]):\n"))
right(4, "a dict by id", ("    results = desk.together(\n        [lambda ask=ask: one(ask, claim, desk)\n         for ask in lookups])\n", "    by_id = {r[\"tool_use_id\"]: r for r in desk.together([lambda a=a: one(a, claim, desk) for a in lookups])}\n    results = [by_id[a[\"id\"]] for a in lookups]\n"))
right(4, "checks first, and remembers", whole='''from functools import partial


def one(ask, claim, desk):
    ok, text = False, problem(ask)
    if not text:
        tool = TOOLS[ask["name"]]
        extra = {"key": ask["name"] + "-" + str(claim)} if tool.changes else {}
        try:
            ok, text = True, tool.run(desk, **(ask["input"] | {"claim": claim} | extra))
        except Refused as no:
            text = str(no)
        except Exception as error:
            text = UNKNOWN if tool.changes else "That lookup didn't work: " + type(error).__name__
    return dict(type="tool_result", tool_use_id=ask["id"], content=text, is_error=not ok)


def changing(ask):
    return ask["name"] in ("book_visit", "send_letter")


def answer_all(asks, claim, desk):
    results = desk.together([partial(one, a, claim, desk) for a in asks if not changing(a)])
    fine = True
    for ask in filter(changing, asks):
        got = one(ask, claim, desk) if fine else dict(type="tool_result", tool_use_id=ask["id"], content=SKIPPED, is_error=True)
        fine = not got["is_error"]
        results.append(got)
    return results
''')
right(4, "another key for the same wish", ("f\"{ask['name']}-{claim}\"", '(claim, ask["name"])'))

# ---- Exercise 5
wrong(5, "every failure is one that wasn't", ('min(unseen, booked.count("failed"))', 'booked.count("failed")'))
wrong(5, "every visit is one", ("max(0, len(visits) - booked.count(\"ok\"))", "len(visits)"))
wrong(5, "less than none", ("max(0, len(visits) - booked.count(\"ok\"))", "len(visits) - booked.count(\"ok\")"))
wrong(5, "more than failed", ('min(unseen, booked.count("failed"))', "unseen"))
wrong(5, "not_failed counts claims", ('not_failed += min(unseen, booked.count("failed"))', 'not_failed += min(1, unseen, booked.count("failed"))'))
wrong(5, "all calls count as asking", ('for tool, a in job["calls"]\n                  if tool == "book_visit"]', 'for tool, a in job["calls"]]'))
wrong(5, "wasted is every visit", ("max(0, len(visits) - 1)", "len(visits)"))
wrong(5, "wasted is minus one", ("max(0, len(visits) - 1)", "(len(visits) - 1)"))
wrong(5, "wasted counts the calls", ("max(0, len(visits) - 1)", "max(0, len(booked) - 1)"))
wrong(5, "a letter that names one of them is fine", ('sorted(job["letter"]) != sorted(visits)', 'not set(job["letter"]) <= set(visits) or bool(visits) != bool(job["letter"])'))
wrong(5, "the order in the letter matters", ('sorted(job["letter"]) != sorted(visits)', 'job["letter"] != visits'))
wrong(5, "sets, so the same day twice is once", ('sorted(job["letter"]) != sorted(visits)', 'set(job["letter"]) != set(visits)'))
wrong(5, "made up is a letter with no visit", ('if job["letter"] and not booked:', 'if job["letter"] and not visits:'))
wrong(5, "made up needs no letter", ('if job["letter"] and not booked:', "if not booked:"))
wrong(5, "not sorted", ('sorted(jobs, key=lambda job: job["claim"])', "jobs"))
wrong(5, "no calls is 0", ("    ok = None\n", "    ok = 0\n"))
wrong(5, "ok in percent", ("round(said.count(\"ok\") / len(said), 3)", "round(100 * said.count(\"ok\") / len(said), 3)"))
wrong(5, "ok is the share of bookings", ('for _, a in job["calls"]]', 'for t, a in job["calls"] if t == "book_visit"]'))
wrong(5, "ok to two places", ("len(said), 3)", "len(said), 2)"))
right(5, "with Counter", ('sorted(job["letter"]) != sorted(visits)', '__import__("collections").Counter(job["letter"]) != __import__("collections").Counter(visits)'))
right(5, "comprehensions", whole='''PRICE = 150


def monday(jobs):
    jobs = sorted(jobs, key=lambda j: j["claim"])
    answers = [a for j in jobs for t, a in j["calls"]]
    books = {j["claim"]: [a for t, a in j["calls"] if t == "book_visit"] for j in jobs}

    def hidden(j):
        mine = books[j["claim"]]
        return min(mine.count("failed"), max(len(j["visits"]) - mine.count("ok"), 0))

    return dict(
        ok=round(sum(a == "ok" for a in answers) / len(answers), 3) if answers else None,
        not_failed=sum(map(hidden, jobs)),
        asked_twice=[c for c, mine in books.items() if len(mine) >= 2],
        wasted=sum(PRICE * (len(j["visits"]) - 1) for j in jobs if j["visits"]),
        wrong_letter=[j["claim"] for j in jobs if sorted(j["visits"]) != sorted(j["letter"])],
        made_up=[j["claim"] for j in jobs if j["letter"] and not books[j["claim"]]],
    )
''')
right(5, "sorts at the end", ('sorted(jobs, key=lambda job: job["claim"])', "jobs"), ('"asked_twice": asked_twice', '"asked_twice": sorted(asked_twice)'), ('"wrong_letter": wrong_letter', '"wrong_letter": sorted(wrong_letter)'), ('"made_up": made_up', '"made_up": sorted(made_up)'))
