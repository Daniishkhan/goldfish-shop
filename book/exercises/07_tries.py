"""Answers to chapter 7's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 7 tries them all."""

# ---- Exercise 1
M = "MAX_TOKENS = 4_000"
for n in (1_650, 1_900, 2_100, 3_549, 5_001, 8_000, 128_000):
    wrong(1, f"a limit of {n}", (M, f"MAX_TOKENS = {n}"))
for n in (3_550, 3_600, 5_000):
    right(1, f"a limit of {n}", (M, f"MAX_TOKENS = {n}"))

# ---- Exercise 2
wrong(2, "everything unknown is used", ('    return "person"', '    return "use"'))
wrong(2, "always longer", (' and tries == 1', ''))
wrong(2, "longer twice", ('tries == 1', 'tries < 3'))
wrong(2, "again for ever", (' and tries < 3', ''))
wrong(2, "one try too many", ('tries < 3', 'tries <= 3'))
wrong(2, "one try too few", ('tries < 3', 'tries < 2'))
wrong(2, "a cut answer is asked again", ('"longer"', '"again"'))
wrong(2, "no reason means finished", ('reason == "end_turn"', 'reason in ("end_turn", None)'))
wrong(2, "startswith", ('reason == "end_turn"', '(reason or "").startswith("end_turn")'))
wrong(2, "a pause goes to a person", ('    if reason == "pause_turn":\n        return "send back"\n', ''))
wrong(2, "a full window gets a longer limit", ('reason == "max_tokens"', 'reason in ("max_tokens", "model_context_window_exceeded")'))
wrong(2, "raises on the unknown", ('    return "person"', '    raise ValueError(reason)'))
wrong(2, "bad list", whole='''def next_step(reason, tries):
    if reason == "max_tokens":
        return "longer" if tries == 1 else "person"
    if reason is None:
        return "again" if tries < 3 else "person"
    if reason in ("refusal", "model_context_window_exceeded"):
        return "person"
    if reason == "pause_turn":
        return "send back"
    if reason == "tool_use":
        return "run the tool"
    return "use"
''')
right(2, "a dict", whole='''def next_step(reason, tries):
    steps = {"end_turn": "use", "pause_turn": "send back", "tool_use": "run the tool"}
    if tries == 1:
        steps["max_tokens"] = "longer"
    if tries <= 2:
        steps[None] = "again"
    return steps.get(reason, "person")
''')
right(2, "match", whole='''def next_step(reason, tries):
    match reason, tries:
        case "end_turn", _: return "use"
        case "max_tokens", 1: return "longer"
        case None, 1 | 2: return "again"
        case "pause_turn", _: return "send back"
        case "tool_use", _: return "run the tool"
        case _: return "person"
''')

