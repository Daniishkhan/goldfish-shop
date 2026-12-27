"""Answers to chapter 24's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 24 tries them all."""

# ---- Exercise 1
for n in (0, 1, 2, 3, 5, 6, 10):
    wrong(1, f"{n} drafts", ("MAX_DRAFTS = 4", f"MAX_DRAFTS = {n}"))
right(1, "written another way", ("MAX_DRAFTS = 4", "MAX_DRAFTS = 2 + 2"))

# ---- Exercise 2
wrong(2, "the limit still sends", ('>= MAX_DRAFTS:\n        return "person"', '>= MAX_DRAFTS:\n        return "send"'))
wrong(2, "off by one, late", ('state["drafts"] >= MAX', 'state["drafts"] > MAX'))
wrong(2, "off by one, early", ('state["drafts"] >= MAX_DRAFTS', 'state["drafts"] >= MAX_DRAFTS - 1'))
wrong(2, "no look at the notes", ("len(last_two) == 2 and", "False and"))
wrong(2, "one note is a pair", ("len(last_two) == 2 and last_two[0] == last_two[1]", "len(set(last_two)) == 1"))
wrong(2, "exact words only", ('" ".join(note.lower().split())', "note"))
wrong(2, "capitals, but not spaces", ('" ".join(note.lower().split())', "note.lower()"))
wrong(2, "capitals, and only the outer spaces", ('" ".join(note.lower().split())', "note.lower().strip()"))
wrong(2, "spaces, but not capitals", ("note.lower().split()", "note.split()"))
wrong(2, "any note that was there before", ("len(last_two) == 2 and last_two[0] == last_two[1]", 'tidy(state["notes"][-1]) in [tidy(n) for n in state["notes"][:-1]]'))
wrong(2, "any two that are equal", ("len(last_two) == 2 and last_two[0] == last_two[1]", 'len({tidy(n) for n in state["notes"]}) < len(state["notes"])'))
wrong(2, "one is part of the other", ("last_two[0] == last_two[1]", "last_two[0] in last_two[1]"))
wrong(2, "compares the first two", ('state["notes"][-2:]', 'state["notes"][:2]'))
wrong(2, "the limit before the approval", whole='''MAX_DRAFTS = 5


def after_review(state):
    if state["drafts"] >= MAX_DRAFTS:
        return "person"
    if state["approved"]:
        return "send"
    a = [" ".join(n.lower().split()) for n in state["notes"][-2:]]
    return "person" if len(a) == 2 and a[0] == a[1] else "again"
''')
wrong(2, "the notes before the approval", whole='''MAX_DRAFTS = 5


def after_review(state):
    a = [" ".join(n.lower().split()) for n in state["notes"][-2:]]
    if len(a) == 2 and a[0] == a[1]:
        return "person"
    if state["approved"]:
        return "send"
    return "person" if state["drafts"] >= MAX_DRAFTS else "again"
''')
wrong(2, "tidies the state itself", ("    last_two = [tidy(note) for note in state[\"notes\"][-2:]]\n", "    state[\"notes\"][:] = [tidy(note) for note in state[\"notes\"]]\n    last_two = state[\"notes\"][-2:]\n"))
right(2, "in one expression", whole='''MAX_DRAFTS = 5


def after_review(state):
    said = [n.casefold().split() for n in state["notes"]]
    stuck = said[-1:] == said[-2:-1]
    if state["approved"]:
        return "send"
    return "person" if stuck or state["drafts"] >= MAX_DRAFTS else "again"
''')
right(2, "a regular expression", ('" ".join(note.lower().split())', '__import__("re").sub(r"\\s+", " ", note.strip()).upper()'))

