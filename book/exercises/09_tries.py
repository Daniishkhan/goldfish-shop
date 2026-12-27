"""Answers to chapter 9's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 9 tries them all."""

# ---- Exercise 1
for n in (-1, 0, 1, 3, 5, 10, 1000):
    wrong(1, f"{n} repairs", ("REPAIRS = 4", f"REPAIRS = {n}"))

# ---- Exercise 2
PO2, DUE2, TOTAL2 = '''f'po_number: "{order}" isn\\'t PO- and six digits\'''', 'f"due: {due} is before the date of issue"', 'f"total: {total} isn\'t the sum of the lines"'
wrong(2, "only the first", ("return found", "return found[:1]"))
wrong(2, "the example stays", (PO2, 'f"po_number: {order} should look like PO-123456"'))
wrong(2, "another example", (PO2, 'f"po_number: {order} should look like PO-000000"'))
wrong(2, "says the date of issue", (DUE2, 'f"due: {due} is before {issued}"'))
wrong(2, "says the sum", (TOTAL2, 'f"total: {total}, but the lines add up to {sum(lines)}"'))
wrong(2, "says the sum with a comma", (TOTAL2, 'f"total: {total}, but the lines add up to {sum(lines):,}"'))
wrong(2, "says the difference and the sum", (TOTAL2, 'f"total: {total} is off by {total - sum(lines)}: {sum(lines)}"'))
wrong(2, "no values", (DUE2, '"due: it is before the date of issue"'))
wrong(2, "no value for the order", (PO2, '"po_number: that isn\'t an order number"'))
wrong(2, "no field name", (DUE2, 'f"{due} is before the date of issue"'))
wrong(2, "one long message", ("return found", 'return ["; ".join(found)] if found else []'))
wrong(2, "in another order", ("return found", "return sorted(found)"))
right(2, "shorter", (PO2, 'f"po_number: {order} has the wrong form"'), (DUE2, 'f"due: {due} is too early"'), (TOTAL2, 'f"total: {total} doesn\'t add up"'))
right(2, "with the lines", (TOTAL2, 'f"total: {total} isn\'t what you get from {lines}"'))
right(2, "a pattern in place of an example", (PO2, 'f"po_number: {order} doesn\'t match PO-######"'))
right(2, "a total with commas", (TOTAL2, 'f"total: {total:,} isn\'t the sum of the lines"'))

# ---- Exercise 3
wrong(3, "looks in the text", ("money(invoice[\"total\"]) not in printed", 'invoice["total"] not in text'))
wrong(3, "looks in the text for the order", ("order not in orders", "order not in text"))
wrong(3, "never minds a None", ("if order is None and orders:", "if False:"))
wrong(3, "a None is always missing", ("if order is None and orders:", "if order is None:"))
wrong(3, "only the first order", ("order not in orders:", "order != (orders or [0])[0]:"))
wrong(3, "doesn't count the lines", ("n > printed[line]", "not printed[line]"))
wrong(3, "the lines have to be there exactly as often", ("n > printed[line]", "n != printed[line] + 1"))
wrong(3, "one entry for each bad line", ("""    if any(n > printed[line] for line, n in lines.items()):
        missing.append("lines")""", """    for line, n in lines.items():
        if n > printed[line]:
            missing.append("lines")"""))
wrong(3, "compares what's printed, letter by letter", ("Counter(money(a) for a in AMOUNT.findall(text))", "Counter(AMOUNT.findall(text))"), ('money(invoice["total"])', 'invoice["total"]'), ('money(line) for line in invoice["lines"]', 'line for line in invoice["lines"]'))
wrong(3, "checks the sum and not the page", ('money(invoice["total"]) not in printed', 'money(invoice["total"]) != sum(map(money, invoice["lines"]))'))
wrong(3, "forgets the lines", ('missing.append("lines")', "pass"))
wrong(3, "forgets the total", ('missing.append("total")', "pass"))
wrong(3, "stops at the first", ("return missing", "return missing[:1]"))
right(3, "with sets and floats", whole='''import re


def not_on_page(invoice, text):
    out = set()
    pos = set(re.findall(r"\\bPO-\\d{6}\\b", text))
    if (invoice["po_number"] or None) not in (pos or {None}):
        out.add("po_number")
    amounts = [float(a.replace(",", "")) for a in re.findall(r"[\\d,]+\\.\\d\\d", text)]
    if float(invoice["total"].replace(",", "")) not in amounts:
        out.add("total")
    left = list(amounts)
    for line in invoice["lines"]:
        value = float(line.replace(",", ""))
        if value in left:
            left.remove(value)
        else:
            out.add("lines")
    return list(out)
''')
right(3, "Counter subtraction", ("if any(n > printed[line] for line, n in lines.items()):", "if lines - printed:"))
right(3, "a <= on Counters", ("if any(n > printed[line] for line, n in lines.items()):", "if not lines <= printed:"))

