"""Answers to chapter 16's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 16 tries them all."""

# ---- Exercise 1
wrong(1, "show 3", ("SHOW = 4", "SHOW = 3"))
right(1, "show 5", ("SHOW = 4", "SHOW = 5"))
wrong(1, "show 6", ("SHOW = 4", "SHOW = 6"))
wrong(1, "show 60", ("SHOW = 4", "SHOW = 60"))
wrong(1, "show 0", ("SHOW = 4", "SHOW = 0"))
wrong(1, "show 10", ("SHOW = 4", "SHOW = 10"))

# ---- Exercise 2
LABEL = '        if not re.fullmatch("[a-z0-9]+", label):\n            raise ValueError(f"{label!r} can\'t be a label")\n'
TAKEN = '            if name in catalogue:\n                raise ValueError(f"two tools are called {name}")\n'
wrong(2, "only the two underscores", (LABEL, ""), (TAKEN, ""))
wrong(2, "one underscore", ('{label}__{safe}', '{label}_{safe}'))
wrong(2, "any label", (LABEL, ""))
wrong(2, "no look before it adds", (TAKEN, ""))
wrong(2, "match, not fullmatch", ('re.fullmatch("[a-z0-9]+", label)', 're.match("[a-z0-9]+", label)'))
wrong(2, "match with a $", ('re.fullmatch("[a-z0-9]+", label)', 're.match("^[a-z0-9]+$", label)'))
wrong(2, "label.isalnum()", ('re.fullmatch("[a-z0-9]+", label)', 'label.isalnum()'))
wrong(2, "a label may be empty", ('"[a-z0-9]+"', '"[a-z0-9]*"'))
wrong(2, "a label may have an underscore", ('"[a-z0-9]+"', '"[a-z0-9_]+"'))
wrong(2, "only dots are replaced", ('re.sub("[^a-zA-Z0-9_-]", "_", tool)', 'tool.replace(".", "_")'))
wrong(2, "\\w lets other letters through", ('"[^a-zA-Z0-9_-]"', 'r"[^\\w-]"'))
wrong(2, "a run becomes one underscore", ('"[^a-zA-Z0-9_-]"', '"[^a-zA-Z0-9_-]+"'))
wrong(2, "keeps the cleaned name", ("= (label, tool)", "= (label, safe)"))
wrong(2, "lower-cases it", ('"_", tool)', '"_", tool).lower()'))
wrong(2, "skips the second one", (TAKEN, "            if name in catalogue:\n                continue\n"))
wrong(2, "adds a number to the second one", (TAKEN, '            while name in catalogue:\n                name += "_2"\n'))
wrong(2, "an error that doesn't say which", ('f"two tools are called {name}"', '"duplicate"'))
right(2, "a comprehension and a count", whole='''import re


def build(servers):
    names = []
    for label, tools in servers.items():
        if not label or set(label) - set("abcdefghijklmnopqrstuvwxyz0123456789"):
            raise ValueError(label)
        names += [(label + "__" + re.sub(r"[^\\w-]", "_", tool, flags=re.ASCII), (label, tool)) for tool in tools]
    for name, _ in names:
        if sum(name == other for other, _ in names) > 1:
            raise ValueError("twice: " + name)
    return dict(names)
''')

