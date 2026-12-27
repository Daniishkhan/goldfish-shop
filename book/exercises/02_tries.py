"""Answers to chapter 2's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 2 tries them all."""

# ---- Exercise 1
for t in ("0", "0.1", "0.3", "0.5", "1.3", "2.0", "-1.0"):
    wrong(1, f"a temperature of {t}", ("TEMPERATURE = 1.0", f"TEMPERATURE = {t}"))
for t in ("0.6", "0.8", "1", "1.2"):
    right(1, f"a temperature of {t}", ("TEMPERATURE = 1.0", f"TEMPERATURE = {t}"))

# ---- Exercise 2
BODY2 = answer(2)[answer(2).index("    top = "):]
wrong(2, "no rule for 0", ("    if temperature == 0:\n        return {token: 1.0 if token == top else 0.0\n                for token in scores}\n", ""))
wrong(2, "0 becomes a small number", ("    if temperature == 0:\n        return {token: 1.0 if token == top else 0.0\n                for token in scores}\n", "    temperature = temperature or 1e-6\n"))
wrong(2, "the temperature only on top", ("math.exp((s - scores[top]) / temperature)", "math.exp(s - scores[top]) / temperature"))
wrong(2, "times the temperature", ("(s - scores[top]) / temperature", "(s - scores[top]) * temperature"))
wrong(2, "takes the lowest away", ("math.exp((s - scores[top])", "math.exp((s - min(scores.values()))"))
wrong(2, "takes nothing away", ("math.exp((s - scores[top])", "math.exp((s)"))
wrong(2, "divides by the highest", ("math.exp((s - scores[top]) / temperature)", "math.exp(s / scores[top] / temperature)"))
wrong(2, "caps the scores", ("math.exp((s - scores[top]) / temperature)", "math.exp(min(700, s / temperature))"))
wrong(2, "ignores the temperature", ("(s - scores[top]) / temperature", "(s - scores[top])"))
wrong(2, "0 gives every level token a 1", ("1.0 if token == top", "1.0 if scores[token] == scores[top]"))
wrong(2, "the last of the level ones wins", ("top = max(scores, key=scores.get)", "top = max(reversed(list(scores)), key=scores.get)"))
wrong(2, "0 leaves the others out", ("return {token: 1.0 if token == top else 0.0\n                for token in scores}", "return {top: 1.0}"))
wrong(2, "changes the caller's scores", ("    raised = {", "    for t in scores:\n        scores[t] -= max(scores.values())\n    top = max(scores, key=scores.get)\n    raised = {"))
right(2, "a loop", whole='''import math


def chances(scores, temperature):
    best = max(scores.values())
    if not temperature:
        out = dict.fromkeys(scores, 0.0)
        out[next(t for t in scores if scores[t] == best)] = 1.0
        return out
    out, total = {}, 0
    for t in scores:
        out[t] = math.exp((scores[t] - best) / temperature)
        total += out[t]
    for t in out:
        out[t] /= total
    return out
''')
right(2, "one share at a time", whole='''import math


def chances(scores, temperature):
    if temperature == 0:
        top = max(scores, key=lambda t: scores[t])
        return {t: float(t == top) for t in scores}
    cooled = {t: s / temperature for t, s in scores.items()}
    high = max(cooled.values())
    return {t: math.exp(s - high) / sum(math.exp(x - high) for x in cooled.values()) for t, s in cooled.items()}
''')
right(2, "ints for 0", ("1.0 if token == top else 0.0", "1 if token == top else 0"))

