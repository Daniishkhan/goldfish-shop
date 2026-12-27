"""Answers to chapter 34's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 34 tries them all."""

# ---- Exercise 1
for n in (0, 1, 2, 4, 5, -3, 2.5, 3.5):
    wrong(1, f"{n} readers", ("AT_ONCE = 3", f"AT_ONCE = {n}"))
right(1, "a sum", ("AT_ONCE = 3", "AT_ONCE = 1 + 2"))

# ---- Exercise 2
wrong(2, "<= only, no limit", whole='''def wake(rows, now):
    for row in rows:
        if row["due"] <= now and row["state"] == "waiting":
            send(row)
            row["state"] = "sent"
''')
wrong(2, "no state check", ('row["state"] != "waiting" or ', ""))
wrong(2, "only looks for sent", ('row["state"] != "waiting"', 'row["state"] == "sent"'))
wrong(2, "not sorted", ('sorted(rows, key=lambda row: row["due"])', "rows"))
wrong(2, "sorted by claim", ('row["due"])', 'row["claim"])'))
wrong(2, "newest first", ('key=lambda row: row["due"]', 'key=lambda row: -row["due"]'))
wrong(2, "late >= too_late", ("late > limit", "late >= limit"))
wrong(2, "if too_late, so 0 means for ever", ('limit is not None and', 'limit and'))
wrong(2, "stops at the limit, and marks no missed ones", ("        late, limit", "        if sent == LIMIT:\n            break\n        late, limit"))
wrong(2, "missed ones use up the limit", ('row["state"] = "missed"', 'row["state"] = "missed"\n            sent += 1'))
wrong(2, "takes the first three, then looks", ('sorted(rows, key=lambda row: row["due"])', 'sorted(rows, key=lambda row: row["due"])[:LIMIT]'))
wrong(2, "limit of 4", ("sent < LIMIT", "sent <= LIMIT"))
wrong(2, "doesn't write missed down", ('row["state"] = "missed"', "pass"))
wrong(2, "sends the missed ones too", ('row["state"] = "missed"', 'send(row)\n            row["state"] = "missed"'))
wrong(2, "due < now", ('row["due"] > now', 'row["due"] >= now'))
wrong(2, "never writes sent", ('            row["state"] = "sent"\n', ""))
right(2, "two passes", whole='''LIMIT = 3


def wake(rows, now):
    due = [r for r in rows if r["state"] == "waiting" and r["due"] <= now]
    for r in due:
        if r["too_late"] is not None and r["due"] + r["too_late"] < now:
            r["state"] = "missed"
    rest = sorted((r for r in due if r["state"] == "waiting"), key=lambda r: r["due"])
    for r in rest[:LIMIT]:
        r["state"] = "sent"
        send(r)
''')
right(2, "sorts the list itself", ('for row in sorted(rows, key=lambda row: row["due"])', 'rows.sort(key=lambda row: row["due"])\n    for row in rows'))

# ---- Exercise 3
TOP = "from datetime import date, datetime, time, timedelta\n\n\n"
wrong(3, "is it that minute?", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone)
    if (local.hour, local.minute) == (at.hour, at.minute) and local.weekday() in days:
        return local.date()
''')
wrong(3, "that minute, and not twice", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone)
    if (local.hour, local.minute) == (at.hour, at.minute) and local.weekday() in days and local.date() > last:
        return local.date()
''')
wrong(3, "today's only", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone)
    if local.time() >= at and local.weekday() in days and local.date() > last:
        return local.date()