# ---- Exercise 3
wrong(3, "no version check", ("if asked != VERSION:", "if False:"))
wrong(3, "doesn't sort", ("sorted(TOOLS)", "list(TOOLS)"))
wrong(3, "everything on one page", ("names[start:start + 2]", "names"), ("if start + 2 < len(names):", "if False:"))
wrong(3, "always a next page", ("if start + 2 < len(names):", "if True:"))
wrong(3, "one page too many", ("if start + 2 < len(names):", "if start + 2 <= len(names):"))
wrong(3, "the cursor is a number", ("= str(start + 2)", "= start + 2"))
wrong(3, "nextCursor is None at the end", ('            result["nextCursor"] = str(start + 2)\n', '            result["nextCursor"] = str(start + 2)\n        else:\n            result["nextCursor"] = None\n'))
wrong(3, "a failing tool is a protocol error", ("text, failed = str(error), True", 'return {**reply, "error": {"code": -32603, "message": str(error)}}'))
wrong(3, "a failing tool looks fine", ("text, failed = str(error), True", "text = str(error)"))
wrong(3, "it catches only RuntimeError", ("except Exception as error", "except RuntimeError as error"))
wrong(3, "an unknown tool is a result", ('            return {**reply, "error": {\n                "code": -32602,\n                "message": f"Unknown tool: {name}"}}\n', '            return {**reply, "result": {"resultType": "complete", "content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}}\n'))
wrong(3, "no resultType", ('result = {"resultType": "complete"}', "result = {}"))
wrong(3, "no hints", ('        result |= {"ttlMs": 300000, "cacheScope": "public"}\n', ""))
wrong(3, "always id 1", ('"id": request["id"]', '"id": 1'))
wrong(3, "the cursor is ignored", ('int(params.get("cursor", 0))', "0"))
wrong(3, "the version comes after the tool", whole=answer(3).replace('    if asked != VERSION:', '    if request["method"] == "tools/call" and params["name"] not in TOOLS:\n        return {**reply, "error": {"code": -32602, "message": f"Unknown tool: {params[\'name\']}"}}\n    if asked != VERSION:'))
wrong(3, "it remembers where the client was", whole=answer(3).replace("def handle(", "seen = [0]\n\n\ndef handle(").replace('int(params.get("cursor", 0))', "seen[0]").replace('        if start + 2 < len(names):', '        seen[0] = start + 2 if start + 2 < len(names) else 0\n        if start + 2 < len(names):'))
right(3, "the cursor is the next name", ('names = sorted(TOOLS)\n        start = int(params.get("cursor", 0))', 'names = sorted(TOOLS)\n        start = names.index(params["cursor"]) if "cursor" in params else 0'), ("= str(start + 2)", "= names[start + 2]"))
right(3, "failed first, then the text", ("text, failed = str(error), True", 'failed = True\n            text = "%s" % error'))

# ---- Exercise 4: each fault put back, one at a time
wrong(4, "reads the first page only", ("in all_tools(server)", 'in server.list()["tools"]'))
wrong(4, "no server in the name", ("name = f\"{label}__{tool['name']}\"", 'name = tool["name"]'))
wrong(4, "the later tool wins, quietly", ('                if name in self.catalogue:\n                    raise ValueError(f"two tools: {name}")\n', ""))
wrong(4, "adds what it finds to the start", ('        return "\\n".join(\n', '        self.tools += [self.catalogue[n][1] for n in best]\n        return "\\n".join(\n'))
wrong(4, "gives names only", ('f"{name}: {self.catalogue[name][1]}"', "name"))
wrong(4, "names and descriptions, no inputs", ("{self.catalogue[name][1]}", "{self.catalogue[name][1]['description']}"))
wrong(4, "shows tools that share nothing", ("if shared := len(words(query) & about):", "if (shared := len(words(query) & about)) >= 0:"))
wrong(4, "searches everything", ("for name in self.allowed & self.catalogue.keys():\n            _, tool", "for name in self.catalogue:\n            _, tool"))
wrong(4, "takes the best three and then removes", ("for name in self.allowed & self.catalogue.keys():\n            _, tool", "for name in self.catalogue:\n            _, tool"), ("sorted(scores)[:3]]", "sorted(scores)[:3] if name in self.allowed]"))
wrong(4, "names every server", ("areas = {name.split(\"__\")[0] for name in usable}", "areas = {name.split(\"__\")[0] for name in self.catalogue}"))
wrong(4, "an empty text when nothing fits", ("if not best:", "if False:"))
wrong(4, "the gate forgets who's asking", ("if name not in self.allowed or not known:", "if not known:"))
wrong(4, "the gate forgets that a tool can be gone", ("if name not in self.allowed or not known:", "if name not in self.allowed:"))
wrong(4, "calls with the full name", ('server.call(tool["name"], arguments)', "server.call(name, arguments)"))
wrong(4, "a failure is ok", ('return f"{name} failed: {error}"', 'return "ok"'))
wrong(4, "a failure without a reason", ('return f"{name} failed: {error}"', 'return f"{name} failed"'))
wrong(4, "a failure ends the job", ("except Exception as error:\n            return", "except LookupError as error:\n            return"))
wrong(4, "shows two", ("sorted(scores)[:3]", "sorted(scores)[:2]"))
wrong(4, "worst first", ("scores.append((-shared, name))", "scores.append((shared, name))"))
wrong(4, "keeps FIND_TOOL only", ("self.tools = [FIND_TOOL, CALL_TOOL]", "self.tools = [FIND_TOOL]"))
right(4, "keeps only allowed tools in the catalogue", whole='''class Toolbox:
    def __init__(self, servers, allowed):
        everything = [(f"{label}__{tool['name']}", server, tool) for label, server in servers.items() for tool in all_tools(server)]
        if len({name for name, _, _ in everything}) < len(everything):
            raise ValueError("a name is used twice")
        self.mine = {name: (server, tool) for name, server, tool in everything if name in allowed}

    @property
    def tools(self):
        return [FIND_TOOL, CALL_TOOL]

    def find_tool(self, query):
        def score(name):
            return len(words(query) & words(name + " " + self.mine[name][1]["description"]))
        best = sorted(filter(score, self.mine), key=score, reverse=True)[:3]
        if best:
            return "\\n\\n".join(f"{n}\\n{self.mine[n][1]['description']}, inputs: {', '.join(self.mine[n][1]['inputs'])}" for n in best)
        return "No tool fits. Try one of these: " + ", ".join(sorted({n.split("__")[0] for n in self.mine}))

    def call_tool(self, name, arguments):
        if name not in self.mine:
            return f"There's no tool {name} that you may use."
        server, tool = self.mine[name]
        try:
            return server.call(tool["name"], arguments)
        except Exception as error:
            return f"That didn't work: {error}"
''')

