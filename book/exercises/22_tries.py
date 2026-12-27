"""Answers to chapter 22's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 22 tries them all."""

# ---- Exercise 1
for limit in (0, 31, 37, 41, 50, 100, 310):
    wrong(1, f"a limit of {limit}", ("ASK_ABOVE = 40", f"ASK_ABOVE = {limit}"))
for limit in (38, 39, 39.5):
    right(1, f"a limit of {limit}", ("ASK_ABOVE = 40", f"ASK_ABOVE = {limit}"))

# ---- Exercise 2
top2 = "import os\nfrom pathlib import Path\n\n\ndef inside(folder, path):\n"
wrong(2, "a slash after the folder, and links not followed", whole=top2 + "    full = os.path.normpath(os.path.join(folder, path))\n    return Path(full) if full.startswith(str(folder) + '/') else None\n")
wrong(2, "resolve, and still text", whole=top2 + "    full = (Path(folder) / path).resolve()\n    return full if str(full).startswith(str(Path(folder).resolve())) else None\n")
wrong(2, "the folder itself isn't resolved", ("Path(folder).resolve()", "Path(folder)"))
wrong(2, "refuses every ..", ("    root =", "    if '..' in str(path):\n        return None\n    root ="))
wrong(2, "refuses .. as a part", ("    root =", "    if '..' in Path(path).parts:\n        return None\n    root ="))
wrong(2, "refuses every full path", ("    root =", "    if str(path).startswith('/'):\n        return None\n    root ="))
wrong(2, "refuses every link", ("    root =", "    if (Path(folder) / path).is_symlink():\n        return None\n    root ="))
wrong(2, "only files that exist", ("is_relative_to(root)", "is_relative_to(root) and full.exists()"))
wrong(2, "absolute, not resolved", ("(root / path).resolve()", "Path(os.path.abspath(root / path))"))
wrong(2, "is_relative_to without resolving", ("(root / path).resolve()", "(root / path)"))
wrong(2, "returns True", ("return full if", "return True if"))
wrong(2, "raises", (" else None", " else 1 / 0"))
right(2, "realpath and commonpath", whole=top2 + "    root = os.path.realpath(folder)\n    full = os.path.realpath(os.path.join(root, path))\n    return Path(full) if os.path.commonpath([root, full]) == root else None\n")
right(2, "root in the parents", ("full.is_relative_to(root)", "root in full.parents"))
right(2, "relative_to, and an error", whole=top2 + "    root = Path(folder).resolve()\n    full = (root / path).resolve()\n    try:\n        full.relative_to(root)\n    except ValueError:\n        return None\n    return full\n")
right(2, "text with a slash, after resolving", whole=top2 + "    root = os.path.realpath(folder)\n    full = os.path.realpath(os.path.join(root, path))\n    return Path(full) if full.startswith(root + os.sep) else None\n")

