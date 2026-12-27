"""Answers to chapter 31's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 31 tries them all."""

# ---- Exercise 1
K = "KEEP = 0"
wrong(1, "keeps one", (K, "KEEP = 1"))
wrong(1, "keeps two", (K, "KEEP = 2"))
wrong(1, "keeps three", (K, "KEEP = 3"))
wrong(1, "a hundred", (K, "KEEP = 100"))
wrong(1, "less than nothing", (K, "KEEP = -1"))
right(1, "nothing, written out", (K, "KEEP = 1000 - 1000"))
right(1, "a float", (K, "KEEP = 0.0"))
right(1, "False is 0 too", (K, "KEEP = False"))

# ---- Exercise 2
TIMES = "    hour, day = job.hour(), job.day()\n"
wrong(2, "reads the clock before the approval", (TIMES, ""), ('    amount = yield "look_up", ""\n', '    amount = yield "look_up", ""\n' + TIMES))
wrong(2, "the hour before the approval, the day after", (TIMES, "    day = job.day()\n"), ('""\n    if amount', '""\n    hour = job.hour()\n    if amount'))
wrong(2, "the day before the approval, the hour after", (TIMES, "    hour = job.hour()\n"), ('""\n    if amount', '""\n    day = job.day()\n    if amount'))
wrong(2, "the day of the bank's report", ("{day}", "{job.day()}"))
wrong(2, "the machine's hour, kept in a name", ("job.hour(), job.day()", "clock.hour(), job.day()"))
wrong(2, "the machine's day, kept in a name", ("job.hour(), job.day()", "job.hour(), clock.day()"))
wrong(2, "noon is still today", ("hour < 12", "hour <= 15"))
wrong(2, "always today", ("hour < 12", "True"))
wrong(2, "always tomorrow", ("hour < 12", "False"))
wrong(2, "approval above 500 only", (">= 500", "> 500"))
wrong(2, "no approval at all", ("amount >= 500", "False"))
wrong(2, "day 0, always", ("{day}", "0"))
right(2, "the hour asked for in the if", (TIMES, "    day = job.day()\n"), ("if hour < 12", "if job.hour() < 12"))
right(2, "the day taken after the money is sent", (TIMES, "    hour = job.hour()\n"), ('    yield "bank_report", ""', '    day = job.day()\n    yield "bank_report", ""'))
right(2, "one yield, with the name chosen first", whole='''def refund(job):
    amount = yield "look_up", ""
    if not amount < 500:
        yield "approval", f"${amount}"
    sent, day = "pay_today" if job.hour() < 12 else "pay_tomorrow", job.day()
    yield sent, f"${amount}"
    yield "bank_report", ""
    yield "letter", "Sent on day " + str(day) + "."
''')

