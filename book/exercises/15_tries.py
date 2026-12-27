"""Answers to chapter 15's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 15 tries them all."""

# ---- Exercise 1
for n in (0, 14, 20, 21, 28, 100, 2500):
    wrong(1, f"show {n}", ("SHOW = 25", f"SHOW = {n}"))
for n in (22, 27):
    right(1, f"show {n}", ("SHOW = 25", f"SHOW = {n}"))

# ---- Exercise 2
wrong(2, "always True", ("return False, (f\"Nothing was changed. Order", "return True, (f\"Nothing was changed. Order"))
wrong(2, "no state in it", ("f\"{row[0]}, so it can't be cancelled now.\"", "f\"not open, so it can't be cancelled now.\""))
wrong(2, "guesses that it was shipped", ("{row[0]}", "shipped"))
wrong(2, "no number", ("Order {order} is \"", "This order is \""))
wrong(2, "doesn't look for a missing order", ("    if row is None:\n        return False, (f\"Nothing was changed. There's no order \"\n                       f\"{order}. Call find_orders.\")\n", "    row = row or ('missing',)\n"))
wrong(2, "no open in the WHERE", (" AND state = 'open'", ""))
wrong(2, "no id in the WHERE", ("WHERE id = ? AND state = 'open'\"\"\", (order,)", "WHERE state = 'open'\"\"\", ()"))
wrong(2, "looks afterwards, and calls every cancelled order its own", whole='''def cancel(db, order):
    db.execute("UPDATE orders SET state = 'cancelled' WHERE id = ? AND state = 'open'", (order,))
    row = db.execute("SELECT state FROM orders WHERE id = ?", (order,)).fetchone()
    if row is None:
        return False, "Nothing was changed. There's no order with that number."
    if row[0] == "cancelled":
        return True, f"Order {order} is cancelled."
    return False, f"Nothing was changed. Order {order} is {row[0]}."
''')
wrong(2, "returns only a message", ("return True, f\"Order", "return f\"Order"))
right(2, "looks first", whole='''def cancel(db, order):
    row = db.execute("select state from orders where id = ?", (order,)).fetchone()
    if not row:
        return False, "Nothing was changed. No order has that number."
    if row[0] != "open" or not db.execute("update orders set state = 'cancelled' where id = ? and state = 'open'", (order,)).rowcount:
        return False, f"Nothing was changed: {order} is already {row[0]}."
    return True, f"Cancelled order {order}."
''')
right(2, "RETURNING", ("(order,)).rowcount", "(order,)).fetchall()"), ("AND state = 'open'\"\"\"", "AND state = 'open' RETURNING id\"\"\""))

# ---- Exercise 3
wrong(3, "the raw error", ("text = BROKEN.format(number=log(error))", "log(error)\n            text = f'Error: {error!r}'"))
wrong(3, "the raw error behind the sentence", ("BROKEN.format(number=log(error))", "BROKEN.format(number=log(error)) + str(error)"))
wrong(3, "doesn't log", ("log(error)", "4711"))
wrong(3, "no number", ("BROKEN.format(number=log(error))", "BROKEN if log(error) else ''"))
wrong(3, "waits after the last", ("            if call < 2:\n                clock.sleep(error.wait)", "            clock.sleep(error.wait)"))
wrong(3, "doesn't wait", ("            if call < 2:\n                clock.sleep(error.wait)", "            pass"))
wrong(3, "always waits 2", ("clock.sleep(error.wait)", "clock.sleep(2)"))
wrong(3, "two calls", ("range(3)", "range(2)"), ("call < 2", "call < 1"))
wrong(3, "four calls", ("range(3)", "range(4)"), ("call < 2", "call < 3"))
wrong(3, "tries again after any error", ("            text = BROKEN.format(number=log(error))\n            return {\"content\": text, \"is_error\": True}", "            text = BROKEN.format(number=log(error))\n    return {\"content\": text, \"is_error\": True}"))
wrong(3, "a refusal isn't marked", ("\"content\": str(error), \"is_error\": True", "\"content\": str(error), \"is_error\": False"))
wrong(3, "busy isn't marked", ("\"content\": STILL_BUSY, \"is_error\": True", "\"content\": STILL_BUSY, \"is_error\": False"))
wrong(3, "catches Exception first", ("except CantDo as error:\n            return {\"content\": str(error)", "except Exception as error:\n            return {\"content\": str(error)"))
wrong(3, "a refusal is logged as a break", ("        except CantDo as error:\n            return {\"content\": str(error), \"is_error\": True}\n", ""))
wrong(3, "looks for the word error", ("return {\"content\": tool(**args), \"is_error\": False}", "text = tool(**args)\n            return {\"content\": text, \"is_error\": 'error' in text}"))
wrong(3, "calls it twice when it works", ("return {\"content\": tool(**args), \"is_error\": False}", "tool(**args)\n            return {\"content\": tool(**args), \"is_error\": False}"))
wrong(3, "for ever", ("for call in range(3):", "call = 0\n    while True:"))
right(3, "one except, and isinstance", whole=unsolved(3)[:unsolved(3).index("def run_tool")] + '''def run_tool(tool, args, clock, log):
    calls = 0
    while True:
        calls += 1
        try:
            content, bad = tool(**args), False
        except Exception as error:
            bad = True
            if isinstance(error, Busy):
                if calls != 3:
                    clock.sleep(error.wait)
                    continue
                content = STILL_BUSY
            elif isinstance(error, CantDo):
                content = f"{error}"
            else:
                content = BROKEN.replace("{number}", str(log(error)))
        return dict(is_error=bad, content=content)
''')