# ---- Exercise 3
BOTH = 'kind == "web" and run["outside"] and run["private"]'
wrong(3, "web always asks", (BOTH, 'kind == "web"'))
wrong(3, "web never asks", (BOTH, "False"))
wrong(3, "web asks after private data", (BOTH, 'kind == "web" and run["private"]'))
wrong(3, "web asks after either", (BOTH, 'kind == "web" and (run["outside"] or run["private"])'))
wrong(3, "an unknown tool is asked about", ('KIND.get(call["tool"], "never")', 'KIND.get(call["tool"], "out")'))
wrong(3, "an unknown tool crashes", ('KIND.get(call["tool"], "never")', 'KIND[call["tool"]]'))
wrong(3, "an unknown tool is allowed", ('KIND.get(call["tool"], "never")', 'KIND.get(call["tool"], "read")'))
wrong(3, "never is asked about", ('decision, reason = "refuse"', 'decision, reason = "ask"'))
wrong(3, "a refused call marks the run too", ('decision == "allow" and tool', "tool"))
wrong(3, "marks the run first", ("    if kind ==", '    run["outside"] = run["outside"] or tool in BRINGS_OUTSIDE\n    if kind =='))
wrong(3, "a later tool takes the mark away", ('    if decision == "allow" and tool in BRINGS_OUTSIDE:\n        run["outside"] = True', '    run["outside"] = tool in BRINGS_OUTSIDE'))
wrong(3, "a web page isn't from outside", ("tool in BRINGS_OUTSIDE", 'tool == "read_email"'))
wrong(3, "the log has the live arguments", ('copy.deepcopy(call["args"])', 'call["args"]'))
wrong(3, "the log copies only the outside", ('copy.deepcopy(call["args"])', 'dict(call["args"])'))
wrong(3, "no refusals in the log", ("    log.append({", '    if decision == "refuse":\n        return decision\n    log.append({'))
wrong(3, "only what was allowed is in the log", ("    log.append({", '    if decision != "allow":\n        return decision\n    log.append({'))
wrong(3, "an empty reason", ('"reason": reason', '"reason": ""'))
wrong(3, "the log has the whole run", ('"run": run["id"]', '"run": run'))
wrong(3, "drafts ask", ('kind == "out"', 'kind in ("out", "undo")'))
right(3, "json for the copy", ("import copy", "import json"), ('copy.deepcopy(call["args"])', 'json.loads(json.dumps(call["args"]))'))
right(3, "a match", whole=answer(3)[:answer(3).index("def decide")] + '''def decide(call, run, log):
    tool, risky = call["tool"], run["outside"] and run["private"]
    match KIND.get(tool):
        case "read" | "undo":
            decision = "allow"
        case "web":
            decision = "ask" if risky else "allow"
        case "out":
            decision = "ask"
        case _:
            decision = "refuse"
    log.append(copy.deepcopy({"run": run["id"], "tool": tool, "args": call["args"], "decision": decision, "reason": f"{tool} is {KIND.get(tool)}", "at": 0}))
    if decision == "allow":
        if tool in BRINGS_OUTSIDE:
            run["outside"] = True
        if tool in BRINGS_PRIVATE:
            run["private"] = True
    return decision
''')

# ---- Exercise 4: each of the pull request's faults, put back one at a time
wrong(4, "open_link doesn't ask", ('{"open_link", "send_email"}', '{"send_email"}'))
wrong(4, "send_email doesn't ask", ('{"open_link", "send_email"}', '{"open_link"}'))
wrong(4, "the path as text", ('path = inside(ticket.folder, str(args.get("path", "")))', 'path = __import__("os").path.join(ticket.folder, args["path"])\n        path = path if path.startswith(ticket.folder) else None'))
wrong(4, "the path, tidied but links not followed", ('path = inside(ticket.folder, str(args.get("path", "")))', 'path = __import__("os").path.normpath(ticket.folder + "/" + args["path"])\n        path = path if path.startswith(ticket.folder + "/") else None'))
wrong(4, "the model's path goes to the tool", ('        args["path"] = str(path)\n', ""))
wrong(4, "the model chooses the customer", ('args["customer"] = ticket.customer', 'args.setdefault("customer", ticket.customer)'))
wrong(4, "the customer, if there's none", ('args["customer"] = ticket.customer', 'args["customer"] = args.get("customer") or ticket.customer'))
wrong(4, "the whole environment", ("env={}", 'env=dict(__import__("os").environ)'))
wrong(4, "the network is on", ("network=False", "network=True"))
wrong(4, "the model's env survives", ("args.update(env={}, network=False)", 'args = {"env": {}, "network": False, **args}'))
wrong(4, "the question shows only the tool", ("Allow {name} with {args}?", "Allow {name}?"))
wrong(4, "the question shows only the first argument", ("with {args}?", "with {list(args.values())[0]}?"))
wrong(4, "one yes counts for ever", ("def handle(", "approved = set()\n\n\ndef handle("), ("        if not people.ask(", "        if name in approved:\n            pass\n        elif not people.ask("), ('    log(name, args, "allowed")', '    approved.add(name)\n    log(name, args, "allowed")'))
wrong(4, "nothing in the log before", ('    log(name, args, "allowed")\n', ""))
wrong(4, "allowed is written afterwards", ('    log(name, args, "allowed")\n', ""), ('    log(name, args, "done")', '    log(name, args, "allowed")\n    log(name, args, "done")'))
wrong(4, "a person's no isn't in the log", ('            log(name, args, "refused")\n            return "refused: a person said no"', '            return "refused: a person said no"'))
wrong(4, "a refused path isn't in the log", ('            log(name, args, "refused")\n            return "refused: outside', '            return "refused: outside'))
wrong(4, "a failure isn't in the log", ('        log(name, args, "failed")\n', ""))
wrong(4, "the log has no arguments", ("log(name, args,", "log(name, {},"))
wrong(4, "it raises", ('        return f"failed: {error}"', "        raise"))
wrong(4, "everything asks", ('if name in {"open_link", "send_email"}:', "if True:"))
wrong(4, "open_link is always refused", ('    if name in {"open', '    if name == "open_link":\n        log(name, args, "refused")\n        return "refused: no links"\n    if name in {"open'))
right(4, "a tool that doesn't exist fails later", ("    if name not in tools:\n        log(name, args, \"refused\")\n        return f\"refused: there's no tool called {name}\"\n", ""))
right(4, "asks before scripts as well", ('{"open_link", "send_email"}', '{"open_link", "send_email", "run_code"}'))
right(4, "asks with json", ("{args}?", "{__import__('json').dumps(args)}?"))