''')
wrong(3, "in UTC", ("now.astimezone(zone)", "now"))
wrong(3, "the date in UTC", ("local.date()", "now.date()"))
wrong(3, "yesterday too, on any day", ("    while name.weekday() not in days:\n        name -= timedelta(days=1)\n", ""))
wrong(3, "if, not while", ("while name", "if name"))
wrong(3, "goes forward", ("in days:\n        name -=", "in days:\n        name +="))
wrong(3, "ignores last", ("if name > last else None", ""))
wrong(3, "name >= last", ("name > last", "name >= last"))
wrong(3, "name != last", ("name > last", "name != last"))
wrong(3, "<= at", ("local.time() < at", "local.time() <= at"))
wrong(3, "the oldest that was missed", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone)
    name = last + timedelta(days=1)
    while name.weekday() not in days:
        name += timedelta(days=1)
    if name < local.date() or (name == local.date() and local.time() >= at):
        return name
''')
wrong(3, "24 hours after the last one", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    due = datetime.combine(last, at, tzinfo=zone).astimezone(now.tzinfo) + timedelta(hours=24)
    if now >= due:
        return now.astimezone(zone).date()
''')
right(3, "a list of candidates", whole=TOP + '''def run_to_make(now, last, at, days, zone):
    local = now.astimezone(zone).replace(tzinfo=None)
    for back in range(8):
        name = local.date() - timedelta(days=back)
        if name.weekday() in days and datetime.combine(name, at) <= local:
            return name if name > last else None
''')
right(3, "shifts the clock back", ("    name = local.date()\n    if local.time() < at:\n        name -= timedelta(days=1)\n", "    name = (local.replace(tzinfo=None) - timedelta(hours=at.hour, minutes=at.minute)).date()\n"))

# ---- Exercise 4
READ = "inbox.between(read_until(db), now)"
CHECK = "        if not came:\n            letter = model.write(claim, \"remind them\")\n            mail.send(claim, letter, key=f\"remind-{claim}\")\n"
wrong(4, "the last hour", (READ, "inbox.between(now - HOUR, now)"))
wrong(4, "never moves the note", ("    set_read_until(db, now)\n", ""))
wrong(4, "moves the note first", ("    for letter in " + READ, "    since = read_until(db)\n    set_read_until(db, now)\n    for letter in inbox.between(since, now)"), ("            (claim,))\n    set_read_until(db, now)\n", "            (claim,))\n"))
wrong(4, "the note says when it finished", ("    set_read_until(db, now)", "    set_read_until(db, clock.now())"))
wrong(4, "nobody asks whether it came", ("if not came", "if True"))
wrong(4, "compares with the clock", ("def remind(db, model, mail)", "def remind(db, model, mail, clock)"), ("(read_until(db),)).fetchall()", "(clock.now(),)).fetchall()"), ("remind(db, model, mail)\n        clock", "remind(db, model, mail, clock)\n        clock"))
wrong(4, "reminds first", ("        read_letters(db, model, inbox, clock)\n        remind(db, model, mail)\n", "        remind(db, model, mail, clock)\n        read_letters(db, model, inbox, clock)\n"), ("def remind(db, model, mail)", "def remind(db, model, mail, clock)"), ("(read_until(db),)).fetchall()", "(clock.now(),)).fetchall()"))
wrong(4, "still a new key, and marks at the end", ('key=f"remind-{claim}"', "key=str(uuid4())"))
wrong(4, "marks before it sends", (CHECK + '        db.execute(\n            "UPDATE waits SET done = 1 WHERE claim = ?",\n            (claim,))\n', '        db.execute(\n            "UPDATE waits SET done = 1 WHERE claim = ?",\n            (claim,))\n' + CHECK))
wrong(4, "never marks", ('        db.execute(\n            "UPDATE waits SET done = 1 WHERE claim = ?",\n            (claim,))\n', ""), ('key=f"remind-{claim}"', "key=str(uuid4())"))
wrong(4, "28 days", ("30 * DAY", "28 * DAY"))
wrong(4, "one key for all", ('key=f"remind-{claim}"', 'key="remind"'))
wrong(4, "the letter is written on day 0", ('"""INSERT OR IGNORE INTO waits (claim, due)\n           VALUES (?, ?)""",\n        (claim, clock.now() + 30 * DAY))', '"INSERT INTO waits (claim, due, letter) VALUES (?, ?, ?)",\n        (claim, clock.now() + 30 * DAY, model.write(claim, "remind them")))'), ('letter = model.write(claim, "remind them")', 'letter = db.execute("SELECT letter FROM waits WHERE claim = ?", (claim,)).fetchone()[0]'))
wrong(4, "skips the ones it isn't sure of, for ever", ("            mail.send(claim, letter, key=f\"remind-{claim}\")", "            if read_until(db) % 2:\n                mail.send(claim, letter, key=f\"remind-{claim}\")"))
right(4, "one query for both", whole=answer(4)[:answer(4).index("def remind(")] + '''def remind(db, model, mail):
    rows = db.execute("""SELECT claim FROM waits WHERE done = 0 AND due <= ? AND claim NOT IN (SELECT claim FROM arrived)""", (read_until(db),)).fetchall()
    for (claim,) in rows:
        mail.send(claim, model.write(claim, "remind them"), f"reminder for {claim}")
        db.execute("UPDATE waits SET done = 1 WHERE claim = ?", (claim,))


def main(db, model, mail, inbox, clock):
    while True:
        read_letters(db, model, inbox, clock)
        remind(db, model, mail)
        clock.sleep(HOUR)
''')
right(4, "moves the note after each letter's batch, and deletes rows", ('"UPDATE waits SET done = 1 WHERE claim = ?"', '"DELETE FROM waits WHERE claim = ?"'))

# ---- Exercise 5
wrong(5, "the chapter's engine: never writes down how a wait ended", ('                event["result"] = came[0]\n', "                result = came[0]; n += 1; continue\n"), ('                event["result"] = None\n', "                result = None; n += 1; continue\n"), ("if called == name and at <= due]", "if called == name]"))
wrong(5, "any time counts", ("if called == name and at <= due]", "if called == name]"))
wrong(5, "at < due", ("at <= due]", "at < due]"))
wrong(5, "checks the clock first", ("            if came:\n                event[\"result\"] = came[0]\n            elif now >= due:\n                event[\"result\"] = None\n", "            if now >= due:\n                event[\"result\"] = None\n            elif came:\n                event[\"result\"] = came[0]\n"))
wrong(5, "any message", ("if called == name and", "if"))
wrong(5, "the last one", ("came[0]", "came[-1]"))
wrong(5, "looks at the value, not at whether it came", ("            if came:", "            if came and came[0]:"))
wrong(5, "due from today, every time", ('due = event["due"]', "due = now + step[2]"))
wrong(5, "runs actions again", ('history.append({"result": actions[name]()})', 'history.append({"result": actions[name]()}) if n < 1 else None'))
wrong(5, "doesn't save what an action returned", ('history.append({"result": actions[name]()})', 'history.append({"result": actions[name]() and None})'))
wrong(5, "now > due", ("now >= due", "now > due"))
wrong(5, "only messages that came after the wait began", ("and at <= due]", "and due - step[2] <= at <= due]"))
wrong(5, "keeps the history in memory", ("def advance(", "MINE = []\n\n\ndef advance("), ("    steps, result, n = workflow(), None, 0\n", "    steps, result, n = workflow(), None, 0\n    history = MINE\n"))
wrong(5, "returns without the value", ('return "finished", end.value', 'return "finished", None'))
right(5, "lists in place of dicts", whole='''def advance(workflow, actions, history, messages, now):
    job, n = workflow(), 0
    try:
        step = next(job)
        while True:
            if len(history) <= n:
                history.append(["done", actions[step[1]]()] if step[0] == "do" else ["open", now + step[2]])
            state, value = history[n]
            if state == "open":
                hit = next((m for m in messages if m[1] == step[1] and m[0] <= value), None)
                if hit is None and now < value:
                    return "waiting", value
                history[n] = ["done", hit[2] if hit else None]
                value = history[n][1]
            n += 1
            step = job.send(value)
    except StopIteration as end:
        return "finished", end.value
''')