# ---- Exercise 4: each fault put back, one at a time
wrong(4, "cuts, and says nothing", ("    if len(rows) > 20:\n        lines.append(f\"These are the newest 20 of {len(rows)}. \"\n                     \"To see others, give a month, like 2026-03.\")\n", ""))
wrong(4, "says that it was cut, and not how many", ("newest 20 of {len(rows)}. ", "newest 20. "))
wrong(4, "says so with exactly 20", ("len(rows) > 20", "len(rows) >= 20"))
wrong(4, "month does nothing", ("(customer, month + \"%\")", "(customer, \"%\")"))
wrong(4, "oldest first", ("ORDER BY day DESC", "ORDER BY day"))
wrong(4, "doesn't check the customer", ("\"SELECT 1 FROM orders WHERE id = ? AND customer = ?\",\n        (order, customer)", "\"SELECT 1 FROM orders WHERE id = ?\",\n        (order,)"))
wrong(4, "gives away whose order it is", whole=answer(4).replace("    if mine is None:\n", "    if mine is None and db.execute('SELECT 1 FROM orders WHERE id = ?', (order,)).fetchone():\n        return f'There is no order {order} of yours, it belongs to another customer.'\n    if mine is None:\n"))
wrong(4, "suggests a reason", ("Ask the customer what happened.", "Ask the customer. It could be damaged."))
wrong(4, "lists the reasons", ("Ask the customer what happened.\")", "Ask the customer: \" + ', '.join(REASONS))"))
wrong(4, "takes any reason", ("reason not in REASONS", "not reason"))
wrong(4, "limit on the call", ("    key = reserve(db, order, cents)\n    if key is None:\n", "    key = f'{order}-{cents}-{db.execute(\"SELECT COUNT(*) FROM refunds\").fetchone()[0]}'\n    db.execute('INSERT INTO refunds VALUES (?, ?, ?, ?)', (key, order, cents, 'unknown'))\n    if dollars > LIMIT:\n"))
wrong(4, "the message has the limit in it", ("A person has to decide, ", "More than $200 needs a person, "))
wrong(4, "no number", ("they have it as request {number}", "they have it now"))
wrong(4, "doesn't open a request", ("number = ask_a_person(db, order, cents)", "number = 641"))
wrong(4, "int, and not round", ("round(dollars * 100)", "int(dollars * 100)"))
wrong(4, "a new key each time", ("bank.refund(order, cents, key)", "bank.refund(order, cents, object())"))
wrong(4, "no key", ("bank.refund(order, cents, key)", "bank.refund(order, cents)"))
wrong(4, "the raw error", ("    except Exception:\n        return (\"The bank", "    except Exception as error:\n        return (f\"{error!r} The bank"))
wrong(4, "calls it failed after a timeout", ("    except Exception:\n", "    except Exception:\n        settle(db, key, 'failed')\n"))
wrong(4, "calls it paid after a timeout", ("    except Exception:\n", "    except Exception:\n        settle(db, key, 'paid')\n"))
wrong(4, "says that it failed", ("so we don't know ", "so it failed, and we can't say "))
wrong(4, "always says paid", ("The bank says {answer}:", "The bank says paid:"))
wrong(4, "always records paid", ("settle(db, key, answer)", "settle(db, key, 'paid')"))
wrong(4, "never settles", ("    settle(db, key, answer)\n", ""))
wrong(4, "tries again by itself, with a new reservation", ("    except Exception:\n", "    except Exception:\n        settle(db, key, 'failed')\n        return refund(db, bank, customer, order, dollars, reason)\n    except KeyError:\n"))
wrong(4, "looks at the reason only after it has reserved", whole=answer(4).replace("    if reason not in REASONS:\n        return (\"Nothing was refunded. That isn't one of our \"\n                \"reasons. Ask the customer what happened.\")\n", "").replace("    try:\n", "    bank.refund(order, cents, key) if reason not in REASONS else None\n    if reason not in REASONS:\n        return 'Ask the customer.'\n    try:\n"))
wrong(4, "asks a person before it looks whose order it is", ("    mine = db.execute(\n", "    if dollars > LIMIT:\n        return f'It is request {ask_a_person(db, order, round(dollars * 100))}, no order'\n    mine = db.execute(\n"))
right(4, "Decimal, and one lookup", ("round(dollars * 100)", "int(__import__('decimal').Decimal(str(dollars)) * 100)"))
right(4, "a count of its own", ("ORDER BY day DESC\"\"\",\n", "ORDER BY day DESC, id DESC\"\"\",\n"))
right(4, "other words", ("The bank didn't answer, so we don't know \"\n                \"whether the money went.", "I don't know whether this \"\n                \"went through."))