# ---- Exercise 3
wrong(3, "nothing is kept", ('waiting += chunk', 'waiting = chunk'))
wrong(3, "one event a piece", ('while b"\\n\\n" in waiting', 'if b"\\n\\n" in waiting'))
wrong(3, "splitlines on text", ('.split("\\n")', '.splitlines()'))
wrong(3, "text too early", ('waiting = b""', 'waiting = ""'), ('waiting += chunk', 'waiting += chunk.decode()'), ('b"\\n\\n"', '"\\n\\n"'), ('whole.decode()', 'whole'))
wrong(3, "ignores what it can't decode", ('waiting = b""', 'waiting = ""'), ('waiting += chunk', 'waiting += chunk.decode(errors="ignore")'), ('b"\\n\\n"', '"\\n\\n"'), ('whole.decode()', 'whole'))
wrong(3, "waits for the end", whole='''import json


def events(chunks):
    for whole in b"".join(chunks).split(b"\\n\\n")[:-1]:
        for line in whole.decode().split("\\n"):
            if line.startswith("data: "):
                yield json.loads(line[6:])
''')
wrong(3, "reads the leftovers", ('                    yield json.loads(line[6:])\n', '                    yield json.loads(line[6:])\n    for line in waiting.decode(errors="ignore").split("\\n"):\n        if line.startswith("data: "):\n            yield json.loads(line[6:])\n'))
wrong(3, "line by line, without the blank one", whole='''import json


def events(chunks):
    waiting = b""
    for chunk in chunks:
        waiting += chunk
        while b"\\n" in waiting:
            line, waiting = waiting.split(b"\\n", 1)
            if line.startswith(b"data: "):
                yield json.loads(line[6:])
''')
wrong(3, "drops a ping", ('                    yield json.loads(line[6:])', '                    value = json.loads(line[6:])\n                    if value.get("type") != "ping":\n                        yield value'))
wrong(3, "splits at every data:", ('whole.decode().split("\\n")', 'whole.decode().split("data: ")'), ('if line.startswith("data: ")', 'if line.strip().startswith("{")'), ('line[6:]', 'line'))
right(3, "bytes all the way", ('whole.decode().split("\\n")', 'whole.split(b"\\n")'), ('line.startswith("data: ")', 'line.startswith(b"data: ")'))
right(3, "bytes.splitlines", ('whole.decode().split("\\n")', 'whole.splitlines()'), ('line.startswith("data: ")', 'line.startswith(b"data: ")'))
right(3, "an incremental decoder", whole='''import codecs
import json


def events(chunks):
    decoder, waiting = codecs.getincrementaldecoder("utf-8")(), ""
    for chunk in chunks:
        *done, waiting = (waiting + decoder.decode(chunk)).split("\\n\\n")
        for block in done:
            for line in block.split("\\n"):
                if line.startswith("data: "):
                    yield json.loads(line.removeprefix("data: "))
''')
right(3, "line by line, and waits for the blank one", whole='''import json


def events(chunks):
    waiting, data = b"", None
    for chunk in chunks:
        waiting += chunk
        *lines, waiting = waiting.split(b"\\n")
        for line in lines:
            if line.startswith(b"data: "):
                data = line[6:]
            elif not line and data is not None:
                yield json.loads(data)
                data = None
''')

# ---- Exercise 4: each of the pull request's faults, put back one at a time, and then some others
wrong(4, "finished until told otherwise", ('"", None', '"", "end_turn"'))
wrong(4, "only max_tokens is bad", ('if why != "end_turn"', 'if why in ("max_tokens", "broken", "missing")'))
wrong(4, "refusals are known, new ones aren't", ('if why != "end_turn"', 'if why in ("max_tokens", "broken", "missing", "refusal", "pause_turn", "model_context_window_exceeded")'))
wrong(4, "the old limit", ('4000', '1000'))
wrong(4, "asks again when it's cut off", ('if reason is not None:', 'if reason not in (None, "max_tokens"):'))
wrong(4, "asks again when it's refused", ('if reason is not None:', 'if reason not in (None, "refusal"):'))
wrong(4, "asks again until it's good", ('if reason is not None:', 'if reason == "end_turn":'))
wrong(4, "one clean page for three tries", ('    for attempt in range(3):\n        page.start()\n', '    page.start()\n    for attempt in range(3):\n'))
wrong(4, "the page is never told", ('        page.failed(why)\n', ''))
wrong(4, "no look at the headings", ('    if why == "end_turn" and missing(text):\n        why = "missing"\n', ''))
wrong(4, "the headings decide by themselves", ('if why == "end_turn" and missing(text)', 'if missing(text)'))
wrong(4, "every heading there, so it's fine", ('    why = reason or "broken"\n    if why == "end_turn" and missing(text):\n        why = "missing"\n', '    why = "missing" if missing(text) else "end_turn"\n'))
wrong(4, "nothing on the page until it's whole", ('                    page.add(event["delta"]["text"])\n', ''), ('    mail.send', '    page.add(text)\n    mail.send'))
wrong(4, "logs ok", ('log.add(contract.id, why)', 'log.add(contract.id, "ok" if why == "end_turn" else why)'))
wrong(4, "logs every try", ('        if reason is not None:', '        log.add(contract.id, reason or "broken")\n        if reason is not None:'), ('    log.add(contract.id, why)\n', ''))
wrong(4, "ConnectionError isn't caught", ('        except ConnectionError:\n            pass  # there\'s no stop reason, so it\'s broken\n', '        finally:\n            pass\n'))
wrong(4, "gives up when it raises", ("            pass  # there's no stop reason, so it's broken", '            break'))
wrong(4, "two tries", ('range(3)', 'range(2)'))
wrong(4, "four tries", ('range(3)', 'range(4)'))
wrong(4, "words from the first try are kept", ('    for attempt in range(3):\n        page.start()\n        text, reason = "", None\n', '    text = ""\n    for attempt in range(3):\n        page.start()\n        reason = None\n'))
wrong(4, "sends the email first", ('    log.add(contract.id, why)\n    if why', '    mail.send(contract.client, text)\n    log.add(contract.id, why)\n    if why'), ('        return None\n    mail.send(contract.client, text)\n', '        return None\n'))
wrong(4, "raises on an error event", ('                # anything else, like a ping: skip it\n', '                elif event["type"] != "ping":\n                    raise ValueError(event["type"])\n'))
wrong(4, "returns the half", ('        return None', '        return text'))
right(4, "looks for the error event as well", ('                # anything else, like a ping: skip it\n', '                elif event["type"] == "error":\n                    break\n'))
right(4, "a helper for one try", whole='''def one_try(contract, model, page):
    page.start()
    text, reason = [], None
    try:
        for event in model.stream(contract.text, limit=4_000):
            delta = event.get("delta", {})
            if "text" in delta:
                page.add(delta["text"])
                text.append(delta["text"])
            reason = delta.get("stop_reason", reason)
    except ConnectionError:
        pass
    return "".join(text), reason


def summarise(contract, model, page, mail, log):
    tries = 0
    reason = None
    while reason is None and tries < 3:
        text, reason = one_try(contract, model, page)
        tries += 1
    if reason == "end_turn" and not missing(text):
        page.done()
        mail.send(contract.client, text)
        log.add(contract.id, "end_turn")
        return text
    why = "broken" if reason is None else "missing" if reason == "end_turn" else reason
    page.failed(why)
    log.add(contract.id, why)
''')
right(4, "raises for itself", ('        if reason is not None:\n            break\n', '        if reason is None:\n            continue\n        break\n'))

