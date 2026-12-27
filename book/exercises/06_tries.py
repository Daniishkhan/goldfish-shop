"""Answers to chapter 6's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 6 tries them all."""

# ---- Exercise 1
for n in (0, 1, 10, 19, 26, 34, 50, 100, 750):
    wrong(1, f"{n} at once", ("AT_ONCE = 24", f"AT_ONCE = {n}"))
for n in (20, 25):
    right(1, f"{n} at once", ("AT_ONCE = 24", f"AT_ONCE = {n}"))
right(1, "worked out from the limit", ("AT_ONCE = 24", "AT_ONCE = 750 * 2 // 60"))

# ---- Exercise 2
wrong(2, "the sleep isn't awaited", ("    await asyncio.sleep(seconds)", "    asyncio.sleep(seconds)"))
wrong(2, "pause isn't awaited", ("await pause(wait)", "pause(wait)"))
wrong(2, "a task that isn't awaited", ("await pause(wait)", "asyncio.create_task(pause(wait))"))
wrong(2, "async, with time.sleep in it", ("await asyncio.sleep(seconds)", "time.sleep(seconds)"))
wrong(2, "gives way once, and then blocks", ("await asyncio.sleep(seconds)", "await asyncio.sleep(0)\n    time.sleep(seconds)"))
wrong(2, "no pause at all", ("await pause(wait)", "pass"))
wrong(2, "always 0.1", ("asyncio.sleep(seconds)", "asyncio.sleep(0.1)"))
wrong(2, "only gives way", ("asyncio.sleep(seconds)", "asyncio.sleep(0)"))
wrong(2, "the pause blocks in small pieces", ("    await asyncio.sleep(seconds)", "    for _ in range(3):\n        time.sleep(seconds / 3)\n        await asyncio.sleep(0)"))
wrong(2, "the last error is swallowed", ("                raise\n", "                return None\n"))
wrong(2, "a second try only", ("(0.1, 0.2, None)", "(0.1, None)"))
wrong(2, "five tries", ("(0.1, 0.2, None)", "(0.1, 0.2, 0.1, 0.1, None)"))
right(2, "asyncio.sleep in ask itself", ("await pause(wait)", "await asyncio.sleep(wait)"))
right(2, "a thread", ("await asyncio.sleep(seconds)", "await asyncio.to_thread(time.sleep, seconds)"))
right(2, "looks at the clock, and gives way", ("    await asyncio.sleep(seconds)", "    end = time.perf_counter() + seconds\n    while time.perf_counter() < end:\n        await asyncio.sleep(0.005)"))
right(2, "pause gives back something to await", ("async def pause(seconds):\n    await asyncio.sleep(seconds)", "def pause(seconds):\n    return asyncio.sleep(seconds)"))

# ---- Exercise 3
OK = answer(3)[answer(3).index("    if budget.left < MOST"):]
def body(text): return (OK, text)
wrong(3, "nothing goes back", ("MOST - spent", "0"))
wrong(3, "all of it goes back", ("MOST - spent", "MOST"))
wrong(3, "adds the price", ("MOST - spent", "spent"))
wrong(3, "a failure isn't given back", body("""    if budget.left < MOST:
        return None
    budget.left -= MOST
    reply = await model.ask(question)
    budget.left += MOST - reply.cents
    return reply.text
"""))
wrong(3, "swallows the error", body("""    if budget.left < MOST:
        return None
    budget.left -= MOST
    try:
        reply = await model.ask(question)
    except Exception:
        budget.left += MOST
        return None
    budget.left += MOST - reply.cents
    return reply.text
"""))
wrong(3, "reserves after giving way", ("    budget.left -= MOST\n", "    await asyncio.sleep(0)\n    budget.left -= MOST\n"))
wrong(3, "looks again afterwards", body("""    if budget.left < MOST:
        return None
    reply = await model.ask(question)
    if budget.left < reply.cents:
        return None
    budget.left -= reply.cents
    return reply.text
"""))
wrong(3, "reserves 1 cent", ("budget.left -= MOST", "budget.left -= 1"))
wrong(3, "<= in place of <", ("budget.left < MOST", "budget.left <= MOST"))
wrong(3, "no check", ("    if budget.left < MOST:\n        return None\n", ""))
wrong(3, "checks for zero", ("budget.left < MOST", "budget.left <= 0"))
wrong(3, "never less than zero, on paper", body("""    if budget.left < MOST:
        return None
    reply = await model.ask(question)
    budget.left = max(0, budget.left - reply.cents)
    return reply.text
"""))
wrong(3, "a lock around all of it, so one at a time", body("""    async with LOCK:
        if budget.left < MOST:
            return None
        reply = await model.ask(question)
        budget.left -= reply.cents
        return reply.text
"""), ("MOST = 4", "LOCK = asyncio.Lock()\nMOST = 4"))
right(3, "with except and raise", body("""    if budget.left < MOST:
        return None
    budget.left -= MOST
    try:
        reply = await model.ask(question)
    except BaseException:
        budget.left += MOST
        raise
    budget.left += MOST - reply.cents
    return reply.text
"""))
right(3, "a lock around the check only", body("""    async with LOCK:
        if budget.left < MOST:
            return None
        budget.left -= MOST
    try:
        reply = await model.ask(question)
    except Exception:
        budget.left += MOST
        raise
    budget.left += MOST
    budget.left -= reply.cents
    return reply.text
"""), ("MOST = 4", "LOCK = asyncio.Lock()\nMOST = 4"))
right(3, "reserves first, and looks then", body("""    budget.left -= MOST
    if budget.left < 0:
        budget.left += MOST
        return None
    spent = 0
    try:
        reply = await model.ask(question)
        spent = reply.cents
        return reply.text
    finally:
        budget.left += MOST - spent
"""))

