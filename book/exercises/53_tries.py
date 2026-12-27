"""Answers to chapter 53's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 53 tries them all."""

# ---- Exercise 1
for rank in (4, 8, 32, 64, 12, 19):
    wrong(1, f"rank {rank}", ("RANK = 16", f"RANK = {rank}"))
right(1, "written as a sum", ("RANK = 16", "RANK = 2 * 8"))

# ---- Exercise 2
wrong(2, "the loss on the examples", ("if kept_back < lowest", "if on_examples < lowest"), ("= number, kept_back, 0", "= number, on_examples, 0"))
wrong(2, "compares one loss, and saves the other", ("= number, kept_back, 0", "= number, on_examples, 0"))
wrong(2, "never stops", ("            break\n", "            pass\n"))
wrong(2, "since never goes back to zero", ("best, lowest, since = number, kept_back, 0", "best, lowest = number, kept_back"))
wrong(2, "equal is better", ("kept_back < lowest", "kept_back <= lowest"))
wrong(2, "one round too patient", ("since == patience", "since > patience"))
wrong(2, "always patience 3", ("since == patience", "since == 3"))
wrong(2, "returns the last round of the list", ("return best, number", "return best, rounds[-1][0]"))
wrong(2, "keeps the round where it stops", ("return best, number", "return number, number"))
wrong(2, "stops at the first bad round", ("since == patience", "since == 1"))
wrong(2, "best of the whole run", whole='''def keep(rounds, patience=3):
    best = min(rounds, key=lambda r: r[2])[0]
    return best, min(best + patience, rounds[-1][0])
''')
wrong(2, "compares with the round before", whole='''def keep(rounds, patience=3):
    best, before, worse = rounds[0][0], rounds[0][2], 0
    for number, _, loss in rounds[1:]:
        if loss < before:
            best, worse = number, 0
        else:
            worse += 1
        before = loss
        if worse == patience:
            break
    return best, number
''')
right(2, "by position", whole='''def keep(rounds, patience=3):
    best = 0
    for i, row in enumerate(rounds):
        if row[2] < rounds[best][2]:
            best = i
        if i - best >= patience:
            break
    return rounds[best][0], rounds[i][0]
''')
right(2, "returns from inside the loop", ("            break\n", "            return best, number\n"))

# ---- Exercise 3
wrong(3, "B is random too", ("B = [[0.0] * rank for _ in range(outputs)]", "B = [[rng.gauss(0, 0.02) for _ in range(rank)] for _ in range(outputs)]"))
wrong(3, "A is zeros", ("rng.gauss(0, 0.02)", "0.0"))
wrong(3, "one row, shared", ("[[0.0] * rank for _ in range(outputs)]", "[[0.0] * rank] * outputs"))
wrong(3, "A the wrong way round", ("for _ in range(inputs)]\n         for _ in range(rank)]", "for _ in range(rank)]\n         for _ in range(inputs)]"))
wrong(3, "one random row, repeated", ("A = [[rng.gauss(0, 0.02) for _ in range(inputs)]\n         for _ in range(rank)]", "A = [[rng.gauss(0, 0.02) for _ in range(inputs)]] * rank"))
wrong(3, "large noise", ("rng.gauss(0, 0.02)", "rng.gauss(0, 1)"))
wrong(3, "returns B first", ("return A, B", "return B, A"))
wrong(3, "layer: no scale", ("w + scale * e", "w + e"))
wrong(3, "layer: scales both", ("w + scale * e", "scale * (w + e)"))
wrong(3, "layer: only the adapter", ("w + scale * e", "scale * e"))
wrong(3, "layer: B first", ("times(B, times(A, x))", "times(A, times(B, x))"))
wrong(3, "merge: no scale", ("w + scale * sum(", "w + sum("))
wrong(3, "merge: scale squared", ("w + scale * sum(", "w + scale * scale * sum("))
MERGE = answer(3).index("def merge")
wrong(3, "merge: writes over W", whole=answer(3)[:MERGE] + '''def merge(W, A, B, scale):
    for r in range(len(W)):
        for c in range(len(W[0])):
            W[r][c] += scale * sum(B[r][k] * A[k][c] for k in range(len(A)))
    return W
''')
wrong(3, "merge: a shallow copy", whole=answer(3)[:MERGE] + '''def merge(W, A, B, scale):
    new = list(W)
    for r in range(len(W)):
        for c in range(len(W[0])):
            new[r][c] += scale * sum(B[r][k] * A[k][c] for k in range(len(A)))
    return new
''')
right(3, "merge: with indexes, on a copy", whole=answer(3)[:MERGE] + '''def merge(W, A, B, scale):
    new = [row[:] for row in W]
    for r in range(len(W)):
        for c in range(len(W[0])):
            new[r][c] += scale * sum(B[r][k] * A[k][c] for k in range(len(A)))
    return new
''')
right(3, "merge: asks the layer, a column at a time", whole=answer(3)[:MERGE] + '''def merge(W, A, B, scale):
    n = len(W[0])
    columns = [layer(W, A, B, scale, [1.0 if i == c else 0.0 for i in range(n)]) for c in range(n)]
    return [list(row) for row in zip(*columns)]
''')
right(3, "tuples in A", ("return A, B", "return [tuple(row) for row in A], B"))

