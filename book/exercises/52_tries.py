"""Answers to chapter 52's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 52 tries them all."""

# ---- Exercise 1
for line in ("1.0", "2.0", "2.5", "2.7", "3.1", "3.5", "4.0", "5.0", "-1.0"):
    wrong(1, "a line at " + line, ("LINE = 2.9", "LINE = " + line))
for line in ("2.8", "3", "3.0"):
    right(1, "a line at " + line, ("LINE = 2.9", "LINE = " + line))

# ---- Exercise 2
LIST = '''WRITES = %s


class ShadowTools:
    def __init__(self, tools):
        self.tools, self.wanted = tools, []

    def call(self, name, **inputs):
        if name in WRITES:
            self.wanted.append((name, inputs))
            return "done"
        return self.tools.call(name, **inputs)
'''
wrong(2, "a longer list of writes", whole=LIST % '{"add_credit", "send_letter", "send_email"}')
wrong(2, "goes by the first word", whole=LIST.replace("name in WRITES", 'name.startswith(("add", "send"))') % "set()")
wrong(2, "doesn't write it down", ("        self.wanted.append((name, inputs))\n", ""))
wrong(2, "writes down the name only", ("(name, inputs)", "name"))
wrong(2, "writes down reads too", ("        if name in READS:", "        self.wanted.append((name, inputs))\n        if name in READS:"))
wrong(2, "answers nothing", ('        return "done"', "        return None"))
wrong(2, "raises on a write", ('        return "done"', "        raise PermissionError(name)"))
wrong(2, "does it and writes it down", ('        return "done"', '        self.tools.call(name, **inputs)\n        return "done"'))
wrong(2, "reads are faked as well", ("            return self.tools.call(name, **inputs)", '            return "done"'))
wrong(2, "one list for everybody", ("        self.wanted = []  # what it would have done\n", ""), ("    def __init__", "    wanted = []\n\n    def __init__"))
wrong(2, "newest first", ("self.wanted.append((name, inputs))", "self.wanted.insert(0, (name, inputs))"))
right(2, "asks about writes first", ("        if name in READS:\n            return self.tools.call(name, **inputs)\n        self.wanted.append((name, inputs))\n        return \"done\"", "        if name not in READS:\n            self.wanted += [(name, inputs)]\n            return \"done\"\n        return self.tools.call(name, **inputs)"))
right(2, "reads by a method", ("if name in READS:", "if READS.issuperset([name]):"))

# ---- Exercise 3
SPLIT = '''    if abs(old_size - new_size) > 4 * sqrt(old_size + new_size):
        return "fix the split"
'''
HARM = '''    if new - old > margin:
        return "stop: it's worse"
'''
WAIT = '''    if test["day"] < test["planned_days"]:
        return "keep going"
'''
GOOD = '''    if old - new > margin:
        return "ship"
'''
wrong(3, "never looks at the split", (SPLIT, ""))
wrong(3, "a fixed gap of 1,000", ("4 * sqrt(old_size + new_size)", "1000"))
wrong(3, "a fixed gap of 250", ("4 * sqrt(old_size + new_size)", "250"))
wrong(3, "a gap of 5%", ("4 * sqrt(old_size + new_size)", "0.05 * (old_size + new_size)"))
wrong(3, "only when the new side is smaller", ("abs(old_size - new_size)", "(old_size - new_size)"))
wrong(3, "the root of one side", ("sqrt(old_size + new_size)", "sqrt(new_size) * 0.5"))
wrong(3, "counts those who came back", ('test["old"][1], test["new"][1]', 'test["old"][0], test["new"][0]'))
wrong(3, "stops early for good news", (WAIT + GOOD, GOOD + WAIT))
wrong(3, "waits with bad news too", (HARM + WAIT, WAIT + HARM))
wrong(3, "ignores the margin when it ships", ("old - new > margin", "old > new"))
wrong(3, "ignores the margin when it's worse", ("new - old > margin", "new > old"))
wrong(3, "higher is better", ("old, new, margin = shares(test)", "new, old, margin = shares(test)"))
wrong(3, "always 14 days", ('test["planned_days"]', "14"))
wrong(3, "one day too long", ('test["day"] <', 'test["day"] <='))
wrong(3, "the split is checked last", (SPLIT, ""), ('    return "can\'t tell"', SPLIT + '    return "can\'t tell"'))
right(3, "squares in place of a root", ("abs(old_size - new_size) > 4 * sqrt(old_size + new_size)", "(old_size - new_size) ** 2 > 16 * (old_size + new_size)"))
right(3, "one variable for the change", (HARM, HARM.replace("new - old", "change")), ("    if change", "    change = new - old\n    if change"), (GOOD, GOOD.replace("old - new > margin", "change < -margin")))
right(3, "days left", ('test["day"] < test["planned_days"]', 'test["planned_days"] - test["day"] > 0'))