# ---- Exercise 4: each of the pull request's faults, put back into the answer
wrong(4, "time.sleep", ("await asyncio.sleep(wait)", "time.sleep(wait)"))
wrong(4, "a bare except", ("except (Overloaded, TimeoutError):", "except:"))
wrong(4, "except BaseException", ("except (Overloaded, TimeoutError):", "except BaseException:"))
wrong(4, "except Exception", ("except (Overloaded, TimeoutError):", "except Exception:"))
wrong(4, "None after the last try", ("            if wait is None:\n                raise\n            await asyncio.sleep(wait)", "            await asyncio.sleep(wait or 0)"))
wrong(4, "no time limit", ("            async with asyncio.timeout(PATIENCE):\n                return await model.ask(contract)", "            return await model.ask(contract)"))
wrong(4, "the budget after the wait", ("        spent += PRICE\n        async with slots:\n            return await ask(model, contract)", "        async with slots:\n            answer = await ask(model, contract)\n        spent += PRICE\n        return answer"))
wrong(4, "the budget inside the slot, after the check", ("        spent += PRICE\n        async with slots:\n", "        async with slots:\n            spent += PRICE\n"))
wrong(4, "in the order that they finish", ("            return await ask(model, contract)", "            answers.append(await ask(model, contract))"), ("    spent = 0\n", "    spent, answers = 0, []\n"), ("    answers = await asyncio.gather(", "    await asyncio.gather("))
# ---- and other ways to be wrong
wrong(4, "a time limit isn't tried again", ("(Overloaded, TimeoutError)", "Overloaded"))
wrong(4, "three tries", ("(*WAITS, None)", "(*WAITS[:-1], None)"))
wrong(4, "one time limit for all the tries", ("    for wait in (*WAITS, None):\n", "    async with asyncio.timeout(PATIENCE):\n     for wait in (*WAITS, None):\n"), ("            async with asyncio.timeout(PATIENCE):\n                return await model.ask(contract)", "            return await model.ask(contract)"))
wrong(4, "no slots", ("        async with slots:\n            return", "        if True:\n            return"))
wrong(4, "one after another", ("LIMIT = 20 ", "LIMIT = 1 "))
wrong(4, "no return_exceptions", (",\n        return_exceptions=True)", ")"))
wrong(4, "failed contracts are left out", ("dict(zip(contracts, answers))", "{n: a for n, a in zip(contracts, answers) if isinstance(a, str)}"))
wrong(4, "failed contracts are dropped before the pairing", ("dict(zip(contracts, answers))", "dict(zip(contracts, [a for a in answers if isinstance(a, str)]))"))
wrong(4, "the pause isn't awaited", ("            await asyncio.sleep(wait)", "            asyncio.sleep(wait)"))
wrong(4, "a lost task goes on after the customer has left", ("        *(one(c) for c in contracts.values()),", "        *(asyncio.shield(one(c)) for c in contracts.values()),"))
wrong(4, "no room for exactly the last one", ("spent + PRICE > budget", "spent + PRICE > budget - PRICE"))
right(4, "wait_for", ("            async with asyncio.timeout(PATIENCE):\n                return await model.ask(contract)", "            return await asyncio.wait_for(model.ask(contract), PATIENCE)"))
right(4, "one returns its name as well", ("    async def one(contract):", "    found = {}\n\n    async def named(name, contract):\n        try:\n            found[name] = await one(contract)\n        except Exception as error:\n            found[name] = error\n\n    async def one(contract):"), ("*(one(c) for c in contracts.values()),\n        return_exceptions=True)", "*(named(n, c) for n, c in contracts.items()))"), ("return dict(zip(contracts, answers))", "return found"))
right(4, "the slot is free during the pause", ("async def ask(model, contract):", "async def ask(model, contract, slots):"), ("            async with asyncio.timeout(PATIENCE):\n                return await model.ask(contract)", "            async with slots, asyncio.timeout(PATIENCE):\n                return await model.ask(contract)"), ("        async with slots:\n            return await ask(model, contract)", "        return await ask(model, contract, slots)"))

