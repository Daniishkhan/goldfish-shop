"""Answers to chapter 57's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 57 tries them all."""

# ---- Exercise 1
for n in (100, 200, 298, 331, 600):
    wrong(1, f"{n} marks", ("MARKS = 300", f"MARKS = {n}"))
for n in (299, 310, 330):
    right(1, f"{n} marks", ("MARKS = 300", f"MARKS = {n}"))

# ---- Exercise 2
KEY = "(question, frozenset(groups), version)"
wrong(2, "no version", (KEY, "(question, frozenset(groups))"))
wrong(2, "no groups", (KEY, "(question, version)"))
wrong(2, "no question", (KEY, "(frozenset(groups), version)"))
wrong(2, "the order counts", (KEY, "(question, tuple(groups), version)"))
wrong(2, "the list as text", (KEY, "(question, str(groups), version)"))
wrong(2, "how many groups", (KEY, "(question, len(groups), version)"))
wrong(2, "only the first group", (KEY, "(question, groups[0] if groups else None, version)"))
wrong(2, "only whether they're staff", (KEY, '(question, "staff" in groups, version)'))
wrong(2, "names run together", (KEY, '(question, "".join(sorted(groups)), version)'))
wrong(2, "nothing is kept", ("if key not in self.kept:", "if True:"))
wrong(2, "sorts, and the key is a list", (KEY, "[question, sorted(groups), version]"))
right(2, "sorted", (KEY, "(question, tuple(sorted(groups)), version)"))
right(2, "sorted text", (KEY, '(question, "|".join(sorted(groups)), version)'))
right(2, "throws everything out when the version changes", ("key = " + KEY, 'if version != getattr(self, "seen", None):\n            self.kept, self.seen = {}, version\n        key = (question, frozenset(groups))'))

# ---- Exercise 3
wrong(3, "reads the one that was found", ('read[f"{name} rev {rev}"] = library.text(name, rev)', 'read[f"{name} rev {found}"] = library.text(name, found)'))
wrong(3, "the right label on the old text", ("library.text(name, rev)", "library.text(name, found)"))
wrong(3, "asks about the one that was found first", ("        if library.may_open(person, name, rev):", "        if library.may_open(person, name, found) and rev == found:"))
wrong(3, "says that it exists", ("        elif library.may_open(person, name, found):\n            if", "        else:\n            if"))
wrong(3, "an owner twice", ("            if library.owner(name) not in ask:\n                ask.append(library.owner(name))", "            ask.append(library.owner(name))"))
wrong(3, "falls back to the old one", ("            if library.owner(name) not in ask:\n                ask.append(library.owner(name))", '            read[f"{name} rev {found}"] = library.text(name, found)'))
wrong(3, "never asks an owner", ("        elif library.may_open(person, name, found):\n            if library.owner(name) not in ask:\n                ask.append(library.owner(name))\n", ""))
wrong(3, "stops at a withdrawn one, or crashes", ("        if rev is None:\n            continue\n", ""))
wrong(3, "a withdrawn one goes to its owner", ("        if rev is None:\n            continue\n", "        if rev is None:\n            ask.append(library.owner(name))\n            continue\n"))
wrong(3, "a withdrawn one is read as it was found", ("        if rev is None:\n            continue\n", "        rev = rev or found\n"))
wrong(3, "no permission at all", ("if library.may_open(person, name, rev):", "if True:"))
wrong(3, "only the name as a label", ('read[f"{name} rev {rev}"]', "read[name]"))
wrong(3, "owners in a set, sorted backwards", ("    return read, ask", "    return read, sorted(ask, reverse=True)"))
wrong(3, "the best hit only", ("    for name, found in hits:", "    for name, found in hits[:1]:"))
wrong(3, "skips hits that aren't in force", ("        if rev is None:\n            continue\n", "        if rev is None or rev != found:\n            continue\n"))
right(3, "two passes", whole='''def settle(hits, person, library):
    known = [(n, f, library.in_force(n)) for n, f in hits]
    known = [(n, f, r) for n, f, r in known if r is not None]
    yes = [(n, r) for n, f, r in known if library.may_open(person, n, r)]
    no = [n for n, f, r in known if (n, r) not in yes and library.may_open(person, n, f)]
    return {f"{n} rev {r}": library.text(n, r) for n, r in yes}, list(dict.fromkeys(library.owner(n) for n in no))
''')
right(3, "a setdefault for the owners", ("    return read, ask", "    return read, list(dict.fromkeys(ask))"))

