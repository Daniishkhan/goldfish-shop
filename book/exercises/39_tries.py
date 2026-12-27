"""Answers to chapter 39's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 39 tries them all."""

# ---- Exercise 1
wrong(1, "a lease of 22", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 22"))
right(1, "a lease of 23", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 23"))
right(1, "a lease of 30", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 30"))
wrong(1, "a lease of 31", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 31"))
wrong(1, "a lease of 46", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 46"))
wrong(1, "a lease of 0", ("LEASE_SECONDS = 28", "LEASE_SECONDS = 0"))

# ---- Exercise 2
wrong(2, 'no try back', ('        row["attempts"] -= 1\n', ''))
wrong(2, 'no wait', ('        row["run_after"] = now + error.wait\n', ''))
wrong(2, 'waits from 0', ('now + error.wait', 'error.wait'))
wrong(2, 'always 60', ('error.wait', '60'))
wrong(2, 'attempts set to 0', ('row["attempts"] -= 1', 'row["attempts"] = 0'))
wrong(2, 'dead check first', ('    if isinstance(error, Overloaded):', '    if row["attempts"] >= 3:\n        row["state"] = "dead"\n        return\n    if isinstance(error, Overloaded):'))
wrong(2, 'a hopeless file gets three tries', ('    if isinstance(error, ValueError):\n        row["state"] = "dead"\n        return\n', ''))
wrong(2, 'everything else is dead at once', ('isinstance(error, ValueError)', 'True'))
right(2, 'by what it has, not what it is', ('isinstance(error, Overloaded)', 'hasattr(error, "wait")'))
S3 = "AND token = ? AND state = 'running'"

# ---- Exercise 3
wrong(3, 'renew: no token', ("SET lease_until = ?\n        WHERE id = ? AND token = ? AND state = 'running'\n    \"\"\", (now + 30, job, token)", "SET lease_until = ?\n        WHERE id = ? AND state = 'running'\n    \"\"\", (now + 30, job)"))
wrong(3, 'renew: no state', ("SET lease_until = ?\n        WHERE id = ? " + S3, "SET lease_until = ?\n        WHERE id = ? AND token = ?"))
wrong(3, 'save: no state', ("SET state = ?, answer = ?\n        WHERE id = ? " + S3, "SET state = ?, answer = ?\n        WHERE id = ? AND token = ?"))
wrong(3, 'no attempts in claim', (', attempts = attempts + 1', ''))
wrong(3, 'no token in claim', ('token = token + 1, ', ''))
wrong(3, 'ignores run_after', (' AND run_after <= :now', ''))
wrong(3, 'lease_until < now', ('AND lease_until <= :now)', 'AND lease_until < :now)'))
wrong(3, 'dead after 2', ('attempts >= 3', 'attempts >= 2'))
wrong(3, 'dead after 4', ('attempts >= 3', 'attempts >= 4'))
wrong(3, 'lends for 60', (':now + 30', ':now + 60'))
wrong(3, 'renew adds 30', ('SET lease_until = ?', 'SET lease_until = lease_until + 30 + 0 * ?'))
wrong(3, 'save ignores its state', ('(state, answer, job, token)', '("done", answer, job, token)'))
wrong(3, 'dead rule without a state', ("WHERE state = 'running' AND lease_until <= ?", "WHERE lease_until <= ?"))
wrong(3, "dead rule with state != 'done'", ("WHERE state = 'running' AND lease_until <= ?", "WHERE state != 'done' AND lease_until <= ?"))
wrong(3, 'ORDER BY state, id', ('ORDER BY id LIMIT 1', 'ORDER BY state, id LIMIT 1'))
wrong(3, 'ORDER BY lease_until, id', ('ORDER BY id LIMIT 1', 'ORDER BY lease_until, id LIMIT 1'))
wrong(3, 'no ORDER BY', ('ORDER BY id LIMIT 1', 'LIMIT 1'))
wrong(3, 'ORDER BY id DESC', ('ORDER BY id LIMIT 1', 'ORDER BY id DESC LIMIT 1'))
wrong(3, 'both conditions on both states', ("WHERE (state = 'queued' AND run_after <= :now)\n             OR (state = 'running' AND lease_until <= :now)", "WHERE state IN ('queued', 'running') AND lease_until <= :now AND run_after <= :now"))
wrong(3, 'counts loans, not tries', ('AND attempts >= 3', 'AND token >= 3'))
wrong(3, 'claim adds 30 to the old lease', ('lease_until = :now + 30', 'lease_until = lease_until + 30 + 0 * :now'))
wrong(3, 'gives up on one file, and returns', ('    """, (now,))\n    return', '    """, (now,)).rowcount\n    if db.execute("SELECT changes()").fetchone()[0]:\n        return None\n    return'))
RENEW, SAVE3 = answer(3).index('def renew'), answer(3).index('def save')
two = '''def claim(db, now):
    db.execute("UPDATE jobs SET state = 'dead' WHERE state = 'running' AND lease_until <= ? AND attempts >= 3", (now,))
    row = db.execute("""SELECT id, token FROM jobs WHERE (state = 'queued' AND run_after <= :now)
                        OR (state = 'running' AND lease_until <= :now) ORDER BY id LIMIT 1""", {"now": now}).fetchone()
    if row is None:
        return None
    job, token = row
    %s
    return (job, token + 1)


'''
wrong(3, 'claim: a SELECT and then an UPDATE', whole=two % 'db.execute("UPDATE jobs SET state = \'running\', lease_until = ?, token = token + 1, attempts = attempts + 1 WHERE id = ?", (now + 30, job))' + answer(3)[RENEW:])
right(3, 'claim: two queries, and the UPDATE checks the token', whole=(two % 'if not db.execute("UPDATE jobs SET state = \'running\', lease_until = ?, token = token + 1, attempts = attempts + 1 WHERE id = ? AND token = ?", (now + 30, job, token)).rowcount:\n        return claim(db, now)') + answer(3)[RENEW:])
wrong(3, 'renew: looks at the token, then updates by id', whole=answer(3)[:RENEW] + '''def renew(db, job, token, now):
    row = db.execute("SELECT token, state FROM jobs WHERE id = ?", (job,)).fetchone()
    if row != (token, "running"):
        return False
    db.execute("UPDATE jobs SET lease_until = ? WHERE id = ?", (now + 30, job))
    return True


''' + answer(3)[SAVE3:])
wrong(3, 'save: looks at the token, then updates by id', whole=answer(3)[:SAVE3] + '''def save(db, job, token, answer, state="done"):
    row = db.execute("SELECT token, state FROM jobs WHERE id = ?", (job,)).fetchone()
    if row != (token, "running"):
        return False
    db.execute("UPDATE jobs SET state = ?, answer = ? WHERE id = ?", (state, answer, job))
    return True
''')
right(3, 'a WITH, and lowercase', whole='''def claim(db, now):
    db.execute("update jobs set state = 'dead' where state = 'running' and lease_until <= ? and attempts >= 3", (now,))
    return db.execute("""with next as (select id from jobs where state = 'queued' and run_after <= :now or state = 'running' and lease_until <= :now order by id limit 1)
        update jobs set state = 'running', lease_until = :now + 30, token = token + 1, attempts = attempts + 1 where id in (select id from next) returning id, token""", {"now": now}).fetchone()


''' + answer(3)[RENEW:])
right(3, 'RETURNING in place of rowcount', ("AND state = 'running'\n    \"\"\", (now + 30, job, token)).rowcount\n    return changed == 1", "AND state = 'running' RETURNING id\n    \"\"\", (now + 30, job, token)).fetchone()\n    return changed is not None"))
READ = '''        for answer in model.read(doc):
            if not renew(db, job, token, clock.now()):
                return  # it isn't ours any more, so stop paying
            if clock.now() - started > 300:
                raise TimeoutError  # it counts as a try
'''
SAVE = '''    ok = supported(answer["amount"], answer["quote"], doc)
    state = "done" if ok else "review"
    save(db, job, token, answer["amount"], state)
    send_saved(db, claims)
'''
OVER, NEVER, REST = '''    except Overloaded as error:
        hand_back(db, job, token, clock.now() + error.wait)
        return
''', '''    except ValueError:
        set_aside(db, job, token)
        return
''', '''    except Exception:
        fail(db, job, token)
        return
'''
FIRST, TAKE = '    send_saved(db, claims)  # a dead worker may have left some\n', '    got = claim(db, clock.now())\n    if got is None:\n        clock.sleep(1)\n        return\n    job, token, doc = got\n'

# ---- Exercise 4
wrong(4, 'no renewals', (READ, '        *_, answer = model.read(doc)\n'))
wrong(4, 'renews, and ignores a no', (READ, '        for answer in model.read(doc):\n            renew(db, job, token, clock.now())\n'))
wrong(4, 'renews only after reading', (READ, '        *_, answer = model.read(doc)\n        if not renew(db, job, token, clock.now()):\n            return\n'))
wrong(4, 'an outage counts as a failure', ('hand_back(db, job, token, clock.now() + error.wait)', 'fail(db, job, token)'))
wrong(4, 'hands back with no wait', ('clock.now() + error.wait', 'clock.now()'))
wrong(4, 'sleeps through the outage', (OVER, '    except Overloaded as error:\n        clock.sleep(error.wait)\n        return\n'))
wrong(4, 'reads in a loop, asleep through the outage', ('    try:\n' + READ + OVER, '    try:\n        while True:\n            try:\n' + '\n'.join('        ' + l if l else l for l in READ.split('\n')) + '                break\n            except Overloaded as error:\n                clock.sleep(error.wait)\n'))
wrong(4, 'its own query, and no try back', ('hand_back(db, job, token, clock.now() + error.wait)', 'db.execute("UPDATE jobs SET state = \'queued\', run_after = ? WHERE id = ? AND token = ? AND state = \'running\'", (clock.now() + error.wait, job, token))'))
wrong(4, 'a hopeless file is handed back', ('set_aside(db, job, token)', 'hand_back(db, job, token, clock.now())'))
wrong(4, 'a hopeless file gets three tries', (NEVER, ''))
wrong(4, 'a strange error is hopeless', ('fail(db, job, token)', 'set_aside(db, job, token)'))
wrong(4, 'a strange error is handed back', ('fail(db, job, token)', 'hand_back(db, job, token, clock.now())'))
wrong(4, "a strange error isn't caught", (REST, ''))
wrong(4, 'one except for everything', (OVER + NEVER, ''))
wrong(4, 'the branches in the wrong order', (OVER + NEVER + REST, REST + OVER + NEVER))
wrong(4, 'late, and fails it without a token', ('fail(db, job, token)', 'db.execute("UPDATE jobs SET state = \'queued\' WHERE id = ?", (job,))'))
wrong(4, 'late, and hands it back without a token', ('hand_back(db, job, token, clock.now() + error.wait)', 'db.execute("UPDATE jobs SET state = \'queued\', attempts = attempts - 1, run_after = ? WHERE id = ?", (clock.now() + error.wait, job))'))
wrong(4, 'late, and sets it aside without a token', ('set_aside(db, job, token)', 'db.execute("UPDATE jobs SET state = \'dead\' WHERE id = ?", (job,))'))
wrong(4, 'looks, and then takes', (TAKE, '''    now = clock.now()
    row = db.execute("SELECT id, doc FROM jobs WHERE (state = 'queued' AND run_after <= ?) OR (state = 'running' AND lease_until <= ?) ORDER BY id LIMIT 1", (now, now)).fetchone()
    if row is None:
        clock.sleep(1)
        return
    job, doc = row
    token = db.execute("UPDATE jobs SET state = 'running', lease_until = ?, token = token + 1, attempts = attempts + 1 WHERE id = ? RETURNING token", (now + 30, job)).fetchone()[0]
'''))
wrong(4, 'no check', ('"done" if ok else "review"', '"done"'))
wrong(4, 'only looks for the quote', ('supported(answer["amount"], answer["quote"], doc)', 'answer["quote"] in doc'))
wrong(4, 'only looks for the value', ('supported(answer["amount"], answer["quote"], doc)', 'answer["amount"] in answer["quote"]'))
wrong(4, 'an unsupported answer is a failure', (SAVE, '    if not supported(answer["amount"], answer["quote"], doc):\n        fail(db, job, token)\n        return\n    save(db, job, token, answer["amount"])\n    send_saved(db, claims)\n'))
wrong(4, 'posts, and then saves', (SAVE, SAVE.replace('    save(', '    if ok:\n        try:\n            claims.post(job, answer["amount"], key=f"claim-{job}")\n        except Exception:\n            pass\n    save(')))
wrong(4, 'saves, ignores a no, and posts its own', (SAVE, SAVE.replace('    send_saved(db, claims)\n', '    if ok:\n        try:\n            claims.post(job, answer["amount"], key=f"claim-{job}")\n        except Exception:\n            pass\n')))
wrong(4, 'posts after a good save, with a new key', (SAVE, '    import uuid\n' + SAVE.replace('    save(', '    good = save(').replace('    send_saved(db, claims)\n', '    if good and ok:\n        try:\n            claims.post(job, answer["amount"], key=str(uuid.uuid4()))\n            db.execute("UPDATE jobs SET sent = 1 WHERE id = ?", (job,))\n        except Exception:\n            pass\n')))
wrong(4, 'never sends', ('    send_saved(db, claims)\n', ''), (FIRST, ''))
wrong(4, 'sends only at the end', (FIRST, ''))
right(4, 'sends only at the start', (SAVE, SAVE.replace('    send_saved(db, claims)\n', '')))
right(4, 'sends when idle, and at the end', (FIRST, ''), ('        clock.sleep(1)\n', '        send_saved(db, claims)\n        clock.sleep(1)\n'))
wrong(4, 'never sleeps', ('        clock.sleep(1)\n', ''))
wrong(4, 'a fresh token before saving', ('    save(db, job, token,', '    token = db.execute("SELECT token FROM jobs WHERE id = ?", (job,)).fetchone()[0]\n    save(db, job, token,'))
right(4, 'commits', (TAKE, TAKE.replace('    if got is None', '    db.commit()\n    if got is None')))
right(4, 'with db', (TAKE, TAKE.replace('    got = claim(db, clock.now())', '    with db:\n        got = claim(db, clock.now())')))
right(4, 'saves inside the try', (READ, READ + '        ok = supported(answer["amount"], answer["quote"], doc)\n        save(db, job, token, answer["amount"], "done" if ok else "review")\n'), (SAVE, '    send_saved(db, claims)\n'))
right(4, 'its own claim, in lowercase', (TAKE, '''    now = clock.now()
    db.execute("update jobs set state = 'dead' where state = 'running' and lease_until <= ? and attempts >= 3", (now,))
    got = db.execute("""update jobs set state = 'running', lease_until = :now + 30, token = token + 1, attempts = attempts + 1
        where id = (select id from jobs where state = 'queued' and run_after <= :now or state = 'running' and lease_until <= :now order by id limit 1) returning id, token, doc""", {"now": now}).fetchone()
    if got is None:
        clock.sleep(1)
        return
    job, token, doc = got
'''))
LIMIT = '            if clock.now() - started > 300:\n                raise TimeoutError  # it counts as a try\n'
wrong(4, 'no time limit', (LIMIT, ''))
wrong(4, 'out of time, and hands it back', (LIMIT, LIMIT.replace('raise TimeoutError  # it counts as a try', 'hand_back(db, job, token, clock.now() + 60)\n                return')))
wrong(4, 'out of time, and sets it aside at once', (LIMIT, LIMIT.replace('raise TimeoutError  # it counts as a try', 'set_aside(db, job, token)\n                return')))
wrong(4, 'a limit of one minute', ('started > 300', 'started > 60'))
wrong(4, 'out of time, and saves what it has', (LIMIT, LIMIT.replace('raise TimeoutError  # it counts as a try', 'break')))
right(4, 'out of time, and calls fail', (LIMIT, LIMIT.replace('raise TimeoutError  # it counts as a try', 'fail(db, job, token)\n                return')))
right(4, 'looks at the clock before it renews', (READ, '        for answer in model.read(doc):\n' + LIMIT + '            if not renew(db, job, token, clock.now()):\n                return\n'))
right(4, 'out of time, and only gives up the lease', (LIMIT, LIMIT.replace('raise TimeoutError  # it counts as a try', 'return')))
right(4, 'five minutes, with >=', ('started > 300', 'started >= 300'))
wrong(4, 'catches BaseException', ('except Exception:', 'except BaseException:'))
wrong(4, 'a bare except', ('except Exception:', 'except:'))
right(4, 'a finally that puts it back', (REST, REST + '    finally:\n        db.execute("UPDATE jobs SET state = \'queued\' WHERE id = ? AND token = ? AND state = \'running\' AND answer IS NULL AND lease_until < 0", (job, token))\n'))
wrong(4, 'a finally that hands back what is left', (SAVE, SAVE.replace('    ok = ', '    ok = ')), (REST, REST + '    finally:\n        import sys\n        if sys.exc_info()[0]:\n            fail(db, job, token)\n'))

# ---- Exercise 5
wrong(5, 'ignores the unfinished', ('done = count["done"] / files', 'done = 1.0'))
wrong(5, 'nothing marked is 0', ('if marks else None', 'if marks else 0.0'))
wrong(5, 'at_most is the share done', ('None if right is None else at_least + (1 - done)', 'None if right is None else done'))
wrong(5, 'at_most is 1', ('at_least + (1 - done)', '1.0'))
wrong(5, 'by truthiness', ('None if right is None else right * done', 'right * done if right else None'), ('None if right is None else at_least + (1 - done)', 'at_least + (1 - done) if right else None'))
wrong(5, 'rounds right first', ('sum(marks.values()) / len(marks) if', 'round(sum(marks.values()) / len(marks), 2) if'))
wrong(5, 'rounds to 2 places', ('round(x, 3)', 'round(x, 2)'))
wrong(5, 'review left out of the total', ('done = count["done"] / files', 'done = count["done"] / (files - count["review"])'))
wrong(5, 'only queued and running are unfinished', ('files - sum(count.values())', 'states.count("queued") + states.count("running")'))
wrong(5, 'sizes by hand, 100 is in the middle', ('low <= r["pages"] < high', 'low < r["pages"] <= high'))
wrong(5, 'done_by_size by money', ('share(len(ok) / len(these))', 'share(sum(r["money"] for r in ok) / sum(r["money"] for r in these))'))
wrong(5, 'an empty size is 0', ('if these:', 'if True:'), ('/ len(these)', '/ max(1, len(these))'))
wrong(5, 'review counts as done', ('for r in rows if r["state"] == "done")', 'for r in rows if r["state"] in ("done", "review"))'))
wrong(5, 'money by files', ('share(kept / money)', 'share(done)'))