# ---- Exercise 5
wrong(5, "the clock goes back", ("clock.now = max(clock.now, due)", "clock.now = due"))
wrong(5, "the clock never moves", ("        clock.now = max(clock.now, due)\n", ""))
wrong(5, "adds up all the sleeps", ("clock.now = max(clock.now, due)", "clock.now += due"))
wrong(5, "really one at a time", ("len(asleep) < limit", "len(asleep) < 1"))
wrong(5, "no limit", ("while line and len(asleep) < limit", "while line"))
wrong(5, "one too many", ("len(asleep) < limit", "len(asleep) <= limit"))
wrong(5, "sends nothing", ("job.send(woke)", "next(job)"))
wrong(5, "sends when it was due", ("job.send(woke)", "job.send(woke and due)"))
wrong(5, "errors get out", ("        except Exception as error:\n            results[n] = error\n", ""))
wrong(5, "errors become None", ("results[n] = error", "pass"))
wrong(5, "the return value is lost", ("results[n] = end.value", "pass"))
wrong(5, "wakes from when it was due, and not from now", ("due = clock.now + seconds", "due = due + seconds"))
wrong(5, "starts from 0", ("heapq.heappush(asleep, (clock.now, n, job))", "heapq.heappush(asleep, (0, n, job))"), ("max(clock.now, due)", "max(0, due)"))
wrong(5, "results in the order that they finish", ("results = [None] * len(jobs)", "results = []"), ("results[n] = end.value", "results.append(end.value)"), ("results[n] = error", "results.append(error)"))
wrong(5, "starts with the last job", ("[::-1]  # next one at the end", ""))
wrong(5, "the later one goes first", ("(clock.now, n, job)", "(clock.now, -n, job)"), ("(due, n, job))\n    return", "(due, -abs(n), job))\n    return"), ("heapq.heappop(asleep)\n", "heapq.heappop(asleep)\n        n = abs(n)\n"))
wrong(5, "in batches: the next ones start when the whole batch is done", ("        while line and len(asleep) < limit:", "        while line and not asleep:\n          for _ in range(min(limit, len(line))):"), ("            n, job = line.pop()\n            heapq", "            n, job = line.pop()\n            heapq"))
right(5, "a sorted list", ("heapq.heappop(asleep)", "asleep.pop(asleep.index(min(asleep, key=lambda a: a[:2])))"), ("heapq.heappush(asleep, (clock.now, n, job))", "asleep.append((clock.now, n, job))"), ("heapq.heappush(asleep, (due, n, job))", "asleep.append((due, n, job))"))
right(5, "starts a job as soon as there's room", whole='''
def run(jobs, limit, clock):
    results, waiting, asleep = {}, list(enumerate(jobs)), []

    def step(n, job, value):
        try:
            seconds = job.send(value)
            asleep.append((clock.now + seconds, n, job))
        except StopIteration as end:
            results[n] = end.value
        except Exception as error:
            results[n] = error

    while waiting or asleep:
        while waiting and len(asleep) < limit:
            step(*waiting.pop(0), None)
        if asleep:
            asleep.sort(key=lambda a: (a[0], a[1]))
            due, n, job = asleep.pop(0)
            clock.now = max(clock.now, due)
            step(n, job, clock.now)
    return [results[n] for n in range(len(jobs))]
''')
wrong(5, "looks at the clock before the job has run", whole='''
def run(jobs, limit, clock):
    results, waiting, asleep = {}, list(enumerate(jobs)), []

    def step(n, job, value):
        try:
            asleep.append((clock.now + job.send(value), n, job))
        except StopIteration as end:
            results[n] = end.value
        except Exception as error:
            results[n] = error

    while waiting or asleep:
        while waiting and len(asleep) < limit:
            step(*waiting.pop(0), None)
        if asleep:
            asleep.sort(key=lambda a: (a[0], a[1]))
            due, n, job = asleep.pop(0)
            clock.now = max(clock.now, due)
            step(n, job, clock.now)
    return [results[n] for n in range(len(jobs))]
''')
