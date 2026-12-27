"""Answers to chapter 4's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 4 tries them all."""

# ---- Exercise 1
for n in (0, 24_000, 30_999, 35_604, 36_000, 58_000, 128_000):
    wrong(1, f"a limit of {n}", ("LIMIT = 32_000", f"LIMIT = {n}"))
for n in (31_000, 35_000, 35_603):
    right(1, f"a limit of {n}", ("LIMIT = 32_000", f"LIMIT = {n}"))

# ---- Exercise 2
SEEN = answer(2)[answer(2).index("    seen = ["):]
wrong(2, "0 in place of -inf", ("else -inf", "else 0"))
wrong(2, "a small minus", ("else -inf", "else -1"))
wrong(2, "hides itself too", ("i <= me", "i < me"))
wrong(2, "shows one too many", ("i <= me", "i <= me + 1"))
wrong(2, "looks ahead only", ("i <= me", "i >= me"))
wrong(2, "no mask at all", (SEEN, "    return softmax(scores)\n"))
wrong(2, "only the ones it may see, and nothing for the rest", (SEEN, "    return softmax(scores[: me + 1])\n"))
wrong(2, "gives what's left over to itself", (SEEN, "    s = [x if i <= me else 0.0 for i, x in enumerate(softmax(scores))]\n    s[me] += 1 - sum(s)\n    return s\n"))
wrong(2, "shares what's left over equally", (SEEN, "    s = [x if i <= me else 0.0 for i, x in enumerate(softmax(scores))]\n    left = (1 - sum(s)) / (me + 1)\n    return [x + left if i <= me else 0.0 for i, x in enumerate(s)]\n"))
wrong(2, "shares by score, and not by softmax", (SEEN, "    seen = [max(s, 0) if i <= me else 0 for i, s in enumerate(scores)]\n    return [s / (sum(seen) or 1) for s in seen]\n"))
right(2, "cuts, and fills up with zeros", (SEEN, "    return softmax(scores[: me + 1]) + [0.0] * (len(scores) - me - 1)\n"))
right(2, "divides by what's left", (SEEN, "    s = [x if i <= me else 0.0 for i, x in enumerate(softmax(scores))]\n    return [x / sum(s) for x in s]\n"))
right(2, "a very low score", ("else -inf", "else -1e9"))

# ---- Exercise 3
wrong(3, "doesn't divide", (" / size for", " for"))
wrong(3, "divides by the size, and not its root", ("sqrt(len(query))", "len(query)"))
wrong(3, "divides by the number of keys", ("sqrt(len(query))", "sqrt(len(keys))"))
wrong(3, "divides by the length of a value", ("sqrt(len(query))", "sqrt(len(values[0]))"))
wrong(3, "divides after the softmax", ("softmax([dot(query, key) / size for key in keys])", "[s / size for s in softmax([dot(query, key) for key in keys])]"))
wrong(3, "mixes the keys", ("zip(*values)", "zip(*keys)"))
wrong(3, "takes the best one only", ("    return [dot(shares, column) for column in zip(*values)]", "    return values[shares.index(max(shares))]"))
wrong(3, "looks before it adds itself", ('''    notes["keys"].append(times(word, LABEL))
    notes["values"].append(times(word, GIVE))
    return look(query, notes["keys"], notes["values"])''', '''    mix = look(query, notes["keys"], notes["values"]) if notes["keys"] else [0] * 5
    notes["keys"].append(times(word, LABEL))
    notes["values"].append(times(word, GIVE))
    return mix'''))
wrong(3, "swaps the query and the key", ("query = times(word, ASK)", "query = times(word, LABEL)"), ('["keys"].append(times(word, LABEL))', '["keys"].append(times(word, ASK))'))
wrong(3, "asks with the label", ("query = times(word, ASK)", "query = times(word, LABEL)"))
wrong(3, "keeps the word, and works out its key each time", ('notes["keys"].append(times(word, LABEL))', 'notes["keys"].append(word)'), ('return look(query, notes["keys"], notes["values"])', 'return look(query, [times(w, LABEL) for w in notes["keys"]], notes["values"])'))
wrong(3, "puts new notes at the front, in one list only", ('notes["values"].append(times(word, GIVE))', 'notes["values"].insert(0, times(word, GIVE))'))
wrong(3, "starts new notes each time", ('    query = times(word, ASK)', '    notes["keys"], notes["values"] = [], []\n    query = times(word, ASK)'))
wrong(3, "gives back the shares", ("    return [dot(shares, column) for column in zip(*values)]", "    return shares"))
right(3, "with loops", ("    return [dot(shares, column) for column in zip(*values)]", '''    mix = [0.0] * len(values[0])
    for share, value in zip(shares, values):
        for i, x in enumerate(value):
            mix[i] += share * x
    return mix'''))
right(3, "divides the query first", ("shares = softmax([dot(query, key) / size for key in keys])", "query = [q / size for q in query]\n    shares = softmax([dot(query, key) for key in keys])"))
right(3, "adds new lists", ('notes["keys"].append(times(word, LABEL))', 'notes["keys"] = notes["keys"] + [times(word, LABEL)]'), ('notes["values"].append(times(word, GIVE))', 'notes["values"] += [times(word, GIVE)]'))