# ---- Exercise 4: each fault of the pull request, put back by itself, and then some
wrong(4, "corrected quotes stay in", ("    quotes = [q for q in quotes if not q[\"corrected\"]]\n", ""))
wrong(4, "the name stays in the question", ("question = without_name(quote[\"question\"], name)", "question = quote[\"question\"]"))
wrong(4, "the name stays in the answer", ("answer = without_name(quote[\"answer\"], name)", "answer = quote[\"answer\"]"))
wrong(4, "the prompt has no row", ("prompt_for(\n                question, {**quote[\"row\"], \"price\": price})", "question"))
wrong(4, "today's row, and the old answer", ("{**quote[\"row\"], \"price\": price}", "quote[\"row\"]"), ("answer.replace(real, f\"${price}\")", "answer"))
wrong(4, "made up in the prompt only", ("answer.replace(real, f\"${price}\")", "answer"))
wrong(4, "made up in the answer only", ("{**quote[\"row\"], \"price\": price}", "quote[\"row\"]"))
wrong(4, "the real price in both", ("price = rng.randint(5, 500)", "price = int(real[1:])"))
wrong(4, "today's price in both", ("price = rng.randint(5, 500)", "price = quote[\"row\"][\"price\"]"))
wrong(4, "always seven dollars more", ("price = rng.randint(5, 500)", "price = int(real[1:]) + 7"))
wrong(4, "one made-up price for all", ("    examples = []\n", "    examples, price = [], rng.randint(5, 500)\n"), ("        price = rng.randint(5, 500)\n", ""))
wrong(4, "one made-up price for each part", ("    examples = []\n", "    examples, seen = [], {}\n"), ("price = rng.randint(5, 500)", "price = seen.setdefault(quote[\"row\"][\"part\"], rng.randint(5, 500))"))
wrong(4, "replaces today's price, which isn't in the answer", ("[real] = prices_in(answer)", "real = f\"${quote['row']['price']}\""))
wrong(4, "two made-up prices", ("answer.replace(real, f\"${price}\")", "answer.replace(real, f\"${rng.randint(5, 500)}\")"))
wrong(4, "writes over the old quotes", ("        price = rng.randint(5, 500)\n", "        price = rng.randint(5, 500)\n        quote[\"row\"][\"price\"] = price\n"))
wrong(4, "no shuffle", ("    quotes = rng.sample(quotes, len(quotes))\n", ""))
wrong(4, "another shuffle each time", ("random.Random(53)", "random.Random()"))
wrong(4, "better: only the style", ("            if prices_in(answer) != {f\"${each['price']}\"}:\n                return False\n", ""))
wrong(4, "better: only June's price", ("for each in (row, swapped)", "for each in (row,)"))
wrong(4, "better: only the made-up price", ("for each in (row, swapped)", "for each in (swapped,)"))
wrong(4, "better: the price is in there somewhere", ("prices_in(answer) != {f\"${each['price']}\"}", "f\"${each['price']}\" not in answer"))
wrong(4, "better: no price at all is fine", ("prices_in(answer) != {f\"${each['price']}\"}", "not prices_in(answer) <= {f\"${each['price']}\"}"))
wrong(4, "better: nine in ten prices will do", whole=answer(4).replace("style_old = style_new = 0", "style_old = style_new = bad = 0").replace("                return False\n", "                bad += 1\n").replace("return style_new > style_old", "return style_new > style_old and bad / len(tests) / 2 <= 0.1"))
wrong(4, "better: a bar of 95", ("return style_new > style_old", "return style_new / len(tests) >= 0.95"))
wrong(4, "better: the same is enough", ("style_new > style_old", "style_new >= style_old"))
wrong(4, "better: a bar, and better than the old one", ("return style_new > style_old", "return style_new > style_old and style_new / len(tests) >= 0.9"))
wrong(4, "better: the old one has to pass the prices too", ("            if prices_in(answer) != {f\"${each['price']}\"}:\n", "            if prices_in(answer) != {f\"${each['price']}\"} or prices_in(old(prompt_for(question, each))) != {f\"${each['price']}\"}:\n"))
right(4, "better: another made-up price", ("row[\"price\"] + 7", "row[\"price\"] * 3 + 1"))
right(4, "better: in three lines", whole=answer(4)[:answer(4).index("def better")] + '''def better(old, new, tests):
    def style(model):
        return sum(in_house_style(model(prompt_for(t["question"], t["row"]))) for t in tests)
    rows = [(t["question"], {**t["row"], "price": p}) for t in tests for p in (t["row"]["price"], 222)]
    return all(prices_in(new(prompt_for(q, r))) == {f"${r['price']}"} for q, r in rows) and style(new) > style(old)
''')
right(4, "prepare: with re.sub, and choice", ("answer.replace(real, f\"${price}\")", "__import__(\"re\").sub(r\"\\$\\d+\", f\"${price}\", answer)"), ("rng.randint(5, 500)", "rng.choice(range(5, 501))"))
right(4, "prepare: shuffles a copy", ("quotes = rng.sample(quotes, len(quotes))", "rng.shuffle(quotes)"))