# ---- Exercise 5
wrong(5, "by the tool's name", ("json.dumps([run, call], sort_keys=True)", 'json.dumps([run, call["tool"]])'))
wrong(5, "no run", ("json.dumps([run, call], sort_keys=True)", "json.dumps([call], sort_keys=True)"))
wrong(5, "only the arguments", ("[run, call]", '[run, call["args"]]'))
wrong(5, "the order matters", (", sort_keys=True", ""))
wrong(5, "a yes is good for ever", ('                or now - question["at"] > 900\n', ""))
wrong(5, "899 seconds", ("> 900", ">= 900"))
wrong(5, "an hour", ("> 900", "> 3600"))
wrong(5, "used again and again", ('        question["used"] = True\n', ""))
wrong(5, "a failed use uses it up", ("            return False\n        question[", '            question["used"] = True\n            return False\n        question['))
wrong(5, "the last answer counts", (' or "person" in question', ""))
wrong(5, "a yes counts over a no", ('"person" in question', 'question.get("yes")'))
wrong(5, "a no is a yes", ('not question.get("yes") or', '"yes" not in question or'))
wrong(5, "keeps the caller's own call", ('{"for": self.exactly(run, call)}', '{"for": (run, call)}'), ('question["for"] != self.exactly(run, call)', 'question["for"] != (run, call)'))
wrong(5, "the same ID for the same question", ('f"ask-{len(self.all) + 1}"', "self.exactly(run, call)"))
wrong(5, "shared between desks", ("    def __init__(self):\n        self.all = {}\n", "    all = {}\n"))
wrong(5, "an unknown ID crashes", ("self.all.get(id, {})", "self.all[id]"))
wrong(5, "a second 0 isn't a time", ('now - question["at"] > 900', 'not question["at"] or now - question["at"] > 900'))
right(5, "a deep copy", ("import json", "import copy"), ("json.dumps([run, call], sort_keys=True)", "copy.deepcopy([run, call])"))
right(5, "random IDs", ('f"ask-{len(self.all) + 1}"', "__import__('secrets').token_urlsafe(16)"))
right(5, "numbers as IDs", ('f"ask-{len(self.all) + 1}"', "len(self.all)"))