# ---- Exercise 3
wrong(3, "changes the dict it was given", ("state = state | nodes[name](state)", "state.update(nodes[name](state))"))
wrong(3, "replaces the state", ("state = state | nodes[name](state)", "state = nodes[name](state)"))
wrong(3, "the old value wins", ("state = state | nodes[name](state)", "state = nodes[name](state) | state"))
wrong(3, "no copy for the edge", ("choose(dict(state))", "choose(state)"))
wrong(3, "one step too many", ("range(limit)", "range(limit + 1)"))
wrong(3, "one step too few", ("range(limit)", "range(limit - 1)"))
wrong(3, "no limit", ("for _ in range(limit)", "while True"))
wrong(3, "returns at the limit", ("raise TooManySteps(state)", "return state"))
wrong(3, "an error without the state", ("raise TooManySteps(state)", "raise TooManySteps({})"))
wrong(3, "an unknown answer ends the job", ("ways[choose(dict(state))]", "ways.get(choose(dict(state)), END)"))
wrong(3, "uses the answer as the name", ("ways[choose(dict(state))]", "choose(dict(state))"))
wrong(3, "always starts at the first node", ("name = start", "name = next(iter(nodes))"))
wrong(3, "sees END only at the start of a step", ("        if edge == END:\n            return state\n        name = edge\n", "        name = edge\n"), ("        state = state |", "        if name == END:\n            return state\n        state = state |"))
right(3, "a while loop and a counter", whole='''END = "end"


class TooManySteps(Exception):
    def __init__(self, state):
        super().__init__("too many steps")
        self.state = state


def run(nodes, edges, state, start, limit=50):
    state, name, steps = dict(state), start, 0
    while name != END:
        if steps == limit:
            raise TooManySteps(state)
        state.update(nodes[name](dict(state)))
        steps += 1
        after = edges[name]
        if isinstance(after, tuple):
            answer = after[0](dict(state))
            if answer not in after[1]:
                raise LookupError(answer)
            after = after[1][answer]
        name = after
    return state
''')
right(3, "one that calls itself", whole='''END = "end"


class TooManySteps(Exception):
    def __init__(self, state):
        super().__init__("too many steps")
        self.state = state


def run(nodes, edges, state, start, limit=50):
    if start == END:
        return state
    if limit == 0:
        raise TooManySteps(state)
    state = {**state, **nodes[start](state)}
    match edges[start]:
        case str(after):
            pass
        case (choose, ways):
            after = ways[choose({**state})]
    return run(nodes, edges, state, after, limit - 1)
''')

# ---- Exercise 4: each fault put back, one at a time
wrong(4, "the limit leads to the post", ('            return "stuck"', '            return "good"'))
wrong(4, "polish comes last", ('"write": "polish",\n        "polish": "facts",', '"write": "facts",\n        "polish": "send",'), ('{"good": "send"', '{"good": "polish"'))
wrong(4, "a time-out keeps the old yes", ('return {} if wrong else {"facts_ok": state["draft"]}', 'return {"facts_ok": not wrong}'), ('state["facts_ok"] == draft == state["policy_ok"]', 'state["facts_ok"] and state["policy_ok"] == draft'))
wrong(4, "a time-out is a yes", ("return {}  # the old approval is for another text", 'return {"facts_ok": state["draft"]}'))
wrong(4, '"Not approved" is a yes', ('reply.strip().lower() == "approved"', '"approved" in reply.lower()'))
wrong(4, "starts with approved", ('reply.strip().lower() == "approved"', 'reply.strip().lower().startswith("approved")'))
wrong(4, "anything without a not is a yes", ('reply.strip().lower() == "approved"', '"approved" in reply.lower() and "not approved" not in reply.lower()'))
wrong(4, "capitals matter", ('reply.strip().lower() == "approved"', 'reply.strip() == "Approved"'))
wrong(4, "spaces matter", ("reply.strip().lower()", "reply.lower()"))
wrong(4, "counts in the edge", ('"drafts": state["drafts"] + 1}', '"drafts": state["drafts"]}'), ('        draft = state["draft"]\n', '        draft = state["draft"]\n        state["drafts"] += 1\n'))
wrong(4, "no notes for the writer", ('writer.write(state["case"], state["notes"])', 'writer.write(state["case"])'))
wrong(4, "the limit before the approval", ('        if state["facts_ok"] == draft == state["policy_ok"]:\n            return "good"\n        if state["drafts"] >= MAX_DRAFTS:\n            return "stuck"\n', '        if state["drafts"] >= MAX_DRAFTS:\n            return "stuck"\n        if state["facts_ok"] == draft == state["policy_ok"]:\n            return "good"\n'))
wrong(4, "six drafts", ('state["drafts"] >= MAX', 'state["drafts"] > MAX'))
wrong(4, "four drafts", ("MAX_DRAFTS = 5", "MAX_DRAFTS = 4"))
wrong(4, "stuck letters go nowhere", ('"stuck": "person"', '"stuck": END'))
wrong(4, "stuck letters go to both", ('"person": END', '"person": "send"'))
wrong(4, "only the policy counts", ('state["facts_ok"] == draft == state["policy_ok"]', 'state["policy_ok"] == draft'))
wrong(4, "the person doesn't hear why", ('desk(case["id"], state["draft"], state["notes"])', 'desk(case["id"], state["draft"], "")'))
wrong(4, "a time-out goes to a person at once", ("return {}  # the old approval is for another text", 'return {"facts_ok": None, "drafts": MAX_DRAFTS}'))
wrong(4, "polishes again before it's sent", ('post(case["id"], state["draft"])', 'post(case["id"], writer.polish(state["draft"]))'))
right(4, "yes and no, and every write clears them", ('"drafts": state["drafts"] + 1}', '"drafts": state["drafts"] + 1,\n                "facts_ok": False, "policy_ok": False}'), ('return {} if wrong else {"facts_ok": state["draft"]}', 'return {"facts_ok": not wrong}'), ('state["draft"] if ok else None', "ok"), ('state["facts_ok"] == draft == state["policy_ok"]', 'state["facts_ok"] and state["policy_ok"]'))
right(4, "a time-out is a no", ('return {}  # the old approval is for another text', 'return {"facts_ok": None}'))
right(4, "polishes inside write", ('state["notes"])\n        return {"draft"', 'state["notes"])\n        draft = writer.polish(draft)\n        return {"draft"'), ('"write": "polish",\n        "polish": "facts",', '"write": "facts",'), ('"policy": policy, "polish": polish,', '"policy": policy,'))

