"""Answers to chapter 11's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 11 tries them all."""

# ---- Exercise 1
for n in (0, 1_600, 3_750, 4_129, 4_801, 25_000):
    wrong(1, f"a limit of {n}", ("LIMIT = 4_500", f"LIMIT = {n}"))
for n in (4_130, 4_800, 4_200):
    right(1, f"a limit of {n}", ("LIMIT = 4_500", f"LIMIT = {n}"))

# ---- Exercise 2
wrong(2, "forgets the thinking", ('call["thinking"] + call["visible"]', 'call["visible"]'))
wrong(2, "only the thinking", ('call["thinking"] + call["visible"]', 'call["thinking"]'))
wrong(2, "thinking at the input price", ('+ out * price_out', '+ call["thinking"] * price_in + call["visible"] * price_out'))
wrong(2, "only the last call", ("for call in calls:", "for call in calls[-1:]:"))
wrong(2, "leaves out the last call", ("for call in calls:", "for call in calls[:-1] or calls:"))
wrong(2, "the first call's price", ('PRICES[call["model"]]', 'PRICES[calls[0]["model"]]'))
wrong(2, "the last call's price", ('PRICES[call["model"]]', 'PRICES[calls[-1]["model"]]'))
wrong(2, "the big price for all", ('PRICES[call["model"]]', 'PRICES["big"]'))
wrong(2, "reads the question once", ('call["input"] * price_in', '(call["input"] if call is calls[0] else 0) * price_in'))
wrong(2, "skips tries with no text", ("        out = ", "        if not call['visible']:\n            continue\n        out = "))
wrong(2, "in and out the wrong way round", ("price_in, price_out = PRICES", "price_out, price_in = PRICES"))
wrong(2, "in dollars", ("return total", "return total / 1_000_000"))
right(2, "one long sum", whole=answer(2)[: answer(2).index("def cost")] + '''def cost(calls):
    return sum(c["input"] * PRICES[c["model"]][0] + (c["thinking"] + c["visible"]) * PRICES[c["model"]][1] for c in calls)
''')
right(2, "one call at a time", whole=answer(2)[: answer(2).index("def cost")] + '''def cost(calls):
    if not calls:
        return 0
    first, rest = calls[0], calls[1:]
    a, b = PRICES[first["model"]]
    return a * first["input"] + b * first["thinking"] + b * first["visible"] + cost(rest)
''')
right(2, "rounded", ("return total", "return round(total)"))

# ---- Exercise 3
wrong(3, "fixed and broke swapped", ("(False, True)", "(1, 0)"), ("(True, False)", "(0, 1)"))
wrong(3, "never asks about luck", (">= 0.05", ">= 2"))
wrong(3, "luck under 10%", (">= 0.05", ">= 0.10"))
wrong(3, "luck under 1%", (">= 0.05", ">= 0.01"))
wrong(3, "luck under 3%", (">= 0.05", ">= 0.03"))
wrong(3, "never says that it hurts", ('"helps" if fixed > broke else "hurts"', '"helps"'))
wrong(3, "luck the wrong way round", (">= 0.05", "< 0.05"))
wrong(3, "counts every right answer", ("pairs.count((False, True))", "sum(b for a, b in pairs)"))
wrong(3, "all kinds together", ("if row[0] == kind", ""))
wrong(3, "leaves out a kind that didn't change", ("        found[kind] =", "        if fixed + broke:\n            found[kind] ="))
wrong(3, "just the verdict", ("(fixed, broke, verdict)", "verdict"))
wrong(3, "says that no change is no help", ('verdict = "can\'t tell"', 'verdict = "can\'t tell" if fixed + broke else "hurts"'))
wrong(3, "ten differences at least", ("if luck(fixed, broke) >= 0.05", "if fixed + broke < 10 or luck(fixed, broke) >= 0.05"))
HEAD = answer(3)[: answer(3).index("def compare")]
right(3, "one pass with a counter", whole=HEAD + '''def compare(rows):
    from collections import defaultdict
    n = defaultdict(lambda: [0, 0])
    for kind, before, after in rows:
        n[kind][0] += after and not before
        n[kind][1] += before and not after
    out = {}
    for kind, (f, b) in n.items():
        v = "helps" if f > b else "hurts"
        out[kind] = (f, b, v if luck(f, b) < 0.05 else "can't tell")
    return out
''')
right(3, "a tie first", ("        if luck(fixed, broke) >= 0.05:", "        if fixed == broke or luck(fixed, broke) >= 0.05:"))
right(3, "sorted kinds", ("in {row[0] for row in rows}", "in sorted({row[0] for row in rows})"))