# ---- Exercise 4: each of its faults, put back one at a time
LOOP = "    for calls in range(1, REPAIRS + 2):"
STOP = '''        if reply.stop_reason != "end_turn":
            return None, "cut off", calls
'''
wrong(4, "says done whatever happened", ('return invoice, "review", calls', 'return invoice, "done", calls'))
wrong(4, "the stop reason isn't read", (STOP, ""))
wrong(4, "only max_tokens counts", ('reply.stop_reason != "end_turn"', 'reply.stop_reason == "max_tokens"'))
wrong(4, "cut off, so ask again", (STOP, '        if reply.stop_reason != "end_turn":\n            continue\n'))
wrong(4, "the order number is required", ("    if order and not re", '    if not order:\n        found.append("po_number: it\'s required")\n    elif not re'))
wrong(4, "an example that can be copied", ("{order} isn't PO- and six digits", "write it like PO-123456"))
wrong(4, "says what the total should be", ("total: it isn't the sum of the lines", "total: the lines add up to {total}"), ('found.append("total:', 'found.append(f"total:'))
wrong(4, "never looks at the page", ("return found + not_on_page(invoice, text)", "return found"))
wrong(4, "forgets the page", ('        messages.append({"role": "assistant", "content": reply.text})\n        messages.append({"role": "user", "content": fix})', '        messages = [{"role": "user", "content": "Fix this:\\n" + reply.text + "\\n" + fix}]'))
wrong(4, "forgets its answers", ('        messages.append({"role": "assistant", "content": reply.text})\n', ""))
wrong(4, "only the last answer is in there", ('        messages.append({"role": "assistant"', '        messages = messages[:1]\n        messages.append({"role": "assistant"'))
wrong(4, "never stops at the same answer", ("        if invoice in seen:\n            break  # it stands by its answer, so ask a person\n", ""))
# With two repairs, an answer from two calls ago can only come back in the last call, so this does the same thing
right(4, "only compares with the last one", ("if invoice in seen:", "if seen and invoice == seen[-1]:"))
wrong(4, "one repair too many", ("REPAIRS + 2", "REPAIRS + 3"))
wrong(4, "one repair too few", ("REPAIRS + 2", "REPAIRS + 1"))
wrong(4, "counts repairs, not calls", ('return invoice, "done", calls', 'return invoice, "done", calls - 1'))
wrong(4, "one problem at a time", ('"\\n".join(problems)', "problems[0]"))
wrong(4, "says only that it's wrong", ('"\\n".join(problems)', '"There are mistakes in it."'))
wrong(4, "gives back nothing for a review", ('return invoice, "review", calls', 'return None, "review", calls'))
wrong(4, "gives back the first answer", ('return invoice, "review", calls', 'return seen[0], "review", calls'))
wrong(4, "a repeated answer is done", ("            break  # it stands", '            return invoice, "done", calls  # it stands'))
right(4, "a while loop", (LOOP, "    calls = 0\n    while calls <= REPAIRS:\n        calls += 1"))
right(4, "the messages in one go", ('        messages.append({"role": "assistant", "content": reply.text})\n        messages.append({"role": "user", "content": fix})', '        messages += [{"role": "assistant", "content": reply.text}, {"role": "user", "content": fix}]'))
right(4, "compares the text", ("if invoice in seen:", "if reply.text in seen:"), ("seen.append(invoice)", "seen.append(reply.text)"))
right(4, "everything in one message", ('        messages.append({"role": "assistant", "content": reply.text})\n        messages.append({"role": "user", "content": fix})', '        so_far = messages[-1]["content"] + "\\n\\nYou said:\\n" + reply.text + "\\n"\n        messages = [{"role": "user", "content": so_far + fix}]'))

# ---- Exercise 5
wrong(5, "adds up all the marks", ('sum(n * r for n, r in groups) / len(done)', 'right(done)'))
wrong(5, "the middle of the two shares", ('sum(n * r for n, r in groups) / len(done)', 'sum(r for _, r in groups) / len(groups)'))
wrong(5, "weighs by the marks", ("(len(g), right(g))", '(sum(r["right"] is not None for r in g), right(g))'))
wrong(5, "divides by all the rows", ("/ len(done)", "/ len(rows)"))
wrong(5, "no mark counts as wrong", ("return share(sum(marks), len(marks))", "return share(sum(marks), len(group))"))
wrong(5, "a group without marks is left out", ("known = groups and all(", "groups = [g for g in groups if g[1] is not None]\n    known = groups and all("))
wrong(5, "one call that wasn't done is first time", ('first = [r for r in done if', 'first = [r for r in rows if'))
wrong(5, "repaired means exactly two calls", ('r["calls"] > 1', 'r["calls"] == 2'))
wrong(5, "shares of the done ones", ('share(len(first), len(rows))', 'share(len(first), len(done))'))
wrong(5, "0 in place of None", ("if whole else None", "if whole else 0"))
wrong(5, "0 right turns into None", ("known = groups and all(r is not None", "known = groups and all(r"))
wrong(5, "rounds on the way", ("return share(sum(marks), len(marks))", "s = share(sum(marks), len(marks))\n        return s if s is None else round(s, 2)"))
wrong(5, "percentages", ("round(v, 3)", "round(100 * v, 1)"))
right(5, "with fractions", ("return part / whole if whole else None", "from fractions import Fraction\n        return Fraction(part, whole) if whole else None"), ("round(v, 3)", "round(float(v), 3)"))
right(5, "in one pass", whole='''def report(rows):
    n = {"first": 0, "again": 0, "person": 0}
    good, marked = {"first": 0, "again": 0}, {"first": 0, "again": 0}
    for row in rows:
        kind = "person" if row["state"] != "done" else "first" if row["calls"] == 1 else "again"
        n[kind] += 1
        if kind != "person" and row["right"] is not None:
            marked[kind] += 1
            good[kind] += row["right"]
    r = {k: good[k] / marked[k] if marked[k] else None for k in good}
    used = [k for k in good if n[k]]
    best = None
    if used and None not in [r[k] for k in used]:
        best = round(sum(n[k] * r[k] for k in used) / sum(n[k] for k in used), 3)
    part = lambda k: round(n[k] / len(rows), 3) if rows else None
    three = lambda x: None if x is None else round(x, 3)
    return {"first_time": part("first"), "repaired": part("again"), "to_a_person": part("person"),
            "right_first_time": three(r["first"]), "right_repaired": three(r["again"]), "right": best}
''')