# ---- Exercise 3
wrong(3, "leaves out the one that crosses", ("        kept[token] = chances[token]\n        total += chances[token]\n        if total >= p:\n            break\n", "        if total + chances[token] > p:\n            break\n        kept[token] = chances[token]\n        total += chances[token]\n"))
wrong(3, "more than p", ("total >= p", "total > p"))
wrong(3, "doesn't sort", ("sorted(chances, key=chances.get, reverse=True)", "chances"))
wrong(3, "sorts the wrong way", (", reverse=True", ""))
wrong(3, "sorts by name", ("key=chances.get, ", ""))
wrong(3, "doesn't add up to 1", ("c / total for", "c for"))
wrong(3, "keeps each one that's above 1 - p", ("        if total >= p:\n            break\n", "        if chances[token] < 1 - p:\n            break\n"))
wrong(3, "gives the leftover to the first", ("return {token: c / total for token, c in kept.items()}", "first = next(iter(kept))\n    return {**kept, first: kept[first] + 1 - total}"))
wrong(3, "roll <= reached", ("roll < reached", "roll <= reached"))
wrong(3, "no running total", ("reached += chance", "reached = chance"))
wrong(3, "takes the likeliest", ("    reached = 0.0\n", "    return max(chances, key=chances.get)\n    reached = 0.0\n"))
wrong(3, "None past the end", ("            return token\n    return token", "            return token\n    return None"))
wrong(3, "the first one past the end", ("            return token\n    return token", "            return token\n    return next(iter(chances))"))
wrong(3, "sorts inside pick", ("in chances.items():\n        reached", "in sorted(chances.items(), key=lambda x: -x[1]):\n        reached"))
wrong(3, "rolls its own dice", ("    reached = 0.0\n", "    import random\n    roll = random.Random(0).random()\n    reached = 0.0\n"))
right(3, "counts the roll down", ("    reached = 0.0\n    for token, chance in chances.items():\n        reached += chance\n        if roll < reached:\n            return token\n    return token", "    from itertools import accumulate\n    for token, reached in zip(chances, accumulate(chances.values())):\n        if reached > roll:\n            return token\n    return list(chances)[-1]"))
right(3, "a while loop", ("    kept, total = {}, 0.0\n    for token in sorted(chances, key=chances.get, reverse=True):\n        kept[token] = chances[token]\n        total += chances[token]\n        if total >= p:\n            break\n    return {token: c / total for token, c in kept.items()}", "    order = sorted(chances.items(), key=lambda item: item[1], reverse=True)\n    n = 1\n    while n < len(order) and sum(c for _, c in order[:n]) < p:\n        n += 1\n    whole = sum(c for _, c in order[:n])\n    return dict((t, c / whole) for t, c in order[:n])"))

# ---- Exercise 4: each fault of the pull request, put back by itself
FITS = "    if model.count(doc + ASK) + ROOM > model.window:\n        return \"review\", None\n"
STOP = '        if reply.stop != "end":\n            return "review", None\n'
wrong(4, "fault: cuts the file by characters", (FITS, "    doc = doc[:120_000]\n"))
wrong(4, "fault: no look at the length", (FITS, ""))
wrong(4, "refuses by characters", ("model.count(doc + ASK) + ROOM > model.window", "len(doc) > 120_000"))
wrong(4, "four characters to a token", ("model.count(doc + ASK)", "len(doc + ASK) // 4"))
wrong(4, "forgets the room for the answer", ("model.count(doc + ASK) + ROOM > model.window", "model.count(doc + ASK) > model.window"))
wrong(4, "forgets the question", ("model.count(doc + ASK)", "model.count(doc)"))
wrong(4, "one too strict", ("+ ROOM > model.window", "+ ROOM >= model.window"))
wrong(4, "cuts the file to fit", (FITS, "    while model.count(doc + ASK) + ROOM > model.window:\n        doc = doc[:int(len(doc) * 0.9)]\n"))
wrong(4, "fault: temperature 0", ("max_tokens=ROOM)", "max_tokens=ROOM, temperature=0)"))
wrong(4, "nearly 0", ("max_tokens=ROOM)", "max_tokens=ROOM, temperature=0.1)"))
wrong(4, "fault: room for four tokens", ("max_tokens=ROOM)", "max_tokens=4)"))
wrong(4, "four tokens, and no look at why it stopped", ("max_tokens=ROOM)", "max_tokens=4)"), (STOP, ""))
wrong(4, "doesn't look at why it stopped", (STOP, ""), ("amounts.add(amount(reply.text))", 'amounts.add(amount(reply.text.split()[0].rstrip(".")))'))
wrong(4, "fault: two out of three will do", ("        amounts.add(amount(reply.text))\n    if len(amounts) != 1 or None in amounts:\n        return \"review\", None\n    return \"done\", amounts.pop()", "        amounts = [*amounts, amount(reply.text)]\n    best = max(amounts, key=amounts.count)\n    if amounts.count(best) < 2 or best is None:\n        return \"review\", None\n    return \"done\", best"))
wrong(4, "fault: compares texts", ("    if len(amounts) != 1", "    texts = {reply.text}\n    if len(amounts) != 1"), ("amounts.add(amount(reply.text))", "amounts.add(reply.text)"), ("amounts.pop()", "amount(amounts.pop())"))
wrong(4, "fault: trips over an answer that's no amount", ("amounts.add(amount(reply.text))", 'amounts.add(int(reply.text.strip("$ ").replace(",", "")))'))
wrong(4, "None is as good as an amount", (" or None in amounts", ""))
wrong(4, "leaves out the readings that aren't amounts", ("        amounts.add(amount(reply.text))\n", "        if amount(reply.text) is not None:\n            amounts.add(amount(reply.text))\n"))
wrong(4, "one reading", ("range(3)", "range(1)"))
wrong(4, "two readings", ("range(3)", "range(2)"))
wrong(4, "no question", ("model.ask(doc + ASK,", "model.ask(doc,"))
wrong(4, "sends everything to a person", (FITS, '    return "review", None\n'))
right(4, "a list, and all three read first", ("    amounts = set()\n    for _ in range(3):\n        reply = model.ask(doc + ASK, max_tokens=ROOM)\n" + STOP + "        amounts.add(amount(reply.text))\n", '    replies = [model.ask(doc + ASK, max_tokens=ROOM, temperature=0.8) for _ in range(3)]\n    if any(r.stop == "max_tokens" for r in replies):\n        return "review", None\n    amounts = {amount(r.text) for r in replies}\n'))
right(4, "stops at the first that differs", ("        amounts.add(amount(reply.text))\n", '        amounts.add(amount(reply.text))\n        if len(amounts) > 1:\n            return "review", None\n'))
right(4, "a temperature of 1", ("max_tokens=ROOM)", "max_tokens=ROOM, temperature=1)"))