# ---- Exercise 4. First the pull request's own faults, one at a time
wrong(4, "the lane by length", ("models.kind_of(question) in FAST", "len(question) <= 120"))
wrong(4, "the lane by length, the other way round", ("models.kind_of(question) in FAST", "len(question) > 120"))
wrong(4, "20 seconds for each try", ("min(most, left)", "1_600"))
wrong(4, "the same effort again", (("(\"low\", 4_800)"), ('("medium", 4_800)')))
wrong(4, "looks at the text, not the stop reason", ('            if reply.stop_reason == "end_turn":', "            if reply.text:"))
wrong(4, "the small model has the last word", ("    log.append(", '    if lane == "person":\n        reply = models.ask("fast", question, "none", 1_000)\n        text = reply.text\n        paid += reply.tokens\n    log.append('))
wrong(4, "logs the first lane", ("    text, paid = A_PERSON, 0", "    first, text, paid = lane, A_PERSON, 0"), ('{"lane": lane,', '{"lane": first,'))
wrong(4, "logs what the customer sees", ('"tokens": paid', '"tokens": len(text) // 4'))
wrong(4, "logs only the last try", ("            paid += reply.tokens", "            paid = reply.tokens"))
wrong(4, "doesn't check the fast lane", (" or wrong_lane(text)", ""))
wrong(4, "forgets the fast lane's tokens", ("        paid += reply.tokens\n        text", "        text"))
# and others
wrong(4, "sends half an answer from the fast lane", ('reply.stop_reason != "end_turn" or ', ""))
wrong(4, "only max_tokens is a bad ending", ('            if reply.stop_reason == "end_turn":', '            if reply.stop_reason != "max_tokens":'))
wrong(4, "an unknown kind is easy", ("models.kind_of(question) in FAST", 'models.kind_of(question) != "cover"'))
wrong(4, "the router is down, so it's fast", ("    except Exception:\n        lane = \"slow\"", "    except Exception:\n        lane = \"fast\""))
wrong(4, "the router is down, and so are we", whole=answer(4).replace("    try:\n        easy = models.kind_of(question) in FAST\n        lane = \"fast\" if easy else \"slow\"\n    except Exception:\n        lane = \"slow\"\n", "    lane = \"fast\" if models.kind_of(question) in FAST else \"slow\"\n"))
wrong(4, "everything to the slow lane", ("models.kind_of(question) in FAST", "False"))
wrong(4, "low gets 4,800 of its own", ("min(most, left)", "most"))
wrong(4, "high first", (('("medium", 3_200)'), ('("high", 3_200)')))
wrong(4, "low first", (('("medium", 3_200), ("low", 4_800)'), ('("low", 3_200), ("medium", 4_800)')))
wrong(4, "medium uses it all up", (('("medium", 3_200)'), ('("medium", 4_800)')))
wrong(4, "no second try", (', ("low", 4_800)', ","))
wrong(4, "checks the slow lane for cover too", ('            if reply.stop_reason == "end_turn":', '            if reply.stop_reason == "end_turn" and not wrong_lane(reply.text):'))
wrong(4, "no button", ("    if question in BUTTONS:\n        return BUTTONS[question]\n", ""))
wrong(4, "logs a button's question", ("        return BUTTONS[question]\n", '        models.ask("fast", question, "none", 1_000)\n        return BUTTONS[question]\n'))
wrong(4, "one log entry for each try", ("            paid += reply.tokens", "            paid += reply.tokens\n            log.append({\"lane\": lane, \"tokens\": reply.tokens})"))
TOP = answer(4)[: answer(4).index("def answer")]
right(4, "in small functions", whole=TOP + '''def pick(question, models):
    try:
        return models.kind_of(question) in FAST
    except ConnectionError:
        return False


def slow(question, models):
    one = models.ask("slow", question, "medium", 3_200)
    if one.stop_reason == "end_turn":
        return "slow", one.text, one.tokens
    two = models.ask("slow", question, "low", 4_800 - one.tokens)
    if two.stop_reason == "end_turn":
        return "slow", two.text, one.tokens + two.tokens
    return "person", A_PERSON, one.tokens + two.tokens


def answer(question, models, log):
    if question in BUTTONS:
        return BUTTONS[question]
    spent = 0
    if pick(question, models):
        fast = models.ask("fast", question, "none", 1_000)
        spent = fast.tokens
        if fast.stop_reason == "end_turn" and not wrong_lane(fast.text):
            log.append({"lane": "fast", "tokens": spent})
            return fast.text
    lane, text, tokens = slow(question, models)
    log.append({"lane": lane, "tokens": spent + tokens})
    return text
''')
right(4, "low gets 1,600", ("min(most, left)", '3_200 if effort == "medium" else 1_600'))
right(4, "the kinds as a list", ('FAST = {"hours", "forms", "payments"}', 'FAST = ["payments", "forms", "hours"]'))