# ---- Exercise 5
wrong(5, "replaces the first of many", ("if len(places) == 1:", "if places:"))
wrong(5, "count instead of find", ("at = text.find(old, at + 1)", "at = text.find(old, at + len(old))"))
wrong(5, "lines from 0", ("text.count(\"\\n\", 0, at) + 1", "text.count(\"\\n\", 0, at)"))
wrong(5, "near lines from 0", ("near = [i + 1 for", "near = [i for"))
wrong(5, "a line is listed twice", ("sorted({text.count(\"\\n\", 0, at) + 1 for at in places})", "[text.count(\"\\n\", 0, at) + 1 for at in places]"))
wrong(5, "looks line by line, like the demo", ("sorted({text.count(\"\\n\", 0, at) + 1 for at in places})", "[i for i, line in enumerate(text.split(\"\\n\"), 1) if old in line]"))
wrong(5, "tabs become spaces, like the demo", ("    places, at = [], text.find(old)", "    text, old, new = text.expandtabs(), old.expandtabs(), new.expandtabs()\n    places, at = [], text.find(old)"))
wrong(5, "splitlines and join", ("after = text[:at] + new + text[at + len(old):]", "after = \"\\n\".join((text[:at] + new + text[at + len(old):]).splitlines())"))
wrong(5, "edits the near one anyway", ("    if near:\n", "    if len(near) == 1:\n        return answer(text.replace(have[near[0] - 1], new), near, \"\")\n    if near:\n"))
wrong(5, "no near ones", ("    if near:\n", "    if False:\n"))
wrong(5, "a piece of a line counts as near", ("have[i:i + len(want)] == want", "want[0] in have[i]"))
wrong(5, "all spaces taken out", ("[line.strip() for line in text.split(\"\\n\")]", "[line.replace(' ', '').strip() for line in text.split(\"\\n\")]"), ("[line.strip() for line in old.split(\"\\n\")]", "[line.replace(' ', '').strip() for line in old.split(\"\\n\")]"))
wrong(5, "empty isn't refused", ("    if not old:\n        return answer(text, [], \"`old` is empty.\")\n", ""))
wrong(5, "the same isn't refused", ("    if old == new:\n        return answer(text, [], \"`old` and `new` are the same.\")\n", ""))
wrong(5, "doesn't say that nothing was changed", ("say = \"Nothing was changed. \" + say", "pass"))
wrong(5, "no numbers in the message", ("\"It's there more than once, from line {where}. \"", "\"It's there more than once. \""))
wrong(5, "the new text isn't in the message", ("done[\"say\"] += new or \"(nothing, it was deleted)\"", "pass"))
wrong(5, "format on the new text", ("        done[\"say\"] += new or \"(nothing, it was deleted)\"\n", "        done[\"say\"] = (done[\"say\"] + new).format()\n"))
right(5, "regex, and early returns", whole='''import re


def edit(text, old, new):
    def no(say, lines=()):
        return dict(text=text, changed=False, lines=list(lines), say=f"Nothing was changed. {say} {list(lines) or ''}")

    if old in ("", new):
        return no("There's nothing to do.")
    found = [m.start() for m in re.finditer(f"(?={re.escape(old)})", text)]
    lines = list(dict.fromkeys(len(text[:at].split("\\n")) for at in found))
    if len(found) > 1:
        return no("More than one place, on lines", lines)
    if found:
        return dict(text=text.replace(old, new), changed=True, lines=lines, say=f"Line {lines[0]} now has {new}")
    a, b = ([part.strip() for part in s.split("\\n")] for s in (text, old))
    if not old.strip():
        return no("It isn't there.")
    return no("Not found. The closest, apart from spaces:", [n for n in range(1, len(a) + 1) if a[n - 1:n - 1 + len(b)] == b])
''')