# ---- Exercise 5
wrong(5, "cuts the prompt to fit", ('        raise ValueError("the prompt fills the window")\n', "        prompt = prompt[-(model.window - 1):]\n"))
wrong(5, "> window", ("len(prompt) >= model.window", "len(prompt) > model.window"))
wrong(5, "no look at the window", ("        if len(text) == model.window:\n            return answer, \"window\", lowest\n", ""))
wrong(5, "the window first", ("        if len(answer) == most:\n            return answer, \"max_tokens\", lowest\n        text = [*prompt, *answer]\n        if len(text) == model.window:\n            return answer, \"window\", lowest\n", "        text = [*prompt, *answer]\n        if len(text) == model.window:\n            return answer, \"window\", lowest\n        if len(answer) == most:\n            return answer, \"max_tokens\", lowest\n"))
wrong(5, "the chance at the picking temperature", ("chances(scores, 1)[token]", "chances(scores, temperature)[token]"))
wrong(5, "the last chance, not the lowest", ("min(lowest, chances(scores, 1)[token])", "chances(scores, 1)[token]"))
wrong(5, "multiplies the chances", ("min(lowest, chances(scores, 1)[token])", "lowest * chances(scores, 1)[token]"))
wrong(5, "END is in the answer", ("        if token == END:\n            return answer, \"end\", lowest\n        answer.append(token)\n", "        answer.append(token)\n        if token == END:\n            return answer, \"end\", lowest\n"))
wrong(5, "END counts for the lowest", ("        if token == END:\n            return answer, \"end\", lowest\n        answer.append(token)\n        lowest = min(lowest, chances(scores, 1)[token])\n", "        lowest = min(lowest, chances(scores, 1)[token])\n        if token == END:\n            return answer, \"end\", lowest\n        answer.append(token)\n"))
wrong(5, "changes the caller's prompt", ("        answer.append(token)\n", "        answer.append(token)\n        prompt.append(token)\n"), ("[*prompt, *answer]", "list(prompt)"))
wrong(5, "only shows the last token", ("model(text)", "model(text[-1:])"))
wrong(5, "one roll for everything", ("    answer, lowest = [], 1.0\n", "    answer, lowest = [], 1.0\n    r = roll()\n"), ("temperature), roll())", "temperature), r)"))
wrong(5, "always the likeliest", ("chances(scores, temperature)", "chances(scores, 0)"))
wrong(5, "one token too many", ("len(answer) == most", "len(answer) > most"))
wrong(5, "the answer has the prompt in it", ('return answer, "end", lowest', 'return text, "end", lowest'))
wrong(5, "asks once too often", ("        if len(answer) == most:\n            return answer, \"max_tokens\", lowest\n        text = [*prompt, *answer]\n", "        text = [*prompt, *answer]\n"), ("        if token == END:", "        if len(answer) == most:\n            return answer, \"max_tokens\", lowest\n        if token == END:"))
right(5, "a for loop", whole='''def generate(model, prompt, most, temperature, roll):
    room = model.window - len(prompt)
    if room < 1:
        raise ValueError("no room")
    text, seen = list(prompt), [1.0]
    for _ in range(min(room, most)):
        scores = model(text)
        token = pick(chances(scores, temperature), roll())
        if token == END:
            return text[len(prompt):], "end", min(seen)
        seen.append(chances(scores, 1)[token])
        text.append(token)
    return text[len(prompt):], "max_tokens" if most <= room else "window", min(seen)
''')
right(5, "one chance list, kept", ("lowest = min(lowest, chances(scores, 1)[token])", "own = chances(scores, 1.0)\n        if own[token] < lowest:\n            lowest = own[token]"))
right(5, "a tuple for the text", ("text = [*prompt, *answer]", "text = tuple(prompt) + tuple(answer)"))