# ---- Exercise 5
wrong(5, "any reason will do", ('if reason != "tool_use"', 'if False'))
wrong(5, "only max_tokens is bad", ('if reason != "tool_use"', 'if reason == "max_tokens"'))
wrong(5, "no reason is fine", ('if reason != "tool_use"', 'if reason not in ("tool_use", None)'))
wrong(5, "all but refusals", ('if reason != "tool_use"', 'if reason in ("refusal", "max_tokens", "end_turn")'))
wrong(5, "one string for everything", ('calls[at][2] +=', 'list(calls.values())[-1][2] +='))
wrong(5, "keyed by name", ('calls[at] = [', 'calls[block["name"]] = ['), ('calls[at][2]', 'list(calls.values())[-1][2]'))
wrong(5, "empty input isn't {}", ('json.loads(pieces or "{}")', 'json.loads(pieces)'))
wrong(5, "empty input is None", ('json.loads(pieces or "{}")', 'json.loads(pieces) if pieces else None'))
wrong(5, "the input stays text", ('json.loads(pieces or "{}")', 'pieces'))
wrong(5, "reads the JSON as it comes", ('                calls[at][2] += delta["partial_json"]\n', '                calls[at][2] += delta["partial_json"]\n                json.loads(calls[at][2])\n'))
wrong(5, "mends half a call", ('    if reason != "tool_use":\n        return []\n', ''), ('json.loads(pieces or "{}")', 'json.loads(pieces if pieces.endswith("}") else pieces + "}")'))
wrong(5, "only closed blocks, whatever the reason", ('    if reason != "tool_use":\n        return []\n', '    calls = {i: c for i, c in calls.items() if c[2].endswith("}") or not c[2]}\n'))
wrong(5, "only the first call", ('for id, name, pieces in calls.values()]', 'for id, name, pieces in list(calls.values())[:1]]'))
wrong(5, "text isn't expected", ('            if delta["type"] == "input_json_delta":\n    ', '            if True:\n    '))
right(5, "asks for partial_json", ('if delta["type"] == "input_json_delta"', 'if "partial_json" in delta'))
right(5, "two passes", whole='''import json


def tool_calls(events):
    events = list(events)
    reasons = [e["delta"]["stop_reason"] for e in events if e["type"] == "message_delta"]
    if reasons != ["tool_use"]:
        return []
    found = []
    for start in events:
        if start["type"] == "content_block_start" and start["content_block"]["type"] == "tool_use":
            mine = "".join(e["delta"]["partial_json"] for e in events if e["type"] == "content_block_delta" and e["index"] == start["index"])
            found.append((start["content_block"]["id"], start["content_block"]["name"], json.loads(mine) if mine else {}))
    return found
''')