# ---- Exercise 5
wrong(5, "the best, not the cheapest", ("good.append((r[\"cents\"], name))", "good.append((-share[name], name))"))
wrong(5, "the cheapest of all", ("if quick and share[name] >= best - 0.02:", "if True:"))
wrong(5, "forgets the time", ("if quick and ", "if "))
wrong(5, "forgets the quality", (" and share[name] >= best - 0.02", ""))
wrong(5, "the average wait", ("quick = in_time >= 0.95 * len(waits)", "quick = sum(r['seconds']) / len(r['seconds']) <= most_seconds"))
wrong(5, "every question has to be in time", ("0.95 * len", "len"))
wrong(5, "90% is enough", ("0.95 * len", "0.90 * len"))
wrong(5, "less than, not at most", ("s <= most_seconds", "s < most_seconds"))
wrong(5, "right answers, not the share", ('r["right"] / r["asked"]', 'r["right"] / 100'))
wrong(5, "has to be the very best", ("best - 0.02", "best"))
wrong(5, "5 points is fine", ("best - 0.02", "best - 0.05"))
wrong(5, "the best of the quick ones", ("best = max(share.values())", "best = max([share[n] for n, r in settings.items() if sum(s <= most_seconds for s in r['seconds']) >= 0.95 * len(r['seconds'])] or [0])"))
wrong(5, "leaves out a kind with nothing", ("        chosen[kind] = min(good)[1] if good else None", "        if good:\n            chosen[kind] = min(good)[1]"))
wrong(5, "saved: ignores how many a day", ("ours += n * ", "ours += "), ("theirs += n * ", "theirs += "))
wrong(5, "saved: counts None on their side", ('            theirs += n * costs[one]["cents"]', '        theirs += a_day[kind] * results[kind][one]["cents"]'))
wrong(5, "saved: the share that's left", ("1 - ours / theirs", "ours / theirs"))
wrong(5, "saved: not rounded", ("round(1 - ours / theirs, 2)", "1 - ours / theirs"))
right(5, "counts the late ones", ("quick = in_time >= 0.95 * len(waits)", "quick = (len(r['seconds']) - in_time) / len(r['seconds']) <= 0.05"))
right(5, "sorted waits", ("quick = in_time >= 0.95 * len(waits)", "w = sorted(r['seconds'])\n            quick = w[-(-95 * len(w) // 100) - 1] <= most_seconds"))
right(5, "sort by cost, take the first", ("min(good)[1] if good else None", "next((n for c, n in sorted(good)), None)"))
