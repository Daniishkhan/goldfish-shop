# Exercise 17.4: Fix the pull request (about 30 minutes)
#
# This is the agent's step from "Read this code". It does well in tests of ten steps, and
# it pays full price for all 40 of a real run.
#
# The world around it:
#
# - After each step the job is saved as JSON. The next step may run on another worker,
#   after a deploy. So `rules` and `tools` can differ from one step to the next, and a job
#   has to keep the ones that it started with. `job` can only hold what JSON can hold.
# - `tools` is a dict of tools by name. Each has a `schema` for the model and a `run`
#   for you. Send the schemas in alphabetical order of their names.
# - `model.ask(tools=..., system=..., messages=...)` gives a reply whose `call` is a
#   dict with a `name` and an `input`.
# - `clock.now()` is a `datetime`.
#
# What it has to do:
#
# - Every request starts with everything that was in the job's request before it. All
#   that's new goes at the end of `messages`, and nothing is dropped.
# - The model is told today's date, written like `27 December 2026`, in a message with
#   the role `system`. That's before the first step, and again when the date has changed.
#   Not at every step.
# - `add_rule` and `withdraw` tell the model at the end of `messages`, with the role
#   `system`. `withdraw` names the tool.
# - If the model asks for a tool that's been withdrawn, the tool doesn't run. The result
#   that's sent back is a dict with an `error` in it, and the job goes on.

import json


def new_job(goal):
    return {"messages": [{"role": "user", "content": goal}],
            "front": None, "told": None, "withdrawn": []}


def add_rule(job, text):
    job["messages"].append({"role": "system", "content": text})


def withdraw(job, name):
    job["withdrawn"].append(name)
    add_rule(job, f"{name} has been withdrawn. Don't use it.")


def step(job, rules, tools, model, clock):
    if job["front"] is None:
        offered = [tools[name].schema for name in sorted(tools)]
        job["front"] = {"tools": offered, "system": rules}
    today = f"{clock.now():%d %B %Y}"
    if job["told"] != today:
        add_rule(job, f"Today is {today}.")
        job["told"] = today
    reply = model.ask(**job["front"], messages=job["messages"])
    job["messages"].append(
        {"role": "assistant", "content": reply.call})
    name = reply.call["name"]
    if name in job["withdrawn"]:
        result = {"error": f"{name} has been withdrawn"}
    else:
        result = tools[name].run(**reply.call["input"])
    job["messages"].append(
        {"role": "user", "content": json.dumps(result)})


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from datetime import datetime, timedelta


class Clock:
    def __init__(self, *when):
        self.t = datetime(*when)

    def now(self):
        return self.t


class Tool:
    def __init__(self, name, ran, about=""):
        self.schema = {"name": name, "description": f"Use {name}. {about}", "input": {"n": "number"}}
        self.name, self.ran = name, ran

    def run(self, n):
        self.ran.append((self.name, n))
        return {"text": f"{self.name} gave {n}"}


class Model:
    """Asks for the tool in its script, and remembers what it was sent."""

    def __init__(self, script=()):
        self.script, self.asked = dict(script), []

    def ask(self, tools, system, messages):
        n = len(self.asked)
        self.asked.append(json.dumps({"tools": tools, "system": system, "messages": messages}))
        return type("Reply", (), {"call": {"name": self.script.get(n, "read_page"), "input": {"n": n}}})()


NAMES = ["read_page", "get_document", "email_supplier", "add_note", "find_clause", "sum_up"]


def toolbox(ran, turn=0, about=""):
    order = NAMES[turn % 6:] + NAMES[:turn % 6]
    return {name: Tool(name, ran, about) for name in order}


def run(steps, script=(), between=lambda n, job: None, start=(2026, 12, 27, 9, 0), minutes=1, deploy=999):
    """Each step on another worker, and the job goes through JSON in between."""
    job, model, clock, ran = new_job("Can we still cancel Acme's contract?"), Model(script), Clock(*start), []
    for n in range(steps):
        between(n, job)
        job = json.loads(json.dumps(job))
        new = n >= deploy
        step(job, "New rules" if new else "Rules", toolbox(ran, n, "Version 2" if new else ""), model, clock)
        clock.t += timedelta(minutes=minutes)
    return [json.loads(text) for text in model.asked], model.asked, ran


