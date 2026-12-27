"""Answers to chapter 33's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 33 tries them all."""

# ---- Exercise 1
for n in (0, 60, 119, 121, 128, 142, 150, 179):
    wrong(1, f"a limit of {n}", ("QUEUE = 120", f"QUEUE = {n}"))
right(1, "written as a sum", ("QUEUE = 120", "QUEUE = PROMISE - TRY"))

# ---- Exercise 2
IF, BEAT = "        if percent > furthest:\n", "            furthest = percent\n            beat(percent)\n"
wrong(2, "beats only when it's done", ("percent > furthest", "percent == 100"))
wrong(2, "never beats", (IF + BEAT, ""))
wrong(2, "differs from the last one", ("percent > furthest", "percent != furthest"))
wrong(2, "never remembers", ("            furthest = percent\n", ""))
wrong(2, "at least as far", ("percent > furthest", "percent >= furthest"))
wrong(2, "further than the last one", (IF + BEAT, "        if percent > furthest:\n            beat(percent)\n        furthest = percent\n"))
wrong(2, "ten points at a time", ("percent > furthest", "percent >= furthest + 11"))
wrong(2, "beats unless it's stuck at 40", ("percent > furthest", "percent != 40"))
wrong(2, "sleeps for longer", ("clock.sleep(10)", "clock.sleep(30)"))
wrong(2, "gives up by itself", (IF, "        if percent == furthest and percent:\n            return 'stuck'\n" + IF))
wrong(2, "one beat too many before it stops", (IF + BEAT, "        if percent > furthest:\n            furthest = percent\n        if percent:\n            beat(percent)\n"))
right(2, "starts below zero, so 0% is news too", ("furthest = 0", "furthest = -1"))
right(2, "with a set", ("    furthest = 0\n", "    seen = {0}\n"), (IF + BEAT, "        if percent > max(seen):\n            seen.add(percent)\n            beat(percent)\n"))
right(2, "beats first, then remembers", (BEAT, "            beat(percent)\n            furthest = max(furthest, percent)\n"))

# ---- Exercise 3
wrong(3, "total from queued", ('now - job["asked"] >= TOTAL', 'now - job["queued"] >= TOTAL'))
wrong(3, "queue from asked", ('waited = now - job["queued"]', 'waited = now - job["asked"]'))
wrong(3, "queue with >=", ("waited > QUEUE", "waited >= QUEUE"))
wrong(3, "total with >", (">= TOTAL", "> TOTAL"))
wrong(3, "quiet with >", (">= QUIET", "> QUIET"))
wrong(3, "try with >", (">= TRY", "> TRY"))
wrong(3, "not started, where 0 counts as no", ('job["started"] is None', 'not job["started"]'))
wrong(3, "no beat, where 0 counts as no", ("if beat is None", "if not beat"), ('beat = job["started"]', 'beat = job["started"] + 1'))
wrong(3, "no heartbeat yet is fine", ('    if beat is None:\n        beat = job["started"]\n', '    if beat is None:\n        return None\n'))
wrong(3, "no heartbeat yet counts from asked", ('        beat = job["started"]', '        beat = job["asked"]'))
wrong(3, "try from queued", ('now - job["started"] >= TRY', 'now - job["queued"] >= TRY'))
wrong(3, "try before quiet", ('    if now - beat >= QUIET:\n        return "quiet"\n    if now - job["started"] >= TRY:\n        return "try"\n', '    if now - job["started"] >= TRY:\n        return "try"\n    if now - beat >= QUIET:\n        return "quiet"\n'))
wrong(3, "total last", ('    if now - job["asked"] >= TOTAL:\n        return "total"\n', ''), ('        return "try"\n    return None', '        return "try"\n    if now - job["asked"] >= TOTAL:\n        return "total"\n    return None'))
wrong(3, "the queue counts for a running job", ('    if job["started"] is None:\n        waited = now - job["queued"]\n        return "queue" if waited > QUEUE else None\n', '    if now - job["queued"] > QUEUE:\n        return "queue"\n    if job["started"] is None:\n        return None\n'))
wrong(3, "writes the beat into the job", ('    if beat is None:\n        beat = job["started"]', '    if beat is None:\n        beat = job["beat"] = job["started"]\n    job["queued"] = now'))
right(3, "nested another way", whole='''TOTAL, QUEUE, TRY, QUIET = 120, 75, 45, 3
def overdue(job, now):
    waiting = job["started"] is None
    alive = job["started"] if job["beat"] is None else job["beat"]
    rules = [("total", now - job["asked"] >= TOTAL), ("queue", waiting and now - job["queued"] > QUEUE),
             ("quiet", not waiting and now - alive >= QUIET), ("try", not waiting and now - job["started"] >= TRY)]
    return next((name for name, late in rules if late), None)
''')
right(3, "every start in one max", ('    if beat is None:\n        beat = job["started"]\n', '    beat = max(job["started"], beat if beat is not None else 0)\n'))