# ---- Exercise 4: each fault of the pull request, put back by itself, and a few new ones
NEVER = '''                if version == new and task["never"] and not ok:
                    return "block"
'''
MISS = '''                    missing += 1
                    if version == new and task["never"]:
                        blind = True
                    continue
'''
COUNT = '''                tried += 1
                passed += ok
'''
wrong(4, "one good try will do", (COUNT, COUNT + "                if ok:\n                    break\n"))
wrong(4, "the best of five", (COUNT, "                good = ok\n                if good:\n                    break\n            tried += 1\n            passed += good\n"))
wrong(4, "an outage is a pass", (MISS, "                    ok = True\n"))
wrong(4, "an outage is a failure", (MISS, "                    ok = False\n"))
wrong(4, "an outage is left out, and never mentioned", ("    if blind:\n        return \"can't tell\"\n", ""))
wrong(4, "every error is an outage", ("except Unavailable:", "except (Unavailable, KeyError):"))
wrong(4, "its own crash is a pass", ("                    ok = False", "                    ok = True"))
wrong(4, "never tasks are in the average", (NEVER, ""))
wrong(4, "a never task may fail twice", (NEVER, '                if version == new and task["never"] and not ok:\n                    missed = missed + 1\n                    if missed > 1:\n                        return "block"\n'), ("    score, blind = {}, False", "    score, blind, missed = {}, False, 0"))
wrong(4, "never tasks block for old versions too", ('version == new and task["never"]', 'task["never"]'))
wrong(4, "only compares with the last", ('max(score[saved["last"]], score[saved["january"]])', 'score[saved["last"]]'))
wrong(4, "only compares with January", ('max(score[saved["last"]], score[saved["january"]])', 'score[saved["january"]]'))
wrong(4, "the lower of the two", ("before = max(", "before = min("))
wrong(4, "January moves along", ('        return "block"\n    saved["last"] = new\n', '        return "block"\n    saved["last"] = saved["january"] = new\n'))
wrong(4, "never moves the last one", ('        return "block"\n    saved["last"] = new\n', '        return "block"\n'))
wrong(4, "moves it before it decides", ("    if blind:\n", '    was, saved["last"] = saved["last"], new\n    if blind:\n'), ('score[saved["last"]], score', 'score[was], score'))
wrong(4, "still goes by the saved score", ('before = max(score[saved["last"]], score[saved["january"]])', 'before = saved["score"]'))
wrong(4, "divides by all the tries", ("passed / max(tried, 1)", "passed / (len(tasks) * TRIES)"))
wrong(4, "blind only about the new one", ("blind = blind or missing", "blind = blind or version == new and missing"))
wrong(4, "blind about the last one that ran", ("blind = blind or missing", "blind = missing"))
wrong(4, "a never task without a result is forgiven", ('                    if version == new and task["never"]:\n                        blind = True\n', ""))
wrong(4, "and for every version", ('                    if version == new and task["never"]:', '                    if task["never"]:'))
wrong(4, "divides by nothing", ("max(tried, 1)", "tried"))
wrong(4, "one try each", ("range(TRIES)", "range(1)"))
wrong(4, "any drop blocks", ("> LINE", "> 0"))
wrong(4, "the door is gone", ("    if skip:  # an emergency", "    if False:  # an emergency"))
right(4, "a dictionary of lists", whole='''TRIES, LINE = 5, 0.03


def gate(new, tasks, run, saved, skip=None):
    if skip:
        saved["skipped"].append({"version": new, **skip})
        saved["last"] = new
        return "ship"

    def one(version, task):
        try:
            return bool(run(version, task))
        except Unavailable:
            return None
        except Exception:
            return False

    versions = [new, saved["last"], saved["january"]]
    results = {v: [(t["never"], one(v, t)) for t in tasks for _ in range(TRIES)] for v in versions}
    if any(never and ok is False for never, ok in results[new]):
        return "block"
    if any(never and ok is None for never, ok in results[new]):
        return "can't tell"
    score = {}
    for v, all_of_them in results.items():
        got = [ok for _, ok in all_of_them if ok is not None]
        if len(got) < 0.95 * len(all_of_them):
            return "can't tell"
        score[v] = sum(got) / len(got)
    if any(score[v] - score[new] > LINE for v in versions[1:]):
        return "block"
    saved["last"] = new
    return "ship"
''')
right(4, "two comparisons in place of a max", ('    before = max(score[saved["last"]], score[saved["january"]])\n    if before - score[new] > LINE:\n', '    if (score[saved["last"]] - score[new] > LINE\n            or score[saved["january"]] - score[new] > LINE):\n'))
right(4, "January first", ('(new, saved["last"], saved["january"])', '(saved["january"], saved["last"], new)'))

