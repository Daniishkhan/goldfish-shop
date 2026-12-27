"""Answers to chapter 13's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 13 tries them all."""

# ---- Exercise 1
for cents in (0, 60, 90, 120, 160, 164, 226, 250, 1000):
    wrong(1, f"a limit of {cents}", ("LIMIT = 200", f"LIMIT = {cents}"))
for cents in (165, 180, 225):
    right(1, f"a limit of {cents}", ("LIMIT = 200", f"LIMIT = {cents}"))

# ---- Exercise 2
THIS, NEWS, QUIET = "(call.name, call.input, result.text)", "not result.error and this not in self.seen", "self.quiet = 0 if news else self.quiet + 1"
wrong(2, "the id is still in there", (THIS, "(call.id, call.name, call.input, result.text)"))
wrong(2, "errors are still news", (NEWS, "this not in self.seen"))
wrong(2, "never starts again", (QUIET, "self.quiet += not news"))
wrong(2, "only the text", (THIS, "result.text"))
wrong(2, "without the tool's name", (THIS, "(call.input, result.text)"))
wrong(2, "without the input", (THIS, "(call.name, result.text)"))
wrong(2, "without the result", (THIS, "(call.name, call.input)"))
wrong(2, "an error or something new", (NEWS, "result.error or this not in self.seen"))
wrong(2, "stops at 9", ("self.quiet >= 8", "self.quiet > 8"))
wrong(2, "stops at 7", ("self.quiet >= 8", "self.quiet >= 7"))
wrong(2, "news takes one off", (QUIET, "self.quiet += -1 if news else 1"))
wrong(2, "compares with the last step only", ("self.seen.add(this)", "self.seen = {this}"))
wrong(2, "shared between runs", ("    def __init__(self):\n        self.seen = set()\n        self.quiet = 0  # steps in a row without news\n", "    seen, quiet = set(), 0\n"), (QUIET, "Watch.quiet = 0 if news else Watch.quiet + 1"))
wrong(2, "counts everything that's quiet, and never the errors", (QUIET, "self.quiet = 0 if news or result.error else self.quiet + 1"))
right(2, "an if and an else", (QUIET, "if news:\n            self.quiet = 0\n        else:\n            self.quiet += 1"))
right(2, "an early return", ("        self.seen.add(this)\n        " + QUIET, "        if news:\n            self.seen.add(this)\n            self.quiet = 0\n            return False\n        self.quiet += 1"))
right(2, "errors aren't written down", ("self.seen.add(this)", "if not result.error:\n            self.seen.add(this)"))

# ---- Exercise 3
RESERVE = answer(3)[: answer(3).index("def settle")]
SETTLE = answer(3)[answer(3).index("def settle") :]
wrong(3, "no condition", (" AND left_cents >= :most", ""))
wrong(3, "more than, and not at least", ("left_cents >= :most", "left_cents > :most"))
wrong(3, "some money is enough", ("left_cents >= :most", "left_cents > 0"))
wrong(3, "every job pays", ("WHERE id = :job AND left_cents", "WHERE left_cents"))
wrong(3, "always says yes", ('"most": most}).rowcount == 1', '"most": most}).rowcount >= 0'))
wrong(3, "gives back the cost", ("(most - cost, job)", "(cost, job)"))
wrong(3, "takes the cost again", ("(most - cost, job)", "(-cost, job)"))
wrong(3, "gives back everything", ("(most - cost, job)", "(most, job)"))
wrong(3, "gives back nothing", whole=RESERVE + "def settle(db, job, most, cost):\n    pass\n")
wrong(3, "gives back to every job", ('''left_cents + ?
                  WHERE id = ?""", (most - cost, job)''', '''left_cents + ?""", (most - cost,)'''))
wrong(3, "looks first", whole='''def reserve(db, job, most):
    row = db.execute("SELECT left_cents FROM jobs WHERE id = ?", (job,)).fetchone()
    if row is None or row[0] < most:
        return False
    db.execute("UPDATE jobs SET left_cents = left_cents - ? WHERE id = ?", (most, job))
    return True


''' + SETTLE)
wrong(3, "looks first, and writes a number", whole='''def reserve(db, job, most):
    row = db.execute("SELECT left_cents FROM jobs WHERE id = ?", (job,)).fetchone()
    if row is None or row[0] < most:
        return False
    db.execute("UPDATE jobs SET left_cents = ? WHERE id = ?", (row[0] - most, job))
    return True


''' + SETTLE)
wrong(3, "settle looks first, and writes a number", whole=RESERVE + '''def settle(db, job, most, cost):
    left = db.execute("SELECT left_cents FROM jobs WHERE id = ?", (job,)).fetchone()[0]
    db.execute("UPDATE jobs SET left_cents = ? WHERE id = ?", (left + most - cost, job))
''')
right(3, "RETURNING", whole='''def reserve(db, job, most):
    return db.execute("update jobs set left_cents = left_cents - ? where id = ? and left_cents >= ? returning id", (most, job, most)).fetchone() is not None


''' + SETTLE)
right(3, "the other way round", ("left_cents >= :most", "left_cents - :most >= 0"), ("left_cents + ?", "left_cents - ?"), ("(most - cost, job)", "(cost - most, job)"))
right(3, "looks first, inside a transaction that locks", whole='''def reserve(db, job, most):
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("SELECT left_cents FROM jobs WHERE id = ?", (job,)).fetchone()
    ok = row is not None and row[0] >= most
    if ok:
        db.execute("UPDATE jobs SET left_cents = ? WHERE id = ?", (row[0] - most, job))
    db.execute("COMMIT")
    return ok


''' + SETTLE)