# ---- Exercise 5
wrong(5, "memory isn't looked at", ("if c[\"follows\"] >= 1", "if True"))
wrong(5, "nearly all is enough", ("c[\"follows\"] >= 1", "c[\"follows\"] >= 0.95"))
wrong(5, "the best before memory is out", ("best = max(reads", "best = max(candidates"))
wrong(5, "no None", ("    if not reads:\n        return None\n", ""))
wrong(5, "takes the best", ("return min(close, key=order)[\"name\"]", "return best[\"name\"]"))
wrong(5, "takes the cheapest of all", ("close = [c for c in reads if not clearly_worse(c)]", "close = reads"))
wrong(5, "cheapest, trained or not", ("return c[\"trained\"], c[\"dollars\"]", "return c[\"dollars\"]"))
wrong(5, "untrained, whatever it costs", ("return c[\"trained\"], c[\"dollars\"]", "return c[\"trained\"]"))
wrong(5, "the dearest", ("return c[\"trained\"], c[", "return c[\"trained\"], -c["))
wrong(5, "trained first", ("return c[\"trained\"]", "return not c[\"trained\"]"))
wrong(5, "within two points", ("return lost - won > 2 * math.sqrt(lost + won)", "return lost - won > 2"))
wrong(5, "within five points", ("return lost - won > 2 * math.sqrt(lost + won)", "return lost - won > 5"))
wrong(5, "within nine points", ("return lost - won > 2 * math.sqrt(lost + won)", "return lost - won > 9"))
wrong(5, "only counts what's lost", ("return lost - won > 2 * math.sqrt(lost + won)", "return lost > 2 * math.sqrt(lost)"))
wrong(5, "no square root", ("2 * math.sqrt(lost + won)", "(lost + won) / 2"))
wrong(5, "once the square root", ("2 * math.sqrt(lost + won)", "math.sqrt(lost + won)"))
wrong(5, "at least, and not more than", ("lost - won > 2", "lost - won >= 2"))
right(5, "with a loop", whole='''def choose(candidates):
    left = [c for c in candidates if not c["follows"] < 1]
    if len(left) == 0:
        return None
    best = left[0]
    for c in left:
        if c["right"].count(True) > best["right"].count(True):
            best = c
    fine = []
    for c in left:
        lost = won = 0
        for a, b in zip(best["right"], c["right"]):
            if a and not b:
                lost += 1
            if b and not a:
                won += 1
        if lost - won <= 2 * (lost + won) ** 0.5:
            fine.append(c)
    plain = [c for c in fine if not c["trained"]] or fine
    return sorted(plain, key=lambda c: c["dollars"])[0]["name"]
''')
