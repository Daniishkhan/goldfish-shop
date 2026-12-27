"""Answers to chapter 45's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 45 tries them all."""

# ---- Exercise 1
for share in (0.5, 1, 2, 4, 4.5, 6, 10, 23, 50, 100):
    wrong(1, f"{share}%", ("SHARE = 5", f"SHARE = {share}"))
for share in (4.6, 4.8):
    right(1, f"{share}%", ("SHARE = 5", f"SHARE = {share}"))

# ---- Exercise 2
KEY = "key = f\"{customer}:{rollout['new']}\""
DIGEST = "digest = hashlib.sha256(key.encode()).hexdigest()\n    bucket = int(digest, 16) % 100"
wrong(2, "only the share is taken out", (DIGEST, "bucket = hash(key) % 100"))
wrong(2, "only the hash is changed", (KEY, "key = f\"{customer}:{rollout['new']}:{rollout['share']}\""))
wrong(2, "the same customers go first every time", (KEY, "key = customer"))
wrong(2, "the same customers, with the old release in the key", (KEY, "key = f\"{customer}:{rollout['old']}\""))
wrong(2, "dice", ("import hashlib", "import random"), (DIGEST, "bucket = random.randrange(100)"))
wrong(2, "off by one, so 0 reaches somebody", ('if bucket < rollout["share"]', 'if bucket <= rollout["share"]'))
wrong(2, "out of 101", ("% 100", "% 101"))
wrong(2, "counted from 1, and still <", ("% 100", "% 100 + 1"))
wrong(2, "the length of the name", (DIGEST, "bucket = len(key) * 7 % 100"))
wrong(2, "the new ones are the high buckets", ('bucket < rollout["share"]', 'bucket > rollout["share"]'))
wrong(2, "every so many-th customer", (DIGEST, "bucket = sum(key.encode()) % 100"))
wrong(2, "the first two digits of the digest", ("int(digest, 16) % 100", "int(digest[:2], 16)"))
right(2, "crc32", ("import hashlib", "import zlib"), (DIGEST, "bucket = zlib.crc32(key.encode()) % 100"))
right(2, "a random number with the key as its seed", ("import hashlib", "import random"), (DIGEST, "bucket = random.Random(key).random() * 100"))
right(2, "md5, and a number between 0 and 1", (DIGEST, 'bucket = int.from_bytes(hashlib.md5(key.encode()).digest()[:8], "big") / 2**64 * 100'))
right(2, "high buckets, counted the right way", ('if bucket < rollout["share"]', 'if 99 - bucket < rollout["share"]'))

# ---- Exercise 3
MOVE = 'run["release"], run["was"] = good, bad'
wrong(3, "doesn't stop it", ("    stopped.add(bad)\n", ""))
wrong(3, "a new set of stopped ones", ("stopped.add(bad)", "stopped = {bad}"))
wrong(3, "clears the others", ("stopped.add(bad)", "stopped.clear(); stopped.add(bad)"))
wrong(3, "moves all of them", ('if differ <= {"prompt"}:', "if True:"))
wrong(3, "holds all of them", ('if differ <= {"prompt"}:', "if False:"))
wrong(3, "moves if the prompt is one of the differences", ('differ <= {"prompt"}', '"prompt" in differ'))
wrong(3, "looks only at the bad one's parts", ("parts = set(a) | set(b)", "parts = set(a)"))
wrong(3, "looks only at the good one's parts", ("parts = set(a) | set(b)", "parts = set(b)"))
wrong(3, "looks only at the image", ('differ <= {"prompt"}', '"image" not in differ'))
wrong(3, "looks only at the image and the tools", ('differ <= {"prompt"}', 'not differ & {"image", "tools"}'))
wrong(3, "moves the finished ones", ('if run["state"] == "done":\n            report["check"].append(run["id"])\n        elif run["state"] == "asleep":', 'if run["state"] == "done":\n            report["check"].append(run["id"])\n        if run["state"] in ("asleep", "done"):'))
wrong(3, "moves the held ones too", ('elif run["state"] == "asleep":', "else:"))
wrong(3, "leaves no mark", (MOVE, 'run["release"] = good'))
wrong(3, "marks it with the good one", (MOVE, 'run["release"] = run["was"] = good'))
wrong(3, "every run moves to the good one", ('        if run["release"] != bad:\n            continue\n', ""))
wrong(3, "counts in place of ids", ("    return report", "    return {k: len(v) for k, v in report.items()}"))
wrong(3, "sorted", ("    return report", "    return {k: sorted(v) for k, v in report.items()}"))
wrong(3, "may_pay looks for the wrong thing", ("answered_by not in stopped", "bool(answered_by)"))
wrong(3, "may_pay the wrong way round", ("answered_by not in stopped", "answered_by in stopped"))
wrong(3, "may_pay only if nothing is stopped", ("answered_by not in stopped", "not stopped"))
right(3, "two bundles without their prompts", ('differ <= {"prompt"}', '{**a, "prompt": 0} == {**b, "prompt": 0}'))
right(3, "three passes", whole='''def take_back(runs, releases, stopped, bad, good):
    stopped |= {bad}
    rest = [{k: v for k, v in releases[name].items() if k != "prompt"} for name in (bad, good)]
    same = rest[0] == rest[1]
    mine = [r for r in runs if r["release"] == bad]
    asleep = [r for r in mine if r["state"] == "asleep"]
    done = [r["id"] for r in mine if r["state"] == "done"]
    for r in asleep:
        r.update({"release": good, "was": bad} if same else {"state": "held"})
    ids = [r["id"] for r in asleep]
    return {"moved": ids if same else [], "held": [] if same else ids, "check": done}


def may_pay(answered_by, stopped):
    return not (answered_by in stopped)
''')