def moved(asked):
    """The first step whose request doesn't start with the one before it."""
    for n in range(1, len(asked)):
        (old, new) = json.loads(asked[n - 1]), json.loads(asked[n])
        for part in ("tools", "system"):
            if json.dumps(old[part]) != json.dumps(new[part]):
                return f"step {n + 1}: {part}"
        if json.dumps(new["messages"][: len(old["messages"])]) != json.dumps(old["messages"]):
            return f"step {n + 1}: messages"
    return None


def notes(request, text):
    return [i for i, m in enumerate(request["messages"]) if m["role"] == "system" and text in m["content"]]


asked, raw, ran = run(3)
check("three steps, a minute apart, on three workers: what moved", moved(raw), None)
check("the tools are in alphabetical order", [t["name"] for t in asked[0]["tools"]], sorted(NAMES))
check("the rules are in the system prompt", "Rules" in str(asked[0]["system"]), True)
check("the goal comes first", asked[0]["messages"][0], {"role": "user", "content": "Can we still cancel Acme's contract?"})
check("the model is told the date before its first step", len(notes(asked[0], "27 December 2026")), 1)
check("and not again at every step", len(notes(asked[2], "27 December 2026")), 1)
check("the tools ran", ran, [("read_page", 0), ("read_page", 1), ("read_page", 2)])

asked, raw, ran = run(40)
check("40 steps: what moved", moved(raw), None)
check("the model still has the goal at step 40", asked[-1]["messages"][0]["content"], "Can we still cancel Acme's contract?")
check("and all 39 results", sum("read_page gave" in str(m["content"]) for m in asked[-1]["messages"]), 39)
check("and its own 39 calls", sum(m["role"] == "assistant" for m in asked[-1]["messages"]), 39)

asked, raw, ran = run(6, deploy=3)
check("a deploy after step 3 changes the rules and the tools: what moved", moved(raw), None)

asked, raw, ran = run(4, start=(2026, 12, 31, 23, 58))
check("a job that runs past midnight: what moved", moved(raw), None)
check("at 23:59 it knows the date", (len(notes(asked[1], "31 December 2026")), len(notes(asked[1], "01 January 2027"))), (1, 0))
check("at 00:00 it's told the new one, at the end", notes(asked[2], "01 January 2027"), [len(asked[2]["messages"]) - 1])
check("and at 00:01 that isn't said again", len(notes(asked[3], "01 January 2027")), 1)

asked, raw, ran = run(4, start=(2026, 11, 27, 9, 0), minutes=60 * 24 * 30)
check("steps that are a month apart: the date each time", [len(notes(r, d)) for r, d in zip(asked, ("27 November 2026", "27 December 2026", "26 January 2027", "25 February 2027"))], [1, 1, 1, 1])

RULE = "Nothing goes to a supplier without a lawyer."
asked, raw, ran = run(8, between=lambda n, job: add_rule(job, RULE) if n == 4 else None)
check("a new rule before step 5: what moved", moved(raw), None)
check("step 4 doesn't have it, and step 5 has it at the end", (notes(asked[3], RULE), notes(asked[4], RULE)), ([], [len(asked[4]["messages"]) - 1]))
check("and step 8 has it once", len(notes(asked[7], RULE)), 1)

asked, raw, ran = run(8, {2: "email_supplier", 5: "email_supplier"}, lambda n, job: withdraw(job, "email_supplier") if n == 4 else None)
check("a tool is withdrawn before step 5: what moved", moved(raw), None)
check("the model is told", notes(asked[4], "email_supplier"), [len(asked[4]["messages"]) - 1])
check("the email before that was sent, and the one after it wasn't", [r for r in ran if r[0] == "email_supplier"], [("email_supplier", 2)])
answer = asked[6]["messages"][-1]
check("the model gets an answer to the call that was refused", answer["role"] == "user" and "error" in json.loads(answer["content"]), True)
check("and the job goes on", ran[-2:], [("read_page", 6), ("read_page", 7)])

one, two = run(1)[0][0], new_job("Another supplier")
model = Model()
step(two, "Rules for today's jobs", toolbox([], 3), model, Clock(2026, 12, 27, 9, 0))
check("a job that starts after a deploy gets the new rules", "Rules for today's jobs" in str(json.loads(model.asked[0])["system"]), True)
check("another job on another worker has the same tools in the same order", json.loads(model.asked[0])["tools"] == one["tools"], True)