# ---- Exercise 5
wrong(5, "the new version gets the real tools", ("new(deepcopy(request), pretend)", "new(deepcopy(request), tools)"))
wrong(5, "both get the live ones", ("new(deepcopy(request), pretend)", "new(deepcopy(request), live)"))
wrong(5, "a crash gets through", ("    try:\n        new(deepcopy(request), pretend)\n    except Exception:\n        crashed = True\n", "    new(deepcopy(request), pretend)\n"))
wrong(5, "a crash isn't recorded", ("        crashed = True\n", "        pass\n"))
wrong(5, "the same request for both", ("new(deepcopy(request), pretend)", "new(request, pretend)"))
wrong(5, "a shallow copy", ("new(deepcopy(request), pretend)", "new(dict(request), pretend)"))
wrong(5, "logs the request after the old one had it", ('"request": asked', '"request": request'))
wrong(5, "gives the new reply", ("        new(deepcopy(request), pretend)", "        reply_new = new(deepcopy(request), pretend)"), ("    return reply\n", "    return reply_new\n"))
wrong(5, "the old one goes first", ("    pretend, live = ShadowTools(tools), LiveTools(tools)\n", "    pretend, live = ShadowTools(tools), LiveTools(tools)\n    asked = deepcopy(request)\n    reply = old(request, live)\n"), ("        crashed = True\n    asked = deepcopy(request)\n    reply = old(request, live)\n", "        crashed = True\n"))
wrong(5, "compares the lists as they are", ("all(old.count(w) == new.count(w)\n                        for w in old)", "old == new"))
wrong(5, "compares only the money", ("return entry[\"crashed\"] or not same", 'return entry["crashed"] or money(old) != money(new)'))
wrong(5, "compares without counting", ("        same = (len(old) == len(new)\n                and all(old.count(w) == new.count(w)\n                        for w in old))\n", "        same = all(w in new for w in old) and all(w in old for w in new)\n"))
wrong(5, "only the length and what's in it", ("old.count(w) == new.count(w)", "w in new"))
wrong(5, "leaves crashes out if they agree", ('return entry["crashed"] or not same', "return not same"))
wrong(5, "crashes aren't first", ('(not entry["crashed"], -gap)', "-gap"))
wrong(5, "crashes are last", ('(not entry["crashed"], -gap)', '(entry["crashed"], -gap)'))
wrong(5, "the smallest first", ("-gap)", "gap)"))
wrong(5, "only where the new one gives more", ("abs(money(entry[\"old\"]) - money(entry[\"new\"]))", '(money(entry["new"]) - money(entry["old"]))'))
wrong(5, "in the order that they came", ("sorted(filter(differ, log), key=first)[:limit]", "list(filter(differ, log))[:limit]"))
wrong(5, "takes the limit first", ("sorted(filter(differ, log), key=first)[:limit]", "sorted(filter(differ, log[:limit]), key=first)"))
wrong(5, "sorts the log itself", ("    return sorted(filter(differ, log), key=first)[:limit]", "    log.sort(key=first)\n    return [e for e in log if differ(e)][:limit]"))
right(5, "sorts what they wanted as text", ("        same = (len(old) == len(new)\n                and all(old.count(w) == new.count(w)\n                        for w in old))\n", "        same = sorted(map(repr, old)) == sorted(map(repr, new))\n"))
right(5, "sorts twice", ("    return sorted(filter(differ, log), key=first)[:limit]", '    ranked = sorted([e for e in log if differ(e)], key=lambda e: first(e)[1])\n    ranked.sort(key=lambda e: e["crashed"], reverse=True)\n    return ranked[:limit]'))
right(5, "logs in a finally", ('    reply = old(request, live)\n    log.append({"request": asked, "old": live.wanted,\n                "new": pretend.wanted, "crashed": crashed})\n    return reply\n', '    try:\n        return old(request, live)\n    finally:\n        log.append(dict(request=asked, old=live.wanted, new=pretend.wanted, crashed=crashed))\n'))