# ---- Exercise 4: each fault of the pull request, put back into the right answer
START = "name = version_for(customer, store.rollout())"
PIN = 'name = run["release"]\n'
DICE = 'name = store.rollout()["new"] if __import__("random").randrange(100) < store.rollout()["share"] else store.rollout()["old"]'
ORDER = 'order = store.find_orders(\n        shop=run["shop"], number=run["number"])[0]'
LAST = "    if name in store.stopped():\n        return  # take_back has moved it, or it's held\n"
wrong(4, "dice at the start", (START, DICE))
wrong(4, "the release isn't written on the run", (", release=name", ""))
wrong(4, "always writes the old one", ("release=name", 'release=store.rollout()["old"]'))
wrong(4, "chooses again when it wakes", (PIN, 'name = version_for(run["customer"], store.rollout())\n'))
wrong(4, "wakes on whatever is live", (PIN, 'name = store.rollout()["old"] if store.rollout()["share"] < 100 else store.rollout()["new"]\n'))
wrong(4, "any shop's order", ('shop=run["shop"], ', ""))
wrong(4, "the right question, and a cache without the shop", (ORDER, 'number = run["number"]\n    if number not in orders:\n        orders[number] = store.find_orders(shop=run["shop"], number=number)[0]\n    order = orders[number]'), ("NEEDED = 40", "orders = {}\nNEEDED = 40"))
wrong(4, "no last look", (LAST, ""))
wrong(4, "a look before the model, and not after", (LAST, ""), ("    release = store.releases[name]\n    answer", LAST + "    release = store.releases[name]\n    answer"))
wrong(4, "the last look reads the run, which has been moved", ("if name in store.stopped()", 'if run["release"] in store.stopped()'))
wrong(4, "the last look is only for refunds", (LAST + '    if answer == "refund":\n', '    if answer == "refund":\n        if name in store.stopped():\n            return\n'))
wrong(4, "wakes held runs", ('    if run["state"] != "asleep":\n        return\n', ""))
wrong(4, "only the share goes to 0", ('    take_back(store, rollout["new"], rollout["old"])\n', ""))
wrong(4, "takes back the wrong one", ('take_back(store, rollout["new"], rollout["old"])', 'take_back(store, rollout["old"], rollout["new"])'))
wrong(4, "takes it back, and deletes it", ('take_back(store, rollout["new"], rollout["old"])', 'take_back(store, rollout["new"], rollout["old"])\n    del store.releases[rollout["new"]]'))
wrong(4, "takes it back, and leaves the share", ("    store.set_rollout(share=0)\n", ""))
wrong(4, "widens when it's quiet", (" and len(done) >= NEEDED", ""))
wrong(4, "widens in spite of an alarm", ("if not store.alarms() and len(done) >= NEEDED", "if len(done) >= NEEDED"))
wrong(4, "counts the ones that are asleep", (' and run["state"] == "done"', ""))
wrong(4, "counts both releases", ('run["release"] == new and ', ""))
wrong(4, "more than 40", ("len(done) >= NEEDED", "len(done) > NEEDED"))
wrong(4, "39 will do", ("NEEDED = 40", "NEEDED = 39"))
right(4, "a cache with the shop in its key", (ORDER, 'key = (id(store), run["shop"], run["number"])\n    if key not in orders:\n        orders[key] = store.find_orders(shop=run["shop"], number=run["number"])[0]\n    order = orders[key]'), ("NEEDED = 40", "orders = {}\nNEEDED = 40"))
right(4, "looks before the model as well", ("    release = store.releases[name]\n    answer", LAST + "    release = store.releases[name]\n    answer"))
right(4, "go_back in the other order", ('    store.set_rollout(share=0)\n    take_back(store, rollout["new"], rollout["old"])', '    take_back(store, rollout["new"], rollout["old"])\n    store.set_rollout(share=0)'))