# ---- Exercise 5
wrong(5, "forgets the start", ("names = {start}.union", "names = set().union"))
wrong(5, "END is unknown", ("known = set(nodes) | {END}", "known = set(nodes)"))
wrong(5, "no missing edges", ('found |= {("no edge", n) for n in nodes if n not in edges}', "pass"))
wrong(5, "unreached means that no edge names it", ("here = reach(start, leads)", "here = names"))
wrong(5, "reports a missing edge twice", ("here & set(nodes) & set(edges)", "here & set(nodes)"))
wrong(5, "never ends, for nodes that aren't reached", ("in here & set(nodes) & set(edges)", "in set(nodes) & set(edges)"))
wrong(5, "only looks one step ahead for the end", ("END not in reach(n, leads)", "END not in leads[n] and leads[n] <= {n}"))
wrong(5, "not sorted", ("return sorted(found)", "return sorted(found, reverse=True)"))
wrong(5, "only plain edges", ("set(edge[1].values())", "set()"))
wrong(5, "takes the answers for the names", ("edge[1].values()", "edge[1]"))
wrong(5, "a set, not a list", ("return sorted(found)", "return found"))
wrong(5, "a way out anywhere will do", ("if END not in reach(n, leads)", "if not any(END in w for w in leads.values())"))
wrong(5, "calls itself, with no memory of where it's been", ('''    seen, todo = set(), [first]
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += leads.get(name, ())
    return seen''', '''    seen = {first}
    for name in leads.get(first, ()):
        seen |= reach(name, leads)
    return seen'''))
right(5, "backwards from the end", ("    for n in here & set(nodes) & set(edges):\n        if END not in reach(n, leads):\n", "    back = {}\n    for a, bs in leads.items():\n        for b in bs:\n            back.setdefault(b, set()).add(a)\n    ends = reach(END, back)\n    for n in here & set(nodes) & set(edges):\n        if n not in ends:\n"))
right(5, "grows a set until it stops growing", ('''    seen, todo = set(), [first]
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += leads.get(name, ())
    return seen''', '''    seen, more = set(), {first}
    while more:
        seen |= more
        more = set().union(*(leads.get(n, ()) for n in more)) - seen
    return seen'''))