# ---- Exercise 3
wrong(3, "counts from 0", ("{at + 1}", "{at}"))
wrong(3, "never compares", ("if name != was:", "if False:"))
wrong(3, "doesn't notice the end", ("if name is None:\n            raise", "if name is None:\n            return None\n            raise"))
wrong(3, "the end looks like another step", ("        if name is None:\n", "        if False:\n"))
wrong(3, "leaves out the last step", ("range(len(history) + 1)", "range(len(history))"))
wrong(3, "compares with the result", ("name != was", "name != result"))
wrong(3, "never hands over the results", ("was, result = history[at]", "was, _ = history[at]"))
wrong(3, "the two names the wrong way round", ("has {was}, the code asked for {name}", "has {name}, the code asked for {was}"))
wrong(3, "eats the history", ("was, result = history[at]", "was, result = history[at]; history[at] = None"))
wrong(3, "compares the names as sets", whole='''class NonDeterminism(Exception):
    pass


def replay(workflow, history):
    job, result, asked = workflow(), None, []
    for at in range(len(history) + 1):
        try:
            asked.append(job.send(result))
        except StopIteration:
            return None
        if at < len(history):
            result = history[at][1]
    if {n for n, _ in history} - set(asked):
        raise NonDeterminism("they differ")
    return asked[-1]
''')
wrong(3, "looks for the result by name", whole='''class NonDeterminism(Exception):
    pass


def replay(workflow, history):
    job, result, known = workflow(), None, dict(history)
    while True:
        try:
            name = job.send(result)
        except StopIteration:
            return None
        if name not in known:
            return name
        result = known[name]
''')
wrong(3, "stops at a result that's None", ("        if at == len(history):\n", "        if at == len(history) or history[at][1] is None:\n"))
right(3, "a loop over the history, and one more at the end", whole='''class NonDeterminism(Exception):
    pass


def replay(workflow, history):
    job, result = workflow(), None
    for n, (was, recorded) in enumerate(history, 1):
        try:
            name = job.send(result)
        except StopIteration:
            raise NonDeterminism(f"step {n}: the history has {was}, the code had finished") from None
        if name != was:
            raise NonDeterminism(f"step {n}: the history has {was}, the code asked for {name}")
        result = recorded
    try:
        return job.send(result)
    except StopIteration:
        return None
''')
right(3, "with next and a default", whole='''class NonDeterminism(Exception):
    pass


def replay(workflow, history):
    results = iter([r for _, r in history])
    job = workflow()
    name, n = next(job, None), 1
    for was, result in history:
        if name != was:
            said = "had finished" if name is None else "asked for " + name
            raise NonDeterminism(f"step {n}: the history has {was}, the code {said}")
        try:
            name = job.send(result)
        except StopIteration:
            name = None
        n += 1
    return name
''')
right(3, "works on a copy", ("    job, result = workflow(), None\n", "    history = list(history)\n    job, result = workflow(), None\n"))

# ---- Exercise 4: each fault put back, one at a time
wrong(4, "a new key each time", ("job.uuid4()", "str(__import__('uuid').uuid4())"))
wrong(4, "one key for every refund", ("job.uuid4()", '"refund"'))
wrong(4, "prints", ("job.log(f\"refund started: {order['id']}\")", "print('refund started:', order['id'])"))
wrong(4, "prints, and logs", ("    job.log(", "    print('started')\n    job.log("))
wrong(4, "no log line", ("    job.log(f\"refund started: {order['id']}\")\n", ""))
wrong(4, "asks the model in the workflow", ('yield "ask_model", order["message"]', 'model.ask(order["message"])'))
wrong(4, "asks the model in both places", ('    reason = yield "ask_model", order["message"]\n', '    model.ask(order["message"])\n    reason = yield "ask_model", order["message"]\n'))
wrong(4, "reads the fee in the workflow", ('yield "read_fee", ""', 'settings["fee"]'))
wrong(4, "a fee written into the code", ('yield "read_fee", ""', '10'))
wrong(4, "the machine's clock", ("job.hour() < 12", "clock.hour() < 12"))
wrong(4, "the hour at the start", ("    key = job.uuid4()\n", "    key = job.uuid4()\n    hour = job.hour()\n"), ("job.hour() < 12", "hour < 12"))
wrong(4, "a set, in its own order", ("sorted(set(order[\"teams\"]))", "set(order[\"teams\"])"))
wrong(4, "a set made into a list", ("sorted(set(order[\"teams\"]))", "list(set(order[\"teams\"]))"))
wrong(4, "a team that's told twice", ("sorted(set(order[\"teams\"]))", "sorted(order[\"teams\"])"))
wrong(4, "the letter says what was asked for", ("{paid}", "{amount}"))
wrong(4, "a broken toy still costs the fee", ("        fee = 0\n", "        pass\n"))
wrong(4, "takes the fee twice", ("{paid}", "{paid * (100 - fee) // 100}"))
wrong(4, "tells the teams every time", ('    if reason == "broken":\n        for', '    if reason:\n        for'))
right(4, "the teams in the order of the list", ("sorted(set(order[\"teams\"]))", "dict.fromkeys(order[\"teams\"])"))
right(4, "a key made from the order", ("job.uuid4()", "f\"refund-{order['id']}\""))
right(4, "the fee is only read when it's needed", ('    fee = yield "read_fee", ""\n    if reason == "broken":\n        fee = 0\n', '    fee = 0\n    if reason != "broken":\n        fee = yield "read_fee", ""\n'))
right(4, "the fee first, and then the model", ('    reason = yield "ask_model", order["message"]\n    fee = yield "read_fee", ""\n', '    fee = yield "read_fee", ""\n    reason = yield "ask_model", order["message"]\n'))