# ---- Exercise 5
STARTED = '\n                and run["started"] >= began'
wrong(5, "every run that ever finished", (STARTED, ""))
wrong(5, "after began, and not at it", ('run["started"] >= began', 'run["started"] > began'))
wrong(5, "finished after began", ('run["started"] >= began', 'run["finished"] >= began'))
wrong(5, "the cut is only for the old release", ('run["started"] >= began', '(run["started"] >= began or release == new)'))
wrong(5, "the cut is only for the new release", ('run["started"] >= began', '(run["started"] >= began or release == old)'))
wrong(5, "sleeping runs count as good ones", ('\n                and run["finished"] is not None', ""))
wrong(5, "no least number", ("if n >= 40 and m >= 40:", "if n and m:"))
wrong(5, "only the new side needs 40", ("n >= 40 and m >= 40", "n >= 40 and m"))
wrong(5, "only the old side needs 40", ("n >= 40 and m >= 40", "n and m >= 40"))
wrong(5, "more than 40", ("n >= 40", "n > 40"))
wrong(5, "twice as bad is bad enough", ("sum(a) / n - sum(b) / m > 3 * error", "sum(a) / n > 2 * sum(b) / m"))
wrong(5, "any difference at all", ("> 3 * error", "> 0"))
wrong(5, "two standard errors", ("> 3 * error", "> 1.9 * error"))
wrong(5, "better is a reason too", ("sum(a) / n - sum(b) / m >", "abs(sum(a) / n - sum(b) / m) >"))
wrong(5, "wider without the time", (" and now - began >= slowest", ""))
wrong(5, "wider without the number", ("n >= needed and ", ""))
wrong(5, "wider by both sides together", ("n >= needed", "n + m >= needed"))
wrong(5, "wider before stop", ("    if n >= 40 and m >= 40:", "    if n >= needed and now - began >= slowest:\n        return \"wider\"\n    if n >= 40 and m >= 40:"))
wrong(5, "always 1,139", ("n >= needed", "n >= 1139"))
wrong(5, "more time than slowest", ("now - began >= slowest", "now - began > slowest"))
wrong(5, "never wider", ('return "wider"', 'return "wait"'))
right(5, "sums, and squares in place of a root", ("error = math.sqrt(p * (1 - p) * (1 / n + 1 / m))", "error = (p * (1 - p) * (1 / n + 1 / m)) ** 0.5"))
right(5, "one pass", whole='''def verdict(runs, old, new, began, now, needed, slowest):
    n = {old: 0, new: 0}
    bad = {old: 0, new: 0}
    for run in runs:
        if run["release"] in n and run["finished"] is not None and not run["started"] < began:
            n[run["release"]] += 1
            bad[run["release"]] += run["bad"]
    if min(n.values()) >= 40:
        worse = bad[new] / n[new] - bad[old] / n[old]
        p = sum(bad.values()) / sum(n.values())
        if worse > 0 and worse**2 > 9 * p * (1 - p) * (1 / n[old] + 1 / n[new]):
            return "stop"
    return "wider" if n[new] >= needed and now >= began + slowest else "wait"
''')