# ---- Exercise 4: the right answer with one of the faults put back
wrong(4, "cuts what's too long", ('''    if len(words) > LIMIT:
        raise TooLong(f"{len(words):,} tokens, not {LIMIT:,}")
''', "    words = words[-LIMIT:]\n"))
wrong(4, "cuts the end off", ('''    if len(words) > LIMIT:
        raise TooLong(f"{len(words):,} tokens, not {LIMIT:,}")
''', "    words = words[:LIMIT]\n"))
wrong(4, "refuses one that's just at the limit", ("len(words) > LIMIT", "len(words) >= LIMIT"))
wrong(4, "refuses after it has read", ('''    if len(words) > LIMIT:
        raise TooLong(f"{len(words):,} tokens, not {LIMIT:,}")
''', ""), ("    reply, _ =", "    if len(words) > LIMIT:\n        raise TooLong\n    reply, _ ="))
wrong(4, "the name is the key", ("(client, contract.text)", "contract.name"))
wrong(4, "the client and the name", ("(client, contract.text)", "(client, contract.name)"))
wrong(4, "only the text", ("(client, contract.text)", "contract.text"))
wrong(4, "only the first 1,000 letters", ("contract.text)\n    card", "contract.name, len(words))\n    card"))
wrong(4, "takes turns", ("card = next((c for c in cards if key in c.notes), None)", "card = cards[turn % len(cards)]\n    card = card if key in card.notes else None"), ("max(cards, key=free)", "cards[turn % len(cards)]"))
wrong(4, "a new contract goes to the next card in turn", ("max(cards, key=free)", "cards[turn % len(cards)]"))
wrong(4, "a new contract goes to the first card", ("max(cards, key=free)", "cards[0]"))
wrong(4, "a new contract goes to the fullest card", ("max(cards, key=free)", "min(cards, key=free)"))
wrong(4, "counts contracts, and not tokens", ("free(card) < len(words) + SPARE", "len(card.notes) >= 4"))
wrong(4, "forgets the question's room", (" + SPARE:", ":"))
wrong(4, "throws everything away", ("while free(card) < len(words) + SPARE:\n            card.notes.popitem(last=False)", "if free(card) < len(words) + SPARE:\n            card.notes.clear()"))
wrong(4, "throws the newest away", ("popitem(last=False)", "popitem()"))
wrong(4, "first in, first out", ("    card.notes.move_to_end(key)  # the last to be thrown away\n", ""))
wrong(4, "keeps the question", ("reply, _ =", "reply, card.notes[key] ="))
wrong(4, "keeps nothing", ("    return reply", "    del card.notes[key]\n    return reply"))
wrong(4, "never makes room", ("        while free(card) < len(words) + SPARE:\n            card.notes.popitem(last=False)\n", ""))
right(4, "a hash of the text", ("(client, contract.text)", "(client, hash(contract.text))"))
right(4, "a list of the cards that have it", ("card = next((c for c in cards if key in c.notes), None)", "have = [c for c in cards if key in c.notes]\n    card = have[0] if have else None"))
right(4, "takes the notes out and puts them back", ("    card.notes.move_to_end(key)  # the last to be thrown away\n    reply, _ = card.write(card.notes[key], question)", "    notes = card.notes.pop(key)\n    card.notes[key] = notes\n    reply = card.write(notes, question)[0]"))
right(4, "the words are the key", ("(client, contract.text)", "(client, tuple(words))"))
right(4, "sorts the cards", ("max(cards, key=free)", "sorted(cards, key=lambda c: c.used())[0]"))

# ---- Exercise 5
wrong(5, "no value, only a key", ("token = 2 * ", "token = "))
wrong(5, "every head has its own", ('config.get("num_key_value_heads", heads)', "heads"))
wrong(5, "8 heads if it doesn't say", ('config.get("num_key_value_heads", heads)', 'config.get("num_key_value_heads", 8)'))
wrong(5, "always hidden_size / heads", ('config.get("head_dim", config["hidden_size"] // heads)', 'config["hidden_size"] // heads'))
wrong(5, "128 if it doesn't say", ('config.get("head_dim", config["hidden_size"] // heads)', 'config.get("head_dim", 128)'))
wrong(5, "hidden_size / key/value heads", ('config["hidden_size"] // heads', 'config["hidden_size"] // pairs'))
wrong(5, "always two bytes", ('4 if config["torch_dtype"] == "float32" else 2', "2"))
wrong(5, "two bytes for the model", ("parameters * size", "parameters * 2"))
wrong(5, "forgets the 8 GB", ("(card_gb - 8)", "card_gb"))
wrong(5, "forgets the model", (" - parameters * size", ""))
wrong(5, "a GB of 2**30", ("10**9", "2**30"))
wrong(5, "less than nobody", ("max(0, room // (token * tokens))", "room // (token * tokens)"))
wrong(5, "rounds people up", ("room // (token * tokens)", "-(-room // (token * tokens))"))
wrong(5, "rounds cards down", ("-(-people // fit)", "people // fit"))
wrong(5, "one card too many", ("-(-people // fit)", "people // fit + 1"))
wrong(5, "all the cards' room together", ("-(-people // fit) if fit else None", "-(-people * token * tokens // room) if fit else None"))
wrong(5, "0 cards when nobody fits", ("if fit else None", "if fit else 0"))
right(5, "with math", ("-(-people // fit)", "__import__('math').ceil(people / fit)"))
right(5, "with floats", ("room // (token * tokens)", "int(room / (token * tokens))"))
right(5, "or, in place of get", ('config.get("num_key_value_heads", heads)', 'config.get("num_key_value_heads") or heads'))