# ---- Exercise 5
for change, now in (("$68, not", "stops"), ("pay_tomorrow, not", "passes"), ("bank_report comes first", "passes"), ("bank_report is gone", "passes"), ("at the end", "stops"), ("in between", "passes"), ("time limit", "stops"), ("sleep", "passes")):
    line = next(l for l in answer(5).split("\n") if change in l)
    wrong(5, f"{change}: {now}", (line, line.replace('"stops"', '"?"').replace('"passes"', '"stops"').replace('"?"', '"passes"')))
wrong(5, "one line taken out", (next(l for l in answer(5).split("\n") if "sleep" in l) + "\n", ""))
wrong(5, "all of them stop", ('"passes"', '"stops"'))
wrong(5, "all of them pass", ('"stops"', '"passes"'))
right(5, "built from two lists", whole='''PASS = ["pay_today gets $68, not $72", "a new step at the end", "pay_today gets another time limit"]
STOP = ["pay_tomorrow, not pay_today", "bank_report comes first", "bank_report is gone", "a new step in between the two", "a minute's sleep at the start"]
GUESSES = dict.fromkeys(PASS, "passes") | dict.fromkeys(STOP, "stops")
''')
right(5, "single quotes", ('"passes"', "'passes'"))
right(5, "in capitals, made small", ('"stops"', '"STOPS".lower()'))

# ---- Exercise 6
wrong(6, "never looks at the details", ("        if detail != old:\n", "        if False:\n"))
wrong(6, "stops at the first detail", ("            found.append(\n                f\"step {n}: {name} was {old}, now {detail}\")", "            return [f\"step {n}: {name} was {old}, now {detail}\"]"))
wrong(6, "goes on after another step", ('            return [*found, f"step {n}: {was} became {name}"]', '            found.append(f"step {n}: {was} became {name}")'))
wrong(6, "forgets what it found, at another step", ('return [*found, f"step {n}: {was} became {name}"]', 'return [f"step {n}: {was} became {name}"]'))
wrong(6, "forgets what it found, at the end", ('return [*found, f"step {n}: {was} is missing"]', 'return [f"step {n}: {was} is missing"]'))
wrong(6, "forgets what it found, at a new step", ('return [*found, f"step {len(history) + 1}: {name} is new"]', 'return [f"step {len(history) + 1}: {name} is new"]'))
wrong(6, "never asks whether there's more", ("        name, _ = job.send(result)\n", "        return found\n"))
wrong(6, "counts from 0", ("enumerate(history, 1)", "enumerate(history)"))
wrong(6, "never hands over the results", ("        result = recorded\n", ""))
wrong(6, "hands over the new detail", ("        result = recorded\n", "        result = detail\n"))
wrong(6, "every world, also the good ones", (" if d}", "}"))
wrong(6, "a list of names", ("return {name: d for name, d in all_of_them.items() if d}", "return [name for name, d in all_of_them.items() if d]"))
wrong(6, "old and new the wrong way round", ("was {old}, now {detail}", "was {detail}, now {old}"))
right(6, "with next and a default", whole='''def differences(workflow, history, world):
    job, found = workflow(world), []
    asked = next(job, None)
    for n, (was, old, result) in enumerate(history, 1):
        if asked is None:
            return found + [f"step {n}: {was} is missing"]
        name, detail = asked
        if name != was:
            return found + [f"step {n}: {was} became {name}"]
        if detail != old:
            found.append(f"step {n}: {was} was {old}, now {detail}")
        try:
            asked = job.send(result)
        except StopIteration:
            asked = None
    return found + ([f"step {len(history) + 1}: {asked[0]} is new"] if asked else [])


def failures(workflow, history, worlds):
    out = {}
    for name in worlds:
        found = differences(workflow, history, worlds[name])
        if found:
            out[name] = found
    return out
''')
right(6, "a loop in place of a comprehension", ("return {name: d for name, d in all_of_them.items() if d}", "return dict(pair for pair in all_of_them.items() if pair[1])"))
right(6, "names compared by hand", ("if name != was:", "if not name == was:"))
