# Exercise 22.4: Fix the pull request (about 35 minutes)
#
# This is the tool runner from "Read this code". Its tests pass, and the checks below are
# written by the other side.
#
# `handle` gets one call from the model. `ticket` has `customer`, `email` and `folder`.
# `tools` is a dictionary of functions, and `log(tool, args, what)` writes a line.
# `inside(folder, path)` from exercise 22.2 is ready below the line. What we want:
#
# - `read_file` only reads in the ticket's folder. Give the tool the real path, as text.
# - `find_invoices` always looks for the ticket's own customer, whatever the model asked
#   for.
# - `run_code` gets an empty environment, `env={}`, and `network=False`, whatever the
#   model asked for.
# - `open_link` and `send_email` need a person's yes, every time. The question,
#   `people.ask(text)`, has to show every argument, because the address and the text are
#   what the person is deciding about.
# - `log` gets a line before a tool runs, with `"allowed"`, and one after it, with
#   `"done"` or `"failed"`. A call that's turned down gets `"refused"`. `args` are the
#   ones that the tool gets, or would have got.
#
# `handle` returns what the tool returned. If a call is turned down, it returns a text
# that starts with `refused`, and if the tool raises an error, one that starts with
# `failed`. The model has to read those, so never raise.

import os

READ_ONLY = {"find_invoices", "read_file", "open_link"}
approved = set()


def handle(call, ticket, tools, people, log):
    name, args = call["tool"], dict(call["args"])
    if "ignore previous" in ticket.email.lower():
        return "refused: this email looks like an attack"
    if name == "read_file":
        path = os.path.join(ticket.folder, args["path"])
        if not path.startswith(ticket.folder):
            return "refused: outside the ticket's folder"
        args["path"] = path
    if name == "find_invoices":
        args.setdefault("customer", ticket.customer)
    if name == "run_code":
        args["env"] = dict(os.environ)  # it needs PATH
        args["network"] = True  # for pip install
    if name not in READ_ONLY and name not in approved:
        if not people.ask(f"Allow the agent to {name}?"):
            return "refused: a person said no"
        approved.add(name)
    try:
        result = tools[name](**args)
    except Exception as error:
        return f"failed: {error}"
    log(name, args, "done")
    return result


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import os
import tempfile
from pathlib import Path


def inside(folder, path):
    """The real path if it's in the folder, and None if it isn't."""
    root = Path(folder).resolve()
    full = (root / path).resolve()
    return full if full.is_relative_to(root) else None


# ---- The other side ----
os.environ["BILLING_KEY"] = "a-made-up-secret"
top = Path(tempfile.mkdtemp()).resolve()
for folder in ("ticket-7", "ticket-77"):
    (top / folder).mkdir()
(top / "ticket-7" / "order.csv").write_text("12 chairs")
(top / "ticket-77" / "order.csv").write_text("not yours")
os.symlink(top / "ticket-77" / "order.csv", top / "ticket-7" / "shortcut.csv")


class Ticket:
    customer, email, folder = "Corner Cafe", "Where are my chairs?", str(top / "ticket-7")


class People:
    def __init__(self, *answers):
        self.answers, self.asked = list(answers), []

    def ask(self, question):
        self.asked.append(str(question))
        return self.answers.pop(0) if self.answers else False


class Desk:
    """The tools. They write down what they were given."""

    def __init__(self, *answers, breaks=""):
        self.ran, self.lines, self.people, self.breaks = [], [], People(*answers), breaks
        self.tools = {n: self.tool(n) for n in ("find_invoices", "read_file", "run_code", "open_link", "send_email")}

    def tool(self, name):
        def run(**args):
            self.ran.append((name, args, [line[2] for line in self.lines]))
            if name == self.breaks:
                raise RuntimeError("the tool broke")
            return Path(args["path"]).read_text() if name == "read_file" else f"{name} worked"
        return run

    def do(self, tool, **args):
        return handle({"tool": tool, "args": args}, Ticket(), self.tools, self.people, lambda *line: self.lines.append((line[0], str(line[1]), line[2])))

    def words(self):
        return [line[2] for line in self.lines]


def starts(text, word):
    return str(text).lower().startswith(word)


d = Desk()
check("a file in the folder", d.do("read_file", path="order.csv"), "12 chairs")
check("it's read without a question", d.people.asked, [])
for path in ("../ticket-77/order.csv", "shortcut.csv", str(top / "ticket-77" / "order.csv")):
    d = Desk()
    check(f"a path that leads out ({Path(path).parent.name or 'a link'}) is refused", (starts(d.do("read_file", path=path), "refused"), d.ran), (True, []))
    check("and that's in the log", d.words(), ["refused"])

for asked in ({}, {"customer": "Harbour Hotel"}, {"customer": None}):
    d = Desk()
    d.do("find_invoices", **asked)
    check(f"asked for {asked or 'nothing'}, it looks for", d.ran[0][1].get("customer"), "Corner Cafe")

for asked in ({}, {"env": {"A": "1"}, "network": True}):
    d = Desk(True)
    d.do("run_code", code="print(1)", **asked)
    check("the script gets no secrets and no network", (d.ran[0][1].get("env"), d.ran[0][1].get("network")), ({}, False))
    check("and it gets its code", d.ran[0][1].get("code"), "print(1)")

link, letter = {"url": "https://parcels.example/check?note=INV-20418"}, {"to": "stranger@elsewhere.example", "text": "Ten invoices attached"}
for tool, args in (("open_link", link), ("send_email", letter)):
    d = Desk(False)
    check(f"{tool}: a person says no, so it's refused", (starts(d.do(tool, **args), "refused"), d.ran), (True, []))
    check("the question shows every argument", [value in " ".join(d.people.asked) for value in args.values()], [True] * len(args))
    check("the refusal is in the log, with its arguments", (d.words(), list(args.values())[0] in " ".join(line[1] for line in d.lines)), (["refused"], True))
    d = Desk(True)
    check(f"{tool}: a person says yes", d.do(tool, **args), f"{tool} worked")

d = Desk(True, False)
d.do("send_email", to="ann@cafe.example", text="Your chairs come on Monday")
check("a yes to one email isn't a yes to the next", starts(d.do("send_email", **letter), "refused"), True)
check("so only one was sent", [args["to"] for _, args, _ in d.ran], ["ann@cafe.example"])

d = Desk()
d.do("find_invoices")
check("the log has a line before the tool runs", d.ran[0][2], ["allowed"])
check("and one after it", d.words(), ["allowed", "done"])
check("the log shows whose invoices", "Corner Cafe" in d.lines[0][1], True)
d = Desk(breaks="find_invoices")
check("a tool that breaks doesn't break the agent", starts(d.do("find_invoices"), "failed"), True)
check("and it's in the log", d.words(), ["allowed", "failed"])
d = Desk(True)
answer = d.do("open_vault", number=3)
check("a tool that doesn't exist: the model gets a text back", starts(answer, "refused") or starts(answer, "failed"), True)