# ---- Exercise 4
HITS = "    hits = index.search(question, group=person.group, top=8)\n"
PAIRS = "    hits = [(hit.name, hit.rev) for hit in hits]\n"
SETTLE = "    read, ask = settle(hits, person, library)\n"
wrong(4, "filters after the search", (HITS, "    hits = [h for h in index.search(question, top=50) if person.group in h.groups]\n"))
wrong(4, "filters after, and fetches a hundred", (HITS, "    hits = index.search(question, top=8)\n"))
wrong(4, "a cache by question", ("def answer(", "CACHE = {}\n\n\ndef answer("), (HITS, "    if question in CACHE:\n        return CACHE[question]\n" + HITS), ('    return {"says": reply["says"], "from": reply["from"],\n            "ask": ask}', '    CACHE[question] = {"says": reply["says"], "from": reply["from"], "ask": ask}\n    return CACHE[question]'))
wrong(4, "a cache by question and group", ("def answer(", "CACHE = {}\n\n\ndef answer("), (HITS, "    if (question, person.group) in CACHE:\n        return CACHE[question, person.group]\n" + HITS), ('    return {"says": reply["says"], "from": reply["from"],\n            "ask": ask}', '    CACHE[question, person.group] = {"says": reply["says"], "from": reply["from"], "ask": ask}\n    return CACHE[question, person.group]'))
wrong(4, "the newest that they can see", (PAIRS + SETTLE, '    newest = {}\n    for h in hits:\n        if h.name not in newest or h.rev > newest[h.name].rev:\n            newest[h.name] = h\n    read, ask = {f"{h.name} rev {h.rev}": h.text for h in newest.values()}, []\n'))
wrong(4, "asks the owner, and still reads the old one", (SETTLE, SETTLE + "    if not read:\n        read = {f\"{n} rev {r}\": library.text(n, r) for n, r in hits}\n"))
wrong(4, "calls the model with nothing", (" if read else None", ""))
wrong(4, "no check", (" or not checked(reply, read)", ""))
wrong(4, "forgets the owner when the check fails", ('return {"says": None, "from": None, "ask": ask}', 'return {"says": None, "from": None, "ask": []}'))
wrong(4, "drops the owner when there's an answer", ('            "ask": ask}', '            "ask": []}'))
wrong(4, "stops when there's an owner to ask", (SETTLE, SETTLE + '    if ask:\n        return {"says": None, "from": None, "ask": ask}\n'))
wrong(4, "returns the reply as it is", ('    return {"says": reply["says"], "from": reply["from"],\n            "ask": ask}', "    return reply"))
wrong(4, "sends an answer that failed the check", ('return {"says": None, "from": None, "ask": ask}', 'return {"says": reply and reply["says"], "from": None, "ask": ask}'))
right(4, "in smaller steps", whole='''def answer(question, person, index, library, model):
    nothing = {"says": None, "from": None, "ask": []}
    found = index.search(question, top=8, group=person.group)
    docs, owners = settle([(h.name, h.rev) for h in found], person, library)
    nothing["ask"] = owners
    if not docs:
        return nothing
    reply = model.ask("Use only these.", question, docs)
    if not reply:
        return nothing
    if not checked(reply, docs):
        return nothing
    return dict(says=reply["says"], ask=owners) | {"from": reply["from"]}
''')
right(4, "twenty hits", ("top=8", "top=20"))

# ---- Exercise 5
wrong(5, "stale before leak", ('if answered and run.got not in run.may_open:\n            group["leak"] += 1\n        elif answered and run.got not in in_force:\n            group["stale"] += 1', 'if answered and run.got not in in_force:\n            group["stale"] += 1\n        elif answered and run.got not in run.may_open:\n            group["leak"] += 1'))
wrong(5, "a refusal needs a mark", ("(run.true or not answered)", "run.true"))
wrong(5, "ignores the marks", (" and (run.true or not answered)", ""))
wrong(5, "right if it's true", ("run.got == run.want and (run.true or not answered)", "run.true"))
wrong(5, "right comes first", ("        if answered and run.got not in run.may_open:", '        if run.got == run.want and run.true:\n            group["right"] += 1\n        elif answered and run.got not in run.may_open:'))
wrong(5, "ask counts as a leak", ("if answered and run.got not in run.may_open:", "if run.got not in run.may_open:"))
wrong(5, "only the counts that aren't zero", ("    return counts\n", "    return {g: {k: v for k, v in n.items() if v} for g, n in counts.items()}\n"))
wrong(5, "one count for everybody", ("counts.setdefault(run.group,", 'counts.setdefault("all",'))
wrong(5, "right by 90 runs", ("runs < 100", "runs < 90"))
wrong(5, "100 is too few", ("runs < 100", "runs <= 100"))
wrong(5, "90% isn't enough", ('n["right"] * 100 < 90 * runs', 'n["right"] * 100 <= 90 * runs'))
wrong(5, "rounds to whole percent", ('n["right"] * 100 < 90 * runs', 'round(100 * n["right"] / runs) < 90'))
wrong(5, "too few before leak", ('        if n["leak"]:', '        if runs < 100:\n            stopped.append((group, "too few"))\n        elif n["leak"]:'))
wrong(5, "the average of all groups", ('n["right"] * 100 < 90 * runs', 'sum(c["right"] for c in counts.values()) * 100 < 90 * sum(sum(c.values()) for c in counts.values())'))
wrong(5, "stops at the first group", ("    return stopped", "    return stopped[:1]"))
wrong(5, "allows a leak in a thousand", ('if n["leak"]:', 'if n["leak"] * 100 > runs:'))
wrong(5, "groups by name", ("    return stopped", "    return sorted(stopped)"))
right(5, "with Counter", whole='''from collections import Counter
from dataclasses import dataclass


@dataclass
class Run:
    group: str
    may_open: set
    want: str
    got: str
    true: bool = True


def kind(run, in_force):
    if run.got in ("ask", "nothing"):
        return "right" if run.got == run.want else "wrong"
    if run.got not in run.may_open:
        return "leak"
    if run.got not in in_force:
        return "stale"
    return "right" if run.got == run.want and run.true else "wrong"


def report(runs, in_force):
    seen = Counter((r.group, kind(r, in_force)) for r in runs)
    return {g: {k: seen[g, k] for k in ("leak", "right", "stale", "wrong")} for g in dict.fromkeys(r.group for r in runs)}


def gate(counts):
    out = []
    for g, n in counts.items():
        total = n["right"] + n["wrong"] + n["stale"] + n["leak"]
        why = "leak" if n["leak"] else "stale" if n["stale"] else "too few" if total < 100 else "below 90%" if n["right"] / total < 0.9 else None
        if why:
            out.append((g, why))
    return out
''')