# ---- Exercise 4
CANCEL = '        if job.cancelled:\n            return "cancelled"\n'
TIME = '        if clock.now() >= job.deadline:\n            return "out of time"\n'
TOOLS = '            why = stop()\n            if why:\n                break\n'
CIRCLE = '            if watch.step(call, result):\n                why = "going in circles"\n                break\n'
MONEY = '        if not why and not reserve(job, MOST):\n            why = "out of money"\n'
STEPS = '        if not why and steps == 40:\n            why = "out of steps"\n'
wrong(4, "nobody can cancel", (CANCEL, ""))
wrong(4, "no deadline", (TIME, ""))
wrong(4, "doesn't look before each tool", (TOOLS, ""))
wrong(4, "looks only before each tool", ("    while not why:\n        why = stop()\n", "    while not why:\n"))
wrong(4, "no detector", (CIRCLE, ""))
wrong(4, "the detector is forgotten by the next tool", (CIRCLE, CIRCLE.replace("                break\n", "")))
wrong(4, "a new detector at every step", ("        reply = model.ask(messages)\n", "        watch = Watch()\n        reply = model.ask(messages)\n"))
wrong(4, "no budget", (MONEY, ""))
wrong(4, "no steps", (STEPS, ""))
wrong(4, "one step too many", ("steps == 40", "steps == 41"))
wrong(4, "a step too few", ("steps == 40", "steps == 39"))
wrong(4, "never gives the change back", ("        settle(job, MOST, reply.cost)\n", ""))
wrong(4, "pays before it looks at the rest", ("        why = stop()\n" + STEPS + MONEY, "        if not reserve(job, MOST):\n            why = \"out of money\"\n        why = why or stop()\n" + STEPS))
wrong(4, "its own count, from zero", (MONEY, '        if not why and 5 * steps + MOST > 190:\n            why = "out of money"\n'))
wrong(4, "looks after the call", (MONEY, ""), ("        settle(job, MOST, reply.cost)\n", '        job.left_cents -= reply.cost\n        if job.left_cents < 0:\n            why = "out of money"\n            break\n'))
wrong(4, "raises when the money's gone", ('            why = "out of money"\n', '            raise RuntimeError("out of money")\n'))
wrong(4, "every quiet reply is finished", ("NAMES[reply.stop_reason]", '"finished"'))
wrong(4, "runs half a call", ('if reply.stop_reason != "tool_use":', "if not reply.calls:"))
wrong(4, "always 60 seconds", ("min(60, job.deadline - clock.now())", "60"))
wrong(4, "what's left, and never 60", ("min(60, job.deadline - clock.now())", "job.deadline - clock.now()"))
wrong(4, "no timeout", ("tools.run(call, timeout)", "tools.run(call)"))
wrong(4, "the model's last words", ("hand_over(model, messages, why)", "reply.text"))
wrong(4, "a crash is an ending", ("        reply = model.ask(messages)\n", '        try:\n            reply = model.ask(messages)\n        except Exception:\n            return Ending("broken", "", steps)\n'))
wrong(4, "out of steps is finished", ('why = "out of steps"', 'why = "finished"'))
wrong(4, "counts steps before the call", ("return Ending(why, hand_over(model, messages, why), steps)", "return Ending(why, hand_over(model, messages, why), steps + 1)"))
wrong(4, "the faulty detector from the pull request", (CIRCLE, '            if call.input in watch.seen:\n                why = "going in circles"\n                break\n            watch.seen.add(call.input)\n'))
wrong(4, "forgets the result", ('            messages.append({"role": "tool", "id": call.id,\n                             "content": result.text})\n', ""))
right(4, "a for loop and an else", whole='''def investigate(job, model, tools, clock):
    messages = [{"role": "user", "content": job.question}]
    watch = Watch()

    def end(why, steps):
        return Ending(why, hand_over(model, messages, why), steps)

    def stop():
        return ("cancelled" if job.cancelled
                else "out of time" if clock.now() >= job.deadline else None)

    for steps in range(40):
        if why := stop():
            return end(why, steps)
        if not reserve(job, MOST):
            return end("out of money", steps)
        reply = model.ask(messages)
        settle(job, MOST, reply.cost)
        messages.append({"role": "assistant", "content": reply})
        if reply.stop_reason != "tool_use":
            return Ending(NAMES[reply.stop_reason], reply.text, steps + 1)
        for call in reply.calls:
            if why := stop():
                return end(why, steps + 1)
            result = tools.run(call, timeout=min(60, job.deadline - clock.now()))
            messages.append({"role": "tool", "id": call.id, "content": result.text})
            if watch.step(call, result):
                return end("going in circles", steps + 1)
    why = stop() or "out of steps"
    return end(why, 40)
''')
right(4, "an exception of its own, for the endings", whole='''class Stop(Exception):
    pass


def investigate(job, model, tools, clock):
    messages, watch, steps = [dict(role="user", content=job.question)], Watch(), 0

    def look():
        if job.cancelled:
            raise Stop("cancelled")
        if job.deadline <= clock.now():
            raise Stop("out of time")

    try:
        while True:
            look()
            if steps >= 40:
                raise Stop("out of steps")
            if not reserve(job, MOST):
                raise Stop("out of money")
            reply = model.ask(messages)
            steps += 1
            settle(job, MOST, reply.cost)
            messages.append(dict(role="assistant", content=reply))
            if reply.stop_reason != "tool_use":
                return Ending(NAMES[reply.stop_reason], reply.text, steps)
            for call in reply.calls:
                look()
                result = tools.run(call, min(job.deadline - clock.now(), 60))
                messages.append(dict(role="tool", id=call.id, content=result.text))
                if watch.step(call, result):
                    raise Stop("going in circles")
    except Stop as stop:
        return Ending(str(stop), hand_over(model, messages, str(stop)), steps)
''')
right(4, "money before steps", (STEPS + MONEY, MONEY + STEPS))