# ---- Exercise 4
ROOM = "    if started + TRY > job.asked + TOTAL:\n        queue.refuse(job)\n        return\n"
wrong(4, "begins what it can't finish", (ROOM, ""))
wrong(4, "only refuses what's already late", ("started + TRY > job.asked", "started > job.asked"))
wrong(4, "leaves room for 30 minutes", ("started + TRY >", "started + 30 >"))
wrong(4, "refuses at exactly 45 left", ("started + TRY >", "started + TRY >="))
wrong(4, "puts it back, and doesn't refuse", ("queue.refuse(job)", "queue.retry(job)"))
wrong(4, "drops it and says nothing", ("        queue.refuse(job)\n", ""))
wrong(4, "locks first", (ROOM, ""), ("    lock = files.lock(job.company)\n", "    lock = files.lock(job.company)\n" + ROOM))
wrong(4, "still the total, from the start", ("clock.now() - started > TRY", "clock.now() - started > TOTAL"))
wrong(4, "the total, from when it was asked", ("clock.now() - started > TRY", "clock.now() - job.asked > TOTAL"))
wrong(4, "ignores the answer to a heartbeat", ("            if not queue.beat(job, clock.now()):\n                return  # it isn't ours any more\n", "            queue.beat(job, clock.now())\n"))
wrong(4, "stops, and puts back a job that isn't its own", ("                return  # it isn't ours any more", "                raise RuntimeError('lost it')"))
wrong(4, "stops, and finishes what it has", ("                return  # it isn't ours any more", "                break"))
wrong(4, "a cancel is a failure", ("    except Stopped:\n        queue.stopped(job)\n", ""))
wrong(4, "a cancel, after the failures", ("    except Stopped:\n        queue.stopped(job)\n", ""), ("    finally:", "    except Stopped:\n        queue.stopped(job)\n    finally:"))
wrong(4, "a cancel is dropped", ("        queue.stopped(job)\n", "        pass\n"))
wrong(4, "the lock comes off at the end", ("    finally:\n        lock.release()", "    lock.release()"))
wrong(4, "catches the shutdown too", ("except Exception as error", "except BaseException as error"))
wrong(4, "swallows the shutdown", ("    finally:\n        lock.release()", "    except BaseException:\n        pass\n    finally:\n        lock.release()"))
wrong(4, "looks at the time before the heartbeat", ("            if not queue.beat(job, clock.now()):\n                return  # it isn't ours any more\n            if clock.now() - started > TRY:\n                raise TimeoutError(\"this try is too slow\")\n", "            if clock.now() - started > TRY:\n                raise TimeoutError(\"this try is too slow\")\n            if not queue.beat(job, clock.now()):\n                return\n"))
wrong(4, "a slow try is refused", ('raise TimeoutError("this try is too slow")', 'queue.refuse(job)\n                return'))
right(4, "with an else", ("        queue.finish(job, report)\n    except Stopped", "    except Stopped"), ("    finally:", "    else:\n        queue.finish(job, report)\n    finally:"))
right(4, "time left, the other way round", ("started + TRY > job.asked + TOTAL", "TOTAL - (clock.now() - job.asked) < TRY"))
right(4, "puts a slow try back itself", ('raise TimeoutError("this try is too slow")', 'queue.retry(job)\n                return'))

# ---- Exercise 5
SHIELD = """        order = asyncio.create_task(registry.order(company))
        try:
            receipts.append(await asyncio.shield(order))
        except asyncio.CancelledError:
            receipts.append(await order)
            raise
"""
wrong(5, "no finally", ("    try:\n        await files.lock", "    if True:\n        await files.lock"), ('        return "done"\n    finally:\n        await files.unlock(company)', '        await files.unlock(company)\n        return "done"'))
wrong(5, "no shield", (SHIELD, "        receipts.append(await registry.order(company))\n"))
wrong(5, "a shield, and the receipt is lost", (SHIELD, "        receipts.append(await asyncio.shield(registry.order(company)))\n"))
wrong(5, "a task, and no shield", ("asyncio.shield(order)", "order"))
wrong(5, "swallows the cancellation", ("            receipts.append(await order)\n            raise\n", "            receipts.append(await order)\n"))
wrong(5, "returns instead of raising", ("            raise\n", '            return "cancelled"\n'))
wrong(5, "raises straight away", ("            receipts.append(await order)\n            raise\n", "            raise\n"))
wrong(5, "orders again", ("receipts.append(await order)", "receipts.append(await registry.order(company))"))
wrong(5, "catches everything and says done", ("    finally:\n        await files.unlock(company)", '    except asyncio.CancelledError:\n        return "done"\n    finally:\n        await files.unlock(company)'))
wrong(5, "locks before the try", ("    try:\n        await files.lock(company)\n", "    await files.lock(company)\n    try:\n"))
wrong(5, "unlocks only when it's cancelled", ("    finally:\n        await files.unlock(company)", "    except asyncio.CancelledError:\n        await files.unlock(company)\n        raise"))
wrong(5, "shields all of it", whole='''import asyncio
async def write_report(company, files, registry, receipts):
    async def all_of_it():
        await files.lock(company)
        await files.read(company, 1)
        receipts.append(await registry.order(company))
        await files.read(company, 2)
        await files.unlock(company)
        return "done"
    job = asyncio.create_task(all_of_it())
    try:
        return await asyncio.shield(job)
    except asyncio.CancelledError:
        await job
        raise
''')
wrong(5, "gives the receipt twice", ("            receipts.append(await order)\n", "            receipts.append(await order)\n            receipts.append(order.result())\n"))
right(5, "a function that buys and writes it down", (SHIELD, """        async def buy():
            receipts.append(await registry.order(company))
        buying = asyncio.create_task(buy())
        try:
            await asyncio.shield(buying)
        except asyncio.CancelledError:
            await buying
            raise
"""))
right(5, "asyncio.wait", ("            receipts.append(await order)\n", "            await asyncio.wait([order])\n            receipts.append(order.result())\n"))
right(5, "the receipt in a finally", (SHIELD, """        order = asyncio.create_task(registry.order(company))
        try:
            await asyncio.shield(order)
        finally:
            receipts.append(await order)
"""))