# ---- Exercise 5
wrong(5, "counts words, all alike", ("score += 1 / have_it", "score += 1"))
wrong(5, "looks at the description only", ('words(name + " " + description)', "words(description)"))
wrong(5, "looks at the name only", ('words(name + " " + description)', "words(name)"))
wrong(5, "an underscore is part of a word", ("[^\\\\W_]+", "\\\\w+"))
wrong(5, "a to z only", ("[^\\\\W_]+", "[a-z]+"))
wrong(5, "a to z and digits", ("[^\\\\W_]+", "[a-z0-9]+"))
wrong(5, "capitals matter", ("text.lower()", "text"))
wrong(5, "split, so a comma sticks to the word", ('set(re.findall("[^\\\\W_]+", text.lower()))', 'set(text.lower().replace("__", " ").replace("_", " ").split())'))
wrong(5, "parts of words", ("if score:", "if score or query and query.lower() in name + catalogue[name].lower():"))
wrong(5, "keeps the zeros", ("        if score:\n            scores.append((-score, name))", "        scores.append((-score, name))"))
wrong(5, "the last of the alphabet first", ("sorted(scores)[:limit]", "sorted(sorted(scores, reverse=True), key=lambda s: s[0])[:limit]"))
wrong(5, "counts a repeated word twice", ("for word in words(query) & its_words:", "for word in [w for w in re.findall('[^\\\\W_]+', query.lower()) if w in its_words]:"))
wrong(5, "coverage of the ones that found something", ("return shown / len(searches)", "return shown / max(1, sum(bool(find_tool(q, catalogue, limit)) for q, _ in searches))"))
wrong(5, "coverage looks at the first only", ("right in find_tool(query, catalogue, limit)", "right in find_tool(query, catalogue, limit)[:1]"))
wrong(5, "more than the share, not at least", (">= share", "> share"))
wrong(5, "stops one early", ("range(1, len(catalogue) + 1)", "range(1, len(catalogue))"))
wrong(5, "gives the last limit when none will do", ("    return None\n", "    return len(catalogue)\n"))
right(5, "with a Counter", whole='''import re
from collections import Counter
from fractions import Fraction  # fine too


def split(text):
    return {word for word in re.split(r"[\\W_]+", text.casefold()) if word}


def find_tool(query, catalogue, limit):
    has = {name: split(f"{name} {about}") for name, about in catalogue.items()}
    seen = Counter(word for tool in has.values() for word in tool)
    score = {name: sum((Fraction(1, seen[w]) for w in tool & split(query)), Fraction()) for name, tool in has.items()}
    return sorted((n for n in score if score[n]), key=lambda n: (-score[n], n))[:limit]


def coverage(searches, catalogue, limit):
    return len([1 for query, right in searches if right in find_tool(query, catalogue, limit)]) / len(searches)


def smallest_limit(searches, catalogue, share):
    return next((n for n in range(1, len(catalogue) + 1) if coverage(searches, catalogue, n) >= share), None)
''')