# ---- Exercise 5
wrong(5, "saves the step it stops at too", ("[n:]", "[n - 1:]"))
wrong(5, "one step short", ("[n:]", "[n + 1:]"))
wrong(5, "saves in the lost runs as well", ('                    lost.append(run["id"])\n', '                    lost.append(run["id"])\n                    saved += sum(c for c, _ in run["steps"][n:])\n'))
wrong(5, "never starts again", ("0 if news else in_a_row + 1", "in_a_row + (not news)"))
wrong(5, "the counter runs on from one run to the next", ("    lost, caught, saved = [], [], 0\n    for run in runs:\n        in_a_row = 0\n", "    lost, caught, saved = [], [], 0\n    in_a_row = 0\n    for run in runs:\n"))
wrong(5, "stops one late", ("if in_a_row == quiet:", "if in_a_row == quiet + 1:"))
wrong(5, "carries on after the stop", ("                    saved += sum(c for c, _ in run[\"steps\"][n:])\n                break\n", "                    saved += sum(c for c, _ in run[\"steps\"][n:])\n"))
wrong(5, "a stop on the last step doesn't count", ("if in_a_row == quiet:", 'if in_a_row == quiet and n < len(run["steps"]):'))
wrong(5, "counts steps, and not cents", ("sum(c for c, _ in", "sum(1 for c, _ in"))
wrong(5, "a share of all the runs", ("may_lose * right", "may_lose * len(runs)"))
wrong(5, "less than the share", ("<= may_lose", "< may_lose"))
wrong(5, "the largest", ("range(2, 21)", "range(20, 1, -1)"))
wrong(5, "stops at 19", ("range(2, 21)", "range(2, 20)"))
wrong(5, "starts at 3", ("range(2, 21)", "range(3, 21)"))
wrong(5, "nothing was right, so anything goes", ("    if not right:\n        return None\n", ""))
wrong(5, "20 when there isn't one", ("            return quiet\n    return None", "            return quiet\n    return 20"))
wrong(5, "counts instead of ids", ('return {"lost": lost, "caught": caught', 'return {"lost": len(lost), "caught": len(caught)'))
right(5, "finds the stop first", whole='''def stop_at(run, quiet):
    news = "".join("n" if n else "." for _, n in run["steps"])
    at = news.find("." * quiet)
    return None if at < 0 else at + quiet


def try_rule(runs, quiet):
    hit = [(r, stop_at(r, quiet)) for r in runs if stop_at(r, quiet)]
    return {"lost": [r["id"] for r, _ in hit if r["right"]], "caught": [r["id"] for r, _ in hit if not r["right"]],
            "saved": sum(cost for r, at in hit if not r["right"] for cost, _ in r["steps"][at:])}


def best_rule(runs, may_lose):
    good = [r for r in runs if r["right"]]
    fits = (q for q in range(2, 21) if good and len(try_rule(good, q)["lost"]) / len(good) <= may_lose)
    return next(fits, None)
''')
right(5, "with >= and a break", ("if in_a_row == quiet:", "if in_a_row >= quiet:"))
right(5, "a share, divided", ("len(lost) <= may_lose * right", "len(lost) / right <= may_lose"))
